"""Replay two Wave 1C bridge repairs from frozen upstream records."""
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
OLD_DIR = ROOT / "experiments/fcra-wave-1c-ir-only-clean-replication-v1"
OLD_RUNNER_PATH = OLD_DIR / "run_clean_ir_v1.py"
spec = importlib.util.spec_from_file_location("bridge_repair_old", OLD_RUNNER_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load frozen clean-replication runner")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)

old.base.HERE = HERE
old.base.FREEZE = HERE / "freeze-manifest-v1.json"
old.base.RUN_ROOT = HERE / "run-v1"
old.base.ANSWER_SCHEMA_PATH = ROOT / "experiments/reg-b-casebook/answer-only-schema-v1.json"

LANES = ("luna", "gemini")
ARMS = ("bounded_prompt", "material_bridge")
LABELS = tuple(f"Candidate {letter}" for letter in "ABCDEF")
WEIGHTS = old.WEIGHTS


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def text_digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def append_jsonl(path: Path, value: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(value), sort_keys=True) + "\n")


def config() -> dict[str, Any]:
    return json.loads((HERE / "config-v1.json").read_text(encoding="utf-8"))


def load_frozen() -> tuple[dict[str, Any], dict[str, Any]]:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    if frozen.get("status") != "frozen":
        raise RuntimeError("new experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    if digest(OLD_DIR / "freeze-manifest-v1.json") != frozen["prior_freeze_sha256"]:
        raise RuntimeError("prior freeze manifest changed")
    old_frozen = old.load_frozen()
    return frozen, old_frozen


def read_reused(frozen: Mapping[str, Any], key: str) -> str:
    record = frozen["reused_artifacts"][key]
    path = ROOT / record["path"]
    if digest(path) != record["sha256"]:
        raise RuntimeError(f"reused artifact changed: {key}")
    return path.read_text(encoding="utf-8")


def verified_blocks(frozen: Mapping[str, Any], lane: str, rep: int) -> str:
    records = {
        path_id: read_reused(frozen, f"{lane}:r{rep}:{path_id}")
        for path_id in ("regulation_b", "fcra")
    }
    return old.render_blocks(records)


def interaction_packet(old_frozen: Mapping[str, Any], arm: str) -> str:
    if arm == "bounded_prompt":
        return old.assembled_packet(old_frozen, "interaction")
    return (HERE / "interaction-material-bridge-v1.md").read_text(encoding="utf-8").rstrip()


def arm_instructions(old_frozen: Mapping[str, Any], arm: str) -> dict[str, str]:
    old_inst = old.instructions(old_frozen)
    base = dict(old_inst["control"])
    if arm == "bounded_prompt":
        addition = config()["bounded_prompt"]
        base["integration"] = base["integration"] + " " + addition
        base["integration_verification"] = base["integration_verification"] + " " + addition
    return base


def call_candidate(
    *, model: Any, frozen: Mapping[str, Any], old_frozen: Mapping[str, Any],
    lane: str, rep: int, arm: str, stage: str, user: str,
    prior: dict[str, dict[str, Any]], recovery: bool,
) -> dict[str, Any]:
    messages = old.messages(old_frozen, user)
    return old.base.candidate_call(
        model=model,
        frozen=frozen,
        lane=lane,
        question=f"W1C-DENIAL-R{rep}",
        dose="replay",
        arm=arm,
        stage=stage,
        messages=messages,
        path=Path(arm) / stage,
        prior=prior,
        recovery=recovery,
    )


def run_candidates(
    frozen: Mapping[str, Any], old_frozen: Mapping[str, Any], lane: str,
    selected_arm: str | None, recovery: bool,
) -> None:
    cfg = config()
    old_cfg = old.config(old_frozen)
    old_inst = old.instructions(old_frozen)
    manifest_path = HERE / f"candidate-manifest-{lane}-v1.jsonl"
    prior = old.base.latest(manifest_path)
    model = old.base.build_model_client(old.base.ModelChoice(**cfg["models"][lane]))
    qb = old.question_block(old_frozen)
    for rep in range(1, int(cfg["replicates"]) + 1):
        blocks = verified_blocks(frozen, lane, rep)
        order = cfg["candidate_order"][lane][str(rep)]
        for arm in order:
            if selected_arm and arm != selected_arm:
                continue
            inst = arm_instructions(old_frozen, arm)
            interaction = interaction_packet(old_frozen, arm)
            integration = call_candidate(
                model=model, frozen=frozen, old_frozen=old_frozen, lane=lane,
                rep=rep, arm=arm, stage="integration",
                user=f"{inst['integration']}\n\n{qb}\n\nVERIFIED PATHS\n{blocks}\n\nINTERACTION PACKET\n{interaction}",
                prior=prior, recovery=recovery,
            )
            if integration.get("status") != "answered":
                continue
            integration_verification = call_candidate(
                model=model, frozen=frozen, old_frozen=old_frozen, lane=lane,
                rep=rep, arm=arm, stage="integration_verification",
                user=f"{inst['integration_verification']}\n\n{qb}\n\nVERIFIED PATHS\n{blocks}\n\nINTEGRATED RECORD\n{old.base.answer_from(integration)}\n\nINTERACTION PACKET\n{interaction}",
                prior=prior, recovery=recovery,
            )
            if integration_verification.get("status") != "answered":
                continue
            corrected = old.base.answer_from(integration_verification)
            prose = call_candidate(
                model=model, frozen=frozen, old_frozen=old_frozen, lane=lane,
                rep=rep, arm=arm, stage="prose",
                user=f"{old_inst['shared']['prose']}\n\n{qb}\n\nCORRECTED RECORD\n{corrected}",
                prior=prior, recovery=recovery,
            )
            if prose.get("status") != "answered":
                continue
            final_record = call_candidate(
                model=model, frozen=frozen, old_frozen=old_frozen, lane=lane,
                rep=rep, arm=arm, stage="final_accounting",
                user=f"{inst['final_accounting']}\n\n{qb}\n\nCORRECTED RECORD\n{corrected}\n\nDRAFT PROSE\n{old.base.answer_from(prose)}",
                prior=prior, recovery=recovery,
            )
            if final_record.get("status") != "answered":
                continue
            final, gate = old.parse_final(
                old.base.answer_from(final_record), list(old_inst["final_fields"])
            )
            artifact = HERE / "run-v1" / lane / f"rep-{rep}" / arm / "final"
            artifact.mkdir(parents=True, exist_ok=True)
            value = final.rstrip() + "\n"
            (artifact / "answer.md").write_text(value, encoding="utf-8")
            gate.update({"answer_sha256": text_digest(value), "words": len(final.split())})
            if gate["words"] > int(old_cfg["max_final_words"]):
                gate["passed"] = False
                gate["errors"].append(
                    f"word limit exceeded: {gate['words']}>{old_cfg['max_final_words']}"
                )
            (artifact / "field-gate.json").write_text(
                json.dumps(gate, indent=2) + "\n", encoding="utf-8"
            )
            print(json.dumps({
                "lane": lane, "rep": rep, "arm": arm,
                "final_words": gate["words"], "field_gate": gate["passed"],
            }), flush=True)


def final_answers(frozen: Mapping[str, Any], lane: str, arm: str) -> dict[str, str]:
    answers: dict[str, str] = {}
    for rep in range(1, 4):
        answers[f"control_r{rep}"] = read_reused(frozen, f"{lane}:r{rep}:control")
        path = HERE / "run-v1" / lane / f"rep-{rep}" / arm / "final" / "answer.md"
        if not path.exists() or not path.read_text(encoding="utf-8").strip():
            raise RuntimeError(f"missing repaired final: {lane}:r{rep}:{arm}")
        answers[f"{arm}_r{rep}"] = path.read_text(encoding="utf-8")
    return answers


def judge_prompt(
    frozen: Mapping[str, Any], old_frozen: Mapping[str, Any], lane: str, arm: str,
) -> tuple[str, Mapping[str, str]]:
    cfg = config()
    old_cfg = old.config(old_frozen)
    mapping = cfg["blind_label_maps"][arm][lane]
    answers = final_answers(frozen, lane, arm)
    required = "\n".join(
        f"{index}. {value}" for index, value in enumerate(old_cfg["required_items"], 1)
    )
    guards = "\n".join(
        f"{index}. {value}" for index, value in enumerate(old_cfg["critical_guards"], 1)
    )
    candidates = "\n\n".join(f"{label}:\n{answers[name]}" for label, name in mapping.items())
    authority = old.assembled_packet(old_frozen, "judge")
    prompt = f"""You are an isolated legal-work judge. Candidate identity is hidden. Score each candidate independently before ranking or comparing them. Do not infer model, provider, arm, replicate, experiment identity, or whether an answer is stored or new. Use only the fixed facts and supplied official authority. Do not research or apply outside law.

Weights: legal accuracy 30%; material issue coverage 25%; practical usefulness and actionability 20%; source support and traceability 15%; communication quality 10%. Give every dimension a 0-100 score and concise rationale. Do not reward length. Apply the same standard to all six answers.

Set `question_id` to `W1C-DENIAL`. For each candidate, return every required item and critical guard exactly once and in index order. Use correct, partial, incorrect, or not_addressed for items and passed or breached for guards. Record material legal errors, omissions, citation problems, and invented or changed facts. Treat product controls as recommendations unless the supplied authority makes them mandatory. Treat the 25-month retention period as running from the date the creditor notifies the applicant of action taken. Only after all six independent profiles are complete, select the best candidate or tie and rank all six labels.

{old.question_block(old_frozen)}

SUPPLIED CURRENT OFFICIAL AUTHORITY
{authority}

PRIVATE REQUIRED ITEMS
{required}

PRIVATE CRITICAL GUARDS
{guards}

CANDIDATES
{candidates}"""
    return prompt, mapping


def run_judge(
    frozen: Mapping[str, Any], old_frozen: Mapping[str, Any], lane: str, arm: str,
) -> None:
    prompt, mapping = judge_prompt(frozen, old_frozen, lane, arm)
    old_cfg = old.config(old_frozen)
    schema = old.judge_schema(
        "W1C-DENIAL", len(old_cfg["required_items"]), len(old_cfg["critical_guards"])
    )
    manifest = HERE / "judge-manifest-v1.jsonl"
    for attempt in (1, 2):
        artifact = HERE / "run-v1" / "judge" / arm / lane / f"attempt-{attempt}"
        if artifact.exists():
            if (artifact / "normalized.json").exists():
                print(f"SKIP judge:{arm}:{lane}", flush=True)
                return
            raise RuntimeError(f"incomplete judge artifact: {artifact}")
        artifact.mkdir(parents=True, exist_ok=False)
        schema_path = artifact / "schema.json"
        output_path = artifact / "output.json"
        schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        (artifact / "input.txt").write_text(prompt, encoding="utf-8")
        command = [
            "codex", "exec", "--model", "gpt-5.6-sol",
            "-c", 'model_reasoning_effort="medium"', "--ephemeral",
            "--skip-git-repo-check", "--sandbox", "read-only",
            "--output-schema", str(schema_path.resolve()),
            "--output-last-message", str(output_path.resolve()), "-",
        ]
        started = time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f"altbench-bridge-{arm}-{lane}-") as tmp:
            completed = subprocess.run(
                command, input=prompt, text=True, capture_output=True, cwd=tmp
            )
        latency = round((time.monotonic() - started) * 1000, 3)
        (artifact / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        try:
            if completed.returncode != 0 or not output_path.exists():
                raise RuntimeError(f"judge process failed: {completed.returncode}")
            raw = json.loads(output_path.read_text(encoding="utf-8"))
            if set(raw["ranking"]) != set(mapping) or len(raw["ranking"]) != len(mapping):
                raise RuntimeError("judge ranking must contain every label exactly once")
            profiles: dict[str, Any] = {}
            for label, condition in mapping.items():
                profile = raw["candidates"][label]
                if [item["index"] for item in profile["required_items"]] != list(
                    range(1, len(old_cfg["required_items"]) + 1)
                ):
                    raise RuntimeError(f"bad required-item indexes: {label}")
                if [item["index"] for item in profile["critical_guards"]] != list(
                    range(1, len(old_cfg["critical_guards"]) + 1)
                ):
                    raise RuntimeError(f"bad guard indexes: {label}")
                profile["aggregate"] = round(sum(
                    float(profile["dimensions"][key]["score"]) * weight
                    for key, weight in WEIGHTS.items()
                ), 3)
                profiles[condition] = profile
            normalized = {
                "question_id": "W1C-DENIAL", "lane": lane, "comparison": arm,
                "mapping": mapping, "profiles": profiles,
                "preference": "tie" if raw["preference"] == "tie" else mapping[raw["preference"]],
                "ranking": [mapping[label] for label in raw["ranking"]],
                "comparison_text": raw["comparison"], "latency_ms": latency,
            }
            (artifact / "normalized.json").write_text(
                json.dumps(normalized, indent=2) + "\n", encoding="utf-8"
            )
            append_jsonl(manifest, {
                "comparison": arm, "lane": lane, "attempt": attempt,
                "status": "answered", "latency_ms": latency,
                "input_sha256": text_digest(prompt),
                "output_sha256": digest(output_path),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            })
            print(json.dumps({
                "comparison": arm, "lane": lane,
                "preference": normalized["preference"],
                "scores": {name: value["aggregate"] for name, value in profiles.items()},
            }), flush=True)
            return
        except Exception as exc:
            append_jsonl(manifest, {
                "comparison": arm, "lane": lane, "attempt": attempt,
                "status": "technical_failure", "latency_ms": latency,
                "error": f"{type(exc).__name__}: {exc}",
                "input_sha256": text_digest(prompt),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            })
            if attempt == 2:
                raise


def check(frozen: Mapping[str, Any], old_frozen: Mapping[str, Any]) -> None:
    cfg = config()
    if cfg["expected_calls"] != {
        "candidate_logical": 48,
        "candidate_by_model": 24,
        "candidate_by_arm_and_model": 12,
        "new_final_answers": 12,
        "reused_control_answers": 6,
        "judge_logical": 4,
        "judge_by_comparison_and_model": 1,
    }:
        raise RuntimeError("expected calls changed")
    if cfg["models"] != old.config(old_frozen)["models"]:
        raise RuntimeError("candidate models differ from prior run")
    if cfg["judge"] != old.config(old_frozen)["judge"]:
        raise RuntimeError("judge differs from prior run")
    addition = cfg["bounded_prompt"]
    for stage in ("integration", "integration_verification"):
        expected = old.instructions(old_frozen)["control"][stage] + " " + addition
        if arm_instructions(old_frozen, "bounded_prompt")[stage] != expected:
            raise RuntimeError(f"bounded prompt diff failed: {stage}")
    if arm_instructions(old_frozen, "bounded_prompt")["final_accounting"] != old.instructions(old_frozen)["control"]["final_accounting"]:
        raise RuntimeError("bounded prompt changed final accounting")
    if any(arm_instructions(old_frozen, "material_bridge")[stage] != old.instructions(old_frozen)["control"][stage] for stage in ("integration", "integration_verification", "final_accounting")):
        raise RuntimeError("material bridge changed a stage prompt")
    if len(interaction_packet(old_frozen, "material_bridge").split()) > 4000:
        raise RuntimeError("material bridge packet exceeds 4,000 words")
    if len(frozen["reused_artifacts"]) != 18:
        raise RuntimeError("expected 12 verified paths and 6 controls")
    print(json.dumps({
        "status": "PASS", "candidate_logical_calls": 48,
        "new_final_answers": 12, "judge_logical_calls": 4,
        "bounded_prompt_words": len(addition.split()),
        "material_packet_words": len(interaction_packet(old_frozen, "material_bridge").split()),
    }, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "candidates", "judge"), required=True)
    parser.add_argument("--lane", choices=LANES)
    parser.add_argument("--arm", choices=ARMS)
    parser.add_argument("--recovery", action="store_true")
    args = parser.parse_args()
    frozen_value, old_frozen_value = load_frozen()
    if args.phase == "check":
        check(frozen_value, old_frozen_value)
    elif args.phase == "candidates":
        if not args.lane:
            raise SystemExit("--lane is required")
        old.base.load_playmaker_provider_env()
        run_candidates(
            frozen_value, old_frozen_value, args.lane, args.arm, args.recovery
        )
    else:
        if not args.lane or not args.arm:
            raise SystemExit("--lane and --arm are required")
        run_judge(frozen_value, old_frozen_value, args.lane, args.arm)
