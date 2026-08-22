"""Run one frozen Luna Medium JIT branch-map compilation."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import time
from typing import Any

from altbench.contracts import ModelChoice
from altbench.jit_branch_map import (
    BranchMapFact,
    BranchMapInput,
    BranchMapSource,
    JitBranchMapCompiler,
    branch_map_schema,
    render_branch_map_input,
)
from altbench.providers import build_model_client, load_playmaker_provider_env

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def append(path: Path, record: dict[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def load_frozen() -> dict[str, Any]:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    if frozen.get("status") != "frozen":
        raise RuntimeError("experiment is not frozen")
    for relative, expected in frozen["frozen_artifacts"].items():
        if digest(ROOT / relative) != expected:
            raise RuntimeError(f"frozen artifact changed: {relative}")
    return frozen


def request_from_file() -> BranchMapInput:
    raw = json.loads((HERE / "resolved-input-v1.json").read_text())
    return BranchMapInput(
        question=raw["question"],
        facts=tuple(BranchMapFact(**item) for item in raw["facts"]),
        sources=tuple(BranchMapSource(**item) for item in raw["sources"]),
        source_boundary=raw["source_boundary"],
    )


def latest(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    return rows[-1] if rows else None


def run(recovery: bool = False) -> None:
    frozen = load_frozen()
    manifest = HERE / "candidate-manifest-luna-v1.jsonl"
    old = latest(manifest)
    if old and old.get("status") == "compiled":
        print("SKIP compiled map", flush=True)
        return
    if old and old.get("status") == "technical_exhausted" and not recovery:
        print("SKIP exhausted map", flush=True)
        return
    start = int(old.get("attempt", 0)) + 1 if old else 1
    maximum = start if recovery else 3
    request = request_from_file()
    prompt = (ROOT / frozen["prompt"]["path"]).read_text()
    messages = [
        {"role": "system", "content": prompt.strip()},
        {"role": "user", "content": render_branch_map_input(request)},
    ]
    for attempt in range(start, maximum + 1):
        artifact = HERE / "run-v1/luna/W1C-ACCOUNT/map" / f"attempt-{attempt}"
        artifact.mkdir(parents=True, exist_ok=False)
        (artifact / "messages.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False) + "\n")
        (artifact / "schema.json").write_text(json.dumps(branch_map_schema(), indent=2) + "\n")
        started = {
            "cell_key": "luna:W1C-ACCOUNT:jit_branch_map",
            "status": "started",
            "attempt": attempt,
            "provider": frozen["candidate"]["provider"],
            "model": frozen["candidate"]["model"],
            "effort": frozen["candidate"]["effort"],
        }
        append(manifest, started)
        began = time.monotonic()
        try:
            model = build_model_client(ModelChoice(**frozen["candidate"]))
            result = JitBranchMapCompiler(model, prompt).compile(request)
            (artifact / "raw-output.txt").write_text(result.raw_output)
            if result.map is not None:
                (artifact / "branch-map.json").write_text(json.dumps(result.map, indent=2, ensure_ascii=False) + "\n")
            record = {
                **started,
                "status": "compiled" if result.raw_output.strip() else "empty_output",
                "map_valid": result.valid,
                "validation_errors": list(result.validation_errors),
                "model_diagnostics": list(result.model_diagnostics),
                "metrics": dict(result.metrics),
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        except Exception as exc:
            record = {
                **started,
                "status": "technical_error",
                "error": f"{type(exc).__name__}: {exc}",
                "latency_ms": round((time.monotonic() - began) * 1000, 3),
                "artifact_dir": str(artifact.relative_to(ROOT)),
            }
        append(manifest, record)
        print("MAP_DONE " + json.dumps(record, sort_keys=True), flush=True)
        if record["status"] == "compiled":
            return
        if record["status"] == "empty_output" or "tempor" in record.get("error", "").casefold() or "timeout" in record.get("error", "").casefold():
            if attempt < maximum:
                time.sleep(2 ** attempt)
                continue
        break
    final = latest(manifest)
    if final and final.get("status") != "compiled":
        append(manifest, {**final, "status": "technical_exhausted"})


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("check", "run", "recover"), default="run")
    args = parser.parse_args()
    if args.phase == "check":
        import subprocess
        subprocess.run(["uv", "run", "python", str(HERE / "preflight_check_v1.py")], cwd=ROOT, check=True)
        return
    load_playmaker_provider_env()
    run(recovery=args.phase == "recover")


if __name__ == "__main__":
    main()
