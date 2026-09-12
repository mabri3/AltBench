#!/usr/bin/env python3
import json
import time
from hashlib import sha256
from pathlib import Path

from altbench.contracts import ModelChoice
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QUESTIONS = HERE / "input/questions.json"
SOURCE = ROOT / "samples/fair-credit-reporting-act-0918.txt"
# The repository's ChatGPT adapter exposes `low` as its lightest Sol effort.
# Record this explicit mapping rather than using the unsupported `light` name.
MODEL = {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "low"}


def digest(value: str | bytes) -> str:
    return sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def main() -> None:
    questions = json.loads(QUESTIONS.read_text())["questions"]
    source = SOURCE.read_text(encoding="utf-8")
    prompt = (
        "You are a legal-source packet editor. Build a narrow candidate-visible "
        "packet for the one question below from the supplied frozen FCRA text. "
        "Copy only exact contiguous source excerpts, preserving section and "
        "paragraph labels. Add a short neutral heading before each excerpt. Do "
        "not answer the question, paraphrase law, state an outcome, add facts, "
        "or use any source outside the supplied text. Include definitions, "
        "operative duties, exceptions, and cross-references only when needed to "
        "analyze the question. Return JSON with packet_text and selected_sections."
    )
    schema = {
        "type": "object",
        "properties": {
            "packet_text": {"type": "string", "minLength": 100},
            "selected_sections": {"type": "array", "items": {"type": "string"}, "minItems": 1},
        },
        "required": ["packet_text", "selected_sections"],
        "additionalProperties": False,
    }
    load_playmaker_provider_env()
    client = build_model_client(ModelChoice(**MODEL))
    out_root = HERE / "packet-build-v1"
    out_root.mkdir(exist_ok=False)
    manifest = []
    for q in questions:
        qid = q["id"]
        user = (
            f"QUESTION ID: {qid}\nQUESTION: {q['matter']}\n\nFIXED FACTS:\n"
            + "\n".join(f"- {x}" for x in q["fixed_facts"])
            + f"\n\nDECISION REQUESTED: {q['decision_requested']}\n\n"
            + "FROZEN FCRA SOURCE TEXT:\n"
            + source
        )
        messages = [{"role": "system", "content": prompt}, {"role": "user", "content": user}]
        cell = out_root / qid
        cell.mkdir()
        (cell / "messages.json").write_text(json.dumps(messages, ensure_ascii=False, indent=2) + "\n")
        started = time.monotonic()
        try:
            response = client.call(messages, schema=schema)
            raw = response.text or ""
            (cell / "raw-output.txt").write_text(raw, encoding="utf-8")
            value = json.loads(raw)
            packet = value["packet_text"].strip()
            sections = value["selected_sections"]
            (cell / "packet.md").write_text(packet + "\n", encoding="utf-8")
            (cell / "selection.json").write_text(json.dumps({"selected_sections": sections}, indent=2) + "\n")
            row = {"question_id": qid, "status": "complete", "model": MODEL, "packet": str((cell / "packet.md").relative_to(ROOT)), "packet_sha256": digest(packet), "source_sha256": digest(source), "selected_sections": sections, "words": len(packet.split()), "latency_ms": round((time.monotonic() - started) * 1000, 3), "metrics": dict(response.metrics)}
            manifest.append(row)
            print("PACKET_DONE " + json.dumps(row, sort_keys=True), flush=True)
        except Exception as exc:
            (cell / "error.txt").write_text(f"{type(exc).__name__}: {exc}\n", encoding="utf-8")
            row = {"question_id": qid, "status": "failed", "error": f"{type(exc).__name__}: {exc}"}
            manifest.append(row)
            print("PACKET_FAILED " + json.dumps(row), flush=True)
    (HERE / "packet-build-results-v1.json").write_text(json.dumps(manifest, indent=2) + "\n")
    if any(row["status"] != "complete" for row in manifest):
        raise SystemExit(3)


if __name__ == "__main__":
    main()
