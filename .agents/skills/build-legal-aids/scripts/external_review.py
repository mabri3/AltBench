#!/usr/bin/env python3
"""Prepare and record a manual external review of evaluator packages."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from typing import Iterable


SKILL_ROOT = Path(__file__).resolve().parents[1]
PROMPT_TEMPLATE = SKILL_ROOT / "assets" / "opus-evaluator-review-template.md"
DISPOSITION_TEMPLATE = SKILL_ROOT / "assets" / "external-review-disposition-template.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def require_file(path: Path, label: str) -> Path:
    resolved = path.resolve()
    if not resolved.is_file() or resolved.stat().st_size == 0:
        raise ValueError(f"{label} must be a non-empty file: {path}")
    return resolved


def require_empty_dir(path: Path) -> Path:
    resolved = path.resolve()
    if resolved.exists() and any(resolved.iterdir()):
        raise ValueError(f"output directory must be new or empty: {path}")
    resolved.mkdir(parents=True, exist_ok=True)
    return resolved


def display_path(path: Path, repo_root: Path) -> str:
    try:
        return path.relative_to(repo_root).as_posix()
    except ValueError:
        return str(path)


def file_record(path: Path, role: str, repo_root: Path) -> dict[str, object]:
    return {
        "role": role,
        "path": display_path(path, repo_root),
        "absolute_path": str(path),
        "sha256": sha256(path),
        "bytes": path.stat().st_size,
    }


def bullet_paths(paths: Iterable[Path], repo_root: Path) -> str:
    return "\n".join(f"- `{display_path(path, repo_root)}`" for path in paths)


def prepare(args: argparse.Namespace) -> None:
    repo_root = Path(args.repo_root).resolve()
    questions = require_file(Path(args.questions), "questions")
    coverage = require_file(Path(args.coverage), "coverage") if args.coverage else None
    sources = [require_file(Path(value), "source") for value in args.source]
    packages_dir = Path(args.packages_dir).resolve()
    if not packages_dir.is_dir():
        raise ValueError(f"packages directory does not exist: {args.packages_dir}")
    packages = sorted(path.resolve() for path in packages_dir.glob("*.md") if path.stat().st_size)
    if not packages:
        raise ValueError("packages directory must contain at least one non-empty Markdown file")
    if not sources:
        raise ValueError("at least one closed-source file is required")
    output_dir = require_empty_dir(Path(args.output_dir))

    records = [file_record(questions, "questions", repo_root)]
    records.extend(file_record(path, "evaluator_package", repo_root) for path in packages)
    records.extend(file_record(path, "closed_source", repo_root) for path in sources)
    if coverage:
        records.append(file_record(coverage, "source_coverage", repo_root))

    manifest = {
        "schema_version": 1,
        "status": "awaiting_external_review",
        "reviewer": args.reviewer,
        "files": records,
        "excluded": [
            "candidate answers",
            "scores",
            "rankings",
            "model and provider identities",
            "run results",
            "treatment labels",
        ],
    }
    manifest_path = output_dir / "review-input-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    template = PROMPT_TEMPLATE.read_text()
    prompt = (
        template.replace("{{QUESTION_FILE}}", f"`{display_path(questions, repo_root)}`")
        .replace("{{PACKAGE_FILES}}", bullet_paths(packages, repo_root))
        .replace("{{SOURCE_FILES}}", bullet_paths(sources, repo_root))
        .replace(
            "{{COVERAGE_FILE}}",
            f"`{display_path(coverage, repo_root)}`" if coverage else "Not supplied.",
        )
    )
    (output_dir / "opus-review-prompt.md").write_text(prompt.rstrip() + "\n")
    print(json.dumps({"status": manifest["status"], "files": len(records), "output_dir": str(output_dir)}, indent=2))


def resolve_recorded_path(record: dict[str, object], repo_root: Path) -> Path:
    raw = Path(str(record["path"]))
    return raw if raw.is_absolute() else (repo_root / raw)


FINDING_PATTERN = re.compile(r"(?m)^\*\*([A-Za-z][A-Za-z0-9_-]*)\s+(?:—|-)\s+")


def finding_ids(text: str) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for match in FINDING_PATTERN.finditer(text):
        finding_id = match.group(1)
        if finding_id not in seen:
            seen.add(finding_id)
            result.append(finding_id)
    return result


def record(args: argparse.Namespace) -> None:
    repo_root = Path(args.repo_root).resolve()
    handoff_dir = Path(args.handoff_dir).resolve()
    manifest_path = require_file(handoff_dir / "review-input-manifest.json", "review manifest")
    manifest = json.loads(manifest_path.read_text())
    if manifest.get("status") != "awaiting_external_review":
        raise ValueError("review manifest is not awaiting external review")
    for item in manifest.get("files", []):
        path = require_file(resolve_recorded_path(item, repo_root), str(item.get("role", "input")))
        actual = sha256(path)
        if actual != item.get("sha256"):
            raise ValueError(f"reviewed input changed after handoff: {path}")

    response = require_file(Path(args.response), "review response")
    output_dir = require_empty_dir(Path(args.output_dir))
    preserved = output_dir / "external-review-response.md"
    shutil.copyfile(response, preserved)

    template = json.loads(DISPOSITION_TEMPLATE.read_text())
    template["review_response_sha256"] = sha256(preserved)
    ids = finding_ids(preserved.read_text(errors="replace"))
    template["findings"] = [
        {
            "finding_id": finding_id,
            "disposition": "unresolved",
            "package_path": "",
            "section": "",
            "source_ids": [],
            "reason": "",
            "applied_in_version": "",
        }
        for finding_id in ids
    ]
    (output_dir / "external-review-disposition.json").write_text(
        json.dumps(template, indent=2) + "\n"
    )
    receipt = {
        "schema_version": 1,
        "status": "review_received_pending_disposition",
        "input_manifest_sha256": sha256(manifest_path),
        "review_response_sha256": sha256(preserved),
        "finding_ids_detected": ids,
    }
    (output_dir / "review-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": receipt["status"], "findings": len(ids), "output_dir": str(output_dir)}, indent=2))


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description=__doc__)
    subparsers = root.add_subparsers(dest="command", required=True)
    prepare_parser = subparsers.add_parser("prepare")
    prepare_parser.add_argument("--questions", required=True)
    prepare_parser.add_argument("--packages-dir", required=True)
    prepare_parser.add_argument("--source", action="append", default=[], required=True)
    prepare_parser.add_argument("--coverage")
    prepare_parser.add_argument("--output-dir", required=True)
    prepare_parser.add_argument("--reviewer", default="Opus")
    prepare_parser.add_argument("--repo-root", default=".")
    prepare_parser.set_defaults(func=prepare)

    record_parser = subparsers.add_parser("record")
    record_parser.add_argument("--handoff-dir", required=True)
    record_parser.add_argument("--response", required=True)
    record_parser.add_argument("--output-dir", required=True)
    record_parser.add_argument("--repo-root", default=".")
    record_parser.set_defaults(func=record)
    return root


def main() -> None:
    args = parser().parse_args()
    try:
        args.func(args)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        raise SystemExit(f"ERROR: {exc}") from exc


if __name__ == "__main__":
    main()
