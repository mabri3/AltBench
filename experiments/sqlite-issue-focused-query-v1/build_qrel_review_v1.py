#!/usr/bin/env python3
"""Write the complete reviewer-side qrel-cell table from frozen analysis."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
analysis = json.loads((HERE / "analysis-v1.json").read_text())
rows = []
for cell in analysis["cells"]:
    for qrel in cell["qrels"]:
        rows.append({"question_id": cell["question_id"], "arm": cell["arm"], **qrel})
if len(rows) != 282:
    raise ValueError("282 qrel-cell rows are required")
output = HERE / "qrel-review-v1.json"
if output.exists():
    raise FileExistsError(output.name)
output.write_text(json.dumps({"schema_version": 1, "status": "complete reviewer table",
                              "row_count": len(rows), "rows": rows}, indent=2) + "\n")
print("QREL REVIEW PASS: wrote 282 rows")
