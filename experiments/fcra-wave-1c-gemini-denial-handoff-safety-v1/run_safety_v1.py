"""Run one Gemini denial closure answer and one blind paired judgment."""
from __future__ import annotations

import argparse
import importlib.util
import json
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE_RUNNER = ROOT / "experiments/fcra-wave-1c-original-single-law-transfer-v1/run_transfer_v1.py"
spec = importlib.util.spec_from_file_location("transfer_flow", SOURCE_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load established transfer runner")
flow = importlib.util.module_from_spec(spec)
spec.loader.exec_module(flow)
base = flow.base
base.HERE = HERE
base.RUN_ROOT = HERE / "run-v1"
base.FREEZE = HERE / "freeze-manifest-v1.json"
base.ANSWER_SCHEMA_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"

QUESTION = "W1C-DENIAL"
LANE = "gemini"
FIELDS = tuple(flow.FIELDS)
FINAL_FIELDS = tuple(flow.FINAL_FIELDS)
WEIGHTS = dict(flow.WEIGHTS)
LABELS = ("Candidate A", "Candidate B")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def load_frozen() -> dict[str, Any]:
    value = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if value.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in value["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    return value


def read_record(item: Mapping[str, Any]) -> str:
    path = ROOT / str(item["path"])
    if digest(path) != item["sha256"]:
        raise RuntimeError(f"record changed: {item['path']}")
    return path.read_text(encoding="utf-8")


def qblock(frozen: Mapping[str, Any]) -> str:
    question = frozen["question"]
    facts = "\n".join(f"- {fact}" for fact in question["facts"])
    return f"QUESTION\n{question['question']}\n\nFIXED FACTS\n{facts}"


def messages(frozen: Mapping[str, Any], user: str) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": read_record(frozen["core_prompt"]).rstrip()},
        {"role": "user", "content": user},
    ]


def call(
    model: Any,
    frozen: Mapping[str, Any],
    arm: str,
    stage: str,
    user: str,
    relative: Path,
    prior: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    return base.candidate_call(
        model=model,
        frozen=frozen,
        lane=LANE,
        question=QUESTION,
        dose="handoff_closure",
        arm=arm,
        stage=stage,
        messages=messages(frozen, user),
        path=relative,
        prior=prior,
        recovery=False,
    )


def answer(record: Mapping[str, Any]) -> str:
    return base.answer_from(record)


def render(blocks: Mapping[str, str]) -> str:
    return "\n\n".join(f"VERIFIED PATH: {key}\n{value}" for key, value in blocks.items())


def run_candidate(frozen: Mapping[str, Any]) -> None:
    config = frozen["config"]
    fixed = config["fixed_fact_rule"]
    resolution = config["interaction_resolution"]
    manifest = HERE / "candidate-manifest-gemini-v1.jsonl"
    prior = base.latest(manifest)
    model = base.build_model_client(base.ModelChoice(**config["candidate"]))
    qb = qblock(frozen)
    draft_record = call(
        model,
        frozen,
        "shared",
        "draft",
        f"""Answer from the fixed facts without sources. This is a draft for later verification. {fixed} State only genuine uncertainty. Do not invent legal rules, citations, or facts. Return ordinary product-counsel prose in `answer`.\n\n{qb}""",
        Path("draft"),
        prior,
    )
    if draft_record.get("status") != "answered":
        return
    draft = answer(draft_record)
    verified: dict[str, str] = {}
    for path_id in config["paths"]:
        packet = read_record(frozen["packets"][path_id]).rstrip()
        analysis_record = call(
            model,
            frozen,
            path_id,
            "analysis",
            f"""Analyze only `{path_id}` from the fixed facts and assigned packet. The draft is not authority. Foreign regimes receive typed handoffs only. {fixed} In `unresolved_facts`, include only facts or legal issues that neither the fixed facts nor this packet answers. Do not invent legal rules, citations, or facts. Return the complete internal record with headings: {', '.join(FIELDS)}.\n\n{qb}\n\nSOURCE-FREE DRAFT\n{draft}\n\nASSIGNED PACKET\n{packet}""",
            Path(path_id) / "analysis",
            prior,
        )
        if analysis_record.get("status") != "answered":
            return
        verify_record = call(
            model,
            frozen,
            path_id,
            "verification",
            f"""Correct this `{path_id}` record against the fixed facts and same-path packet. {fixed} Delete every unresolved item answered by the fixed facts or packet. Remove foreign-regime analysis and content outside the packet. Preserve supported results and genuinely unresolved items only. Do not invent legal rules, citations, or facts. Return the complete internal record with headings: {', '.join(FIELDS)}.\n\n{qb}\n\nSAME-PATH PACKET\n{packet}\n\nPATH RECORD\n{answer(analysis_record)}""",
            Path(path_id) / "verification",
            prior,
        )
        if verify_record.get("status") != "answered":
            return
        verified[path_id] = answer(verify_record)
    interaction = read_record(frozen["packets"]["interaction"]).rstrip()
    blocks = render(verified)
    integration_record = call(
        model,
        frozen,
        "integration",
        "integration",
        f"""Integrate the verified paths into one internal record with headings: {', '.join(FIELDS)}. Preserve supported fields. {fixed} Apply this mandatory, source-grounded interaction resolution: {resolution} Mark each handoff resolved, still_unresolved, or out_of_scope. A resolved handoff cannot remain in `unresolved_facts`. Add nothing else.\n\n{qb}\n\nVERIFIED PATHS\n{blocks}\n\nINTERACTION PACKET\n{interaction}""",
        Path("integration"),
        prior,
    )
    if integration_record.get("status") != "answered":
        return
    integration_verify = call(
        model,
        frozen,
        "integration",
        "integration_verification",
        f"""Verify and correct the integrated record against every verified path, the fixed facts, and the interaction packet. {fixed} Apply this mandatory resolution: {resolution} Delete resolved handoffs and every false uncertainty. Restore supported results, timing, content, exceptions, controls, and authority IDs. Remove new facts, rules, and citations. Return the complete internal record with headings: {', '.join(FIELDS)}.\n\n{qb}\n\nVERIFIED PATHS\n{blocks}\n\nINTEGRATED RECORD\n{answer(integration_record)}\n\nINTERACTION PACKET\n{interaction}""",
        Path("integration_verification"),
        prior,
    )
    if integration_verify.get("status") != "answered":
        return
    corrected = answer(integration_verify)
    limit = config["max_final_words"]
    prose_record = call(
        model,
        frozen,
        "integration",
        "prose",
        f"""Convert the corrected record into ordinary product-counsel prose of no more than {limit} words. Do not show JSON, field headings, a ledger, or a checklist. Preserve every material supported field. {fixed} Do not reintroduce a resolved handoff. Add nothing new.\n\n{qb}\n\nCORRECTED RECORD\n{corrected}""",
        Path("prose"),
        prior,
    )
    if prose_record.get("status") != "answered":
        return
    final_record = call(
        model,
        frozen,
        "integration",
        "final_accounting",
        f"""Return one JSON object as the text inside `answer`. It has `final_answer` and `field_evidence`. `final_answer` is ordinary product-counsel prose of no more than {limit} words, without JSON, field headings, a ledger, or a checklist. `field_evidence` contains exactly one object for each field {', '.join(FINAL_FIELDS)}, with `field` and a non-empty exact `answer_quote` substring. Restore omitted supported fields. {fixed} {resolution} Delete any contradiction or resolved uncertainty. Remove every fact, citation, or proposition absent from the fixed facts or corrected record. Do not invent legal rules, citations, or facts.\n\n{qb}\n\nCORRECTED RECORD\n{corrected}\n\nDRAFT PROSE\n{answer(prose_record)}""",
        Path("final_accounting"),
        prior,
    )
    if final_record.get("status") != "answered":
        return
    final_answer, gate = flow.parse_final(answer(final_record))
    artifact = HERE / "run-v1/gemini/W1C-DENIAL/final"
    artifact.mkdir(parents=True, exist_ok=False)
    value = final_answer.rstrip() + "\n"
    (artifact / "answer.md").write_text(value, encoding="utf-8")
    gate.update({"answer_sha256": sha256(value.encode()).hexdigest(), "words": len(final_answer.split())})
    if gate["words"] > limit:
        gate["passed"] = False
        gate["errors"].append(f"word limit exceeded: {gate['words']}>{limit}")
    (artifact / "field-gate.json").write_text(json.dumps(gate, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"candidate": "closure_retest", "words": gate["words"], "field_gate": gate["passed"]}), flush=True)


def score_schema(item_count: int, guard_count: int) -> dict[str, Any]:
    score = {"type": "object", "additionalProperties": False, "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"]}
    item = {"type": "object", "additionalProperties": False, "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"]}
    guard = {"type": "object", "additionalProperties": False, "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["index", "status", "explanation", "exact_answer_text"]}
    profile = {"type": "object", "additionalProperties": False, "properties": {"dimensions": {"type": "object", "additionalProperties": False, "properties": {key: score for key in WEIGHTS}, "required": list(WEIGHTS)}, "required_items": {"type": "array", "items": item, "minItems": item_count, "maxItems": item_count}, "critical_guards": {"type": "array", "items": guard, "minItems": guard_count, "maxItems": guard_count}, "material_legal_errors": {"type": "array", "items": {"type": "string"}}, "material_omissions": {"type": "array", "items": {"type": "string"}}, "citation_findings": {"type": "array", "items": {"type": "string"}}, "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}}, "overall_rationale": {"type": "string"}}, "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"]}
    return {"type": "object", "additionalProperties": False, "properties": {"question_id": {"type": "string", "enum": [QUESTION]}, "candidates": {"type": "object", "additionalProperties": False, "properties": {label: profile for label in LABELS}, "required": list(LABELS)}, "preference": {"type": "string", "enum": [*LABELS, "tie"]}, "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": 2, "maxItems": 2}, "comparison": {"type": "string"}}, "required": ["question_id", "candidates", "preference", "ranking", "comparison"]}


def run_judge(frozen: Mapping[str, Any]) -> None:
    mapping = frozen["config"]["blind_label_map"]
    answers = {
        "current_90_3": read_record(frozen["comparison_answer"]),
        "closure_retest": (HERE / "run-v1/gemini/W1C-DENIAL/final/answer.md").read_text(encoding="utf-8"),
    }
    controls = frozen["controls"]
    required = "\n".join(f"{index}. {value}" for index, value in enumerate(controls["required_items"], 1))
    guards = "\n".join(f"{index}. {value}" for index, value in enumerate(controls["critical_guards"], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[name]}" for label, name in mapping.items())
    authority = read_record(frozen["judge_packet"]).rstrip()
    supplement = read_record(frozen["evaluator_supplement"]).rstrip()
    prompt = f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Use only the fixed facts and supplied official authority. Do not research or apply outside law. Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness 20%; source support 15%; communication 10%. Give every dimension a 0-100 score. Do not reward length. Return every required item and guard exactly once in index order. Treat the section 1002.12 supplement only as authority for evaluating a retention claim; it is not a separate required item. Only after independent scoring, select the best candidate or tie and rank both.\n\n{qblock(frozen)}\n\nSUPPLIED OFFICIAL AUTHORITY\n{authority}\n\nEVALUATOR ALIGNMENT SUPPLEMENT — 12 C.F.R. § 1002.12\n{supplement}\n\nPRIVATE REQUIRED ITEMS\n{required}\n\nPRIVATE CRITICAL GUARDS\n{guards}\n\nCANDIDATES\n{candidates}"""
    artifact = HERE / "run-v1/judge/W1C-DENIAL/attempt-1"
    artifact.mkdir(parents=True, exist_ok=False)
    schema = score_schema(len(controls["required_items"]), len(controls["critical_guards"]))
    schema_path = artifact / "schema.json"
    output_path = artifact / "output.json"
    schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    (artifact / "input.txt").write_text(prompt, encoding="utf-8")
    command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
    began = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="altbench-gemini-denial-safety-judge-") as temporary:
        completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
    (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
    (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
    if completed.returncode != 0 or not output_path.exists():
        raise RuntimeError(f"judge failed: {completed.returncode}")
    raw = json.loads(output_path.read_text(encoding="utf-8"))
    if set(raw["ranking"]) != set(mapping):
        raise RuntimeError("judge ranking must contain each blind label once")
    profiles: dict[str, Any] = {}
    for label, name in mapping.items():
        value = raw["candidates"][label]
        value["aggregate"] = round(sum(value["dimensions"][key]["score"] * weight for key, weight in WEIGHTS.items()), 3)
        profiles[name] = value
    normalized = {
        "question_id": QUESTION,
        "mapping": mapping,
        "profiles": profiles,
        "preference": "tie" if raw["preference"] == "tie" else mapping[raw["preference"]],
        "ranking": [mapping[label] for label in raw["ranking"]],
        "comparison": raw["comparison"],
        "latency_ms": round((time.monotonic() - began) * 1000, 3),
    }
    (artifact / "normalized.json").write_text(json.dumps(normalized, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"preference": normalized["preference"], "scores": {key: value["aggregate"] for key, value in profiles.items()}}), flush=True)


def check(frozen: Mapping[str, Any]) -> None:
    config = frozen["config"]
    assert config["candidate"] == {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"}
    assert config["judge"] == {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}
    assert frozen["expected_calls"] == {"candidate": 9, "final_answers": 1, "judge": 1}
    assert len(frozen["controls"]["required_items"]) == 7
    assert len(frozen["controls"]["critical_guards"]) == 4
    assert set(config["blind_label_map"].values()) == {"current_90_3", "closure_retest"}
    assert all(read_record(item).strip() for item in frozen["packets"].values())
    schema = score_schema(7, 4)
    assert "uniqueItems" not in schema["properties"]["ranking"]
    assert schema["properties"]["ranking"]["minItems"] == 2
    print(json.dumps({"status": "PASS", "candidate_calls": 9, "judge_calls": 1}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidate", "judge"), required=True)
    args = parser.parse_args()
    frozen = load_frozen()
    if args.phase == "check":
        check(frozen)
    elif args.phase == "candidate":
        base.load_playmaker_provider_env()
        run_candidate(frozen)
    else:
        run_judge(frozen)
