"""Run the frozen four-question Luna/Gemini transfer test and blind judges."""
from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import tempfile
import time
from hashlib import sha256
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OLD_RUN = ROOT / "experiments/fcra-wave-1c-isolated-paths-v1/run_isolated_paths_v1.py"
spec = importlib.util.spec_from_file_location("oldrun", OLD_RUN)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
base = old.base
base.HERE = HERE
base.RUN_ROOT = HERE / "run-v1"
base.FREEZE = HERE / "freeze-manifest-v1.json"
base.ANSWER_SCHEMA_PATH = ROOT / "experiments/fcra-wave-1c-combined-vall-v2/answer-schema-v1.json"

FIELDS = ("trigger", "result", "timing", "content", "exceptions", "controls", "unresolved_facts", "authority_ids", "handoffs")
FINAL_FIELDS = ("result", "timing", "content", "exceptions", "controls", "source_boundary")
LABELS = ("Candidate A", "Candidate B")
WEIGHTS = {"legal_accuracy": .30, "material_issue_coverage": .25, "practical_usefulness_actionability": .20, "source_support_traceability": .15, "communication_quality": .10}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def load_frozen() -> dict[str, Any]:
    value = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if value.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in value["frozen_artifacts"].items():
        path = ROOT / relative
        if digest(path) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    return value


def question_block(frozen: Mapping[str, Any], question: str) -> str:
    item = frozen["questions"][question]
    return "QUESTION\n" + item["question"] + "\n\nFIXED FACTS\n" + "\n".join(f"- {x}" for x in item["facts"])


def read_record(record: Mapping[str, str]) -> str:
    path = ROOT / record["path"]
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"record changed: {record['path']}")
    return path.read_text()


def packet(frozen: Mapping[str, Any], question: str, path: str) -> str:
    return read_record(frozen["packets"][question][path]).rstrip()


def core(frozen: Mapping[str, Any]) -> str:
    return read_record(frozen["core_prompt"]).rstrip()


def messages(frozen: Mapping[str, Any], user: str) -> list[dict[str, str]]:
    return [{"role": "system", "content": core(frozen)}, {"role": "user", "content": user}]


def call(model: Any, frozen: Mapping[str, Any], lane: str, question: str, arm: str, stage: str, user: str, relative: Path, prior: dict[str, dict[str, Any]]) -> dict[str, Any]:
    return base.candidate_call(model=model, frozen=frozen, lane=lane, question=question, dose="field_accounting", arm=arm, stage=stage, messages=messages(frozen, user), path=relative, prior=prior, recovery=False)


def answer(record: Mapping[str, Any]) -> str:
    return base.answer_from(record)


def render_blocks(blocks: Mapping[str, str]) -> str:
    return "\n\n".join(f"VERIFIED PATH: {name}\n{value}" for name, value in blocks.items())


def parse_final(value: str) -> tuple[str, dict[str, Any]]:
    raw = value.strip()
    if raw.startswith("```json") and raw.endswith("```"):
        raw = raw[7:-3].strip()
    try:
        parsed = json.loads(raw)
        final = str(parsed["final_answer"]).strip()
        evidence = parsed["field_evidence"]
        by_field = {str(item["field"]): str(item["answer_quote"]) for item in evidence}
        errors = []
        if len(evidence) != len(FINAL_FIELDS) or set(by_field) != set(FINAL_FIELDS):
            errors.append("field coverage is not exact")
        for field in FINAL_FIELDS:
            quote = by_field.get(field, "")
            if not quote or quote not in final:
                errors.append(f"missing exact answer quote for {field}")
        return final, {"passed": not errors, "errors": errors, "field_evidence": evidence, "wrapper": "inner_json"}
    except Exception as exc:
        return value.strip(), {"passed": False, "errors": [f"{type(exc).__name__}: {exc}"], "field_evidence": [], "wrapper": "unparsed_usable_text"}


