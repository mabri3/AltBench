#!/usr/bin/env python3
"""Validate and analyze normalized legal-evaluator calibration results."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Iterable, Sequence


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def mean(values: Sequence[float]) -> float:
    return sum(values) / len(values)


def pearson(left: Sequence[float], right: Sequence[float]) -> float:
    if len(left) != len(right) or len(left) < 2:
        raise ValueError("correlation requires equal sequences with at least two values")
    left_mean, right_mean = mean(left), mean(right)
    numerator = sum((a - left_mean) * (b - right_mean) for a, b in zip(left, right))
    denominator = math.sqrt(
        sum((a - left_mean) ** 2 for a in left)
        * sum((b - right_mean) ** 2 for b in right)
    )
    if denominator == 0:
        raise ValueError("correlation is undefined for a constant score sequence")
    return numerator / denominator


def ranks(values: Sequence[float]) -> list[float]:
    ordered = sorted(range(len(values)), key=lambda index: values[index])
    result = [0.0] * len(values)
    position = 0
    while position < len(ordered):
        end = position + 1
        while end < len(ordered) and values[ordered[end]] == values[ordered[position]]:
            end += 1
        average_rank = ((position + 1) + end) / 2
        for index in ordered[position:end]:
            result[index] = average_rank
        position = end
    return result


def spearman(left: Sequence[float], right: Sequence[float]) -> float:
    return pearson(ranks(left), ranks(right))


def score_band(score: float, cutoffs: Sequence[float]) -> int:
    return sum(score >= cutoff for cutoff in cutoffs)


def ordered_pairs(ranking: Sequence[str]) -> set[tuple[str, str]]:
    return {
        (ranking[left], ranking[right])
        for left in range(len(ranking))
        for right in range(left + 1, len(ranking))
    }


def pairwise_agreement(left: Sequence[str], right: Sequence[str]) -> tuple[int, int]:
    left_pairs = ordered_pairs(left)
    right_pairs = ordered_pairs(right)
    total = len(left_pairs)
    return len(left_pairs & right_pairs), total


def require_keys(value: dict[str, object], keys: Iterable[str], label: str) -> None:
    missing = [key for key in keys if key not in value]
    if missing:
        raise ValueError(f"{label} is missing: {', '.join(missing)}")


def load_json(path: Path) -> dict[str, object]:
    value = json.loads(path.read_text())
    if not isinstance(value, dict):
        raise ValueError(f"JSON root must be an object: {path}")
    return value


def baseline_score(answer: dict[str, object], label: str) -> float:
    fields = [name for name in ("baseline_score", "legacy_score") if name in answer]
    if len(fields) != 1:
        raise ValueError(
            f"{label} must contain exactly one of baseline_score or legacy_score"
        )
    return float(answer[fields[0]])


def validate_manifest(manifest: dict[str, object], manifest_path: Path) -> dict[str, object]:
    require_keys(
        manifest,
        ["schema_version", "status", "corpus_id", "evaluator_id", "answer_root", "score_band_cutoffs", "gates", "questions"],
        "manifest",
    )
    if manifest["schema_version"] != 1 or manifest["status"] != "frozen":
        raise ValueError("manifest must use schema version 1 and status frozen")
    corpus_mode = str(manifest.get("corpus_mode", "legacy_compat"))
    if corpus_mode not in {"legacy_compat", "stored_anchor", "new_question_bootstrap"}:
        raise ValueError(f"unsupported corpus_mode: {corpus_mode}")
    if corpus_mode != "legacy_compat":
        require_keys(manifest, ["roles"], "versioned corpus manifest")
        roles = manifest["roles"]
        if not isinstance(roles, dict):
            raise ValueError("manifest roles must be an object")
        require_keys(
            roles,
            [
                "reference_answer_builder",
                "external_package_reviewer",
                "candidate_answer_builder",
                "baseline_judge",
                "compact_judge",
            ],
            "manifest roles",
        )
        if roles["reference_answer_builder"] != "chatgpt/gpt-5.6-sol/high":
            raise ValueError("reference answer builder must be chatgpt/gpt-5.6-sol/high")
        if roles["baseline_judge"] != "chatgpt/gpt-5.6-sol/medium":
            raise ValueError("baseline judge must be chatgpt/gpt-5.6-sol/medium")
        if roles["compact_judge"] != "chatgpt/gpt-5.6-sol/medium":
            raise ValueError("compact judge must be chatgpt/gpt-5.6-sol/medium")
        if roles["candidate_answer_builder"] == roles["reference_answer_builder"]:
            raise ValueError("candidate and reference-answer builders must be different")
    questions = manifest["questions"]
    if not isinstance(questions, list) or not questions:
        raise ValueError("manifest questions must be a non-empty list")
    root_value = Path(str(manifest["answer_root"]))
    answer_root = root_value if root_value.is_absolute() else (manifest_path.parent / root_value).resolve()
    seen_questions: set[str] = set()
    for question in questions:
        if not isinstance(question, dict):
            raise ValueError("each manifest question must be an object")
        require_keys(question, ["question_id", "baseline_ranking", "answers"], "manifest question")
        question_id = str(question["question_id"])
        if question_id in seen_questions:
            raise ValueError(f"duplicate manifest question: {question_id}")
        seen_questions.add(question_id)
        if corpus_mode == "new_question_bootstrap":
            require_keys(
                question,
                ["evaluator_ready_status", "evaluator_package", "reference_answer"],
                f"{question_id} bootstrap question",
            )
            if question["evaluator_ready_status"] != "reviewed":
                raise ValueError(f"{question_id} is not evaluator-ready")
            for field in ("evaluator_package", "reference_answer"):
                record = question[field]
                if not isinstance(record, dict):
                    raise ValueError(f"{question_id} {field} must be an object")
                require_keys(record, ["path", "sha256"], f"{question_id} {field}")
                record_path = Path(str(record["path"]))
                resolved_record = record_path if record_path.is_absolute() else answer_root / record_path
                if not resolved_record.is_file() or sha256(resolved_record) != record["sha256"]:
                    raise ValueError(f"{question_id} {field} file or hash is invalid: {resolved_record}")
            reference = question["reference_answer"]
            require_keys(reference, ["model", "effort"], f"{question_id} reference_answer")
            if reference["model"] != "gpt-5.6-sol" or reference["effort"] != "high":
                raise ValueError(f"{question_id} reference answer must use Sol High")
        answers = question["answers"]
        if not isinstance(answers, list) or len(answers) < 2:
            raise ValueError(f"{question_id} must have at least two answers")
        answer_ids: list[str] = []
        for answer in answers:
            if not isinstance(answer, dict):
                raise ValueError(f"{question_id} answer must be an object")
            require_keys(answer, ["answer_id", "path", "sha256", "material_finding_ids"], f"{question_id} answer")
            answer_id = str(answer["answer_id"])
            if answer_id in answer_ids:
                raise ValueError(f"duplicate answer ID in {question_id}: {answer_id}")
            answer_ids.append(answer_id)
            if corpus_mode == "new_question_bootstrap":
                require_keys(answer, ["baseline_score", "generation"], f"{question_id}/{answer_id}")
                if "legacy_score" in answer:
                    raise ValueError(f"new bootstrap answer cannot use legacy_score: {question_id}/{answer_id}")
                generation = answer["generation"]
                if not isinstance(generation, dict):
                    raise ValueError(f"{question_id}/{answer_id} generation must be an object")
                require_keys(
                    generation,
                    ["provider", "model", "effort", "attempt"],
                    f"{question_id}/{answer_id} generation",
                )
                if (
                    generation["provider"] == "chatgpt"
                    and generation["model"] == "gpt-5.6-sol"
                    and generation["effort"] == "high"
                ):
                    raise ValueError(f"Sol High cannot build candidate calibration answers: {question_id}/{answer_id}")
            path = Path(str(answer["path"]))
            resolved = path if path.is_absolute() else answer_root / path
            if not resolved.is_file():
                raise ValueError(f"answer file does not exist: {resolved}")
            if sha256(resolved) != answer["sha256"]:
                raise ValueError(f"answer hash mismatch: {resolved}")
            score = baseline_score(answer, f"{question_id}/{answer_id}")
            if score < 0 or score > 100:
                raise ValueError(f"baseline score outside 0-100: {question_id}/{answer_id}")
        if question["baseline_ranking"] != list(dict.fromkeys(question["baseline_ranking"])):
            raise ValueError(f"baseline ranking contains duplicates: {question_id}")
        if set(question["baseline_ranking"]) != set(answer_ids):
            raise ValueError(f"baseline ranking does not match answers: {question_id}")
    return manifest


def index_result(result: dict[str, object], manifest: dict[str, object]) -> dict[str, dict[str, object]]:
    require_keys(result, ["schema_version", "evaluator_id", "repetition", "questions"], "result")
    if result["schema_version"] != 1 or result["evaluator_id"] != manifest["evaluator_id"]:
        raise ValueError("result schema or evaluator identity does not match manifest")
    if int(result["repetition"]) < 1:
        raise ValueError("result repetition must be positive")
    expected_questions = {str(question["question_id"]): question for question in manifest["questions"]}
    result_questions = result["questions"]
    if not isinstance(result_questions, list):
        raise ValueError("result questions must be a list")
    indexed: dict[str, dict[str, object]] = {}
    for question in result_questions:
        if not isinstance(question, dict):
            raise ValueError("result question must be an object")
        require_keys(question, ["question_id", "ranking", "answers"], "result question")
        question_id = str(question["question_id"])
        if question_id not in expected_questions or question_id in indexed:
            raise ValueError(f"unexpected or duplicate result question: {question_id}")
        expected_ids = {str(answer["answer_id"]) for answer in expected_questions[question_id]["answers"]}
        answers = question["answers"]
        if not isinstance(answers, list):
            raise ValueError(f"result answers must be a list: {question_id}")
        answer_index: dict[str, dict[str, object]] = {}
        for answer in answers:
            if not isinstance(answer, dict):
                raise ValueError(f"result answer must be an object: {question_id}")
            require_keys(answer, ["answer_id", "aggregate", "material_finding_ids"], f"result {question_id} answer")
            answer_id = str(answer["answer_id"])
            if answer_id not in expected_ids or answer_id in answer_index:
                raise ValueError(f"unexpected or duplicate result answer: {question_id}/{answer_id}")
            score = float(answer["aggregate"])
            if score < 0 or score > 100:
                raise ValueError(f"result score outside 0-100: {question_id}/{answer_id}")
            answer_index[answer_id] = answer
        if set(answer_index) != expected_ids or set(question["ranking"]) != expected_ids or len(question["ranking"]) != len(expected_ids):
            raise ValueError(f"result membership or ranking mismatch: {question_id}")
        indexed[question_id] = {**question, "answer_index": answer_index}
    if set(indexed) != set(expected_questions):
        raise ValueError("result question set does not match manifest")
    return indexed


def finding_keys(question_id: str, answer_id: str, ids: Iterable[object]) -> set[str]:
    return {f"{question_id}:{answer_id}:{finding_id}" for finding_id in ids}


def analyze_one(manifest: dict[str, object], indexed: dict[str, dict[str, object]]) -> dict[str, object]:
    baseline_scores: list[float] = []
    observed_scores: list[float] = []
    band_matches = 0
    pair_matches = pair_total = winner_matches = 0
    expected_findings: set[str] = set()
    observed_findings: set[str] = set()
    cutoffs = [float(value) for value in manifest["score_band_cutoffs"]]
    questions = manifest["questions"]
    for question in questions:
        question_id = str(question["question_id"])
        result_question = indexed[question_id]
        for answer in question["answers"]:
            answer_id = str(answer["answer_id"])
            baseline = baseline_score(answer, f"{question_id}/{answer_id}")
            observed = float(result_question["answer_index"][answer_id]["aggregate"])
            baseline_scores.append(baseline)
            observed_scores.append(observed)
            band_matches += score_band(baseline, cutoffs) == score_band(observed, cutoffs)
            expected_findings |= finding_keys(question_id, answer_id, answer["material_finding_ids"])
            observed_findings |= finding_keys(question_id, answer_id, result_question["answer_index"][answer_id]["material_finding_ids"])
        matched, total = pairwise_agreement(question["baseline_ranking"], result_question["ranking"])
        pair_matches += matched
        pair_total += total
        winner_matches += question["baseline_ranking"][0] == result_question["ranking"][0]

    deltas = [observed - baseline for baseline, observed in zip(baseline_scores, observed_scores)]
    true_findings = expected_findings & observed_findings
    false_findings = observed_findings - expected_findings
    missed_findings = expected_findings - observed_findings
    return {
        "answer_count": len(baseline_scores),
        "mean_absolute_score_error": mean([abs(delta) for delta in deltas]),
        "mean_score_bias": mean(deltas),
        "pearson_score_correlation": pearson(baseline_scores, observed_scores),
        "spearman_score_correlation": spearman(baseline_scores, observed_scores),
        "score_band_agreement": band_matches / len(baseline_scores),
        "pairwise_rank_agreement": pair_matches / pair_total,
        "winner_agreement": winner_matches / len(questions),
        "material_finding_recall": len(true_findings) / len(expected_findings) if expected_findings else 1.0,
        "false_material_findings": len(false_findings),
        "missed_material_finding_ids": sorted(missed_findings),
        "false_material_finding_ids": sorted(false_findings),
    }


def gate_first(metrics: dict[str, object], gates: dict[str, object]) -> dict[str, bool]:
    return {
        "mean_absolute_score_error": metrics["mean_absolute_score_error"] <= gates["max_mean_absolute_score_error"],
        "absolute_mean_score_bias": abs(metrics["mean_score_bias"]) <= gates["max_absolute_mean_score_bias"],
        "score_band_agreement": metrics["score_band_agreement"] >= gates["min_score_band_agreement"],
        "spearman_correlation": metrics["spearman_score_correlation"] >= gates["min_spearman_correlation"],
        "pairwise_rank_agreement": metrics["pairwise_rank_agreement"] >= gates["min_pairwise_rank_agreement"],
        "winner_agreement": metrics["winner_agreement"] >= gates["min_winner_agreement"],
        "material_finding_recall": metrics["material_finding_recall"] >= gates["min_material_finding_recall"],
        "false_material_findings": metrics["false_material_findings"] <= gates["max_false_material_findings"],
    }


def repeat_metrics(manifest: dict[str, object], left: dict[str, dict[str, object]], right: dict[str, dict[str, object]]) -> dict[str, object]:
    cutoffs = [float(value) for value in manifest["score_band_cutoffs"]]
    score_deltas: list[float] = []
    band_matches = pair_matches = pair_total = winner_matches = finding_matches = answer_count = 0
    for question in manifest["questions"]:
        question_id = str(question["question_id"])
        left_question, right_question = left[question_id], right[question_id]
        matched, total = pairwise_agreement(left_question["ranking"], right_question["ranking"])
        pair_matches += matched
        pair_total += total
        winner_matches += left_question["ranking"][0] == right_question["ranking"][0]
        for answer in question["answers"]:
            answer_id = str(answer["answer_id"])
            left_answer = left_question["answer_index"][answer_id]
            right_answer = right_question["answer_index"][answer_id]
            left_score, right_score = float(left_answer["aggregate"]), float(right_answer["aggregate"])
            score_deltas.append(abs(left_score - right_score))
            band_matches += score_band(left_score, cutoffs) == score_band(right_score, cutoffs)
            finding_matches += set(left_answer["material_finding_ids"]) == set(right_answer["material_finding_ids"])
            answer_count += 1
    return {
        "mean_absolute_score_change": mean(score_deltas),
        "score_band_agreement": band_matches / answer_count,
        "pairwise_rank_agreement": pair_matches / pair_total,
        "winner_agreement": winner_matches / len(manifest["questions"]),
        "finding_set_agreement": finding_matches / answer_count,
    }


def gate_repeat(metrics: dict[str, object], gates: dict[str, object]) -> dict[str, bool]:
    return {
        "mean_absolute_score_change": metrics["mean_absolute_score_change"] <= gates["max_repeat_mean_absolute_score_change"],
        "score_band_agreement": metrics["score_band_agreement"] >= gates["min_repeat_score_band_agreement"],
        "pairwise_rank_agreement": metrics["pairwise_rank_agreement"] >= gates["min_repeat_pairwise_rank_agreement"],
        "winner_agreement": metrics["winner_agreement"] >= gates["min_repeat_winner_agreement"],
        "finding_set_agreement": metrics["finding_set_agreement"] >= gates["min_repeat_finding_set_agreement"],
    }


def analyze(manifest_path: Path, result_paths: list[Path]) -> dict[str, object]:
    if len(result_paths) not in {1, 2}:
        raise ValueError("provide one first-pass result or two repeated results")
    manifest = validate_manifest(load_json(manifest_path), manifest_path)
    gates = manifest["gates"]
    indexed_results: list[dict[str, dict[str, object]]] = []
    repetitions: list[int] = []
    first_passes: list[dict[str, object]] = []
    for path in result_paths:
        result = load_json(path)
        repetition = int(result.get("repetition", 0))
        if repetition in repetitions:
            raise ValueError(f"duplicate repetition: {repetition}")
        repetitions.append(repetition)
        indexed = index_result(result, manifest)
        indexed_results.append(indexed)
        metrics = analyze_one(manifest, indexed)
        first_passes.append({"repetition": repetition, "metrics": metrics, "gates": gate_first(metrics, gates)})
    first_ok = all(all(record["gates"].values()) for record in first_passes)
    repeat = None
    repeat_ok = False
    if len(indexed_results) == 2:
        metrics = repeat_metrics(manifest, indexed_results[0], indexed_results[1])
        repeat = {"metrics": metrics, "gates": gate_repeat(metrics, gates)}
        repeat_ok = all(repeat["gates"].values())
    status = "not_ready"
    if first_ok and len(indexed_results) == 1:
        status = "pass_pending_repeat"
    elif first_ok and repeat_ok:
        status = "ready"
    return {
        "schema_version": 1,
        "status": status,
        "corpus_id": manifest["corpus_id"],
        "evaluator_id": manifest["evaluator_id"],
        "first_pass": first_passes,
        "repeatability": repeat,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--result", action="append", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        output = analyze(Path(args.manifest).resolve(), [Path(path).resolve() for path in args.result])
        output_path = Path(args.output).resolve()
        if output_path.exists():
            raise ValueError(f"output already exists: {output_path}")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(output, indent=2) + "\n")
        print(json.dumps({"status": output["status"], "output": str(output_path)}, indent=2))
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"ERROR: {exc}") from exc


if __name__ == "__main__":
    main()
