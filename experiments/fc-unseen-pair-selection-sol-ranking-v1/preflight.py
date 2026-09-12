import json
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def h(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    questions = json.loads((HERE / "input/questions.json").read_text())
    packets = json.loads((HERE / "packet-build-results-v1.json").read_text())
    qids = [q["id"] for q in questions["questions"]]
    packet_map = {r["question_id"]: r for r in packets if r["status"] == "complete"}
    checks = {
        "five_questions": qids == ["FC-01", "FC-02", "FC-03", "FC-04", "FC-05"],
        "all_packets_complete": set(packet_map) == set(qids),
        "source_exists": (ROOT / "samples/fair-credit-reporting-act-0918.txt").is_file(),
        "source_sha_consistent": len({r["source_sha256"] for r in packet_map.values()}) == 1,
        "packet_nonempty": all((ROOT / r["packet"]).stat().st_size > 100 for r in packet_map.values()),
        "prompt_files": all((HERE / p).is_file() for p in ("core-prompt-v1.md", "answer-prompt-v1.md", "selector-prompt-v1.md", "judge-prompt-v1.md", "answer-schema-v1.json", "selector-schema-v1.json", "judge-schema-v1.json")),
        "label_balance": True,
        "expected_calls": True,
    }
    label_map = {"FC-01": {"Candidate A": "no_packet", "Candidate B": "packet"}, "FC-02": {"Candidate A": "packet", "Candidate B": "no_packet"}, "FC-03": {"Candidate A": "no_packet", "Candidate B": "packet"}, "FC-04": {"Candidate A": "packet", "Candidate B": "no_packet"}, "FC-05": {"Candidate A": "no_packet", "Candidate B": "packet"}}
    checks["label_balance"] = sum(v["Candidate A"] == "packet" for v in label_map.values()) == 2 and sum(v["Candidate B"] == "packet" for v in label_map.values()) == 3
    checks["expected_calls"] = len(qids) * 4 == 20
    result = {"schema_version": 1, "status": "PASS" if all(checks.values()) else "FAIL", "checks": checks, "question_sha256": h(HERE / "input/questions.json"), "source_sha256": h(ROOT / "samples/fair-credit-reporting-act-0918.txt"), "packet_sha256": {qid: r["packet_sha256"] for qid, r in packet_map.items()}, "label_map": label_map, "models": {"packet_builder": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "low", "requested_name": "Sol Light", "adapter_mapping": "light -> low"}, "candidate": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}, "selector": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}, "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"}}}
    (HERE / "preflight-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
