#!/usr/bin/env python3
"""Create clean legal text from a frozen raw-source manifest."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from altbench.sources import _visible_text


BLOCK_TAGS = {"HEAD", "HED", "P", "FP", "PSPACE"}


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def clean_xml(content: str, selector: dict[str, str] | None) -> str:
    root = ET.fromstring(content)
    selected = root
    if selector:
        matches = [
            element
            for element in root.iter()
            if element.tag == selector["tag"]
            and element.attrib.get(selector["attribute"]) == selector["value"]
        ]
        if len(matches) != 1:
            raise ValueError(f"XML selector matched {len(matches)} elements")
        selected = matches[0]
    lines: list[str] = []
    for element in selected.iter():
        if element.tag in BLOCK_TAGS:
            line = " ".join("".join(element.itertext()).split())
            if line:
                lines.append(line)
    if not lines:
        raise ValueError("XML extraction produced no visible legal text")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-manifest", type=Path, required=True)
    parser.add_argument("--raw-dir", type=Path)
    parser.add_argument("--selector-config", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit(f"refusing to overwrite output: {args.output}")
    manifest = json.loads(args.input_manifest.read_text(encoding="utf-8"))
    selectors = (
        json.loads(args.selector_config.read_text(encoding="utf-8"))["selectors"]
        if args.selector_config
        else {}
    )
    clean_dir = args.output / "clean"
    clean_dir.mkdir(parents=True)
    records: list[dict[str, object]] = []
    for source in manifest["sources"]:
        if "raw_path" in source:
            raw_path = (args.input_manifest.parent / source["raw_path"]).resolve()
        elif args.raw_dir:
            raw_path = (args.raw_dir / f"{source['id']}.source").resolve()
        else:
            raise SystemExit(f"raw path is missing for source: {source['id']}")
        raw = raw_path.read_bytes()
        if digest(raw) != source["raw_sha256"]:
            raise SystemExit(f"raw source hash mismatch: {source['id']}")
        content = raw.decode(source.get("encoding", "utf-8"))
        media_type = source["media_type"]
        if "xml" in media_type.casefold():
            text = clean_xml(content, source.get("selector") or selectors.get(source["id"]))
        else:
            text = _visible_text(content, media_type)
        text = text.replace("\r\n", "\n").replace("\r", "\n").strip()
        if not text:
            raise SystemExit(f"clean extraction produced no text: {source['id']}")
        clean_bytes = text.encode("utf-8")
        clean_path = clean_dir / f"{source['id']}.txt"
        clean_path.write_bytes(clean_bytes)
        record = dict(source)
        record.update({
            "raw_path": str(raw_path),
            "clean_path": str(clean_path.resolve()),
            "clean_sha256": digest(clean_bytes),
            "clean_characters": len(text),
        })
        records.append(record)
    output_manifest = {"schema_version": 1, "sources": records}
    (args.output / "source-manifest.json").write_text(
        json.dumps(output_manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(args.output / "source-manifest.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
