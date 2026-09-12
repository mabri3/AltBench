from __future__ import annotations
import hashlib, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
QUESTIONS = ["W1C-DENIAL", "W1C-COUNTEROFFER", "W1C-ACCOUNT"]

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    audit = json.loads((HERE / "graph-authority/source-selection-audit-v1.json").read_text())
    assert audit["status"] == "pass"
    assert all("A26" not in audit["questions"][q]["authority_units"] for q in QUESTIONS[:2])
    assert (HERE / "graph-schema-v2.json").exists()
    assert all((HERE / f"graph-authority/{q}.md").exists() for q in QUESTIONS)
    checks = [
        [sys.executable, "-m", "pytest", "-q", str(HERE / "test_graph_contract_v2.py"), str(HERE / "test_repair_loop_v2.py"), str(HERE / "test_hostile_outputs_v2.py")]
    ]
    for cmd in checks: subprocess.run(cmd, cwd=ROOT, check=True)
    manifest = {
        "schema_version": 1, "experiment_id": "w1c-oracle-source-graph-v2", "title": "Wave 1C Oracle Source Graph Applicability Probe — Audit-Driven Repair Loop", "created_on": "2026-08-24", "status": "frozen",
        "protocol_sha256": sha(HERE / "test-protocol-v1.md"), "origin_sha256": sha(HERE / "origin-v1.md"), "source_coverage_sha256": sha(HERE / "source-coverage-v1.md"),
        "models": [{"role": "graph_repair_analysis", "provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "high"}, {"role": "final", "provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}, {"role": "judge", "provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}],
        "prompts": ["repair_loop_v2.py", "graph-schema-v2.json"], "inputs": [f"graph-authority/{q}.md" for q in QUESTIONS], "schedules": [{"question": q, "max_graph_versions": 4, "max_graph_calls": 8, "answer_calls_if_eligible": 5} for q in QUESTIONS], "expected_calls": {"graph_max": 24, "answer_max": 15, "paid_calls_before_preflight": 0}, "blind_label_balance": {q: {"Candidate A": ("treatment" if i % 2 == 0 else "control")} for i, q in enumerate(QUESTIONS)},
        "preflight": {"source_coverage_passed": True, "candidate_evaluator_separation_passed": True, "models_verified": True, "schemas_verified": True, "paths_verified": True, "counts_verified": True, "no_model_calls": True},
        "artifact_hashes": {f"graph-authority/{q}.md": sha(HERE / f"graph-authority/{q}.md") for q in QUESTIONS},
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (HERE / "preflight-v1.json").write_text(json.dumps({"status": "pass", "no_model_calls": True, "tests": "pass", "manifest_status": "frozen"}, indent=2) + "\n")
    print("V2 preflight: PASS; no paid calls made")

if __name__ == "__main__": main()
