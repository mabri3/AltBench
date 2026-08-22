"""Run the frozen Wave 1C clean IR-only matched replication and blind judges."""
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
BASE_RUNNER = ROOT / "experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py"
spec = importlib.util.spec_from_file_location("clean_ir_base", BASE_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load established candidate runner")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

base.HERE = HERE
base.FREEZE = HERE / "freeze-manifest-v1.json"
base.RUN_ROOT = HERE / "run-v1"
base.ANSWER_SCHEMA_PATH = ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json"

LANES = ("luna", "gemini")
ARMS = ("control", "interaction_resolution")
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDEF")
WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def digest_bytes(value: bytes) -> str:
    return sha256(value).hexdigest()


def digest(path: Path) -> str:
    return digest_bytes(path.read_bytes())


def text_digest(value: str) -> str:
    return digest_bytes(value.encode("utf-8"))


def append_jsonl(path: Path, record: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(record), sort_keys=True) + "\n")


def load_frozen() -> dict[str, Any]:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        path = ROOT / relative
        if digest(path) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    for name, record in frozen["assembled_packets"].items():
        value = assembled_packet(frozen, name)
        if text_digest(value) != record["sha256"]:
            raise RuntimeError(f"assembled packet changed: {name}")
        if len(value.split()) != record["words"]:
            raise RuntimeError(f"assembled packet word count changed: {name}")
    return frozen


def read_record(record: Mapping[str, Any]) -> str:
    path = ROOT / str(record["path"])
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"record changed: {record['path']}")
    return path.read_text(encoding="utf-8")


def assembled_packet(frozen: Mapping[str, Any], name: str) -> str:
    records = frozen["packet_assembly"][name]
    return "\n\n".join(read_record(record).rstrip() for record in records)


def config(frozen: Mapping[str, Any]) -> Mapping[str, Any]:
    return json.loads(read_record(frozen["config_record"]))


def instructions(frozen: Mapping[str, Any]) -> Mapping[str, Any]:
    return json.loads(read_record(frozen["stage_instructions_record"]))


def question_block(frozen: Mapping[str, Any]) -> str:
    cfg = config(frozen)
    facts = "\n".join(f"- {fact}" for fact in cfg["facts"])
    return f"QUESTION\n{cfg['question']}\n\nFIXED FACTS\n{facts}"


def messages(frozen: Mapping[str, Any], user: str) -> list[dict[str, str]]:
    core = read_record(frozen["core_prompt"]).rstrip()
    return [{"role": "system", "content": core}, {"role": "user", "content": user}]


def call(
    model: Any,
    frozen: Mapping[str, Any],
    lane: str,
    rep: int,
    dose: str | None,
    arm: str | None,
    stage: str,
    user: str,
    relative: Path,
    prior: dict[str, dict[str, Any]],
    recovery: bool,
) -> dict[str, Any]:
    return base.candidate_call(
        model=model,
        frozen=frozen,
        lane=lane,
        question=f"W1C-DENIAL-R{rep}",
        dose=dose,
        arm=arm,
        stage=stage,
        messages=messages(frozen, user),
        path=Path(f"rep-{rep}") / relative,
        prior=prior,
        recovery=recovery,
    )


def answer(record: Mapping[str, Any]) -> str:
    return base.answer_from(record)


def render_blocks(blocks: Mapping[str, str]) -> str:
    return "\n\n".join(f"VERIFIED PATH: {name}\n{value}" for name, value in blocks.items())


def parse_final(value: str, final_fields: list[str]) -> tuple[str, dict[str, Any]]:
    raw = value.strip()
    if raw.startswith("```json") and raw.endswith("```"):
        raw = raw[7:-3].strip()
    errors: list[str] = []
    try:
        parsed: Any = json.loads(raw)
        if isinstance(parsed, Mapping) and "final_answer" not in parsed and isinstance(parsed.get("answer"), str):
            nested = parsed["answer"].strip()
            if nested.startswith("```json") and nested.endswith("```"):
                nested = nested[7:-3].strip()
            parsed = json.loads(nested)
        final = str(parsed["final_answer"]).strip()
        evidence = parsed["field_evidence"]
        by_field = {str(item["field"]): str(item["answer_quote"]) for item in evidence}
        if len(evidence) != len(final_fields) or set(by_field) != set(final_fields):
            errors.append("field coverage is not exact")
        for field in final_fields:
            quote = by_field.get(field, "")
            if not quote or quote not in final:
                errors.append(f"missing exact answer quote for {field}")
        boundary = by_field.get("source_boundary", "").casefold()
        if "supplied" not in boundary or not any(term in boundary for term in ("does not", "do not", "not supply", "not establish", "doesn't")):
            errors.append("source_boundary quote does not state a supplied-record limit")
        return final, {
            "passed": not errors,
            "errors": errors,
            "field_evidence": evidence,
            "wrapper": "inner_json",
        }
    except Exception as exc:
        return value.strip(), {
            "passed": False,
            "errors": [f"{type(exc).__name__}: {exc}"],
            "field_evidence": [],
            "wrapper": "unparsed_usable_text",
        }


