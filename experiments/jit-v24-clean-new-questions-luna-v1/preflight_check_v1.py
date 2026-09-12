#!/usr/bin/env python3
"""No-call preflight for the frozen four-question JIT transfer experiment."""

from __future__ import annotations

from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

from altbench.jit_branch_map import MAP_VERSION, branch_map_schema, render_branch_map_input


REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QUESTIONS = ("FC-18", "FC-13", "FC-17", "CX-17")


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def load_runner():
    path = HERE / "run_experiment_v1.py"
    spec = importlib.util.spec_from_file_location("jit_new_preflight_runner", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load runner")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main() -> None:
    checks = []

    def check(name: str, passed: bool, detail: object) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
    check("freeze_status", frozen.get("status") == "frozen", frozen.get("status"))
    hash_results = {path: digest(REPO / path) == expected for path, expected in frozen["frozen_artifacts"].items()}
    check("frozen_artifact_hashes", all(hash_results.values()), {"count": len(hash_results), "failures": [path for path, passed in hash_results.items() if not passed]})

    prompt_hashes = {name: row["sha256"] for name, row in frozen["prompts"].items()}
    expected_prompts = {"map": "9553c142c0b468a837b7d1b8953bfa02d401d6143fa77e35be9f20230ee1a2b5", "map_v24_reference": "9553c142c0b468a837b7d1b8953bfa02d401d6143fa77e35be9f20230ee1a2b5", "revision": "22426b6e23899f93e22ac91ee5689028f43a237bf568a2e1e208580af573d594"}
    check("fixed_prompt_identities", all(prompt_hashes[name] == value for name, value in expected_prompts.items()) and (REPO / frozen["prompts"]["map"]["path"]).read_bytes() == (REPO / frozen["prompts"]["map_v24_reference"]["path"]).read_bytes(), {name: prompt_hashes[name] for name in expected_prompts})
    check("model_identities", frozen["candidate"] == {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"} and frozen["judge"] == {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}, {"candidate": frozen["candidate"], "judge": frozen["judge"]})
    check("component_identity", MAP_VERSION == "jit_branch_map.v3" and frozen["component"]["sha256"] == digest(REPO / frozen["component"]["path"]), {"map_version": MAP_VERSION, "hash": frozen["component"]["sha256"]})

    validation = json.loads((HERE / "validation/preprocessing-validation-v3.json").read_text(encoding="utf-8"))
    review = (HERE / "validation/independent-source-rereview-v3.md").read_text(encoding="utf-8")
    check("legal_material_gate", validation.get("status") == "pass" and "Status: **PASS" in review and "Status: **pass; final focused independent rereview passed**" in (HERE / "source-coverage-v1.md").read_text(encoding="utf-8"), {"mechanical": validation.get("status"), "independent_pass": "Status: **PASS" in review})

    check("question_and_schedule", tuple(frozen["questions"]) == QUESTIONS and tuple(frozen["schedule"]) == QUESTIONS and all(row["neutral_label"] == "Candidate A" and row["stages"] == ["draft", "map", "revision", "judge"] for row in frozen["schedule"].values()), {"questions": list(frozen["questions"]), "expected": frozen["expected_calls"]})
    check("call_counts", frozen["expected_calls"] == {"draft_successes": 4, "map_successes": 4, "revision_successes": 4, "judge_successes": 4, "total_successes": 16, "maximum_total_attempts": 48} and frozen["execution"]["fresh_client_or_ephemeral_context_per_logical_call"] and not frozen["execution"]["history_shared_across_calls"], frozen["execution"])

    output_paths = [HERE / "run-v1", HERE / "candidate-manifest-luna-v1.jsonl", HERE / "judge-manifest-sol-v1.jsonl"]
    check("output_paths_absent", all(not path.exists() for path in output_paths), [str(path) for path in output_paths if path.exists()])
    schedule_paths = [path for row in frozen["schedule"].values() for path in row["output_paths"].values()]
    check("schedule_paths_bounded", len(schedule_paths) == 16 and len(set(schedule_paths)) == 16 and all(path.startswith("run-v1/") and ".." not in path for path in schedule_paths), schedule_paths)

    runner = load_runner()
    schema_results = {"branch_map": branch_map_schema() == json.loads((REPO / frozen["schemas"]["branch_map"]["path"]).read_text(encoding="utf-8")), "answer": bool(json.loads((REPO / frozen["schemas"]["answer"]["path"]).read_text(encoding="utf-8")))}
    for qid in QUESTIONS:
        schema_results[f"judge_{qid}"] = runner.score_schema(frozen, qid) == json.loads((REPO / frozen["schemas"]["judge"][qid]["path"]).read_text(encoding="utf-8"))
    check("schemas", all(schema_results.values()), schema_results)

    controls = [row for qid in QUESTIONS for row in frozen["required_items"][qid] + frozen["critical_guards"][qid]]
    markers = {row["id"] for row in controls} | {row.get("text", "") for row in controls if row.get("text")} | {row.get("proposition", "") for row in controls if row.get("proposition")}
    size_results, leak_results, source_results, path_results = {}, {}, {}, {}
    for qid in QUESTIONS:
        request = runner.request_for(frozen, qid)
        map_input = render_branch_map_input(request)
        core = runner.read_record(frozen["prompts"]["core"])
        draft_prompt = runner.read_record(frozen["prompts"]["draft"]) + runner.question_block(frozen, qid)
        packet = runner.read_record(frozen["packets"][qid])
        revision_worst = runner.read_record(frozen["prompts"]["revision"]) + core + runner.question_block(frozen, qid) + packet + ("D" * 20_000) + ("M" * 200_000)
        judge_worst = runner.read_record(frozen["prompts"]["judge_rubric"]) + runner.question_block(frozen, qid) + packet + ("A" * 20_000) + "\n".join(row.get("proposition", row.get("text", "")) for row in controls)
        sizes = {"draft": len(draft_prompt), "map": len(map_input) + len(runner.read_record(frozen["prompts"]["map"])), "revision_worst_case": len(revision_worst), "judge_worst_case": len(judge_worst)}
        size_results[qid] = sizes
        leak_results[qid] = not any(marker and marker in draft_prompt + map_input + revision_worst.replace("D" * 20_000, "").replace("M" * 200_000, "") for marker in markers)
        source_results[qid] = len(request.sources) == len(frozen["packets"][qid]["source_ids"]) and set(source.id for source in request.sources) == set(frozen["packets"][qid]["source_ids"]) and all(source.text.strip() for source in request.sources)
        path_results[qid] = not any(str(HERE) in value or str(REPO) in value for value in (map_input, draft_prompt, revision_worst, judge_worst))
    check("provider_input_sizes", all(max(sizes.values()) < frozen["input_limit_characters"] for sizes in size_results.values()), size_results)
    check("packet_closure", all(source_results.values()), source_results)
    check("candidate_private_separation", all(leak_results.values()), leak_results)
    check("no_local_paths_in_model_inputs", all(path_results.values()), path_results)

    pool_manifest = json.loads((HERE / "input/source-pool-manifest-v1.json").read_text(encoding="utf-8"))["sources"]
    full_raw_sizes = {row["id"]: row["characters"] for row in pool_manifest}
    packet_sizes = {qid: frozen["packets"][qid]["characters"] for qid in QUESTIONS}
    check("no_complete_raw_pool_file_in_packet", all(size < min(full_raw_sizes.values()) for size in packet_sizes.values()), {"raw": full_raw_sizes, "packets": packet_sizes})

    result = {"schema_version": 1, "status": "pass" if all(row["passed"] for row in checks) else "fail", "planned_successful_calls": 16, "model_calls_made": 0, "checks": checks}
    output = HERE / "preflight/preflight-v1.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "checks": len(checks), "planned_calls": 16, "model_calls": 0}, indent=2))
    if result["status"] != "pass":
        raise SystemExit("preflight failed: " + ", ".join(row["name"] for row in checks if not row["passed"]))


if __name__ == "__main__":
    main()
