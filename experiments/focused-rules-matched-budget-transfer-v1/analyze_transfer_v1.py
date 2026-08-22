"""Validate results, summarize R-G, and build the neutral Opus package."""

from __future__ import annotations

import hashlib
import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FREEZE = HERE / "freeze-manifest-v1.json"
OUT = HERE / "analysis-v1.json"
BLIND = HERE / "blind-opus-package-v1"
MAP = HERE / "withheld-arm-map-v1.json"
PREFIX = "focused-rules-matched-budget-transfer-v1"
LANES = ("luna", "deepseek", "gemini")
ARMS = ("G", "R")
DIMENSIONS = ("legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality")
METRICS = ("aggregate",) + DIMENSIONS


def digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def manifest_state(path: Path) -> dict[str, dict[str, Any]]:
    result = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                result[item["cell_key"]] = item
    return result


def mean(values: Iterable[float | None]) -> float | None:
    data = [float(value) for value in values if isinstance(value, (int, float)) and math.isfinite(float(value))]
    return round(statistics.mean(data), 3) if data else None


def metric(profile: Mapping[str, Any], name: str) -> float:
    return float(profile["aggregate"] if name == "aggregate" else profile["dimensions"][name]["score"])


def numeric(record: Mapping[str, Any], *names: str) -> float | None:
    values = record.get("metrics", {})
    for name in names:
        if isinstance(values.get(name), (int, float)):
            return float(values[name])
    return None


