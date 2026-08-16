"""Blinded, user-triggered Sol evaluation for frozen candidate answers."""

from __future__ import annotations

import json
import random
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Mapping

from .harness import BenchmarkRun


DIMENSION_WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}


def _output_schema(labels: tuple[str, ...] = ("candidate_a", "candidate_b")) -> dict[str, Any]:
    score = {
        "type": "object",
        "properties": {
            "score": {"type": "number", "minimum": 0, "maximum": 100},
            "rationale": {"type": "string"},
        },
        "required": ["score", "rationale"],
        "additionalProperties": False,
    }
    profile = {
        "type": "object",
        "properties": {
            "dimensions": {
                "type": "object",
                "properties": {name: score for name in DIMENSION_WEIGHTS},
                "required": list(DIMENSION_WEIGHTS),
                "additionalProperties": False,
            },
            "weighted_aggregate": {"type": "number", "minimum": 0, "maximum": 100},
            "material_findings": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["dimensions", "weighted_aggregate", "material_findings"],
        "additionalProperties": False,
    }
    return {
        "type": "object",
        "properties": {
            "candidates": {
                "type": "object",
                "properties": {label: profile for label in labels},
                "required": list(labels),
                "additionalProperties": False,
            },
            "comparison": {"type": "string"},
        },
        "required": ["candidates", "comparison"],
        "additionalProperties": False,
    }


def _normalized_profile(value: Any) -> dict[str, Any]:
    if not isinstance(value, Mapping):
        raise ValueError("judge candidate profile is missing")
    raw_dimensions = value.get("dimensions")
    if not isinstance(raw_dimensions, Mapping):
        raise ValueError("judge dimensions are missing")
    dimensions: dict[str, dict[str, Any]] = {}
    for name in DIMENSION_WEIGHTS:
        raw = raw_dimensions.get(name)
        if not isinstance(raw, Mapping):
            raise ValueError(f"judge dimension {name!r} is missing")
        numeric = raw.get("score")
        if not isinstance(numeric, (int, float)):
            raise ValueError(f"judge dimension {name!r} has no numeric score")
        dimensions[name] = {
            "score": max(0.0, min(100.0, float(numeric))),
            "rationale": str(raw.get("rationale", "")),
        }
    aggregate = sum(dimensions[name]["score"] * weight for name, weight in DIMENSION_WEIGHTS.items())
    findings = value.get("material_findings", [])
    return {
        "dimensions": dimensions,
        # Compute the aggregate in code so a judge arithmetic mistake does not
        # distort an otherwise useful dimension profile.
        "weighted_aggregate": round(aggregate, 3),
        "material_findings": [str(item) for item in findings] if isinstance(findings, list) else [],
    }


@dataclass
class CodexJudgeRunner:
    """Invoke only the configured Codex judge, never a candidate provider."""

    command: str = "codex"
    timeout_seconds: float = 600.0
    schema_labels: tuple[str, ...] = ("candidate_a", "candidate_b")

    def __call__(self, prompt: str, artifact_dir: Path) -> tuple[dict[str, Any], dict[str, Any]]:
        artifact_dir.mkdir(parents=True, exist_ok=True)
        schema_path = artifact_dir / "judge-output-schema.json"
        output_path = artifact_dir / "judge-output.json"
        schema_path.write_text(json.dumps(_output_schema(self.schema_labels), indent=2) + "\n", encoding="utf-8")
        command = [
            self.command, "--search", "exec", "--model", "gpt-5.6-sol",
            "-c", 'model_reasoning_effort="medium"', "--ephemeral",
            "--sandbox", "read-only", "--output-schema", str(schema_path),
            "--output-last-message", str(output_path), "-",
        ]
        started = time.monotonic()
        try:
            completed = subprocess.run(
                command,
                input=prompt,
                text=True,
                capture_output=True,
                cwd=artifact_dir,
                timeout=self.timeout_seconds,
                check=False,
            )
        except Exception as exc:
            raise RuntimeError(f"Codex judge could not run: {type(exc).__name__}: {exc}") from exc
        diagnostics = {
            "command": command[:-1] + ["<stdin>"],
            "returncode": completed.returncode,
            "latency_ms": round((time.monotonic() - started) * 1000, 3),
            # Current non-interactive Codex output does not expose stable usage
            # accounting without also changing its output transport. Preserve
            # the field honestly so a future exposed value has a fixed seam.
            "usage": {},
            "stdout": completed.stdout,
            "stderr": completed.stderr,
        }
        (artifact_dir / "judge-stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (artifact_dir / "judge-stderr.txt").write_text(completed.stderr, encoding="utf-8")
        if completed.returncode != 0:
            raise RuntimeError(
                f"Codex judge exited with status {completed.returncode}: "
                f"{completed.stderr.strip() or completed.stdout.strip()}"
            )
        try:
            payload = json.loads(output_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise RuntimeError("Codex judge returned no valid JSON result") from exc
        if not isinstance(payload, dict):
            raise RuntimeError("Codex judge result must be a JSON object")
        return payload, diagnostics


class BlindedJudge:
    """Freeze available answers, randomize neutral labels, and reveal afterward."""

    def __init__(
        self,
        *,
        runner: Callable[[str, Path], tuple[dict[str, Any], dict[str, Any]]] | None = None,
        shuffle: Callable[[list[str]], None] | None = None,
    ) -> None:
        self.runner = runner or CodexJudgeRunner()
        self.shuffle = shuffle or random.SystemRandom().shuffle

    def evaluate(
        self,
        *,
        run: BenchmarkRun,
        judge_prompt: str,
        prior: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        answers = {
            arm: result.answer.strip()
            for arm, result in (("raw", run.raw), ("staged", run.staged))
            if isinstance(result.answer, str) and result.answer.strip()
        }
        if not answers:
            raise ValueError("there are no candidate answers to evaluate")
        arms = list(answers)
        self.shuffle(arms)
        labels = {f"candidate_{chr(97 + index)}": arm for index, arm in enumerate(arms)}
        if isinstance(self.runner, CodexJudgeRunner):
            self.runner.schema_labels = tuple(labels)
        source_lines = []
        seen: set[tuple[str, str]] = set()
        for result in (run.raw, run.staged):
            for source in result.state.sources.values():
                identity = (source.name, source.final_url or source.origin)
                if identity not in seen:
                    seen.add(identity)
                    source_lines.append(f"- {identity[0]}: {identity[1]}")
        candidates = "\n\n".join(
            f"{label.replace('_', ' ').title()}:\n{answers[arm]}" for label, arm in labels.items()
        )
        prompt = "\n\n".join((
            judge_prompt,
            f"Question:\n{run.raw.state.question}",
            "Starting or discovered source provenance available to the candidates:\n" +
            ("\n".join(source_lines) if source_lines else "(none)"),
            candidates,
            "Score only the candidate labels supplied above. A missing second candidate means "
            "the peer produced no answer; do not invent or score it.",
        ))
        run.trace.write_artifact(f"judge-turn-{run.turn}-input.txt", prompt)
        run.trace.append({"type": "evaluation_started", "turn": run.turn, "candidate_labels": list(labels)})
        payload: dict[str, Any] | None = None
        diagnostics: dict[str, Any] = {}
        try:
            runner_dir = run.trace.run_dir / f"judge-turn-{run.turn}"
            payload, diagnostics = self.runner(prompt, runner_dir)
            candidates_payload = payload.get("candidates", {})
            if not isinstance(candidates_payload, Mapping):
                raise ValueError("judge result has no candidates object")
            profiles: dict[str, Any] = {}
            aggregates: dict[str, float] = {}
            findings: dict[str, list[str]] = {}
            for label, arm in labels.items():
                profile = _normalized_profile(candidates_payload.get(label))
                profiles[arm] = profile["dimensions"]
                aggregates[arm] = profile["weighted_aggregate"]
                findings[arm] = profile["material_findings"]
            previous_profiles = (prior or {}).get("profiles", {})
            previous_aggregates = (prior or {}).get("aggregates", {})
            for arm, dimensions in profiles.items():
                prior_dimensions = previous_profiles.get(arm, {}) if isinstance(previous_profiles, Mapping) else {}
                for name, score in dimensions.items():
                    previous = prior_dimensions.get(name) if isinstance(prior_dimensions, Mapping) else None
                    if isinstance(previous, Mapping) and isinstance(previous.get("score"), (int, float)):
                        score["delta"] = round(score["score"] - float(previous["score"]), 3)
            aggregate_deltas = {
                arm: round(value - float(previous_aggregates[arm]), 3)
                for arm, value in aggregates.items()
                if isinstance(previous_aggregates, Mapping)
                and isinstance(previous_aggregates.get(arm), (int, float))
            }
            result = {
                "status": "complete",
                "profiles": profiles,
                "aggregates": aggregates,
                "aggregate_deltas": aggregate_deltas,
                "findings": findings,
                "comparison": str(payload.get("comparison", "")),
                "mapping": labels,
            }
            run.trace.write_artifact(
                f"judgment-turn-{run.turn}.json", json.dumps({"judge": payload, "revealed": result}, indent=2),
            )
            runner_trace = {
                key: diagnostics.get(key) for key in ("command", "returncode", "usage", "latency_ms")
                if key in diagnostics
            }
            run.trace.append({"type": "evaluation_finished", "turn": run.turn, "mapping": labels,
                              "profiles": profiles, "aggregates": aggregates,
                              "aggregate_deltas": aggregate_deltas, "comparison": result["comparison"],
                              "runner": runner_trace})
            return result
        except Exception as exc:
            failure = {
                "status": "error",
                "error": f"Judge failed: {type(exc).__name__}: {exc}",
                "mapping": labels,
            }
            # Preserve every available output and diagnostic without entering
            # either candidate history or changing candidate state.
            run.trace.write_artifact(
                f"judgment-turn-{run.turn}-failure.json",
                json.dumps({"error": failure["error"], "judge": payload, "diagnostics": diagnostics}, indent=2),
            )
            run.trace.append({"type": "evaluation_error", "turn": run.turn, **failure})
            return failure
