"""Build and audit V2 graph-closed packets from frozen reviewed Oracle text."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OLD = ROOT / "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle"
OUT = Path(__file__).resolve().parent / "graph-authority"

KEEP = {
    "W1C-DENIAL": {"A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10", "A24", "A25"},
    "W1C-COUNTEROFFER": {"A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10", "A11", "A12", "A13", "A14", "A15", "A16", "A17", "A18", "A19", "A20", "A21", "A24", "A25", "A27", "A28", "A29"},
    # A14 is added as the parent duty cross-referenced by account-review A22.
    "W1C-ACCOUNT": {"A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10", "A11", "A12", "A13", "A14", "A20", "A22", "A24", "A25", "A26"},
}

REG_B_SOURCES = {
    "W1C-DENIAL": ("W1C-DENIAL",),
    "W1C-COUNTEROFFER": ("W1C-COUNTEROFFER",),
    "W1C-ACCOUNT": ("W1C-ACCOUNT",),
}

DEPENDENCIES = {
    "A2": {"A1"}, "A3": {"A1"}, "A4": {"A1", "A7", "A8", "A9", "A10"},
    "A5": {"A1"}, "A6": {"A1"}, "A7": {"A4"}, "A9": {"A7"}, "A10": {"A7"},
    "A11": {"A12", "A13"}, "A12": {"A11"}, "A13": {"A11"}, "A14": {"A11"},
    "A15": {"A14"}, "A16": {"A15"}, "A17": {"A14"}, "A18": {"A14"},
    "A19": {"A14"}, "A20": {"A3"}, "A21": {"A14", "A27", "A28", "A29"},
    "A22": {"A14"}, "A24": {"A25"}, "A25": {"A24"}, "A26": {"A24"},
    "A27": {"A21"}, "A28": {"A21"}, "A29": {"A21"},
}

def blocks(text: str, pattern: str) -> list[str]:
    starts = [m.start() for m in re.finditer(pattern, text, re.MULTILINE)]
    return [text[a:b].rstrip() for a, b in zip(starts, starts[1:] + [len(text)])]

def build(qid: str) -> tuple[str, list[str]]:
    old = (OLD / f"{qid}.md").read_text()
    reg, *authority = old.split("# OFFICIAL AUTHORITY — FCRA AND REGULATION V", 1)
    source_blocks = [x.strip() for x in blocks(reg, r"^Source: ")]
    authority_blocks = blocks(authority[0] if authority else "", r"^Authority unit A")
    selected = []
    for block in authority_blocks:
        match = re.match(r"Authority unit (A\d+):", block)
        if match and match.group(1) in KEEP[qid]:
            selected.append(block)
    # Account's cross-referenced Regulation V parent units are borrowed verbatim
    # from the reviewed counteroffer Oracle packet.
    if qid == "W1C-ACCOUNT":
        other = (OLD / "W1C-COUNTEROFFER.md").read_text()
        selected += [x for x in blocks(other.split("# OFFICIAL AUTHORITY — FCRA AND REGULATION V", 1)[1], r"^Authority unit A") if re.match(r"Authority unit (A11|A12|A13|A14):", x)]
    header = [
        f"# V2 GRAPH-CLOSED AUTHORITY PACKET — {qid}",
        "",
        "This packet contains exact reviewed authority text selected for the frozen question.",
        "It is a source artifact, not an evaluator rubric or legal conclusion.",
        "",
        "## Selection disposition",
        "",
        f"Retained authority units: {', '.join(sorted(KEEP[qid], key=lambda x: int(x[1:])))}.",
        "Removed unrelated units include A23 and, where present, A26 for DENIAL/COUNTEROFFER.",
        "Cross-referenced parent duties are retained when needed for graph closure.",
        "",
        "## Regulation B exact excerpts",
        "",
    ]
    text = "\n".join(header) + "\n\n" + "\n\n".join(source_blocks)
    text += "\n\n## FCRA and Regulation V exact authority units\n\n" + "\n\n".join(selected) + "\n"
    return text, [hashlib.sha256(text.encode()).hexdigest()]

def audit() -> dict:
    OUT.mkdir(exist_ok=True)
    report = {"status": "pass", "questions": {}, "source_hashes": {}}
    for source in ["samples/regulation-b-1002-2.txt", "samples/regulation-b-1002-9.txt", "samples/fair-credit-reporting-act-0918.txt", "samples/RegVFCRA.txt"]:
        data = (ROOT / source).read_bytes()
        report["source_hashes"][source] = {"raw_sha256": hashlib.sha256(data).hexdigest(), "clean_sha256": hashlib.sha256(b" ".join(data.split())).hexdigest()}
    for qid in KEEP:
        text, hashes = build(qid)
        path = OUT / f"{qid}.md"
        path.write_text(text)
        ids = {m.group(1) for m in re.finditer(r"^Authority unit (A\d+):", text, re.MULTILINE)}
        missing = sorted(set().union(*(DEPENDENCIES.get(x, set()) for x in ids)) - ids, key=lambda x: int(x[1:]))
        report["questions"][qid] = {"authority_units": sorted(ids, key=lambda x: int(x[1:])), "packet_sha256": hashes[0], "missing_dependencies": missing, "selection_reasons": {x: ("required scored path or guard" if x in KEEP[qid] else "") for x in sorted(ids, key=lambda x: int(x[1:]))}}
        if missing or ids != KEEP[qid]:
            report["status"] = "fail"
    (OUT / "source-selection-audit-v1.json").write_text(json.dumps(report, indent=2) + "\n")
    return report

if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["status"] == "pass" else 1)