def run_candidates(frozen: Mapping[str, Any], lane: str, recovery: bool = False) -> None:
    cfg = config(frozen)
    inst = instructions(frozen)
    manifest_path = HERE / f"candidate-manifest-{lane}-v1.jsonl"
    prior = base.latest(manifest_path)
    model = base.build_model_client(base.ModelChoice(**cfg["models"][lane]))
    qb = question_block(frozen)
    for rep in range(1, int(cfg["replicates"]) + 1):
        draft_record = call(
            model, frozen, lane, rep, None, None, "draft",
            f"{inst['shared']['draft']}\n\n{qb}",
            Path("shared/draft"), prior, recovery,
        )
        if draft_record.get("status") != "answered":
            continue
        draft = answer(draft_record)
        verified: dict[str, str] = {}
        for path_id in cfg["paths"]:
            packet = assembled_packet(frozen, path_id)
            analysis_record = call(
                model, frozen, lane, rep, "shared", path_id, "analysis",
                f"{inst['shared']['path_analysis'][path_id]}\n\n{qb}\n\nSOURCE-FREE DRAFT\n{draft}\n\nASSIGNED PACKET\n{packet}",
                Path("shared") / path_id / "analysis", prior, recovery,
            )
            if analysis_record.get("status") != "answered":
                continue
            verification_record = call(
                model, frozen, lane, rep, "shared", path_id, "verification",
                f"{inst['shared']['path_verification'][path_id]}\n\n{qb}\n\nSAME-PATH PACKET\n{packet}\n\nPATH RECORD\n{answer(analysis_record)}",
                Path("shared") / path_id / "verification", prior, recovery,
            )
            if verification_record.get("status") == "answered":
                verified[path_id] = answer(verification_record)
        if set(verified) != set(cfg["paths"]):
            continue
        blocks = render_blocks(verified)
        interaction = assembled_packet(frozen, "interaction")
        for arm in cfg["arm_order"][lane][str(rep)]:
            arm_inst = inst[arm]
            integration_record = call(
                model, frozen, lane, rep, arm, "integration", "integration",
                f"{arm_inst['integration']}\n\n{qb}\n\nVERIFIED PATHS\n{blocks}\n\nINTERACTION PACKET\n{interaction}",
                Path(arm) / "integration", prior, recovery,
            )
            if integration_record.get("status") != "answered":
                continue
            integration_verify = call(
                model, frozen, lane, rep, arm, "integration", "integration_verification",
                f"{arm_inst['integration_verification']}\n\n{qb}\n\nVERIFIED PATHS\n{blocks}\n\nINTEGRATED RECORD\n{answer(integration_record)}\n\nINTERACTION PACKET\n{interaction}",
                Path(arm) / "integration_verification", prior, recovery,
            )
            if integration_verify.get("status") != "answered":
                continue
            corrected = answer(integration_verify)
            prose_record = call(
                model, frozen, lane, rep, arm, "integration", "prose",
                f"{inst['shared']['prose']}\n\n{qb}\n\nCORRECTED RECORD\n{corrected}",
                Path(arm) / "prose", prior, recovery,
            )
            if prose_record.get("status") != "answered":
                continue
            final_record = call(
                model, frozen, lane, rep, arm, "integration", "final_accounting",
                f"{arm_inst['final_accounting']}\n\n{qb}\n\nCORRECTED RECORD\n{corrected}\n\nDRAFT PROSE\n{answer(prose_record)}",
                Path(arm) / "final_accounting", prior, recovery,
            )
            if final_record.get("status") != "answered":
                continue
            final, gate = parse_final(answer(final_record), list(inst["final_fields"]))
            artifact = HERE / "run-v1" / lane / f"rep-{rep}" / arm / "final"
            artifact.mkdir(parents=True, exist_ok=True)
            value = final.rstrip() + "\n"
            (artifact / "answer.md").write_text(value, encoding="utf-8")
            gate.update({"answer_sha256": text_digest(value), "words": len(final.split())})
            if gate["words"] > int(cfg["max_final_words"]):
                gate["passed"] = False
                gate["errors"].append(f"word limit exceeded: {gate['words']}>{cfg['max_final_words']}")
            (artifact / "field-gate.json").write_text(json.dumps(gate, indent=2) + "\n", encoding="utf-8")
            print(json.dumps({"lane": lane, "rep": rep, "arm": arm, "final_words": gate["words"], "field_gate": gate["passed"]}), flush=True)


