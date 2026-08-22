"""Build the closed, blind four-answer packet for an Opus Wave 1C rescore."""
from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE_INPUT = ROOT / "experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/run-v1/judge/W1C-DENIAL/attempt-1/input.txt"
ANSWERS = {
    "Candidate A": ROOT / "experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/run-v1/gemini/W1C-DENIAL/final/answer.md",
    "Candidate B": ROOT / "experiments/fcra-wave-1c-original-single-law-transfer-v1/run-v1/luna/W1C-DENIAL/final/answer.md",
    "Candidate C": ROOT / "experiments/fcra-wave-1c-original-single-law-transfer-v1/run-v1/gemini/W1C-DENIAL/final/answer.md",
    "Candidate D": ROOT / "experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/run-v1/luna/W1C-DENIAL/final/answer.md",
}
MAP = {
    "Candidate A": "Gemini closure treatment",
    "Candidate B": "Luna stored current answer",
    "Candidate C": "Gemini stored current answer",
    "Candidate D": "Luna closure treatment",
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def main() -> None:
    source = SOURCE_INPUT.read_text(encoding="utf-8")
    evidence = source[source.index("QUESTION\n") : source.index("\nCANDIDATES\n")].rstrip()
    blocks = "\n\n".join(
        f"## {label}\n\n{path.read_text(encoding='utf-8').strip()}"
        for label, path in ANSWERS.items()
    )
    packet = f"""# Wave 1C W1C-DENIAL blind four-answer packet

Closed universe: exact W1C-DENIAL facts, supplied authority, seven required
items, four critical guards, and four existing answers. No other matter,
answer, source, experiment, or repository record is in scope.

{evidence}

CANDIDATES

{blocks}
"""
    packet_path = HERE / "opus-blind-packet-v1.md"
    packet_path.write_text(packet, encoding="utf-8")
    private = {
        "warning": "Do not give this file or its contents to Opus before the blind scores are final.",
        "mapping": MAP,
        "source_answers": {
            label: {
                "path": str(path.relative_to(ROOT)),
                "sha256": digest(path),
                "words": len(path.read_text(encoding="utf-8").split()),
            }
            for label, path in ANSWERS.items()
        },
    }
    map_path = HERE / "private-label-map-v1.json"
    map_path.write_text(json.dumps(private, indent=2) + "\n", encoding="utf-8")
    manifest = {
        "schema_version": 1,
        "scope": "W1C-DENIAL four-answer Luna/Gemini current-versus-closure rescore",
        "source_input": {
            "path": str(SOURCE_INPUT.relative_to(ROOT)),
            "sha256": digest(SOURCE_INPUT),
        },
        "packet_sha256": digest(packet_path),
        "prompt_sha256": digest(HERE / "opus-rescore-prompt-v1.md"),
        "private_map_sha256": digest(map_path),
        "candidate_count": 4,
    }
    (HERE / "manifest-v1.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