def main() -> None:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    errors: list[str] = []
    rows: list[dict[str, Any]] = []
    candidate_statuses: Counter[str] = Counter()
    judge_statuses: Counter[str] = Counter()
    word_violations: list[str] = []
    resources: list[dict[str, Any]] = []
    blind_pairs: list[dict[str, Any]] = []
    withheld: dict[str, Any] = {"version": PREFIX, "pairs": {}}
    source_by_id = {item["id"]: item for item in frozen["sources"]}

    if BLIND.exists() or MAP.exists():
        raise RuntimeError("Blind package or withheld map already exists")
    BLIND.mkdir()

    pair_number = 0
    for lane in LANES:
        candidates = manifest_state(HERE / f"candidate-manifest-{lane}-v1.jsonl")
        judges = manifest_state(HERE / f"judge-manifest-{lane}-v1.jsonl")
        for matter_id in frozen["matters"]:
            draft_key = f"{PREFIX}:{lane}:{matter_id}:draft:A"
            draft = candidates.get(draft_key)
            if not draft:
                errors.append(f"missing {draft_key}")
                continue
            candidate_statuses[f"draft:{draft.get('status')}"] += 1
            finals: dict[str, dict[str, Any]] = {}
            for arm in ARMS:
                memo_key = f"{PREFIX}:{lane}:{matter_id}:memo:{arm}"
                final_key = f"{PREFIX}:{lane}:{matter_id}:final:{arm}"
                memo_record = candidates.get(memo_key)
                final_record = candidates.get(final_key)
                for kind, record, key in (("memo", memo_record, memo_key), ("final", final_record, final_key)):
                    if not record:
                        errors.append(f"missing {key}")
                        continue
                    candidate_statuses[f"{kind}:{record.get('status')}"] += 1
                    if record.get("status") != "answered":
                        errors.append(f"{key} status {record.get('status')}")
                    if record.get("word_limit_compliant") is False:
                        word_violations.append(key)
                if final_record:
                    finals[arm] = final_record
                if memo_record and final_record:
                    call_records = [draft, memo_record, final_record]
                    resources.append({
                        "lane": lane, "matter_id": matter_id, "arm": arm, "path_calls_including_shared_draft": 3,
                        "incremental_calls_after_shared_draft": 2,
                        "tokens": sum(value for record in call_records if (value := numeric(record, "total_tokens", "tokens")) is not None),
                        "input_tokens": sum(value for record in call_records if (value := numeric(record, "input_tokens", "prompt_tokens")) is not None),
                        "output_tokens": sum(value for record in call_records if (value := numeric(record, "output_tokens", "completion_tokens")) is not None),
                        "latency_ms": sum(value for record in call_records if (value := numeric(record, "latency_ms")) is not None),
                        "memo_words": memo_record.get("memo_words"), "answer_words": final_record.get("answer_words"),
                    })
            judge_key = f"{PREFIX}:{lane}:{matter_id}:judge:R-G"
            judge = judges.get(judge_key)
            if not judge:
                errors.append(f"missing {judge_key}")
                continue
            judge_statuses[str(judge.get("status"))] += 1
            if judge.get("status") != "complete":
                errors.append(f"{judge_key} status {judge.get('status')}")
                continue
            profiles = judge["profiles"]
            delta = {name: round(metric(profiles["R"], name) - metric(profiles["G"], name), 3) for name in METRICS}
            checklist = {}
            for arm in ARMS:
                issue_counts = Counter(item["status"] for item in profiles[arm]["required_issues"])
                guard_counts = Counter(item["status"] for item in profiles[arm]["critical_errors"])
                checklist[arm] = {"required_issue_statuses": dict(issue_counts), "critical_error_statuses": dict(guard_counts)}
            rows.append({"lane": lane, "matter_id": matter_id, "delta": delta, "profiles": profiles, "checklist": checklist, "preference": judge.get("preference"), "comparison": judge.get("comparison")})

            if len(finals) != 2 or any(item.get("status") != "answered" for item in finals.values()):
                continue
            pair_number += 1
            pair_id = f"PAIR-{pair_number:02d}"
            pair_dir = BLIND / pair_id
            pair_dir.mkdir()
            mapping = frozen["schedule"]["judge_pairs"][f"{lane}:{matter_id}"]
            answers: dict[str, dict[str, str]] = {}
            for label, arm in mapping.items():
                neutral = "Candidate A" if label == "candidate_a" else "Candidate B"
                path = ROOT / finals[arm]["artifact_dir"] / "answer.md"
                value = path.read_text(encoding="utf-8")
                out_path = pair_dir / ("candidate-a.md" if label == "candidate_a" else "candidate-b.md")
                out_path.write_text(value, encoding="utf-8")
                answers[neutral] = {"path": str(out_path.relative_to(BLIND)), "sha256": digest(value.encode())}
            matter = frozen["matters"][matter_id]
            authority = "\n\n".join((ROOT / source_by_id[source_id]["text_path"]).read_text(encoding="utf-8") for source_id in matter["source_ids"])
            (pair_dir / "authority.txt").write_text(authority, encoding="utf-8")
            review = {"pair_id": pair_id, "matter_id": matter_id, "question": matter["question"], "fixed_facts": matter["fixed_facts"], "required_issue_checks": matter["required_issue_checks"], "critical_error_guards": matter["critical_error_guards"], "authority_path": f"{pair_id}/authority.txt", "authority_sha256": digest(authority.encode()), "answers": answers}
            (pair_dir / "review-input.json").write_text(json.dumps(review, indent=2) + "\n", encoding="utf-8")
            blind_pairs.append({"pair_id": pair_id, "matter_id": matter_id, "review_input_path": f"{pair_id}/review-input.json", "review_input_sha256": digest((pair_dir / "review-input.json").read_bytes()), "answers": answers})
            withheld["pairs"][pair_id] = {"lane": lane, "matter_id": matter_id, "candidate_a": mapping["candidate_a"], "candidate_b": mapping["candidate_b"]}

    summary = {name: mean(row["delta"][name] for row in rows) for name in METRICS}
    by_model = {lane: {name: mean(row["delta"][name] for row in rows if row["lane"] == lane) for name in METRICS} for lane in LANES}
    by_matter = {matter: {name: mean(row["delta"][name] for row in rows if row["matter_id"] == matter) for name in METRICS} for matter in frozen["matters"]}
    wins = {"positive": sum(row["delta"]["aggregate"] > 0 for row in rows), "tie": sum(row["delta"]["aggregate"] == 0 for row in rows), "negative": sum(row["delta"]["aggregate"] < 0 for row in rows)}
    checklist_totals = {arm: {"correct": sum(sum(item["status"] == "correct" for item in row["profiles"][arm]["required_issues"]) for row in rows), "incorrect": sum(sum(item["status"] == "incorrect" for item in row["profiles"][arm]["required_issues"]) for row in rows), "missing": sum(sum(item["status"] == "missing" for item in row["profiles"][arm]["required_issues"]) for row in rows), "critical_fails": sum(sum(item["status"] == "fail" for item in row["profiles"][arm]["critical_errors"]) for row in rows)} for arm in ARMS}

    blind_manifest = {"version": PREFIX, "purpose": "Independent blind review. No Sol results, condition names, model names, or prior conclusions are included.", "pair_count": len(blind_pairs), "pairs": blind_pairs}
    blind_path = BLIND / "blind-package-manifest-v1.json"
    blind_path.write_text(json.dumps(blind_manifest, indent=2) + "\n", encoding="utf-8")
    withheld["blind_manifest_sha256"] = digest(blind_path.read_bytes())
    MAP.write_text(json.dumps(withheld, indent=2) + "\n", encoding="utf-8")
    analysis = {"version": PREFIX, "validation_errors": errors, "candidate_statuses": dict(candidate_statuses), "judge_statuses": dict(judge_statuses), "completed_calls": {"drafts": candidate_statuses["draft:answered"], "memos": candidate_statuses["memo:answered"], "finals": candidate_statuses["final:answered"], "sol_judgments": judge_statuses["complete"]}, "summary_r_minus_g": summary, "by_model": by_model, "by_matter": by_matter, "win_loss_tie": wins, "checklist_totals": checklist_totals, "word_limit_violations": word_violations, "resources": resources, "rows": rows, "blind_package": {"path": str(blind_path.relative_to(ROOT)), "sha256": digest(blind_path.read_bytes()), "pair_count": len(blind_pairs)}, "withheld_map": {"path": str(MAP.relative_to(ROOT)), "sha256": digest(MAP.read_bytes())}}
    OUT.write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS" if not errors else "FAIL", "errors": errors, "summary_r_minus_g": summary, "checklist_totals": checklist_totals, "calls": analysis["completed_calls"], "blind_package": analysis["blind_package"]}, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
