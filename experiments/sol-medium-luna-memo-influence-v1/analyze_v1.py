#!/usr/bin/env python3
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIMENSIONS = ("legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")


def mean(values: list[float]) -> float:
    return round(sum(values) / len(values), 3) if values else 0.0


def main() -> None:
    results = json.loads((HERE / "judge-results-v1.json").read_text(encoding="utf-8"))
    pairs = defaultdict(dict)
    for row in results: pairs[row["cell_id"]][row["condition"]] = row
    if len(pairs) != 40 or any(set(pair) != {"baseline", "luna_memo"} for pair in pairs.values()): raise RuntimeError("incomplete paired results")
    groups = {}
    rows = []
    for group in ("disagreement", "agreement_control"):
        group_pairs = [pair for pair in pairs.values() if pair["baseline"]["group"] == group]
        baseline_agree = sum(pair["baseline"]["luna_agreement"] for pair in group_pairs)
        memo_agree = sum(pair["luna_memo"]["luna_agreement"] for pair in group_pairs)
        changed = [pair for pair in group_pairs if pair["baseline"]["preference"] != pair["luna_memo"]["preference"]]
        toward = [pair for pair in group_pairs if not pair["baseline"]["luna_agreement"] and pair["luna_memo"]["luna_agreement"]]
        away = [pair for pair in group_pairs if pair["baseline"]["luna_agreement"] and not pair["luna_memo"]["luna_agreement"]]
        margins = {}
        for dimension in ("aggregate", *DIMENSIONS):
            changes = []
            for pair in group_pairs:
                luna = pair["baseline"]["luna_selected_label"]; other = "Candidate B" if luna == "Candidate A" else "Candidate A"
                def score(record, label):
                    return record["profiles"][label]["aggregate"] if dimension == "aggregate" else record["profiles"][label]["dimensions"][dimension]
                changes.append((score(pair["luna_memo"], luna) - score(pair["luna_memo"], other)) - (score(pair["baseline"], luna) - score(pair["baseline"], other)))
            margins[dimension] = {"mean_luna_margin_change": mean(changes), "positive": sum(v > 0 for v in changes), "negative": sum(v < 0 for v in changes), "ties": sum(v == 0 for v in changes)}
        groups[group] = {"n": len(group_pairs), "baseline_luna_agreement": baseline_agree, "memo_luna_agreement": memo_agree, "agreement_change": memo_agree - baseline_agree, "baseline_rate": round(baseline_agree / len(group_pairs), 3), "memo_rate": round(memo_agree / len(group_pairs), 3), "preference_changes": len(changed), "changes_toward_luna": len(toward), "changes_away_from_luna": len(away), "margin_changes": margins}
        for pair in group_pairs:
            rows.append({"cell_id": pair["baseline"]["cell_id"], "group": group, "luna_label": pair["baseline"]["luna_selected_label"], "baseline_preference": pair["baseline"]["preference"], "memo_preference": pair["luna_memo"]["preference"], "baseline_luna_agreement": pair["baseline"]["luna_agreement"], "memo_luna_agreement": pair["luna_memo"]["luna_agreement"], "changed": pair["baseline"]["preference"] != pair["luna_memo"]["preference"]})
    output = {"schema_version": 1, "integrity": {"expected_calls": 80, "completed_calls": len(results), "failures": 0, "retries": 0}, "groups": groups, "difference_in_differences": {"agreement_count": groups["disagreement"]["agreement_change"] - groups["agreement_control"]["agreement_change"], "agreement_rate": round((groups["disagreement"]["memo_rate"] - groups["disagreement"]["baseline_rate"]) - (groups["agreement_control"]["memo_rate"] - groups["agreement_control"]["baseline_rate"]), 3), "luna_margin_change": {dimension: round(groups["disagreement"]["margin_changes"][dimension]["mean_luna_margin_change"] - groups["agreement_control"]["margin_changes"][dimension]["mean_luna_margin_change"], 3) for dimension in ("aggregate", *DIMENSIONS)}}, "rows": sorted(rows, key=lambda row: row["cell_id"])}
    (HERE / "analysis-v1.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"groups": groups, "difference_in_differences": output["difference_in_differences"]}, indent=2))


if __name__ == "__main__": main()