def judge_schema(question: str, item_count: int, guard_count: int) -> dict[str, Any]:
    score = {
        "type": "object", "additionalProperties": False,
        "properties": {"score": {"type": "number", "minimum": 0, "maximum": 100}, "rationale": {"type": "string"}},
        "required": ["score", "rationale"],
    }
    item = {
        "type": "object", "additionalProperties": False,
        "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["correct", "partial", "incorrect", "not_addressed"]}, "explanation": {"type": "string"}},
        "required": ["index", "status", "explanation"],
    }
    guard = {
        "type": "object", "additionalProperties": False,
        "properties": {"index": {"type": "integer"}, "status": {"type": "string", "enum": ["passed", "breached"]}, "explanation": {"type": "string"}, "exact_answer_text": {"type": "string"}},
        "required": ["index", "status", "explanation", "exact_answer_text"],
    }
    profile = {
        "type": "object", "additionalProperties": False,
        "properties": {
            "dimensions": {"type": "object", "additionalProperties": False, "properties": {key: score for key in WEIGHTS}, "required": list(WEIGHTS)},
            "required_items": {"type": "array", "items": item, "minItems": item_count, "maxItems": item_count},
            "critical_guards": {"type": "array", "items": guard, "minItems": guard_count, "maxItems": guard_count},
            "material_legal_errors": {"type": "array", "items": {"type": "string"}},
            "material_omissions": {"type": "array", "items": {"type": "string"}},
            "citation_findings": {"type": "array", "items": {"type": "string"}},
            "invented_or_changed_facts": {"type": "array", "items": {"type": "string"}},
            "overall_rationale": {"type": "string"},
        },
        "required": ["dimensions", "required_items", "critical_guards", "material_legal_errors", "material_omissions", "citation_findings", "invented_or_changed_facts", "overall_rationale"],
    }
    return {
        "type": "object", "additionalProperties": False,
        "properties": {
            "question_id": {"type": "string", "enum": [question]},
            "candidates": {"type": "object", "additionalProperties": False, "properties": {label: profile for label in LABELS}, "required": list(LABELS)},
            "preference": {"type": "string", "enum": [*LABELS, "tie"]},
            "ranking": {"type": "array", "items": {"type": "string", "enum": list(LABELS)}, "minItems": len(LABELS), "maxItems": len(LABELS)},
            "comparison": {"type": "string"},
        },
        "required": ["question_id", "candidates", "preference", "ranking", "comparison"],
    }


