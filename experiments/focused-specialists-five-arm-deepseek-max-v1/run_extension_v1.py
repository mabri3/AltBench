"""Run the official-DeepSeek max five-arm extension."""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import time
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import httpx

from altbench.contracts import ModelCallResult, ModelChoice
from altbench.providers import load_playmaker_provider_env
from playmaker.providers.base import schema_instruction


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARENT_DIR = ROOT / "experiments" / "focused-specialists-five-arm-v1"
PARENT_RUNNER = PARENT_DIR / "run_five_arm_v1.py"
FREEZE_PATH = HERE / "freeze-manifest-v1.json"
PREFIX = "focused-specialists-five-arm-deepseek-max-v1"
LANE = "deepseek"
CONDITIONS = ("S0", "S1", "S2", "P", "C")

spec = importlib.util.spec_from_file_location("deepseek_max_parent_runner", PARENT_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("Could not load parent runner")
PARENT = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PARENT)
BASE = PARENT.BASE
ACTIVE = PARENT.ACTIVE
ORIGINAL_BUILD_MODEL_CLIENT = BASE.build_model_client

PARENT.HERE = HERE
PARENT.ARTIFACT_ROOT = HERE / "run-v1"
PARENT.PREFIX = PREFIX
PARENT.LANES = (LANE,)
PARENT.MANIFEST_PATH = FREEZE_PATH


class DeepSeekMaxClient:
    """One-call DeepSeek V4 transport with the documented max effort."""

    def __init__(self, choice: ModelChoice):
        load_playmaker_provider_env()
        key = os.environ.get("DEEPSEEK_API_KEY")
        if not key:
            raise ValueError("DeepSeek max requires the allowlisted DEEPSEEK_API_KEY")
        self.choice = choice
        self._key = key

    def call(
        self,
        messages: Sequence[Mapping[str, str]],
        schema: dict[str, Any] | None = None,
    ) -> ModelCallResult:
        prepared = [dict(message) for message in messages]
        if schema is not None:
            prepared.insert(0, {"role": "system", "content": schema_instruction(schema)})
        payload: dict[str, Any] = {
            "model": self.choice.model,
            "messages": prepared,
            "reasoning_effort": "max",
            "thinking": {"type": "enabled"},
        }
        if schema is not None:
            payload["response_format"] = {"type": "json_object"}
        started = time.monotonic()
        try:
            with httpx.Client(timeout=600) as client:
                response = client.post(
                    "https://api.deepseek.com/chat/completions",
                    headers={"Authorization": f"Bearer {self._key}"},
                    json=payload,
                )
            response.raise_for_status()
            body = response.json()
            choice = body["choices"][0]
            content = choice.get("message", {}).get("content") or ""
            if isinstance(content, list):
                content = "".join(
                    part.get("text", "") for part in content if isinstance(part, Mapping)
                )
            if not isinstance(content, str):
                content = str(content)
        except Exception as exc:
            detail = ""
            if "response" in locals():
                try:
                    detail = f"; response={response.text[-1000:]}"
                except Exception:
                    detail = ""
            raise RuntimeError(f"DeepSeek max call failed: {type(exc).__name__}: {exc}{detail}") from exc
        metrics: dict[str, Any] = {
            "latency_ms": round((time.monotonic() - started) * 1000, 3),
            "finish_reason": choice.get("finish_reason"),
            "requested_reasoning_effort": "max",
            "requested_thinking": "enabled",
        }
        usage = body.get("usage", {})
        if isinstance(usage, Mapping):
            for source, target in (
                ("prompt_tokens", "input_tokens"),
                ("completion_tokens", "output_tokens"),
                ("total_tokens", "total_tokens"),
            ):
                value = usage.get(source)
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    metrics[target] = value
            details = usage.get("completion_tokens_details", {})
            if isinstance(details, Mapping):
                value = details.get("reasoning_tokens")
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    metrics["reasoning_tokens"] = value
        diagnostics = () if content.strip() else ("provider returned no non-empty candidate text",)
        return ModelCallResult(text=content, metrics=metrics, diagnostics=diagnostics)


