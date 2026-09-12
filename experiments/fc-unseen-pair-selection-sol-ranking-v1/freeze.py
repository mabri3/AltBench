import json
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def h(p: Path) -> str:
    return sha256(p.read_bytes()).hexdigest()


def main() -> None:
    files = [
        "input/questions.json", "input/build-brief.md", "input/source-pool.json",
        "source-coverage-v1.md", "origin-v1.md", "test-protocol-v1.md",
        "core-prompt-v1.md", "answer-prompt-v1.md", "answer-schema-v1.json",
        "selector-prompt-v1.md", "selector-schema-v1.json", "judge-prompt-v1.md",
        "judge-schema-v1.json", "preflight-v1.json", "packet-build-results-v1.json",
    ]
    for qid in ("FC-01", "FC-02", "FC-03", "FC-04", "FC-05"):
        files.append(f"packet-build-v1/{qid}/packet.md")
    artifact_hashes = {p: h(HERE / p) for p in files}
    manifest = {
        "schema_version": 1,
        "status": "frozen",
        "experiment": "fc-unseen-pair-selection-sol-ranking-v1",
        "frozen_artifacts": artifact_hashes,
        "models": {
            "packet_builder": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "low", "requested_name": "Sol Light", "adapter_mapping": "light -> low"},
            "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
            "selector": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
            "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        },
        "expected_calls": {"packet_builder": 5, "candidate_answers": 10, "selector": 5, "judge": 5, "total_after_packet_build": 20},
        "label_map": {"FC-01": {"Candidate A": "no_packet", "Candidate B": "packet"}, "FC-02": {"Candidate A": "packet", "Candidate B": "no_packet"}, "FC-03": {"Candidate A": "no_packet", "Candidate B": "packet"}, "FC-04": {"Candidate A": "packet", "Candidate B": "no_packet"}, "FC-05": {"Candidate A": "no_packet", "Candidate B": "packet"}},
        "source_sha256": h(ROOT / "samples/fair-credit-reporting-act-0918.txt"),
    }
    (HERE / "freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
