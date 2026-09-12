#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()

def main() -> None:
    resolved = HERE / "resolved-inputs-v2.json"
    files = [HERE / name for name in (
        "origin-v3.md", "test-protocol-v3.md", "source-coverage-v3.md",
        "selector-prompt-v3.md", "selector-schema-v1.json", "resolved-inputs-v2.json",
    )]
    manifest = {
        "schema_version": 3,
        "experiment_id": "w1c-luna-selector-only-replay-v1",
        "version": 3,
        "created_on": "2026-09-01",
        "status": "frozen",
        "selector": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
        "expected_calls": {"selector": 3, "judge": 0, "total_new": 3},
        "contrast": "only system instruction changed from version 2",
        "v2_resolved_inputs": {"path": str(resolved.relative_to(ROOT)), "sha256": digest(resolved)},
        "frozen_artifacts": {str(path.relative_to(ROOT)): digest(path) for path in files},
    }
    (HERE / "freeze-manifest-v3.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "expected_calls": 3}, indent=2))

if __name__ == "__main__":
    main()