def build_model_client(choice: ModelChoice):
    if choice.provider == "deepseek" and choice.effort == "max":
        if choice.model != "deepseek-v4-flash":
            raise ValueError(f"Unexpected DeepSeek max model: {choice.model}")
        return DeepSeekMaxClient(choice)
    return ORIGINAL_BUILD_MODEL_CLIENT(choice)


BASE.build_model_client = build_model_client


def specialist_prompt(specialist: str) -> str:
    name = "challenge-instructions-v1.md" if specialist == "challenge" else "associate-instructions-v1.md"
    return (PARENT_DIR / name).read_text(encoding="utf-8")


PARENT.specialist_prompt = specialist_prompt


def effort_manifest() -> Path:
    return HERE / "effort-judge-manifest-deepseek-v1.jsonl"


def effort_key(matter: str, condition: str) -> str:
    return f"{PREFIX}:{LANE}:{matter}:r2:judge:NEW-PRIOR:{condition}"


def run_effort_judge(
    *, matter: str, condition: str, frozen: Mapping[str, Any],
    candidate_state: Mapping[str, Mapping[str, Any]], manifest_path: Path,
) -> dict[str, Any]:
    key = effort_key(matter, condition)
    new_record = candidate_state.get(PARENT.final_key(LANE, matter, condition))
    prior_record = frozen["prior_answers"][f"{LANE}:{matter}:r2:{condition}"]
    answers: dict[str, str] = {}
    hashes: dict[str, str] = {}
    if new_record and new_record.get("status") == "answered":
        path = ROOT / new_record["artifact_dir"] / "answer.md"
        answer = path.read_text(encoding="utf-8")
        actual = BASE.sha256_text(answer)
        if actual != new_record.get("answer_sha256"):
            raise RuntimeError(f"New answer changed before judging: {key}")
        answers["new"] = answer
        hashes["new"] = actual
    prior_path = ROOT / prior_record["artifact_path"]
    prior_answer = prior_path.read_text(encoding="utf-8")
    prior_hash = BASE.sha256_text(prior_answer)
    if prior_hash != prior_record["sha256"]:
        raise RuntimeError(f"Prior answer changed before judging: {key}")
    answers["prior"] = prior_answer
    hashes["prior"] = prior_hash
    mapping = frozen["schedule"]["effort_pairs"][f"{LANE}:{matter}:r2:{condition}"]
    labels = {label: identity for label, identity in mapping.items() if identity in answers}
    started = {
        "cell_key": key,
        "status": "started",
        "kind": "effort_judge",
        "lane": LANE,
        "matter_id": matter,
        "repetition": 2,
        "condition": condition,
        "contrast": "NEW-PRIOR",
        "numerator": "new",
        "denominator": "prior",
        "mapping": labels,
        "answer_sha256": hashes,
    }
    BASE.append_manifest(manifest_path, started)
    if len(answers) != 2:
        record = {**started, "status": "missing_new_candidate"}
        BASE.append_manifest(manifest_path, record)
        return record
    artifact_dir = HERE / "run-v1" / LANE / matter / "r2" / "judge" / "NEW-PRIOR" / condition
    artifact_dir.mkdir(parents=True, exist_ok=True)
    prompt = ACTIVE.judge_prompt(frozen=frozen, matter=matter, answers=answers, labels=labels)
    (artifact_dir / "judge-input.txt").write_text(prompt, encoding="utf-8")
    try:
        runner = BASE.CodexJudgeRunner(schema_labels=tuple(labels))
        raw, diagnostics = runner(prompt, artifact_dir)
        candidates = raw.get("candidates")
        if not isinstance(candidates, Mapping):
            raise ValueError("Judge returned no candidates object")
        profiles = {
            identity: BASE.normalize_profile(candidates.get(label))
            for label, identity in labels.items()
        }
        record = {
            **started,
            "status": "complete",
            "profiles": profiles,
            "comparison": str(raw.get("comparison", "")),
            "judge_latency_ms": diagnostics.get("latency_ms"),
            "judge_usage": diagnostics.get("usage", {}),
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    except Exception as exc:
        record = {
            **started,
            "status": "judge_error",
            "error": f"{type(exc).__name__}: {exc}",
            "artifact_dir": str(artifact_dir.relative_to(ROOT)),
        }
    BASE.append_manifest(manifest_path, record)
    print("EFFORT_JUDGE_DONE " + json.dumps(record, sort_keys=True), flush=True)
    return record


def run_effort_judges(frozen: Mapping[str, Any]) -> None:
    candidates = BASE.manifest_state(PARENT.candidate_manifest(LANE))
    path = effort_manifest()
    state = BASE.manifest_state(path)
    terminal = {"complete", "judge_error", "missing_new_candidate"}
    for block in frozen["schedule"]["blocks"]:
        matter = block["matter_id"]
        for condition in CONDITIONS:
            key = effort_key(matter, condition)
            prior = state.get(key)
            if prior and prior.get("status") in terminal:
                print(f"SKIP {key} {prior['status']}", flush=True)
            elif prior:
                raise RuntimeError(f"Incomplete effort judge cannot be retried: {key}")
            else:
                state[key] = run_effort_judge(
                    matter=matter,
                    condition=condition,
                    frozen=frozen,
                    candidate_state=candidates,
                    manifest_path=path,
                )
    print("EFFORT_JUDGE_LANE_COMPLETE lane=deepseek", flush=True)


def verify_visible_models(frozen: Mapping[str, Any]) -> None:
    import urllib.request

    with urllib.request.urlopen("http://127.0.0.1:8765/api/bootstrap", timeout=60) as response:
        bootstrap = json.load(response)
    providers = {item["name"]: item for item in bootstrap["providers"]}
    deepseek = providers.get("deepseek", {})
    if frozen["models"][LANE]["model"] not in deepseek.get("models", []):
        raise RuntimeError("The exact official DeepSeek model is unavailable")
    judge = frozen["judge"]
    judge_provider = providers.get(judge["provider"], {})
    if judge["model"] not in judge_provider.get("models", []):
        raise RuntimeError("The exact judge model is unavailable")
    if judge["effort"] not in judge_provider.get("efforts", []):
        raise RuntimeError("The exact judge effort is unavailable")


def check_only(frozen: Mapping[str, Any]) -> None:
    original = BASE.verify_live_models
    BASE.verify_live_models = lambda _value: verify_visible_models(frozen)
    try:
        PARENT.check_only(LANE, frozen)
    finally:
        BASE.verify_live_models = original
    for condition in CONDITIONS:
        first = [
            frozen["schedule"]["effort_pairs"][
                f"{LANE}:{block['matter_id']}:r2:{condition}"
            ]["candidate_a"]
            for block in frozen["schedule"]["blocks"]
        ]
        if Counter(first) != Counter({"new": 2, "prior": 2}):
            raise RuntimeError(f"Effort judge labels are not balanced: {condition}")
    print(json.dumps({
        "status": "PASS",
        "new_model": frozen["models"][LANE],
        "prior_model": frozen["prior_models"][LANE],
        "specialist_calls": 16,
        "final_calls": 20,
        "within_judge_calls": 24,
        "direct_effort_judge_calls": 20,
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--phase",
        choices=("candidate", "judge", "effort-judge"),
        default="candidate",
    )
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    frozen = PARENT.load_frozen()
    if args.check_only:
        check_only(frozen)
    elif args.phase == "candidate":
        PARENT.run_candidates(LANE, frozen)
    elif args.phase == "judge":
        PARENT.run_judges(LANE, frozen)
    else:
        run_effort_judges(frozen)


if __name__ == "__main__":
    main()
