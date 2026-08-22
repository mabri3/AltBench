"""Validate and analyze the corrected-oracle casebook factorial."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any

from altbench.judge import DIMENSION_WEIGHTS


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PREFIX = "oracle-casebook-factorial-v1"
LANES = ("luna", "gemini", "deepseek")
ARMS = ("C_casebook", "CR_casebook_rules", "CP_casebook_playbook", "CRP_casebook_rules_playbook")
DIMENSIONS = tuple(DIMENSION_WEIGHTS)
METRICS = ("aggregate", *DIMENSIONS)
CONTRASTS = {
    "rules_without_playbook_CR_minus_C": ("CR_casebook_rules", "C_casebook"),
    "playbook_without_rules_CP_minus_C": ("CP_casebook_playbook", "C_casebook"),
    "both_minus_casebook_CRP_minus_C": ("CRP_casebook_rules_playbook", "C_casebook"),
    "playbook_given_rules_CRP_minus_CR": ("CRP_casebook_rules_playbook", "CR_casebook_rules"),
    "rules_given_playbook_CRP_minus_CP": ("CRP_casebook_rules_playbook", "CP_casebook_playbook"),
    "playbook_minus_rules_CP_minus_CR": ("CP_casebook_playbook", "CR_casebook_rules"),
}


def load_citation_analyzer():
    path = ROOT / "experiments/context-precision-v1/analyze_context_precision_v1.py"
    spec = importlib.util.spec_from_file_location("citation_analyzer_for_factorial", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load citation analyzer")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def state(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                result[item["cell_key"]] = item
    return result


def hash_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def mean(values) -> float:
    values = list(values)
    return statistics.fmean(values) if values else 0.0


def effect_summary(values: list[float], mde: float) -> dict[str, Any]:
    average = mean(values)
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    dz = average / sd if sd else None
    half = 2.1447866879169273 * sd / math.sqrt(len(values)) if len(values) > 1 else 0.0
    return {
        "n": len(values),
        "mean": average,
        "sd": sd,
        "standardized_effect_dz": dz,
        "exploratory_95pct_ci": [average - half, average + half],
        "signs": dict(Counter("positive" if value > 0 else "negative" if value < 0 else "tie" for value in values)),
        "below_mde_is_null": dz is None or abs(dz) < mde,
    }


def summarize_resources(rows: list[dict[str, Any]]) -> dict[str, Any]:
    result = {}
    for arm in ARMS:
        selected = [row for row in rows if row["arm"] == arm]
        result[arm] = {}
        for field in ("words", "input_tokens", "output_tokens", "cost", "latency_ms"):
            values = [row[field] for row in selected if isinstance(row.get(field), (int, float))]
            result[arm][field] = {"reported": len(values), "mean": mean(values), "total": sum(values)}
    return result


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    citation_analyzer = load_citation_analyzer()
    oracle = "\n\n".join((ROOT / item["path"]).read_text(encoding="utf-8") for item in frozen["doses"]["oracle"])
    common = oracle + "\n\n" + (ROOT / frozen["common_casebook"]["path"]).read_text(encoding="utf-8")
    rules = (ROOT / frozen["rules"]["path"]).read_text(encoding="utf-8")
    playbook = (ROOT / frozen["playbook"]["path"]).read_text(encoding="utf-8")
    full = common + "\n\n" + rules + "\n\n" + playbook

    errors: list[str] = []
    cells = []
    resources = []
    citation_rows = []
    required = {arm: Counter() for arm in ARMS}
    required_by_question = {question: {arm: Counter() for arm in ARMS} for question in frozen["questions"]}
    preferences = Counter()
    for lane in LANES:
        candidate_state = state(HERE / f"candidate-manifest-{lane}-v1.jsonl")
        judge_state = state(HERE / f"judge-manifest-{lane}-v1.jsonl")
        for question in frozen["questions"]:
            answers = {}
            for arm in ARMS:
                key = f"{PREFIX}:{lane}:oracle:{question}:{arm}"
                record = candidate_state.get(key)
                if not record or record.get("status") != "answered":
                    errors.append(f"Missing answered candidate: {key}")
                    continue
                answer = (ROOT / record["artifact_dir"] / "answer.md").read_text(encoding="utf-8")
                if hash_text(answer) != record.get("answer_sha256"):
                    errors.append(f"Candidate hash mismatch: {key}")
                answers[arm] = answer
                supplied = common
                if frozen["factors"][arm]["rules"]:
                    supplied += "\n\n" + rules
                if frozen["factors"][arm]["playbook"]:
                    supplied += "\n\n" + playbook
                classified = citation_analyzer.classify_citations(answer, supplied, full)
                citation_rows.append({"lane": lane, "question": question, "arm": arm, "counts": dict(Counter(item["status"] for item in classified)), "citations": classified})
                metrics = record.get("metrics", {})
                resources.append({"lane": lane, "question": question, "arm": arm, "words": record.get("answer_words"), "input_tokens": metrics.get("input_tokens"), "output_tokens": metrics.get("output_tokens"), "cost": metrics.get("cost"), "latency_ms": record.get("latency_ms")})

            judge_key = f"{PREFIX}:{lane}:oracle:{question}:judge"
            judgment = judge_state.get(judge_key)
            if not judgment or judgment.get("status") != "complete":
                errors.append(f"Missing complete judgment: {judge_key}")
                continue
            if set(judgment.get("profiles", {})) != set(ARMS):
                errors.append(f"Wrong judgment arms: {judge_key}")
                continue
            profiles = judgment["profiles"]
            for arm in ARMS:
                if arm in answers and judgment["answer_sha256"].get(arm) != hash_text(answers[arm]):
                    errors.append(f"Judgment answer hash mismatch: {judge_key}:{arm}")
                issues = profiles[arm]["required_issues"]
                if len(issues) != len(frozen["checklists"][question]):
                    errors.append(f"Required issue count mismatch: {judge_key}:{arm}")
                for issue in issues:
                    required[arm][issue["status"]] += 1
                    required_by_question[question][arm][issue["status"]] += 1
            preferences[judgment["preference"]] += 1
            scores = {arm: {"aggregate": profiles[arm]["aggregate"], **{dimension: profiles[arm]["dimensions"][dimension]["score"] for dimension in DIMENSIONS}} for arm in ARMS}
            cells.append({"lane": lane, "question": question, "scores": scores, "profiles": profiles, "preference": judgment["preference"], "comparison": judgment["comparison"]})

    mde = frozen["minimum_detectable_effect_within_judge_sd"]
    arm_means = {arm: {metric: mean(cell["scores"][arm][metric] for cell in cells) for metric in METRICS} for arm in ARMS}
    contrasts = {}
    for name, (positive, negative) in CONTRASTS.items():
        contrasts[name] = {metric: effect_summary([cell["scores"][positive][metric] - cell["scores"][negative][metric] for cell in cells], mde) for metric in METRICS}

    factorial = {"rules_main_effect": {}, "playbook_main_effect": {}, "rules_x_playbook_interaction": {}}
    for metric in METRICS:
        rules_values = []
        playbook_values = []
        interaction_values = []
        for cell in cells:
            s = cell["scores"]
            c, cr, cp, crp = (s[arm][metric] for arm in ARMS)
            rules_values.append(((cr - c) + (crp - cp)) / 2)
            playbook_values.append(((cp - c) + (crp - cr)) / 2)
            interaction_values.append(crp - cr - cp + c)
        factorial["rules_main_effect"][metric] = effect_summary(rules_values, mde)
        factorial["playbook_main_effect"][metric] = effect_summary(playbook_values, mde)
        factorial["rules_x_playbook_interaction"][metric] = effect_summary(interaction_values, mde)
    for effect in ("rules_main_effect", "playbook_main_effect"):
        factorial[effect]["gate"] = {
            "coverage_points_pass": factorial[effect]["material_issue_coverage"]["mean"] >= frozen["gates"]["coverage_points"],
            "aggregate_mde_pass": not factorial[effect]["aggregate"]["below_mde_is_null"],
            "manual_error_gate_pending": True,
        }

    by_lane = {}
    for lane in LANES:
        selected = [cell for cell in cells if cell["lane"] == lane]
        by_lane[lane] = {effect: mean((
            ((cell["scores"]["CR_casebook_rules"]["aggregate"] - cell["scores"]["C_casebook"]["aggregate"]) + (cell["scores"]["CRP_casebook_rules_playbook"]["aggregate"] - cell["scores"]["CP_casebook_playbook"]["aggregate"])) / 2
            if effect == "rules" else
            ((cell["scores"]["CP_casebook_playbook"]["aggregate"] - cell["scores"]["C_casebook"]["aggregate"]) + (cell["scores"]["CRP_casebook_rules_playbook"]["aggregate"] - cell["scores"]["CR_casebook_rules"]["aggregate"])) / 2
        ) for cell in selected) for effect in ("rules", "playbook")}
    by_question = {}
    for question in frozen["questions"]:
        selected = [cell for cell in cells if cell["question"] == question]
        by_question[question] = {arm: mean(cell["scores"][arm]["aggregate"] for cell in selected) for arm in ARMS}

    citation_summary = {}
    for arm in ARMS:
        counts = Counter()
        for row in citation_rows:
            if row["arm"] == arm:
                counts.update(row["counts"])
        total = sum(counts.values())
        citation_summary[arm] = {"counts": dict(counts), "total": total, "rates": {status: counts[status] / total if total else 0.0 for status in ("resolves", "unresolvable", "outside_supplied")}}

    result = {
        "version": PREFIX,
        "validation_errors": errors,
        "cell_count": len(cells),
        "candidate_count": len(resources),
        "arm_means": arm_means,
        "preferences": dict(preferences),
        "contrasts": contrasts,
        "factorial": factorial,
        "by_lane": by_lane,
        "by_question": by_question,
        "required_issue_status": {arm: dict(counts) for arm, counts in required.items()},
        "required_issue_by_question": {question: {arm: dict(counts) for arm, counts in arms.items()} for question, arms in required_by_question.items()},
        "citation_summary": citation_summary,
        "citation_rows": citation_rows,
        "resource_summary": summarize_resources(resources),
        "resources": resources,
        "cells": cells,
    }
    (HERE / "analysis-v1.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS" if not errors else "FAIL", "errors": errors, "cells": len(cells), "candidates": len(resources), "arm_means": arm_means, "factorial": factorial}, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