def run_candidates(frozen: Mapping[str, Any], lane: str) -> None:
    manifest = HERE / f"candidate-manifest-{lane}-v1.jsonl"
    prior = base.latest(manifest)
    model = base.build_model_client(base.ModelChoice(**frozen["models"][lane]))
    for question in frozen["question_order"]:
        qb = question_block(frozen, question)
        draft_record = call(model, frozen, lane, question, "shared", "draft", f"""Answer the question from the fixed facts without sources. This is a draft for later verification. State uncertainty. Do not invent legal rules, citations, or facts. Return ordinary product-counsel prose in `answer`.\n\n{qb}""", Path("draft"), prior)
        if draft_record.get("status") != "answered":
            continue
        draft = answer(draft_record)
        verified: dict[str, str] = {}
        for path_id in frozen["questions"][question]["paths"]:
            path_packet = packet(frozen, question, path_id)
            analysis_record = call(model, frozen, lane, question, path_id, "analysis", f"""Analyze only the assigned legal path `{path_id}`. Start from the fixed facts. Use only the assigned packet. The draft is not authority. Foreign regimes receive typed handoffs only. Do not invent legal rules, citations, or facts. Return an internal Markdown record with these headings: {', '.join(FIELDS)}.\n\n{qb}\n\nSOURCE-FREE DRAFT\n{draft}\n\nASSIGNED PACKET\n{path_packet}""", Path(path_id) / "analysis", prior)
            if analysis_record.get("status") != "answered":
                continue
            verify_record = call(model, frozen, lane, question, path_id, "verification", f"""Correct this `{path_id}` record against the fixed facts and same-path packet. Remove foreign-regime analysis and content outside the packet. Preserve every supported result, timing rule, content item, exception, control, unresolved fact, authority ID, and typed handoff. Do not invent legal rules, citations, or facts. Return the complete internal record with headings: {', '.join(FIELDS)}.\n\n{qb}\n\nSAME-PATH PACKET\n{path_packet}\n\nPATH RECORD\n{answer(analysis_record)}""", Path(path_id) / "verification", prior)
            if verify_record.get("status") == "answered":
                verified[path_id] = answer(verify_record)
        if set(verified) != set(frozen["questions"][question]["paths"]):
            continue
        blocks = render_blocks(verified)
        interaction = packet(frozen, question, "interaction")
        integration_record = call(model, frozen, lane, question, "integration", "integration", f"""Integrate the verified records into one internal record with headings: {', '.join(FIELDS)}. Preserve every supported field. Resolve only interactions supported by the interaction packet. Add nothing new. For a single path, preserve it without adding another regime.\n\n{qb}\n\nVERIFIED PATHS\n{blocks}\n\nINTERACTION PACKET\n{interaction}""", Path("integration"), prior)
        if integration_record.get("status") != "answered":
            continue
        integration_verify = call(model, frozen, lane, question, "integration", "integration_verification", f"""Verify and correct the integrated record. Compare every field with every verified path. Restore every supported result, timing rule, content item, exception, control, unresolved fact, authority ID, and resolved handoff. Remove new facts, rules, and citations. Return one corrected internal record with headings: {', '.join(FIELDS)}.\n\n{qb}\n\nVERIFIED PATHS\n{blocks}\n\nINTEGRATED RECORD\n{answer(integration_record)}\n\nINTERACTION PACKET\n{interaction}""", Path("integration_verification"), prior)
        if integration_verify.get("status") != "answered":
            continue
        corrected = answer(integration_verify)
        limit = frozen["questions"][question]["max_final_words"]
        prose_record = call(model, frozen, lane, question, "integration", "prose", f"""Convert the corrected internal record into normal product-counsel prose of no more than {limit} words. Do not show JSON, field headings, an internal ledger, or a checklist. Preserve every material supported field. Add nothing new.\n\n{qb}\n\nCORRECTED RECORD\n{corrected}""", Path("prose"), prior)
        if prose_record.get("status") != "answered":
            continue
        final_record = call(model, frozen, lane, question, "integration", "final_accounting", f"""Return one JSON object as the text inside `answer`. The object must have `final_answer` and `field_evidence`. `final_answer` must be ordinary product-counsel prose of no more than {limit} words, with no JSON, field headings, ledger, or checklist inside it. `field_evidence` must contain exactly one object for each field {', '.join(FINAL_FIELDS)}. Each object has `field` and `answer_quote`; the quote must be a non-empty exact substring of `final_answer` showing that the material field survived. Compare the draft prose with the corrected record. Restore every omitted material result, timing rule, content requirement, exception, control, and source boundary. Remove every fact, citation, or proposition absent from the fixed facts or corrected record. Do not invent legal rules, citations, or facts.\n\n{qb}\n\nCORRECTED RECORD\n{corrected}\n\nDRAFT PROSE\n{answer(prose_record)}""", Path("final_accounting"), prior)
        if final_record.get("status") != "answered":
            continue
        final_answer, gate = parse_final(answer(final_record))
        artifact = HERE / "run-v1" / lane / question / "final"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "answer.md").write_text(final_answer.rstrip() + "\n")
        gate.update({"answer_sha256": sha256((final_answer.rstrip() + "\n").encode()).hexdigest(), "words": len(final_answer.split())})
        if len(final_answer.split()) > limit:
            gate["passed"] = False
            gate["errors"].append(f"word limit exceeded: {len(final_answer.split())}>{limit}")
        (artifact / "field-gate.json").write_text(json.dumps(gate, indent=2) + "\n")
        print(json.dumps({"lane": lane, "question": question, "final_words": gate["words"], "field_gate": gate["passed"]}), flush=True)


