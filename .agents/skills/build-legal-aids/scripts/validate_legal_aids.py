#!/usr/bin/env python3
"""Validate legal-aids structure, hashes, IDs, and exact source spans."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path


REQUIRED_CANDIDATE = {
    "authority-map.json", "coverage-plan.json", "guide.md",
    "packet-index.json", "relations.json",
}
REQUIRED_CANDIDATE_DIRS = {"rules", "casebook", "playbook"}


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--profile", choices=("complete", "public"), default="complete")
    args = parser.parse_args()
    root = args.workspace
    errors: list[str] = []
    manifest = json.loads((root / "source-manifest.json").read_text(encoding="utf-8"))
    sources = {item["id"]: item for item in manifest["sources"]}
    for source_id, source in sources.items():
        path = Path(source["clean_path"])
        if not path.exists() or digest(path.read_bytes()) != source["clean_sha256"]:
            errors.append(f"clean hash mismatch: {source_id}")
    candidate = root / "candidate"
    missing = sorted(REQUIRED_CANDIDATE - {path.name for path in candidate.glob("*") if path.is_file()})
    errors.extend(f"missing candidate artifact: {name}" for name in missing)
    for name in sorted(REQUIRED_CANDIDATE_DIRS):
        path = candidate / name
        if not path.is_dir() or not any(path.glob("*.md")):
            errors.append(f"missing or empty candidate directory: {name}")
    authority_ids: set[str] = set()
    if (candidate / "authority-map.json").exists():
        authority = json.loads((candidate / "authority-map.json").read_text(encoding="utf-8"))
        for unit in authority["units"]:
            authority_ids.add(unit["id"])
            source = sources.get(unit["source_id"])
            if source is None:
                errors.append(f"unknown source for authority unit: {unit['id']}")
                continue
            lines = Path(source["clean_path"]).read_text(encoding="utf-8").splitlines()
            actual = "\n".join(lines[unit["start_line"] - 1 : unit["end_line"]])
            if actual != unit["quote"]:
                errors.append(f"authority quote mismatch: {unit['id']}")
    if (candidate / "packet-index.json").exists():
        packets = json.loads((candidate / "packet-index.json").read_text(encoding="utf-8"))
        for packet in packets["packets"]:
            for unit_id in packet["authority_unit_ids"]:
                if unit_id not in authority_ids:
                    errors.append(f"packet {packet['id']} uses unknown authority unit: {unit_id}")
    oracle_root = root / "oracle"
    if oracle_root.exists():
        for index_path in oracle_root.glob("*/index.json"):
            index = json.loads(index_path.read_text(encoding="utf-8"))
            for excerpt in index["excerpts"]:
                source = sources[excerpt["source_id"]]
                lines = Path(source["clean_path"]).read_text(encoding="utf-8").splitlines()
                actual = "\n".join(lines[excerpt["start_line"] - 1 : excerpt["end_line"]])
                stored = (index_path.parent / excerpt["path"]).read_text(encoding="utf-8")
                if actual != stored or digest(stored.encode("utf-8")) != excerpt["excerpt_sha256"]:
                    errors.append(f"oracle excerpt mismatch: {index['matter_id']}/{excerpt['path']}")
    private_coverage = root / "private" / "source-coverage.md"
    if args.profile == "complete":
        if not oracle_root.exists():
            errors.append("complete profile requires oracle output")
        if not private_coverage.exists() or "evaluator-only" not in private_coverage.read_text(encoding="utf-8").casefold():
            errors.append("private source coverage is missing or not labeled evaluator-only")
    report = {
        "schema_version": 1,
        "valid": not errors,
        "profile": args.profile,
        "validation_scope": "structure, hashes, exact spans, known IDs, and artifact separation only",
        "legal_review_required": True,
        "errors": errors,
    }
    output = root / "validation" / "structural-validation.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(output)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
