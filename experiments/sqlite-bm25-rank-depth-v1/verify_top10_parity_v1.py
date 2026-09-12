#!/usr/bin/env python3
"""Compare frozen rank-depth top tens with the stored C0 candidates."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RAW_PATH = HERE / "raw-results-v1.json"
PARITY_PATH = HERE / "top10-parity-v1.json"
CONTROL_PATH = ROOT / "experiments/sqlite-legal-chunking-v1/raw-results-v1.json"
FIELDS = ("source_id", "start", "end", "text", "text_sha256")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def digest(value: Any) -> str:
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def normalized(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{key: item[key] for key in FIELDS} for item in items]


def build_parity() -> dict[str, Any]:
    raw = read_json(RAW_PATH)
    control = read_json(CONTROL_PATH)
    rows = []
    for cell in raw["cells"]:
        prior = next(item for item in control["cells"]
                     if item["question_id"] == cell["question_id"]
                     and item["arm"] == "C0-current-1800")
        expected = normalized(prior["candidates"])
        observed = normalized(cell["candidates"][:10])
        rows.append({"question_id": cell["question_id"], "fields": list(FIELDS),
                     "expected_sha256": digest(expected), "observed_sha256": digest(observed),
                     "exact_match": expected == observed})
    return {"schema_version": 1, "status": "pass" if all(r["exact_match"] for r in rows) else "fail",
            "control_path": str(CONTROL_PATH.relative_to(ROOT)), "rows": rows}


def validate_parity(path: Path = PARITY_PATH) -> int:
    data = read_json(path)
    if data.get("status") != "pass" or len(data.get("rows", [])) != 4:
        raise ValueError("top-10 parity failed")
    if not all(row["exact_match"] for row in data["rows"]):
        raise ValueError("top-10 parity failed")
    return len(data["rows"])


def main() -> None:
    if PARITY_PATH.exists():
        raise FileExistsError("top10-parity-v1.json already exists")
    record = build_parity()
    PARITY_PATH.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    if record["status"] != "pass":
        raise ValueError("FAILED SETUP: stored C0 top-10 parity failed")
    validate_parity()
    print("PREFLIGHT PASS: all four top tens match stored C0 exactly")


if __name__ == "__main__":
    main()