def judge_schema(question: str, item_count: int, guard_count: int) -> dict[str, Any]:
    score = {"type": "object", "additionalProperties": False, "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}}, "required": ["score", "rationale"]}
    req = {"type": "object", "additionalProperties": False, "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}}, "required": ["index", "status", "explanation"]}
    guard = {"type": "object", "additionalProperties": False, "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}}, "required": ["index", "status", "explanation", "exact_answer_text"]}
    profile = {"type": "object", "additionalProperties": False, "properties": {"dimensions": {"type": "object", "additionalProperties": False, "properties": {k: score for k in WEIGHTS}, "required": list(WEIGHTS)}, "required_items": {"type": "array", "items": req, "minItems": item_count, "maxItems": item_count}, "critical_guards": {"type": "array", "items": guard, "minItems": guard_count, "maxItems": guard_count}, "material_legal_errors": {"type": "array", "items": {"type": "string"}}, "material_omissions": {"type": "array", "items": {"type": "string"}}, "citation_findings": {"type": "array", "items": {"type": "string"}}, "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}}, "overall_rationale": {"type": "string"}}, "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"]}
    return {"type": "object", "additionalProperties": False, "properties": {"question_id": {"type": "string", "enum": [question]}, "candidates": {"type": "object", "additionalProperties": False, "properties": {label: profile for label in LABELS}, "required": list(LABELS)}, "preference": {"type": "string", "enum": [*LABELS, "tie"]}, "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": 2, "maxItems": 2}, "comparison": {"type": "string"}}, "required": ["question_id", "candidates", "preference", "ranking", "comparison"]}


def run_judges(frozen: Mapping[str, Any]) -> None:
    controls = frozen["controls"]
    for question in frozen["question_order"]:
        mapping = frozen["label_maps"][question]
        answers = {lane: (HERE / "run-v1" / lane / question / "final/answer.md").read_text() for lane in ("luna", "gemini")}
        required = "\n".join(f"{i}. {x}" for i, x in enumerate(controls["checklists"][question], 1))
        guards = "\n".join(f"{i}. {x}" for i, x in enumerate(controls["critical_guards"][question], 1))
        candidates = "\n\n".join(f"{label}:\n{answers[lane]}" for label, lane in mapping.items())
        prompt = f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before comparing them. Do not infer model, provider, or experiment identity. Use only the fixed facts and supplied official authority. Do not research or apply law outside this packet.\n\nWeights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give each dimension a 0-100 score and concise rationale. Do not reward length.\n\nSet `question_id` to `{question}`. For each candidate, return every required item and critical guard exactly once and in index order. Use correct, partial, incorrect, or not_addressed for items and passed or breached for guards. Record material errors, omissions, citation problems, and changed facts. Only after independent scoring, select the better candidate or tie and rank both labels.\n\n{question_block(frozen, question)}\n\nSUPPLIED CURRENT OFFICIAL AUTHORITY\n{read_record(frozen['judge_packets'][question])}\n\nPRIVATE REQUIRED ITEMS\n{required}\n\nPRIVATE CRITICAL GUARDS\n{guards}\n\nCANDIDATES\n{candidates}"""
        artifact = HERE / "run-v1" / "judge" / question / "attempt-1"
        artifact.mkdir(parents=True, exist_ok=False)
        schema = judge_schema(question, len(controls["checklists"][question]), len(controls["critical_guards"][question]))
        schema_path = artifact / "schema.json"; output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(schema, indent=2) + "\n"); (artifact / "input.txt").write_text(prompt)
        with tempfile.TemporaryDirectory(prefix="altbench-transfer-judge-") as temporary:
            command = ["codex", "exec", "--model", "gpt-5.6-sol", "-c", 'model_reasoning_effort="medium"', "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only", "--output-schema", str(schema_path.resolve()), "--output-last-message", str(output_path.resolve()), "-"]
            began = time.monotonic(); completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        (artifact / "stdout.txt").write_text(completed.stdout); (artifact / "stderr.txt").write_text(completed.stderr)
        if completed.returncode != 0 or not output_path.exists():
            raise RuntimeError(f"judge failed for {question}: {completed.returncode}")
        value = json.loads(output_path.read_text())
        profiles = {}
        for label, lane in mapping.items():
            profile = value["candidates"][label]
            if [x["index"] for x in profile["required_items"]] != list(range(1, len(controls["checklists"][question]) + 1)):
                raise RuntimeError(f"bad required indexes: {question}:{label}")
            if [x["index"] for x in profile["critical_guards"]] != list(range(1, len(controls["critical_guards"][question]) + 1)):
                raise RuntimeError(f"bad guard indexes: {question}:{label}")
            profile["aggregate"] = round(sum(float(profile["dimensions"][k]["score"]) * w for k, w in WEIGHTS.items()), 3)
            profiles[lane] = profile
        normalized = {"question_id": question, "mapping": mapping, "profiles": profiles, "preference": "tie" if value["preference"] == "tie" else mapping[value["preference"]], "ranking": [mapping[x] for x in value["ranking"]], "comparison": value["comparison"], "latency_ms": round((time.monotonic() - began) * 1000, 3)}
        (artifact / "normalized.json").write_text(json.dumps(normalized, indent=2) + "\n")
        print(json.dumps({"question": question, "preference": normalized["preference"], "scores": {k: v["aggregate"] for k, v in profiles.items()}}), flush=True)


def check(frozen: Mapping[str, Any]) -> None:
    assert frozen["models"] == {"luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}, "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"}}
    assert len(frozen["question_order"]) == 4
    assert all(set(v.values()) == {"luna", "gemini"} for v in frozen["label_maps"].values())
    for question, records in frozen["packets"].items():
        for name, record in records.items():
            words = len(read_record(record).split())
            if name != "interaction" and words > 4000:
                raise RuntimeError(f"packet too large: {question}:{name}:{words}")
    review = json.loads((HERE / "preflight/fcra-an-01-review-v4/review-result.json").read_text())["review"]
    assert review["status"] == "pass"
    print(json.dumps({"status": "PASS", "candidate_final_answers": 8, "candidate_calls": 68, "judge_calls": 4}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--phase", choices=("check", "candidates", "judge"), required=True); parser.add_argument("--lane", choices=("luna", "gemini"))
    args = parser.parse_args(); frozen = load_frozen()
    if args.phase == "check": check(frozen)
    elif args.phase == "candidates":
        if not args.lane: raise SystemExit("--lane is required")
        base.load_playmaker_provider_env(); run_candidates(frozen, args.lane)
    else: run_judges(frozen)
