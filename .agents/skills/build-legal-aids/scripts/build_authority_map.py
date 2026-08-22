#!/usr/bin/env python3
"""Build an authority map from exact line selections in frozen clean sources."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-manifest", type=Path, required=True)
    parser.add_argument("--selections", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    if args.output.exists():
        raise SystemExit(f"refusing to overwrite existing file: {args.output}")

    manifest = json.loads(args.source_manifest.read_text(encoding="utf-8"))
    sources = {item["id"]: item for item in manifest["sources"]}
    selections = json.loads(args.selections.read_text(encoding="utf-8"))
    units: list[dict[str, object]] = []
    seen: set[str] = set()

    for selection in selections["units"]:
        unit_id = selection["id"]
        if unit_id in seen:
            raise SystemExit(f"duplicate authority unit id: {unit_id}")
        seen.add(unit_id)
        source_id = selection["source_id"]
        if source_id not in sources:
            raise SystemExit(f"unknown source id: {source_id}")
        lines = Path(sources[source_id]["clean_path"]).read_text(encoding="utf-8").splitlines()
        start = int(selection["start_line"])
        end = int(selection["end_line"])
        if start < 1 or end < start or end > len(lines):
            raise SystemExit(f"invalid line range for {unit_id}: {start}-{end}")
        units.append({**selection, "quote": "\n".join(lines[start - 1:end])})

    output = {
        "schema_version": 1,
        "source_manifest": str(args.source_manifest.resolve()),
        "units": units,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
