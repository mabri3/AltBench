from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v1.json").read_text())
    frozen["experiment_id"] = "judge-model-calibration-luna-terra-v2"
    frozen["status"] = "frozen"
    frozen["supersedes_protocol"] = "test-protocol-v1.md stop rule for direct historical comparison"
    frozen["models"] = {key: value for key, value in frozen["models"].items() if key in ("luna", "terra")}
    frozen["expected_calls"] = {"luna": 4, "terra": 4, "total": 8}
    frozen["inputs"].pop("test-protocol-v1.md", None)
    frozen["inputs"].pop("origin-v1.md", None)
    for name in ("origin-v2.md", "test-protocol-v2.md"):
        path = HERE / name
        frozen["inputs"][name] = {"path": str(path.relative_to(ROOT)), "sha256": digest(path)}
    (HERE / "freeze-manifest-v2.json").write_text(json.dumps(frozen, indent=2) + "\n")


if __name__ == "__main__":
    main()
