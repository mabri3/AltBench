#!/usr/bin/env python3
"""Validate the frozen JIT family route table and compute boundary metrics."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parents[1]
INPUT = ROOT / "router-cases-v1.json"
HELDOUT_INPUT = ROOT / "historical-heldout-routes-v1.json"
OUTPUT = ROOT / "router-audit-output-v1.json"


def main() -> None:
    data = json.loads(INPUT.read_text(encoding="utf-8"))
    heldout_data = json.loads(HELDOUT_INPUT.read_text(encoding="utf-8"))
    catalog = {item["id"]: item for item in data["translator_catalog"]}
    cases = data["question_routes"]
    sources = data["legacy_family_sources"]

    errors: list[str] = []
    ids = [case["question_id"] for case in cases]
    if len(ids) != len(set(ids)):
        errors.append("duplicate question_id")

    for case in cases:
        if not case["translators"]:
            errors.append(f'{case["question_id"]}: no translator')
        if len(case["translators"]) != len(set(case["translators"])):
            errors.append(f'{case["question_id"]}: duplicate translator')
        for translator_id in case["translators"]:
            if translator_id not in catalog:
                errors.append(
                    f'{case["question_id"]}: unknown translator {translator_id}'
                )

    source_ids: set[str] = set()
    for source in sources:
        neighbor_path = REPO_ROOT / source["neighbor_file"]
        neighbor_data = json.loads(neighbor_path.read_text(encoding="utf-8"))
        source_ids.add(source["seed_id"])
        source_ids.update(item["id"] for item in neighbor_data["questions"])
    case_ids = set(ids)
    if source_ids != case_ids:
        missing = sorted(source_ids - case_ids)
        extra = sorted(case_ids - source_ids)
        errors.append(f"source/case ID mismatch; missing={missing}; extra={extra}")

    families: dict[str, list[dict[str, object]]] = defaultdict(list)
    for case in cases:
        families[case["legacy_family"]].append(case)

    family_metrics = []
    for family, family_cases in sorted(families.items()):
        bundles = Counter(
            tuple(sorted(case["translators"])) for case in family_cases
        )
        dominant_bundle, dominant_count = bundles.most_common(1)[0]
        family_metrics.append(
            {
                "legacy_family": family,
                "question_count": len(family_cases),
                "distinct_route_bundles": len(bundles),
                "dominant_bundle": list(dominant_bundle),
                "dominant_bundle_count": dominant_count,
                "dominant_bundle_share": dominant_count / len(family_cases),
                "boundary_result": (
                    "cohesive" if len(bundles) == 1 else "contains_multiple_process_routes"
                ),
            }
        )

    route_counts = Counter(
        translator_id
        for case in cases
        for translator_id in case["translators"]
    )
    multi_route = [case["question_id"] for case in cases if len(case["translators"]) > 1]
    heldout_counts: dict[str, Counter[str]] = defaultdict(Counter)
    for heldout in heldout_data["cases"]:
        if heldout["question_id"] not in case_ids:
            errors.append(f'unknown held-out question {heldout["question_id"]}')
        heldout_counts[heldout["route_relation"]][heldout["color"]] += 1

    heldout_route_summary = {}
    for relation, counts in sorted(heldout_counts.items()):
        total = sum(counts.values())
        heldout_route_summary[relation] = {
            "count": total,
            "colors": dict(sorted(counts.items())),
            "red_share": counts["Red"] / total,
        }

    output = {
        "schema_version": 1,
        "status": "pass" if not errors else "fail",
        "integrity_errors": errors,
        "question_count": len(cases),
        "legacy_family_count": len(families),
        "translator_count": len(catalog),
        "multi_route_question_count": len(multi_route),
        "single_route_question_count": len(cases) - len(multi_route),
        "multi_route_questions": multi_route,
        "translator_use_counts": dict(sorted(route_counts.items())),
        "family_metrics": family_metrics,
        "historical_heldout_route_summary": heldout_route_summary,
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    if errors:
        raise SystemExit("route audit failed: " + "; ".join(errors))


if __name__ == "__main__":
    main()
