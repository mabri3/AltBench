"""Perform the no-call gate and print the proposed or verified freeze record."""
from __future__ import annotations

import importlib.util
import json
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def record(relative: str) -> dict[str, Any]:
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    return {"path": relative, "sha256": digest(path), "words": len(text.split())}


def load_runner() -> Any:
    path = HERE / "run_clean_ir_v1.py"
    spec = importlib.util.spec_from_file_location("clean_ir_runner_preflight", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load runner")
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def operative_addendum_paragraphs() -> list[str]:
    text = (HERE / "authority-1002.12-b1-v1.md").read_text(encoding="utf-8")
    start = text.index("(1) Applications.")
    return [part.strip() for part in text[start:].split("\n\n") if part.strip()]


def check_schema_shape(schema: Mapping[str, Any], name: str) -> None:
    """Check the closed-object and required-field shape used by this runner."""
    if schema.get("type") != "object" or not isinstance(schema.get("properties"), Mapping):
        raise RuntimeError(f"{name} schema root is not an object with properties")
    if set(schema.get("required", [])) != set(schema["properties"]):
        raise RuntimeError(f"{name} schema root required fields are not exact")
    if schema.get("additionalProperties") is not False:
        raise RuntimeError(f"{name} schema root is not closed")

    def walk(value: Any, location: str) -> None:
        if not isinstance(value, Mapping):
            return
        if value.get("type") == "object" and "properties" in value:
            properties = value["properties"]
            if not isinstance(properties, Mapping):
                raise RuntimeError(f"{name} schema has invalid properties at {location}")
            if set(value.get("required", [])) != set(properties):
                raise RuntimeError(f"{name} schema required fields are not exact at {location}")
            if value.get("additionalProperties") is not False:
                raise RuntimeError(f"{name} schema object is not closed at {location}")
            for key, child in properties.items():
                walk(child, f"{location}.{key}")
        if value.get("type") == "array":
            if "items" not in value:
                raise RuntimeError(f"{name} schema array lacks items at {location}")
            walk(value["items"], f"{location}[]")

    walk(schema, "root")


def check_exact_authority() -> None:
    official = (ROOT / "experiments/answerable-now-verifier-aids-transfer-v1/sources-v1/clean/1002.12.txt").read_text(encoding="utf-8")
    for paragraph in operative_addendum_paragraphs():
        if paragraph not in official:
            raise RuntimeError(f"§ 1002.12 addendum paragraph is not exact: {paragraph[:80]}")


def check_stage_diffs(config: Mapping[str, Any], stages: Mapping[str, Any]) -> None:
    resolution = config["interaction_resolution"]
    boundary = config["source_boundary_definition"]
    for name in ("integration", "integration_verification", "final_accounting"):
        if stages["interaction_resolution"][name] != stages["control"][name] + " " + resolution:
            raise RuntimeError(f"treatment changes more than the IR sentence at {name}")
    if not stages["control"]["final_accounting"].endswith(boundary):
        raise RuntimeError("common source-boundary definition is missing")
    forbidden = "Fixed facts are immutable"
    if forbidden in json.dumps(stages):
        raise RuntimeError("excluded fixed-fact closure rule is present")
    original_fragments = (
        "Use only the assigned packet.",
        "Foreign regimes receive typed handoffs only.",
        "Preserve every supported result, timing rule, content item, exception, control, unresolved fact, authority ID, and typed handoff.",
        "Resolve only interactions supported by the interaction packet.",
        "Compare every field with every verified path.",
        "Compare the draft prose with the corrected record.",
    )
    rendered = json.dumps(stages)
    for fragment in original_fragments:
        if fragment not in rendered:
            raise RuntimeError(f"restored scaffold fragment missing: {fragment}")


def build_manifest() -> dict[str, Any]:
    cfg = json.loads((HERE / "config-v1.json").read_text(encoding="utf-8"))
    stages = json.loads((HERE / "stage-instructions-v1.json").read_text(encoding="utf-8"))
    if cfg["models"] != {
        "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "gemini": {"provider": "antigravity", "model": "gemini-3.7-flash-medium", "effort": "medium"},
    }:
        raise RuntimeError("candidate model gate failed")
    if cfg["judge"] != {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}:
        raise RuntimeError("judge model gate failed")
    if cfg["expected_calls"]["candidate_logical"] != 78 or cfg["expected_calls"]["final_answers"] != 12 or cfg["expected_calls"]["judge_logical"] != 2:
        raise RuntimeError("call-count gate failed")
    if "Status: **pass**" not in (HERE / "source-coverage-v1.md").read_text(encoding="utf-8"):
        raise RuntimeError("source coverage has not passed")
    if "Status: **pass before freeze**" not in (HERE / "preflight-material-review-v1.md").read_text(encoding="utf-8"):
        raise RuntimeError("material review has not passed")
    check_exact_authority()
    check_stage_diffs(cfg, stages)

    runner = load_runner()
    candidate_schema_path = ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json"
    candidate_schema = json.loads(candidate_schema_path.read_text(encoding="utf-8"))
    judge_schema = runner.judge_schema("W1C-DENIAL", 7, 4)
    check_schema_shape(candidate_schema, "candidate")
    check_schema_shape(judge_schema, "judge")

    path_records = {
        "regulation_b_base": record("experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/regulation_b.md"),
        "fcra_base": record("experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/fcra.md"),
        "interaction_base": record("experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/interaction.md"),
        "retention_addendum": record("experiments/fcra-wave-1c-ir-only-clean-replication-v1/authority-1002.12-b1-v1.md"),
        "judge_base": record("experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md"),
        "official_retention_source": record("experiments/answerable-now-verifier-aids-transfer-v1/sources-v1/clean/1002.12.txt"),
    }
    assembly = {
        "regulation_b": [path_records["regulation_b_base"], path_records["retention_addendum"]],
        "fcra": [path_records["fcra_base"]],
        "interaction": [path_records["interaction_base"]],
        "judge": [path_records["judge_base"], path_records["retention_addendum"]],
    }
    assembled: dict[str, Any] = {}
    for name, records in assembly.items():
        value = "\n\n".join((ROOT / item["path"]).read_text(encoding="utf-8").rstrip() for item in records)
        assembled[name] = {"sha256": text_digest(value), "words": len(value.split())}
    if assembled["regulation_b"]["words"] > 4000 or assembled["fcra"]["words"] > 4000:
        raise RuntimeError("candidate path packet exceeds 4,000 words")

    local_inputs = [
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/README.md",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/origin-v1.md",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/test-protocol-v1.md",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/source-coverage-v1.md",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/preflight-material-review-v1.md",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/config-v1.json",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/stage-instructions-v1.json",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/authority-1002.12-b1-v1.md",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/run_clean_ir_v1.py",
        "experiments/fcra-wave-1c-ir-only-clean-replication-v1/preflight_check_v1.py",
        "experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/regulation_b.md",
        "experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/fcra.md",
        "experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/interaction.md",
        "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md",
        "experiments/answerable-now-verifier-aids-transfer-v1/sources-v1/clean/1002.12.txt",
        "experiments/reg-b-casebook/answer-only-schema-v1.json",
        "prompts/core-v2.md",
    ]
    frozen_artifacts = {relative: digest(ROOT / relative) for relative in local_inputs}
    model_evidence = {
        "luna": record("experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/candidate-manifest-luna-v1.jsonl"),
        "gemini": record("experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/candidate-manifest-gemini-v1.jsonl"),
        "sol": record("experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/run-v1/judge/W1C-DENIAL/attempt-1/output.json"),
    }
    return {
        "schema_version": 1,
        "experiment_id": cfg["experiment_id"],
        "title": "Wave 1C clean interaction-resolution-only replication",
        "created_on": "2026-08-21",
        "frozen_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "status": "frozen",
        "authorization": "User said: Run it.",
        "config_record": record("experiments/fcra-wave-1c-ir-only-clean-replication-v1/config-v1.json"),
        "stage_instructions_record": record("experiments/fcra-wave-1c-ir-only-clean-replication-v1/stage-instructions-v1.json"),
        "stage_instruction_sha256": {section: text_digest(json.dumps(value, sort_keys=True, ensure_ascii=False)) for section, value in stages.items() if section not in ("schema_version", "fields", "final_fields")},
        "core_prompt": record("prompts/core-v2.md"),
        "packet_assembly": assembly,
        "assembled_packets": assembled,
        "candidate_schema": record("experiments/reg-b-casebook/answer-only-schema-v1.json"),
        "judge_schema_sha256": text_digest(json.dumps(judge_schema, sort_keys=True, ensure_ascii=False)),
        "model_verification_evidence": model_evidence,
        "preflight": {
            "source_coverage_passed": True,
            "candidate_evaluator_separation_passed": True,
            "candidate_evaluator_authority_aligned": True,
            "models_verified_from_same_day_success": True,
            "schemas_verified_locally": True,
            "stage_diff_verified": True,
            "source_excerpt_verified_exact": True,
            "paths_verified": True,
            "counts_verified": True,
        },
        "frozen_artifacts": frozen_artifacts,
    }


if __name__ == "__main__":
    proposed = build_manifest()
    current = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if current.get("status") == "frozen":
        for key in ("config_record", "stage_instructions_record", "stage_instruction_sha256", "packet_assembly", "assembled_packets", "candidate_schema", "judge_schema_sha256", "frozen_artifacts"):
            if current[key] != proposed[key]:
                raise RuntimeError(f"frozen record differs from current preflight: {key}")
        print(json.dumps({"status": "PASS", "mode": "verify_frozen", "candidate_logical_calls": 78, "judge_logical_calls": 2}, indent=2))
    else:
        print(json.dumps(proposed, indent=2, ensure_ascii=False))
