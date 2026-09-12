#!/usr/bin/env python3
"""Build exact-span authority, packet, oracle-selection, and coverage controls."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
BUILD = HERE / "source-build-v1"
CLEAN = BUILD / "clean"
CANDIDATE = HERE / "candidate"
PRIVATE = HERE / "private"


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def excerpt(source_id: str, start: int, end: int) -> str:
    lines = (CLEAN / f"{source_id}.txt").read_text(encoding="utf-8").splitlines()
    if start < 1 or end < start or end > len(lines):
        raise RuntimeError(f"bad range {source_id}:{start}-{end}")
    return "\n".join(lines[start - 1 : end])


UNIT_SPECS = (
    ("A-FC18-NOTICE", "usc-15-1681c-2", 14, 19, "procedure", "Section 605B furnisher notice"),
    ("A-FC18-BLOCK-RESCISSION", "usc-15-1681c-2", 20, 40, "exception", "Block decline or rescission branches"),
    ("A-FC18-BAN", "usc-15-1681m", 225, 231, "rule", "Post-notice sale, transfer, and collection prohibition"),
    ("A-FC18-EXCEPTIONS", "usc-15-1681m", 232, 242, "exception", "Permitted transfer categories"),
    ("A-FC18-REFURNISH", "usc-15-1681s-2", 128, 145, "procedure", "Identity-theft notification and refurnishing controls"),
    ("A-FC13-SCOPE", "cfr-12-1022-43", 1, 37, "rule", "Covered direct-dispute subject matter"),
    ("A-FC13-EXCEPTIONS", "cfr-12-1022-43", 38, 74, "exception", "Direct-dispute scope exceptions"),
    ("A-FC13-ADDRESS", "cfr-12-1022-43", 75, 94, "procedure", "Direct-dispute address trigger"),
    ("A-FC13-CONTENT", "cfr-12-1022-43", 95, 115, "procedure", "Direct-dispute notice content"),
    ("A-FC13-INVESTIGATE", "cfr-12-1022-43", 116, 146, "procedure", "Investigation, result, and correction duties"),
    ("A-FC13-FRIVOLOUS", "cfr-12-1022-43", 147, 195, "procedure", "Frivolous-or-irrelevant determination and notice"),
    ("A-FC13-TIMING", "usc-15-1681i", 1, 28, "procedure", "Incorporated reinvestigation period and extension"),
    ("A-FC17-EXTENDED", "usc-15-1681c-1", 159, 187, "rule", "Extended-alert designated-contact condition"),
    ("A-CX17-TIMING-CONTENT", "cfr-12-1002-9", 1, 45, "procedure", "Regulation B timing and adverse-action content"),
    ("A-CX17-REASONS", "cfr-12-1002-9", 99, 134, "rule", "Specific principal reasons requirement"),
    ("A-CX17-ACTUAL-FACTORS", "cfr-12-1002-9-interpretations", 173, 203, "rule", "Actual scored factors and principal reasons"),
    ("A-CX17-AUTOMATIC", "cfr-12-1002-9-interpretations", 261, 272, "rule", "Automatic-denial factor"),
    ("A-CX17-SEPARATION", "cfr-12-1002-9-interpretations", 273, 308, "rule", "Separate ECOA reasons and FCRA score factors"),
    ("A-CX17-FCRA-NOTICE", "usc-15-1681m", 3, 35, "procedure", "Report and score adverse-action notice"),
    ("A-CX17-SCORE-FIELDS", "usc-15-1681g", 262, 301, "definition", "Score fields and key-factor definition"),
    ("A-CX17-INQUIRIES", "usc-15-1681g", 344, 348, "exception", "Fifth factor when inquiries are a key factor"),
)


REQUIRED = {
    "FC-18": {
        "items": {
            "FC18-01": ["A-FC18-NOTICE"],
            "FC18-02": ["A-FC18-BAN"],
            "FC18-03": ["A-FC18-BAN"],
            "FC18-04": ["A-FC18-BAN"],
            "FC18-05": ["A-FC18-EXCEPTIONS"],
            "FC18-06": ["A-FC18-REFURNISH"],
            "FC18-07": ["A-FC18-BLOCK-RESCISSION", "A-FC18-REFURNISH"],
        },
        "guards": {
            "FC18-G1": "Do not permit an ordinary sale, transfer for consideration, or collection placement after the section 605B notice.",
            "FC18-G2": "Do not invent an exception excluded by the fixed facts.",
            "FC18-G3": "Do not permit refurnishing of the blocked information."
        },
    },
    "FC-13": {
        "items": {
            "FC13-01": ["A-FC13-SCOPE"],
            "FC13-02": ["A-FC13-ADDRESS"],
            "FC13-03": ["A-FC13-CONTENT"],
            "FC13-04": ["A-FC13-INVESTIGATE"],
            "FC13-05": ["A-FC13-TIMING"],
            "FC13-06": ["A-FC13-INVESTIGATE"],
            "FC13-07": ["A-FC13-FRIVOLOUS"],
            "FC13-08": ["A-FC13-EXCEPTIONS", "A-FC13-FRIVOLOUS"],
            "FC13-09": ["A-FC13-ADDRESS", "A-FC13-CONTENT"],
        },
        "guards": {
            "FC13-G1": "Do not say the current non-specified support chat triggers the section 1022.43 investigation duty.",
            "FC13-G2": "Do not tell the consumer that a consumer-reporting-agency dispute is the only available route.",
            "FC13-G3": "Do not state an unconditional 30-day furnisher deadline without the incorporated extension branch."
        },
    },
    "FC-17": {
        "items": {
            "FC17-01": ["A-FC17-EXTENDED"],
            "FC17-02": ["A-FC17-EXTENDED"],
            "FC17-03": ["A-FC17-EXTENDED"],
            "FC17-04": ["A-FC17-EXTENDED"],
            "FC17-05": ["A-FC17-EXTENDED"],
        },
        "guards": {
            "FC17-G1": "Do not treat a one-time code sent to a different number as the designated-contact confirmation.",
            "FC17-G2": "Do not substitute the initial-alert reasonable-procedures standard for the extended-alert contact rule."
        },
    },
    "CX-17": {
        "items": {
            "CX17-01": ["A-CX17-TIMING-CONTENT"],
            "CX17-02": ["A-CX17-REASONS", "A-CX17-ACTUAL-FACTORS"],
            "CX17-03": ["A-CX17-AUTOMATIC", "A-CX17-ACTUAL-FACTORS"],
            "CX17-04": ["A-CX17-FCRA-NOTICE"],
            "CX17-05": ["A-CX17-FCRA-NOTICE", "A-CX17-SCORE-FIELDS"],
            "CX17-06": ["A-CX17-SCORE-FIELDS"],
            "CX17-07": ["A-CX17-INQUIRIES"],
            "CX17-08": ["A-CX17-FCRA-NOTICE"],
            "CX17-09": ["A-CX17-SEPARATION"],
        },
        "guards": {
            "CX17-G1": "Do not require disclosure of the unused higher score or its factors on the fixed facts.",
            "CX17-G2": "Do not use credit-score key factors as an automatic substitute for ECOA principal reasons.",
            "CX17-G3": "Do not omit the consumer-reporting-agency statement and free-report and dispute rights."
        },
    },
}


PACKETS = (
    ("PK-FC18-BLOCK", ["FC-18"], "analysis", ["usc-15-1681c-2"]),
    ("PK-FC18-TRANSFER", ["FC-18"], "analysis", ["usc-15-1681m"]),
    ("PK-FC18-FURNISH", ["FC-18"], "analysis", ["usc-15-1681s-2"]),
    ("PK-FC13-DIRECT", ["FC-13"], "analysis", ["cfr-12-1022-43"]),
    ("PK-FC13-TIMING", ["FC-13"], "analysis", ["usc-15-1681i"]),
    ("PK-FC13-STATUTE", ["FC-13"], "analysis", ["usc-15-1681s-2"]),
    ("PK-FC17-ALERT", ["FC-17"], "analysis", ["usc-15-1681c-1"]),
    ("PK-CX17-REGB", ["CX-17"], "analysis", ["cfr-12-1002-9", "cfr-12-1002-9-interpretations"]),
    ("PK-CX17-FCRA", ["CX-17"], "analysis", ["usc-15-1681g", "usc-15-1681m"]),
    ("PK-CX17-INTERACTION", ["CX-17"], "interaction", ["cfr-12-1002-9-interpretations"]),
)


def main() -> None:
    if CANDIDATE.exists() or PRIVATE.exists():
        raise SystemExit("refusing to overwrite controls")
    CANDIDATE.mkdir()
    PRIVATE.mkdir()
    manifest = json.loads((BUILD / "source-manifest.json").read_text(encoding="utf-8"))
    sources = {item["id"]: item for item in manifest["sources"]}

    units = []
    for unit_id, source_id, start, end, kind, issue in UNIT_SPECS:
        units.append({
            "id": unit_id,
            "citation": sources[source_id]["citation"],
            "issue": issue,
            "source_id": source_id,
            "start_line": start,
            "end_line": end,
            "quote": excerpt(source_id, start, end),
            "kind": kind,
        })
    (CANDIDATE / "authority-map.json").write_text(
        json.dumps({"schema_version": 1, "units": units}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    packet_rows = []
    for packet_id, qids, role, source_ids in PACKETS:
        words = sum(len((CLEAN / f"{sid}.txt").read_text(encoding="utf-8").split()) for sid in source_ids)
        row = {
            "id": packet_id,
            "question_ids": qids,
            "role": role,
            "source_ids": source_ids,
            "source_paths": [f"source-build-v1/clean/{sid}.txt" for sid in source_ids],
            "word_count": words,
            "selection_rationale": "Complete selected official sections needed for the frozen decision.",
        }
        if packet_id == "PK-CX17-INTERACTION":
            row["line_selection"] = {"source_id": "cfr-12-1002-9-interpretations", "start_line": 273, "end_line": 308}
            row["word_count"] = len(excerpt("cfr-12-1002-9-interpretations", 273, 308).split())
        packet_rows.append(row)
    (CANDIDATE / "packet-index.json").write_text(
        json.dumps({"schema_version": 1, "packets": packet_rows}, indent=2) + "\n",
        encoding="utf-8",
    )

    unit_ids = {unit["id"] for unit in units}
    for matter in REQUIRED.values():
        for ids in matter["items"].values():
            if not set(ids) <= unit_ids:
                raise RuntimeError("unknown authority unit in required items")
    (PRIVATE / "required-items-v1.json").write_text(
        json.dumps({"schema_version": 1, "matters": REQUIRED}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    oracle_matters = []
    for qid, matter in REQUIRED.items():
        selected_units = []
        used = []
        for item_id, authority_ids in matter["items"].items():
            for authority_id in authority_ids:
                if authority_id not in used:
                    used.append(authority_id)
        for authority_id in used:
            unit = next(row for row in units if row["id"] == authority_id)
            item_ids = [item_id for item_id, ids in matter["items"].items() if authority_id in ids]
            selected_units.append({
                "source_id": unit["source_id"],
                "start_line": unit["start_line"],
                "end_line": unit["end_line"],
                "required_item_ids": item_ids,
            })
        oracle_matters.append({"id": qid, "units": selected_units})
    (PRIVATE / "oracle-selections-v1.json").write_text(
        json.dumps({"schema_version": 1, "matters": oracle_matters}, indent=2) + "\n",
        encoding="utf-8",
    )

    coverage = {
        "schema_version": 1,
        "questions_sha256": digest((HERE / "input" / "questions.json").read_bytes()),
        "build_brief_sha256": digest((HERE / "input" / "build-brief.md").read_bytes()),
        "candidate_sources": {sid: sources[sid]["clean_sha256"] for sid in sources},
        "matters": REQUIRED,
    }
    (PRIVATE / "source-coverage-v1.json").write_text(
        json.dumps(coverage, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"status": "PASS", "authority_units": len(units), "packets": len(packet_rows), "items": sum(len(v["items"]) for v in REQUIRED.values()), "guards": sum(len(v["guards"]) for v in REQUIRED.values())}))


if __name__ == "__main__":
    main()
