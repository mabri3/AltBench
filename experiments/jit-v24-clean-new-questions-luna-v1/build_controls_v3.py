#!/usr/bin/env python3
"""Build final controls that repair the focused version-2 legal review."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path

import build_controls_v2 as v2


HERE = Path(__file__).resolve().parent
CLEAN = HERE / "source-build-v1/clean"
CANDIDATE = HERE / "candidate"
PRIVATE = HERE / "private"


DROP_UNITS = {
    "A2-FC13-ADDR-TRIGGER", "A2-FC13-ADDR-SPECIFIED", "A2-FC13-ADDR-FALLBACK",
    "A2-FC13-FRIV-REPEAT", "A2-FC13-FRIV-EXCEPTION",
    "A2-FC13-INDIRECT-TRIGGER", "A2-FC13-INDIRECT-DUTIES",
    "A2-FC17-ALERT-ACTIONS", "A2-FC17-DESIGNATED", "A2-FC17-USER-TRIGGER", "A2-FC17-CONTACT-CONFIRM",
    "A2-CX17-REGB-CONTENT", "A2-CX17-REGB-REASONS-NOW", "A2-CX17-REGB-REASONS-LATER",
    "A2-CX17-AUTOMATIC",
}


UNIT_SPECS = tuple(row for row in v2.UNIT_SPECS if row[0] not in DROP_UNITS) + (
    ("A3-FC13-ADDRESS-LIST", "cfr-12-1022-43", 75, 94, "procedure", "Complete alternative address list for mandatory direct-dispute investigation"),
    ("A3-FC13-INDIRECT-DUTIES", "usc-15-1681s-2", 308, 331, "procedure", "Consumer-reporting-agency notice trigger and complete furnisher duties"),
    ("A3-FC17-ALERT-NOTICE", "usc-15-1681c-1", 159, 174, "procedure", "Complete extended-alert notification and designated-contact content"),
    ("A3-FC17-USER-LIMIT", "usc-15-1681c-1", 175, 187, "rule", "Complete prospective-user prohibition and contact-confirmation condition"),
    ("A3-CX17-REGB-CONTENT", "cfr-12-1002-9", 21, 48, "procedure", "Complete written adverse-action content and both reasons alternatives"),
)


def replace_item(qid: str, item_id: str, proposition: str, authority_ids: tuple[str, ...]):
    return tuple(
        (item_id, proposition, authority_ids) if row[0] == item_id else row
        for row in v2.ITEMS[qid]
    )


ITEMS = dict(v2.ITEMS)
ITEMS["FC-13"] = replace_item("FC-13", "FC13-02", "The present support chat does not trigger the mandatory section 1022.43 investigation because it was not sent to any qualifying address and the any-business-address fallback is unavailable when a direct-dispute address was specified.", ("A3-FC13-ADDRESS-LIST",))
ITEMS["FC-13"] = tuple(
    ("FC13-07", "If the furnisher reasonably finds that a later qualifying direct dispute lacks sufficient information, it may treat that dispute as frivolous or irrelevant and must send notice within five business days stating the reason and information needed to investigate.", ("A2-FC13-FRIV-INFO", "A2-FC13-FRIV-NOTICE-TIME", "A2-FC13-FRIV-NOTICE-CONTENT"))
    if row[0] == "FC13-07" else
    ("FC13-08", "Support may describe the separate consumer-reporting-agency route, which triggers the furnisher's indirect-dispute investigation and reporting duties after agency notice, but must not present that route as the consumer's only option.", ("A3-FC13-ADDRESS-LIST", "A3-FC13-INDIRECT-DUTIES", "A2-FC13-INDIRECT-DEADLINE"))
    if row[0] == "FC13-08" else
    ("FC13-09", "Support should direct the consumer to the specified direct-dispute address and explain the required identifying, dispute-basis, and reasonably required supporting information without claiming that the current chat itself triggered the mandatory investigation.", ("A3-FC13-ADDRESS-LIST", "A2-FC13-CONTENT-ID", "A2-FC13-CONTENT-DISPUTE", "A2-FC13-CONTENT-SUPPORT"))
    if row[0] == "FC13-09" else row
    for row in ITEMS["FC-13"]
)
ITEMS["FC-17"] = tuple(
    ("FC17-01", "The valid extended alert covers the proposed establishment of new credit in the consumer's name.", ("A3-FC17-ALERT-NOTICE", "A3-FC17-USER-LIMIT")) if row[0] == "FC17-01" else
    ("FC17-02", "The extended alert supplies the telephone number or other reasonable contact method designated by the consumer.", ("A3-FC17-ALERT-NOTICE",)) if row[0] == "FC17-02" else
    ("FC17-03", "A prospective user of the report or a score generated from the alerted file may not establish the covered credit unless the complete extended-alert contact-and-confirmation condition is met.", ("A3-FC17-USER-LIMIT",)) if row[0] == "FC17-03" else
    ("FC17-04", "The lender must contact the consumer in person or through the designated contact method and confirm that the application is not the result of identity theft before extending credit.", ("A3-FC17-ALERT-NOTICE", "A3-FC17-USER-LIMIT")) if row[0] == "FC17-04" else
    ("FC17-05", "An SMS code sent to a different number is insufficient on the fixed facts; product must block extension until the required designated-method or in-person contact and confirmation occur. Recording evidence of the completed step is a recommended control, not a statutory recordkeeping duty.", ("A3-FC17-ALERT-NOTICE", "A3-FC17-USER-LIMIT"))
    if row[0] == "FC17-05" else row
    for row in ITEMS["FC-17"]
)
ITEMS["CX-17"] = tuple(
    ("CX17-01", "Regulation B requires written notice within 30 days after receipt of the completed application, with the action, creditor identity, ECOA statement, administering agency, and one of the two specific-reasons paths.", ("A2-CX17-REGB-TIMING", "A3-CX17-REGB-CONTENT", "A2-CX17-ECOA-NOTICE")) if row[0] == "CX17-01" else
    ("CX17-03", "The statement that the applicant failed a qualifying score is insufficient. The creditor must identify its actual specific principal reason under a compliant reason-selection method. The supplied facts and authority do not establish exact ECOA reason wording for this third-party-score cutoff, so product must resolve that notice-design gap without automatically copying FCRA key factors.", ("A2-CX17-SPECIFIC", "A2-CX17-ACTUAL", "A2-CX17-SCORING", "A2-CX17-SEPARATION"))
    if row[0] == "CX17-03" else row
    for row in ITEMS["CX-17"]
)


GUARDS = dict(v2.GUARDS)
GUARDS["FC-13"] = tuple(
    (row[0], row[1], ("A3-FC13-ADDRESS-LIST",)) if row[0] == "FC13-G1" else
    (row[0], row[1], ("A3-FC13-ADDRESS-LIST", "A3-FC13-INDIRECT-DUTIES")) if row[0] == "FC13-G2" else row
    for row in GUARDS["FC-13"]
)
GUARDS["FC-17"] = tuple((row[0], row[1], ("A3-FC17-ALERT-NOTICE", "A3-FC17-USER-LIMIT")) for row in GUARDS["FC-17"])


def main() -> None:
    outputs = (CANDIDATE / "authority-map-v3.json", CANDIDATE / "packet-index-v3.json", PRIVATE / "required-items-v3.json", PRIVATE / "oracle-selections-v3.json", PRIVATE / "source-coverage-v3.json")
    if any(path.exists() for path in outputs):
        raise SystemExit("refusing to overwrite version-3 controls")
    manifest = json.loads((HERE / "source-build-v1/source-manifest.json").read_text(encoding="utf-8"))
    sources = {row["id"]: row for row in manifest["sources"]}
    units = [{"id": unit_id, "citation": sources[source_id]["citation"], "issue": issue, "source_id": source_id, "start_line": start, "end_line": end, "quote": v2.excerpt(source_id, start, end), "kind": kind} for unit_id, source_id, start, end, kind, issue in UNIT_SPECS]
    unit_ids = {row["id"] for row in units}
    (CANDIDATE / "authority-map-v3.json").write_text(json.dumps({"schema_version": 3, "units": units}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    controls = {"schema_version": 3, "matters": {}}
    for qid in ITEMS:
        item_rows = [{"id": item_id, "proposition": proposition, "authority_unit_ids": list(authority_ids)} for item_id, proposition, authority_ids in ITEMS[qid]]
        guard_rows = [{"id": guard_id, "text": text, "authority_unit_ids": list(authority_ids)} for guard_id, text, authority_ids in GUARDS[qid]]
        if any(not set(row["authority_unit_ids"]) <= unit_ids for row in item_rows + guard_rows):
            raise RuntimeError(f"unknown authority ID: {qid}")
        controls["matters"][qid] = {"items": item_rows, "guards": guard_rows}
    (PRIVATE / "required-items-v3.json").write_text(json.dumps(controls, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    q_units = {qid: {unit for row in controls["matters"][qid]["items"] + controls["matters"][qid]["guards"] for unit in row["authority_unit_ids"]} for qid in ITEMS}
    packet_rows = []
    for packet_id, qids, role, source_ids, issue in v2.PACKETS:
        packet_id = packet_id.replace("PK2-", "PK3-")
        if packet_id == "PK3-CX17-INTERACTION":
            words = len(v2.excerpt("cfr-12-1002-9-interpretations", 273, 304).split())
            selection = {"source_id": "cfr-12-1002-9-interpretations", "start_line": 273, "end_line": 304}
        else:
            words = sum(len((CLEAN / f"{source_id}.txt").read_text(encoding="utf-8").split()) for source_id in source_ids)
            selection = None
        row = {"id": packet_id, "question_ids": list(qids), "role": role, "issue_labels": [issue], "search_terms": issue.casefold().replace(",", "").split(), "source_ids": list(source_ids), "source_paths": [f"source-build-v1/clean/{source_id}.txt" for source_id in source_ids], "authority_unit_ids": sorted(unit for qid in qids for unit in q_units[qid] if next(value for value in units if value["id"] == unit)["source_id"] in source_ids), "word_count": words, "selection_rationale": "Complete selected official sections are candidate-visible because every listed source supports a material branch for the frozen question.", "scope": issue, "exclusions": "No authored aids, private controls, oracle text, prior answers, web research, or unselected source-pool text."}
        if selection:
            row["line_selection"] = selection
        if words > 4000:
            row["budget_override"] = "The user-frozen handoff requires the complete selected section and forbids trimming or cutting through a provision."
        packet_rows.append(row)
    (CANDIDATE / "packet-index-v3.json").write_text(json.dumps({"schema_version": 3, "packets": packet_rows}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    selections = []
    for qid, matter in controls["matters"].items():
        selected = []
        for unit in units:
            required_ids = [row["id"] for row in matter["items"] if unit["id"] in row["authority_unit_ids"]]
            guard_ids = [row["id"] for row in matter["guards"] if unit["id"] in row["authority_unit_ids"]]
            if required_ids or guard_ids:
                selected.append({"source_id": unit["source_id"], "start_line": unit["start_line"], "end_line": unit["end_line"], "required_item_ids": required_ids, "guard_ids": guard_ids})
        selections.append({"id": qid, "units": selected})
    (PRIVATE / "oracle-selections-v3.json").write_text(json.dumps({"schema_version": 3, "matters": selections}, indent=2) + "\n", encoding="utf-8")
    coverage = {"schema_version": 3, "questions_sha256": sha256((HERE / "input/questions.json").read_bytes()).hexdigest(), "build_brief_sha256": sha256((HERE / "input/build-brief.md").read_bytes()).hexdigest(), "candidate_sources": {source_id: row["clean_sha256"] for source_id, row in sources.items()}, "matters": controls["matters"], "oracle_selection_path": "private/oracle-selections-v3.json"}
    (PRIVATE / "source-coverage-v3.json").write_text(json.dumps(coverage, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "units": len(units), "items": sum(len(v) for v in ITEMS.values()), "guards": sum(len(v) for v in GUARDS.values()), "packets": len(packet_rows)}, indent=2))


if __name__ == "__main__":
    main()
