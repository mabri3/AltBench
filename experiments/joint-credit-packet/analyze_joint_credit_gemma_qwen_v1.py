"""Analyze the Gemma and Qwen Joint Credit full-packet extension."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import analyze_joint_credit_v1 as base


LANES = ("gemma", "qwen")
PREFIX = "joint-credit-full-gemma-qwen-v1"
OUT = base.PACKET_DIR / "joint-credit-full-gemma-qwen-analysis-v1.json"


def candidate_key(lane: str, matter: str, repetition: int, condition: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:{condition}"


def judge_key(lane: str, matter: str, repetition: int, contrast: str) -> str:
    return f"{PREFIX}:{lane}:{matter}:r{repetition}:judge:{contrast}"


def main() -> None:
    frozen = json.loads(base.FREEZE_PATH.read_text(encoding="utf-8"))
    candidates = {
        lane: base.terminal_manifest(
            base.PACKET_DIR / f"joint-credit-full-manifest-{lane}-v1.jsonl"
        ) for lane in LANES
    }
    judges = {
        lane: base.terminal_manifest(
            base.PACKET_DIR / f"joint-credit-full-judge-manifest-{lane}-v1.jsonl"
        ) for lane in LANES
    }
    candidate_statuses: Counter[str] = Counter()
    judge_statuses: Counter[str] = Counter()
    errors = []
    pairs = []
    resources = {lane: {condition: [] for condition in "ABCD"} for lane in LANES}

    for lane in LANES:
        for block in frozen["schedule"]["candidate_blocks"]:
            matter = str(block["matter_id"])
            repetition = int(block["repetition"])
            for condition in "ABCD":
                key = candidate_key(lane, matter, repetition, condition)
                record = candidates[lane].get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing candidate"})
                    continue
                candidate_statuses[str(record.get("status"))] += 1
                if record.get("status") != "answered":
                    errors.append({"cell_key": key, "error": str(record.get("status"))})
                    continue
                if condition in "CD":
                    draft_condition = "A" if condition == "C" else "B"
                    draft = candidates[lane].get(candidate_key(
                        lane, matter, repetition, draft_condition
                    ))
                    if not draft or record.get("draft_sha256") != draft.get("answer_sha256"):
                        errors.append({"cell_key": key, "error": "wrong frozen draft"})
                metrics = record.get("metrics", {})
                resources[lane][condition].append({
                    "latency_ms": metrics.get("latency_ms"),
                    "input_tokens": metrics.get("input_tokens"),
                    "output_tokens": metrics.get("output_tokens"),
                    "total_tokens": metrics.get("total_tokens"),
                    "answer_words": record.get("answer_words"),
                })
            for contrast, numerator, denominator in base.CONTRASTS:
                key = judge_key(lane, matter, repetition, contrast)
                record = judges[lane].get(key)
                if record is None:
                    errors.append({"cell_key": key, "error": "missing judge"})
                    continue
                judge_statuses[str(record.get("status"))] += 1
                if record.get("status") != "complete":
                    errors.append({"cell_key": key, "error": str(record.get("status"))})
                    continue
                profiles = record.get("profiles", {})
                if numerator not in profiles or denominator not in profiles:
                    errors.append({"cell_key": key, "error": "unpaired because candidate is missing"})
                    continue
                delta = {
                    metric: round(
                        base.profile_metric(profiles[numerator], metric)
                        - base.profile_metric(profiles[denominator], metric), 3
                    ) for metric in base.METRICS
                }
                pairs.append({
                    "lane": lane,
                    "matter_id": matter,
                    "repetition": repetition,
                    "contrast": contrast,
                    "numerator": numerator,
                    "denominator": denominator,
                    "numerator_profile": profiles[numerator],
                    "denominator_profile": profiles[denominator],
                    "delta": delta,
                    "comparison": record.get("comparison", ""),
                })

    by_model = {}
    for lane in LANES:
        by_model[lane] = {}
        for contrast, _, _ in base.CONTRASTS:
            rows = [r for r in pairs if r["lane"] == lane and r["contrast"] == contrast]
            by_model[lane][contrast] = {
                metric: base.mean(r["delta"][metric] for r in rows)
                for metric in base.METRICS
            }
            by_model[lane][contrast]["pairs"] = len(rows)

    combined = {}
    for contrast, _, _ in base.CONTRASTS:
        rows = [r for r in pairs if r["contrast"] == contrast]
        combined[contrast] = {
            metric: base.mean(r["delta"][metric] for r in rows)
            for metric in base.METRICS
        }
        combined[contrast]["pairs"] = len(rows)

    by_matter = {}
    for lane in LANES:
        by_matter[lane] = {}
        for matter in frozen["matters"]:
            by_matter[lane][matter] = {}
            for contrast, _, _ in base.CONTRASTS:
                rows = [r for r in pairs if r["lane"] == lane and r["matter_id"] == matter and r["contrast"] == contrast]
                by_matter[lane][matter][contrast] = {
                    metric: base.mean(r["delta"][metric] for r in rows)
                    for metric in base.METRICS
                }

    resource_summary = {}
    for lane in LANES:
        resource_summary[lane] = {}
        for condition in "ABCD":
            rows = resources[lane][condition]
            resource_summary[lane][condition] = {
                key: base.mean(row.get(key) for row in rows)
                for key in ("latency_ms", "input_tokens", "output_tokens", "total_tokens", "answer_words")
            }

    output = {
        "version": PREFIX,
        "expected_candidates": 64,
        "answered_candidates": candidate_statuses.get("answered", 0),
        "candidate_statuses": dict(candidate_statuses),
        "expected_judges": 80,
        "judge_statuses": dict(judge_statuses),
        "complete_pairs": len(pairs),
        "validation_findings": errors,
        "summary": {
            "by_model": by_model,
            "combined_cell_weighted": combined,
            "by_matter": by_matter,
        },
        "resources": resource_summary,
        "pairs": pairs,
    }
    OUT.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