def final_answers(lane: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for rep in range(1, 4):
        for arm in ARMS:
            path = HERE / "run-v1" / lane / f"rep-{rep}" / arm / "final" / "answer.md"
            if not path.exists() or not path.read_text(encoding="utf-8").strip():
                raise RuntimeError(f"missing final answer: {lane}:r{rep}:{arm}")
            values[f"{arm}_r{rep}"] = path.read_text(encoding="utf-8")
    return values


def run_judge(frozen: Mapping[str, Any], lane: str) -> None:
    cfg = config(frozen)
    mapping = cfg["blind_label_maps"][lane]
    answers = final_answers(lane)
    required = "\n".join(f"{index}. {value}" for index, value in enumerate(cfg["required_items"], 1))
    guards = "\n".join(f"{index}. {value}" for index, value in enumerate(cfg["critical_guards"], 1))
    candidates = "\n\n".join(f"{label}:\n{answers[name]}" for label, name in mapping.items())
    authority = assembled_packet(frozen, "judge")
    prompt = f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before ranking or comparing them. Do not infer model, provider, arm, replicate, or experiment identity. Use only the fixed facts and supplied official authority. Do not research or apply outside law.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give every dimension a 0-100 score and concise rationale. Do not reward length. Apply the same standard to all six answers.

Set `question_id` to `W1C-DENIAL`. For each candidate, return every required item and critical guard exactly once and in index order. Use correct, partial, incorrect, or not_addressed for items and passed or breached for guards. Record material legal errors, omissions, citation problems, and invented or changed facts. Treat product controls as recommendations unless the supplied authority makes them mandatory. Only after all six independent profiles are complete, select the best candidate or tie and rank all six labels.

{question_block(frozen)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{authority}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""
    schema = judge_schema("W1C-DENIAL", len(cfg["required_items"]), len(cfg["critical_guards"]))
    judge_manifest = HERE / "judge-manifest-v1.jsonl"
    for attempt in (1, 2):
        artifact = HERE / "run-v1" / "judge" / lane / f"attempt-{attempt}"
        if artifact.exists():
            output = artifact / "output.json"
            if output.exists():
                print(f"SKIP judge:{lane}:attempt-{attempt}", flush=True)
                return
            raise RuntimeError(f"incomplete existing judge artifact: {artifact}")
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        (artifact / "input.txt").write_text(prompt, encoding="utf-8")
        started = time.monotonic()
        command = [
            "codex", "exec", "--model", "gpt-5.6-sol",
            "-c", 'model_reasoning_effort="medium"', "--ephemeral",
            "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-schema", str(schema_path.resolve()),
            "--output-last-message", str(output_path.resolve()), "-",
        ]
        with tempfile.TemporaryDirectory(prefix=f"altbench-clean-ir-{lane}-judge-") as temporary:
            completed = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=temporary)
        latency = round((time.monotonic() - started) * 1000, 3)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"judge process failed: {completed.returncode}")
            raw = json.loads(output_path.read_text(encoding="utf-8"))
            if set(raw["ranking"]) != set(mapping) or len(raw["ranking"]) != len(mapping):
                raise RuntimeError("judge ranking must contain every blind label exactly once")
            profiles: dict[str, Any] = {}
            for label, condition in mapping.items():
                profile = raw["candidates"][label]
                if [item["index"] for item in profile["required_items"]] != list(range(1, len(cfg["required_items"]) + 1)):
                    raise RuntimeError(f"bad required-item indexes: {label}")
                if [item["index"] for item in profile["critical_guards"]] != list(range(1, len(cfg["critical_guards"]) + 1)):
                    raise RuntimeError(f"bad guard indexes: {label}")
                profile["aggregate"] = round(sum(float(profile["dimensions"][key]["score"]) * weight for key, weight in WEIGHTS.items()), 3)
                profiles[condition] = profile
            normalized = {
                "question_id": "W1C-DENIAL", "lane": lane, "mapping": mapping,
                "profiles": profiles,
                "preference": "tie" if raw["preference"] == "tie" else mapping[raw["preference"]],
                "ranking": [mapping[label] for label in raw["ranking"]],
                "comparison": raw["comparison"], "latency_ms": latency,
            }
            (artifact / "normalized.json").write_text(json.dumps(normalized, indent=2) + "\n", encoding="utf-8")
            append_jsonl(judge_manifest, {"lane": lane, "attempt": attempt, "status": "answered", "latency_ms": latency, "input_sha256": text_digest(prompt), "output_sha256": digest(output_path), "artifact_dir": str(artifact.relative_to(ROOT))})
            print(json.dumps({"lane": lane, "preference": normalized["preference"], "scores": {name: profile["aggregate"] for name, profile in profiles.items()}}), flush=True)
            return
        except Exception as exc:
            append_jsonl(judge_manifest, {"lane": lane, "attempt": attempt, "status": "technical_failure", "error": f"{type(exc).__name__}: {exc}", "latency_ms": latency, "input_sha256": text_digest(prompt), "artifact_dir": str(artifact.relative_to(ROOT))})
            if attempt == 2:
                raise


def check(frozen: Mapping[str, Any]) -> None:
    cfg = config(frozen)
    if cfg["models"] != {
        "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
    }:
        raise RuntimeError("candidate models changed")
    if cfg["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge changed")
    if cfg["expected_calls"] != {"candidate_logical": 78, "candidate_by_model": 39, "final_answers": 12, "judge_logical": 2, "judge_by_model": 1}:
        raise RuntimeError("expected calls changed")
    if any(len(assembled_packet(frozen, name).split()) > 4000 for name in ("regulation_b", "fcra")):
        raise RuntimeError("path packet exceeds 4,000 words")
    print(json.dumps({"status": "PASS", "candidate_logical_calls": 78, "final_answers": 12, "judge_logical_calls": 2}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge"), required=True)
    parser.add_argument("--lane", choices=LANES)
    parser.add_argument("--recovery", action="store_true")
    args = parser.parse_args()
    frozen_value = load_frozen()
    if args.phase == "check":
        check(frozen_value)
    elif args.phase == "candidates":
        if not args.lane:
            raise SystemExit("--lane is required")
        base.load_playmaker_provider_env()
        run_candidates(frozen_value, args.lane, recovery=args.recovery)
    else:
        if not args.lane:
            raise SystemExit("--lane is required")
        run_judge(frozen_value, args.lane)
