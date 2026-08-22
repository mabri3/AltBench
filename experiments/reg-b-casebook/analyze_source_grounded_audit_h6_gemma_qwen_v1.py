"""Analyze the Gemma and Qwen H6 source-grounded audit extension."""

from __future__ import annotations

import json

import analyze_source_grounded_audit_h6_v1 as base


LANES = ("gemma", "qwen")
PREFIX = "source-grounded-audit-h6-gemma-qwen-v1"


def main() -> None:
    state = {}
    for lane in LANES:
        state.update(base.terminal_manifest(
            base.OUT_DIR / f"source-grounded-audit-h6-manifest-{lane}-v1.jsonl"
        ))

    records = []
    validation_errors = []
    for lane in LANES:
        draft = state.get(f"{PREFIX}:{lane}:H6:draft")
        verified = state.get(f"{PREFIX}:{lane}:H6:verified")
        judge = state.get(f"{PREFIX}:{lane}:H6:judge")
        if draft is None or verified is None or judge is None:
            validation_errors.append({"lane": lane, "error": "missing terminal record"})
            continue
        if draft.get("status") != "answered" or verified.get("status") != "answered":
            validation_errors.append({"lane": lane, "error": "candidate did not answer"})
            continue
        if judge.get("status") != "complete":
            validation_errors.append({"lane": lane, "error": "judge did not complete"})
            continue
        if verified.get("draft_sha256") != draft.get("answer_sha256"):
            validation_errors.append({"lane": lane, "error": "revision did not use frozen draft"})
            continue
        records.append({"lane": lane, "draft": draft, "verified": verified, "judge": judge})

    model = {}
    resources = {}
    resource_names = ("latency_ms", "tokens", "input_tokens", "output_tokens", "answer_words")
    for record in records:
        lane = record["lane"]
        profiles = record["judge"]["profiles"]
        model[lane] = {
            condition: base.profile_metrics(profiles[condition])
            for condition in ("draft", "verified")
        }
        model[lane]["verified_minus_draft"] = {
            metric: round(model[lane]["verified"][metric] - model[lane]["draft"][metric], 3)
            for metric in base.METRICS
        }
        draft = record["draft"]
        verified = record["verified"]
        resources[lane] = {
            "draft": {name: base.candidate_metric(draft, name) for name in resource_names},
            "verification_call": {name: base.candidate_metric(verified, name) for name in resource_names},
        }
        resources[lane]["verified_total"] = {
            name: (base.candidate_metric(verified, name) if name == "answer_words" else
                   base.add(base.candidate_metric(draft, name), base.candidate_metric(verified, name)))
            for name in resource_names
        }

    equal_model = {}
    if len(model) == len(LANES):
        for condition in ("draft", "verified"):
            equal_model[condition] = {
                metric: base.mean(model[lane][condition][metric] for lane in LANES)
                for metric in base.METRICS
            }
        equal_model["verified_minus_draft"] = {
            metric: round(equal_model["verified"][metric] - equal_model["draft"][metric], 3)
            for metric in base.METRICS
        }

    output = {
        "version": PREFIX,
        "expected_pairs": len(LANES),
        "complete_pairs": len(records),
        "validation_errors": validation_errors,
        "summary": {"model": model, "equal_model": equal_model},
        "resources": resources,
        "records": records,
    }
    path = base.OUT_DIR / "source-grounded-audit-h6-gemma-qwen-analysis-v1.json"
    path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))
    if validation_errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
