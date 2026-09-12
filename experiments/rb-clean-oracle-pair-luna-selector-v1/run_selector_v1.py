#!/usr/bin/env python3
import argparse
import json
import time
from hashlib import sha256
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE_BASE = ROOT / "experiments/answerable-now-verifier-aids-transfer-v1"
INPUTS = HERE / "resolved-inputs-v1.json"
QUESTIONS = SOURCE_BASE / "questions-v1.md"
PROMPT = HERE / "selector-prompt-v1.md"
SCHEMA = HERE / "selector-schema-v1.json"
MODEL = {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def question_blocks() -> dict[str, str]:
    text = QUESTIONS.read_text()
    blocks: dict[str, str] = {}
    current = None
    buf: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if current is not None:
                blocks[current] = "\n".join(buf).strip()
            current = line[3:].split(" — ", 1)[0].strip()
            buf = [line]
        elif current is not None:
            buf.append(line)
    if current is not None:
        blocks[current] = "\n".join(buf).strip()
    return {k: blocks[k] for k in ("RB-01", "RB-02", "RB-03", "RB-04", "RB-05")}


def load_inputs() -> dict:
    return json.loads(INPUTS.read_text())


def resolve(rel: str) -> Path:
    return SOURCE_BASE / rel if rel.startswith("run-") else SOURCE_BASE / "sources-v1/oracle" / rel


def preflight() -> dict:
    data = load_inputs()
    checks = {
        "five_cells": list(data["cells"]) == ["RB-01", "RB-02", "RB-03", "RB-04", "RB-05"],
        "question_source": QUESTIONS.exists(),
        "prompt": PROMPT.exists(),
        "schema": SCHEMA.exists(),
        "label_balance": sum(c["labels"]["Candidate A"] == "clean:V" for c in data["cells"].values()) == 3,
        "model": MODEL == {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    }
    blocks = question_blocks()
    checks["questions"] = set(blocks) == set(data["cells"])
    file_records = {}
    for cid, cell in data["cells"].items():
        for role, rel in (("clean_answer", cell["clean_answer"]), ("oracle_answer", cell["oracle_answer"]), ("oracle_packet", f"sources-v1/oracle/{cell['oracle_packet']}"), ("reference_judgment", cell["reference_judgment"])):
            path = SOURCE_BASE / rel
            key = f"{cid}:{role}"
            ok = path.exists() and path.is_file() and path.stat().st_size > 0
            checks[key] = ok
            if ok:
                file_records[key] = {"path": str(path.relative_to(ROOT)), "sha256": digest(path), "bytes": path.stat().st_size}
        checks[f"{cid}:answers_differ"] = checks[f"{cid}:clean_answer"] and checks[f"{cid}:oracle_answer"] and digest(SOURCE_BASE / cell["clean_answer"]) != digest(SOURCE_BASE / cell["oracle_answer"])
    checks["expected_calls"] = len(data["cells"]) == 5
    checks["all"] = all(checks.values())
    result = {"schema_version": 1, "status": "PASS" if checks["all"] else "FAIL", "checks": checks, "files": file_records, "question_source_sha256": digest(QUESTIONS), "prompt_sha256": digest(PROMPT), "schema_sha256": digest(SCHEMA), "inputs_sha256": digest(INPUTS)}
    (HERE / "preflight-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run"), default="run")
    args = parser.parse_args()
    pf = preflight()
    print(json.dumps(pf, indent=2))
    if args.phase == "check":
        if pf["status"] != "PASS":
            raise SystemExit(2)
        return
    if pf["status"] != "PASS":
        raise RuntimeError("preflight failed")
    data = load_inputs()
    blocks = question_blocks()
    system = PROMPT.read_text().strip()
    schema = json.loads(SCHEMA.read_text())
    load_playmaker_provider_env()
    client = build_model_client(ModelChoice(**MODEL))
    results = []
    for cid, cell in data["cells"].items():
        answers = {
            "clean:V": (SOURCE_BASE / cell["clean_answer"]).read_text().strip(),
            "oracle:V": (SOURCE_BASE / cell["oracle_answer"]).read_text().strip(),
        }
        packet = (SOURCE_BASE / "sources-v1/oracle" / cell["oracle_packet"]).read_text().strip()
        user = (
            f"MATTER {cid}\n\nQUESTION AND FIXED FACTS\n{blocks[cid]}\n\n"
            f"SUPPLIED UNDERLYING LAW\n{packet}\n\n"
            f"Candidate A\n{answers[cell['labels']['Candidate A']]}\n\n"
            f"Candidate B\n{answers[cell['labels']['Candidate B']]}\n"
        )
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        out_dir = HERE / "run-v1" / "selector" / cid / "attempt-1"
        out_dir.mkdir(parents=True, exist_ok=False)
        (out_dir / "messages.json").write_text(json.dumps(messages, indent=2) + "\n")
        started = time.monotonic()
        try:
            response = client.call(messages, schema=schema)
            raw = response.text or ""
            (out_dir / "raw-output.txt").write_text(raw)
            value = json.loads(raw)
            selected_label = value.get("selected_label")
            reasoning = str(value.get("reasoning", "")).strip()
            if selected_label not in ("Candidate A", "Candidate B") or not reasoning:
                raise ValueError("invalid reviewer output")
            selected_arm = cell["labels"][selected_label]
            row = {
                "cell_id": cid,
                "selected_label": selected_label,
                "selected_arm": selected_arm,
                "target_arm": cell["target_arm"],
                "target_match": selected_arm == cell["target_arm"],
                "reasoning": reasoning,
                "answer_hashes": {label: digest(SOURCE_BASE / (cell["clean_answer"] if arm == "clean:V" else cell["oracle_answer"])) for label, arm in cell["labels"].items()},
                "latency_ms": round((time.monotonic() - started) * 1000, 3),
                "metrics": dict(response.metrics),
                "status": "answered",
            }
            (out_dir / "selection.json").write_text(json.dumps(value, indent=2) + "\n")
            results.append(row)
            print("SELECTOR_DONE " + json.dumps(row))
        except Exception as exc:
            (out_dir / "error.txt").write_text(f"{type(exc).__name__}: {exc}\n")
            results.append({"cell_id": cid, "status": "failed", "error": f"{type(exc).__name__}: {exc}"})
            print("SELECTOR_FAILED " + json.dumps(results[-1]))
    (HERE / "selector-results-v1.json").write_text(json.dumps(results, indent=2) + "\n")
    if len(results) != len(data["cells"]) or any(r.get("status") != "answered" for r in results):
        raise SystemExit(3)


if __name__ == "__main__":
    main()
