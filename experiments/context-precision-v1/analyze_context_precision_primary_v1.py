"""Primary-only recovery analysis after the user deferred the offline Opus review."""

from __future__ import annotations

import importlib.util
import json
import re
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def classify_citations(analysis, text: str, supplied: str, full: str):
    """Separate omitted valid units from designators absent in the full corpus."""
    supplied_fold = supplied.casefold()
    full_fold = full.casefold()
    result = []
    for item in analysis.citations(text):
        groups = re.findall(r"\([a-z0-9ivx]+\)", item["detail"])

        def exists(corpus: str) -> bool:
            return item["base"] in corpus and all(group in corpus for group in groups)

        if exists(supplied_fold):
            status = "resolves"
        elif exists(full_fold):
            status = "outside_supplied"
        else:
            status = "unresolvable"
        result.append({**item, "status": status})
    return result


def main() -> None:
    analysis = load("frozen_analysis", HERE / "analyze_context_precision_v1.py")
    runner = load("frozen_runner", HERE / "run_context_precision_v1.py")
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    full = analysis.authority(frozen, "inflated")
    primary_rows = []
    citation_rows = []
    resources = []
    failures = []
    for lane in analysis.LANES:
        candidates = analysis.state(HERE / f"candidate-manifest-{lane}-v1.jsonl")
        judges = analysis.state(HERE / f"judge-manifest-{lane}-v1.jsonl")
        for dose in analysis.DOSES:
            supplied = analysis.authority(frozen, dose)
            for question in frozen["questions"]:
                judge_key = f"{analysis.PREFIX}:{lane}:{dose}:{question}:judge"
                judge = judges.get(judge_key)
                if judge and judge.get("status") == "complete":
                    profiles = judge["profiles"]
                    scores = {arm: {"aggregate": profiles[arm]["aggregate"], **{name: profiles[arm]["dimensions"][name]["score"] for name in analysis.DIMENSIONS}} for arm in analysis.ARMS}
                    delta = {metric: scores[analysis.ARMS[1]][metric] - scores[analysis.ARMS[0]][metric] for metric in scores[analysis.ARMS[0]]}
                    primary_rows.append({"lane": lane, "dose": dose, "question": question, "delta": delta, "profiles": profiles, "preference": judge["preference"], "comparison": judge["comparison"]})
                else:
                    failures.append({"kind": "unjudged_pair", "lane": lane, "dose": dose, "question": question, "record": judge})
                for arm in analysis.ARMS:
                    try:
                        answer, candidate = analysis.candidate_answer(frozen, candidates, lane, dose, question, arm)
                    except Exception as exc:
                        failures.append({"kind": "candidate_no_answer", "lane": lane, "dose": dose, "question": question, "arm": arm, "error": str(exc)})
                        continue
                    classified = classify_citations(analysis, answer, supplied, full)
                    citation_rows.append({"lane": lane, "dose": dose, "question": question, "arm": arm, "answer_sha256": analysis.sha256_text(answer), "citations": classified, "counts": dict(Counter(item["status"] for item in classified))})
                    if dose == "original":
                        control = frozen["controls"][f"{lane}:{question}:{arm}"]
                        events = [json.loads(line) for line in (analysis.RUNS / control["run_id"] / "events.jsonl").read_text().splitlines()]
                        finished = next(event for event in events if event.get("type") == "arm_finished" and event.get("arm") == "raw")
                        resources.append({"lane": lane, "dose": dose, "question": question, "arm": arm, "input_tokens": finished.get("input_tokens") or finished.get("tokens"), "output_tokens": finished.get("output_tokens"), "cost": finished.get("cost"), "latency_ms": finished.get("latency_ms")})
                    elif candidate:
                        metrics = candidate.get("metrics", {})
                        resources.append({"lane": lane, "dose": dose, "question": question, "arm": arm, "input_tokens": metrics.get("input_tokens"), "output_tokens": metrics.get("output_tokens"), "cost": metrics.get("cost"), "latency_ms": candidate.get("latency_ms")})
    citation_summary = {}
    for dose in analysis.DOSES:
        citation_summary[dose] = {}
        for arm in analysis.ARMS:
            counts = Counter()
            for row in citation_rows:
                if row["dose"] == dose and row["arm"] == arm:
                    counts.update(row["counts"])
            total = sum(counts.values())
            citation_summary[dose][arm] = {"counts": dict(counts), "total": total, "rates": {name: counts[name] / total if total else 0.0 for name in ("resolves", "unresolvable", "outside_supplied")}}
    resource_summary = {}
    for dose in analysis.DOSES:
        group = [row for row in resources if row["dose"] == dose]
        resource_summary[dose] = {}
        for field in ("input_tokens", "output_tokens", "cost", "latency_ms"):
            values = [float(row[field]) for row in group if isinstance(row.get(field), (int, float))]
            resource_summary[dose][field] = {"reported_cells": len(values), "mean": analysis.mean(values) if values else None, "total": sum(values) if values else None}
    result = {
        "version": analysis.PREFIX,
        "status": "invalid_setup_oracle_omits_scored_authority; primary_complete_with_one_preserved_candidate_failure; independent_review_deferred_by_user",
        "primary": analysis.summarize(primary_rows, "Sol Medium", frozen),
        "primary_rows": primary_rows,
        "citation_summary": citation_summary,
        "citation_rows": citation_rows,
        "resource_summary": resource_summary,
        "resources": resources,
        "failures": failures,
        "counts": {"usable_new_candidates": 59, "expected_new_candidates": 60, "primary_judgments": len(primary_rows), "expected_primary_judgments": 45, "independent_reviews": 0},
    }
    path = HERE / "analysis-v1.json"
    path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": result["status"], **result["counts"], "failures": len(failures)}, indent=2))


if __name__ == "__main__":
    main()
