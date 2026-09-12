#!/usr/bin/env python3
"""Assemble one deterministic clean-source packet for each frozen question."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
CLEAN = HERE / "source-build-v1/clean"
OUTPUT = HERE / "candidate/packets"
SOURCES = {
    "FC-18": ("usc-15-1681c-2", "usc-15-1681m", "usc-15-1681s-2"),
    "FC-13": ("cfr-12-1022-43", "usc-15-1681i", "usc-15-1681s-2"),
    "FC-17": ("usc-15-1681c-1",),
    "CX-17": ("cfr-12-1002-9", "cfr-12-1002-9-interpretations", "usc-15-1681g", "usc-15-1681m"),
}


def main() -> None:
    if OUTPUT.exists():
        raise SystemExit("refusing to overwrite question packets")
    OUTPUT.mkdir(parents=True)
    manifest = json.loads((HERE / "source-build-v1/source-manifest.json").read_text(encoding="utf-8"))
    rows = {row["id"]: row for row in manifest["sources"]}
    records = {}
    for question_id, source_ids in SOURCES.items():
        parts = []
        for source_id in source_ids:
            row = rows[source_id]
            text = (CLEAN / f"{source_id}.txt").read_text(encoding="utf-8").rstrip()
            parts.append(f"## {row['citation']}\n\nSource ID: {source_id}\n\n{text}")
        packet = "# Clean official-authority packet\n\n" + "\n\n".join(parts) + "\n"
        path = OUTPUT / f"{question_id}.md"
        path.write_text(packet, encoding="utf-8")
        records[question_id] = {
            "path": str(path.relative_to(HERE)),
            "sha256": sha256(path.read_bytes()).hexdigest(),
            "characters": len(packet),
            "words": len(packet.split()),
            "source_ids": list(source_ids),
        }
    (HERE / "candidate/question-packet-manifest-v1.json").write_text(
        json.dumps({"schema_version": 1, "questions": records}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({qid: {"characters": row["characters"], "words": row["words"]} for qid, row in records.items()}, indent=2))


if __name__ == "__main__":
    main()
