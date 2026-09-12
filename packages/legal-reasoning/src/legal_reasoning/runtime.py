"""One visible learner call. Public payload construction never accepts a private key."""
from __future__ import annotations

import json
import time

from .authority import packet
from .contracts import Authority, Model, ModelRunner, PublicCase, Request, Scope, SetupError, Skill
from .skills import render_skill
from .storage import digest


def learner_request(case: PublicCase, sources: list[Authority], skill: Skill | None, lane: str,
                    model: Model, core_prompt: str, call_id: str, output_chars: int,
                    max_input_chars: int, history: list[dict[str, str]] | None = None) -> Request:
    if type(case) is not PublicCase:
        raise SetupError("runtime accepts only PublicCase")
    if [a.id for a in sources] != case.source_versions:
        raise SetupError("runtime packet differs from public case snapshot")
    for a in sources:
        if (a.workspace_id, a.workflow_id) != (case.workspace_id, case.workflow_id):
            raise SetupError("cross-workflow runtime source")
    if skill and (skill.workspace_id, skill.workflow_id) != (case.workspace_id, case.workflow_id):
        raise SetupError("cross-workflow runtime skill")
    public = {"question": case.question, "facts": case.facts, "as_of": case.as_of,
              "response_type": case.response_type, "authority": packet(sources)}
    messages = [{"role": "system", "content": core_prompt + "\n\n" + render_skill(skill, lane)
                 + f"\nReturn at most {output_chars} characters. Use only the supplied evidence."},
                *(history or []), {"role": "user", "content": json.dumps(public, ensure_ascii=False)}]
    if any(set(m) != {"role", "content"} or m["role"] not in {"user", "assistant", "system"} for m in messages):
        raise SetupError("invalid isolated history")
    if sum(len(m["content"]) for m in messages) > max_input_chars:
        raise SetupError("complete packet exceeds input ceiling; no truncation is permitted")
    request = Request(call_id=call_id, role="learner", model=model, messages=messages, output_chars=output_chars,
                      output_schema={"type": "object", "properties": {"answer": {"type": "string"}},
                                     "required": ["answer"], "additionalProperties": False})
    if len(request.rendered_prompt()) > max_input_chars:
        raise SetupError("complete packet and schema exceed input ceiling; no truncation is permitted")
    return request


def solve(runner: ModelRunner, request: Request) -> dict:
    if request.role != "learner":
        raise SetupError("solve requires a learner request")
    started = time.monotonic()
    response = runner.run(request)
    # A parse diagnostic never erases useful prose and never triggers another call.
    answer = response.text
    parsed = response.parsed
    if parsed is None:
        try:
            parsed = json.loads(response.text)
        except (ValueError, TypeError):
            pass
    if isinstance(parsed, dict) and isinstance(parsed.get("answer"), str) and parsed["answer"].strip():
        answer = parsed["answer"]
    errors = list(response.diagnostics)
    if len(response.text) > request.output_chars:
        errors.append("output ceiling exceeded; full usable output preserved")
    if len(response.attempts) != 1:
        errors.append("one-call attempt contract violated")
    return {"answer": answer, "available": bool(answer.strip()), "raw_text": response.text,
            "input_hash": digest(request), "output_hash": digest(response.text),
            "evidence_valid": bool(answer.strip()) and not errors, "diagnostics": errors,
            "attempts": response.attempts, "fixture": response.fixture,
            "metrics": {"input_tokens": None, "output_tokens": None, "cost_usd": None,
                        "latency_ms": (time.monotonic() - started) * 1000, **response.metrics}}
