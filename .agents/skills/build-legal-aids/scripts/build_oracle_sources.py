#!/usr/bin/env python3
"""Build exact question-specific oracle excerpts from clean legal text."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-manifest", type=Path, required=True)
    parser.add_argument("--selections", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit(f"refusing to overwrite output: {args.output}")
    manifest = json.loads(args.source_manifest.read_text(encoding="utf-8"))
    sources = {item["id"]: item for item in manifest["sources"]}
    selections = json.loads(args.selections.read_text(encoding="utf-8"))
    args.output.mkdir(parents=True)
    matter_records: list[dict[str, object]] = []
    for matter in selections["matters"]:
        matter_dir = args.output / matter["id"]
        matter_dir.mkdir()
        excerpts: list[dict[str, object]] = []
        packet_parts = [
            f"# {matter['id']} — Question-Specific Exact Authority",
            "",
            "The legal text below is copied exactly from the frozen clean sources.",
        ]
        for index, unit in enumerate(matter["units"], start=1):
            source = sources[unit["source_id"]]
            clean_path = Path(source["clean_path"])
            clean_bytes = clean_path.read_bytes()
            if digest(clean_bytes) != source["clean_sha256"]:
                raise SystemExit(f"clean source hash mismatch: {unit['source_id']}")
            lines = clean_bytes.decode("utf-8").splitlines()
            start, end = unit["start_line"], unit["end_line"]
            if start < 1 or end < start or end > len(lines):
                raise SystemExit(f"invalid line range for {matter['id']}: {start}-{end}")
            text = "\n".join(lines[start - 1 : end])
            excerpt_name = f"{index:02d}-{unit['source_id']}.txt"
            excerpt_path = matter_dir / excerpt_name
            excerpt_path.write_text(text, encoding="utf-8")
            excerpt = dict(unit)
            excerpt.update({
                "path": excerpt_name,
                "clean_sha256": source["clean_sha256"],
                "excerpt_sha256": digest(text.encode("utf-8")),
            })
            excerpts.append(excerpt)
            packet_parts.extend(("", f"## {source['citation']} — clean lines {start}-{end}", "", text))
        packet_text = "\n".join(packet_parts).rstrip() + "\n"
        (matter_dir / "packet.md").write_text(packet_text, encoding="utf-8")
        matter_index = {"schema_version": 1, "matter_id": matter["id"], "excerpts": excerpts}
        (matter_dir / "index.json").write_text(
            json.dumps(matter_index, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        matter_records.append({"id": matter["id"], "excerpts": len(excerpts), "packet_sha256": digest(packet_text.encode("utf-8"))})
    (args.output / "oracle-manifest.json").write_text(
        json.dumps({"schema_version": 1, "matters": matter_records}, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(args.output / "oracle-manifest.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
