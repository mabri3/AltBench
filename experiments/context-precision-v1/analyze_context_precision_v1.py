"""Validate and analyze Context Dose Experiment v1."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping

from altbench.judge import DIMENSION_WEIGHTS


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RUNS = ROOT / ".altbench/runs"
PREFIX = "context-precision-v1"
LANES = ("luna", "gemini", "deepseek")
DOSES = ("oracle", "original", "inflated")
ARMS = ("A_rules", "B_rules_playbook")
DIMENSIONS = tuple(DIMENSION_WEIGHTS)
SECTION_RE = re.compile(r"(?:(?:12|15)\s+(?:C\.F\.R\.|U\.S\.C\.)\s*)?§{1,2}\s*((?:1002\.\d+)|(?:1681[a-z])|7001)((?:\([A-Za-z0-9ivx]+\))*)", re.I)
COMMENT_RE = re.compile(r"\b(?:comment|comments?)\s+((?:\d+)(?:\([A-Za-z0-9ivx]+\))*-\d+)\b", re.I)


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def state(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                item = json.loads(line)
                result[item["cell_key"]] = item
    return result


def mean(values: Iterable[float]) -> float:
    return statistics.fmean(values)


def candidate_answer(frozen: Mapping[str, Any], candidates: Mapping[str, Any], lane: str, dose: str, question: str, arm: str) -> tuple[str, Mapping[str, Any] | None]:
    if dose == "original":
        control = frozen["controls"][f"{lane}:{question}:{arm}"]
        value = (RUNS / control["run_id"] / "answer-raw-turn-0.md").read_text()
        return value, None
    record = candidates[f"{PREFIX}:{lane}:{dose}:{question}:{arm}"]
    return (ROOT / record["artifact_dir"] / "answer.md").read_text(), record


def authority(frozen: Mapping[str, Any], dose: str) -> str:
    if dose == "original":
        run_id = frozen["controls"]["luna:H1:A_rules"]["run_id"]
        return "\n\n".join((RUNS / run_id / f"starting-source-{i}.txt").read_text() for i in (0, 1))
    return "\n\n".join((ROOT / item["path"]).read_text() for item in frozen["doses"][dose])


def citations(text: str) -> list[dict[str, str]]:
    found = []
    occupied: set[tuple[int, int]] = set()
    for match in SECTION_RE.finditer(text):
        found.append({"text": match.group(0), "kind": "section", "base": match.group(1).lower(), "detail": match.group(2).lower()})
        occupied.add(match.span())
    for match in COMMENT_RE.finditer(text):
        if match.span() not in occupied:
            base = match.group(1).split("(", 1)[0].split("-", 1)[0]
            found.append({"text": match.group(0), "kind": "comment", "base": f"1002.{base}", "detail": match.group(1).lower()})
    return found


def classify_citations(text: str, supplied: str, full: str) -> list[dict[str, str]]:
    supplied_fold = supplied.casefold()
    full_fold = full.casefold()
    result = []
    for item in citations(text):
        base = item["base"]
        if base not in full_fold:
            status = "unresolvable"
        elif base not in supplied_fold:
            status = "outside_supplied"
        else:
            groups = re.findall(r"\([a-z0-9ivx]+\)", item["detail"])
            status = "resolves" if all(group in supplied_fold for group in groups) else "unresolvable"
        result.append({**item, "status": status})
    return result


def summarize(rows: list[dict[str, Any]], reviewer: str, frozen: Mapping[str, Any]) -> dict[str, Any]:
    by_dose = {}
    for dose in DOSES:
        group = [row for row in rows if row["dose"] == dose]
        deltas = [row["delta"]["aggregate"] for row in group]
        sd = statistics.stdev(deltas) if len(deltas) > 1 else 0.0
        dz = mean(deltas) / sd if sd else None
        by_dose[dose] = {
            "cells": len(group),
            "delta": {metric: mean(row["delta"][metric] for row in group) for metric in ("aggregate", *DIMENSIONS)},
            "signs": dict(Counter("positive" if value > 0 else "negative" if value < 0 else "tie" for value in deltas)),
            "within_judge_delta_sd": sd,
            "standardized_effect_dz": dz,
            "below_mde_is_null": dz is None or abs(dz) < frozen["minimum_detectable_effect_within_judge_sd"],
            "by_lane": {lane: mean(row["delta"]["aggregate"] for row in group if row["lane"] == lane) for lane in LANES},
            "by_question": {question: mean(row["delta"]["aggregate"] for row in group if row["question"] == question) for question in frozen["questions"]},
        }
    coverage = [by_dose[dose]["delta"]["material_issue_coverage"] for dose in DOSES]
    aggregate = [by_dose[dose]["delta"]["aggregate"] for dose in DOSES]
    return {
        "reviewer": reviewer,
        "by_dose": by_dose,
        "coverage_threshold_pass": {dose: by_dose[dose]["delta"]["material_issue_coverage"] >= 2.0 for dose in DOSES},
        "predicted_monotone_coverage": coverage[0] >= coverage[1] >= coverage[2],
        "predicted_monotone_aggregate": aggregate[0] >= aggregate[1] >= aggregate[2],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=HERE / "analysis-v1.json")
    args = parser.parse_args()
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    errors: list[str] = []
    primary_rows = []
    independent_rows = []
    citation_rows = []
    full = authority(frozen, "inflated")
    resources = []
    for lane in LANES:
        candidates = state(HERE / f"candidate-manifest-{lane}-v1.jsonl")
        primary = state(HERE / f"judge-manifest-{lane}-v1.jsonl")
        independent = state(HERE / f"independent-manifest-{lane}-v1.jsonl")
        for dose in DOSES:
            supplied = authority(frozen, dose)
            for question in frozen["questions"]:
                for kind, manifest, target in (("judge", primary, primary_rows), ("independent", independent, independent_rows)):
                    key = f"{PREFIX}:{lane}:{dose}:{question}:{kind}"
                    record = manifest.get(key)
                    if not record or record.get("status") != "complete":
                        errors.append(f"Missing complete {key}: {record}")
                        continue
                    profiles = record["profiles"]
                    scores = {arm: {"aggregate": profiles[arm]["aggregate"], **{name: profiles[arm]["dimensions"][name]["score"] for name in DIMENSIONS}} for arm in ARMS}
                    delta = {metric: scores[ARMS[1]][metric] - scores[ARMS[0]][metric] for metric in scores[ARMS[0]]}
                    target.append({"lane": lane, "dose": dose, "question": question, "delta": delta, "profiles": profiles, "preference": record["preference"], "comparison": record["comparison"]})
                for arm in ARMS:
                    answer, candidate = candidate_answer(frozen, candidates, lane, dose, question, arm)
                    classified = classify_citations(answer, supplied, full)
                    citation_rows.append({"lane": lane, "dose": dose, "question": question, "arm": arm, "answer_sha256": sha256_text(answer), "citations": classified, "counts": dict(Counter(item["status"] for item in classified))})
                    if candidate:
                        metrics = candidate.get("metrics", {})
                        resources.append({"lane": lane, "dose": dose, "question": question, "arm": arm, "input_tokens": metrics.get("input_tokens"), "output_tokens": metrics.get("output_tokens"), "cost": metrics.get("cost"), "latency_ms": candidate.get("latency_ms")})
    citation_summary = {}
    for dose in DOSES:
        citation_summary[dose] = {}
        for arm in ARMS:
            group = [row for row in citation_rows if row["dose"] == dose and row["arm"] == arm]
            counts = Counter()
            for row in group:
                counts.update(row["counts"])
            total = sum(counts.values())
            citation_summary[dose][arm] = {"counts": dict(counts), "total": total, "rates": {name: counts[name] / total if total else 0.0 for name in ("resolves", "unresolvable", "outside_supplied")}}
    result = {
        "version": PREFIX,
        "validation_errors": errors,
        "primary": summarize(primary_rows, "Sol Medium", frozen) if primary_rows else None,
        "independent": summarize(independent_rows, "Claude Opus 4.6 Thinking High", frozen) if independent_rows else None,
        "citation_summary": citation_summary,
        "citation_rows": citation_rows,
        "resources": resources,
        "primary_rows": primary_rows,
        "independent_rows": independent_rows,
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": "PASS" if not errors else "FAIL", "errors": len(errors), "primary_rows": len(primary_rows), "independent_rows": len(independent_rows), "citation_answers": len(citation_rows)}, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
