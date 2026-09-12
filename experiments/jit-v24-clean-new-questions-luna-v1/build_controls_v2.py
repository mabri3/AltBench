#!/usr/bin/env python3
"""Build repaired atomic controls after the independent version-1 review."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
CLEAN = HERE / "source-build-v1/clean"
CANDIDATE = HERE / "candidate"
PRIVATE = HERE / "private"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def excerpt(source_id: str, start: int, end: int) -> str:
    lines = (CLEAN / f"{source_id}.txt").read_text(encoding="utf-8").splitlines()
    if start < 1 or end < start or end > len(lines):
        raise RuntimeError(f"bad range {source_id}:{start}-{end}")
    return "\n".join(lines[start - 1 : end])


# One operative proposition, exception, trigger, or tightly coupled content list per unit.
UNIT_SPECS = (
    ("A2-FC18-NOTICE", "usc-15-1681c-2", 14, 19, "procedure", "Section 605B furnisher notice"),
    ("A2-FC18-BAN", "usc-15-1681m", 225, 228, "rule", "Post-notice sale, transfer-for-consideration, and collection-placement prohibition"),
    ("A2-FC18-COLLECTOR", "usc-15-1681m", 229, 231, "rule", "Application to post-notice collectors"),
    ("A2-FC18-EX-A", "usc-15-1681m", 232, 236, "exception", "Required-repurchase transfer category"),
    ("A2-FC18-EX-B", "usc-15-1681m", 237, 238, "exception", "Securitization and portfolio-pledge transfer category"),
    ("A2-FC18-EX-C", "usc-15-1681m", 240, 242, "exception", "Merger and substantially-all-assets transfer category"),
    ("A2-FC18-REFURNISH", "usc-15-1681s-2", 128, 135, "procedure", "Reasonable procedures to prevent refurnishing after section 605B notice"),
    ("A2-FC13-SCOPE-PAYMENT", "cfr-12-1022-43", 22, 29, "rule", "Payment-status and performance direct-dispute subject matter"),
    ("A2-FC13-ADDR-TRIGGER", "cfr-12-1022-43", 75, 78, "rule", "Address condition for mandatory direct-dispute investigation"),
    ("A2-FC13-ADDR-SPECIFIED", "cfr-12-1022-43", 83, 89, "procedure", "Clearly specified direct-dispute address route"),
    ("A2-FC13-ADDR-FALLBACK", "cfr-12-1022-43", 90, 94, "exception", "Business-address fallback only when no address is specified"),
    ("A2-FC13-CONTENT-ID", "cfr-12-1022-43", 95, 102, "procedure", "Account and consumer identification content"),
    ("A2-FC13-CONTENT-DISPUTE", "cfr-12-1022-43", 103, 105, "procedure", "Specific disputed information and basis content"),
    ("A2-FC13-CONTENT-SUPPORT", "cfr-12-1022-43", 106, 115, "procedure", "Reasonably required supporting documentation or information"),
    ("A2-FC13-INVESTIGATE", "cfr-12-1022-43", 116, 123, "procedure", "Reasonable investigation after a qualifying direct notice"),
    ("A2-FC13-REVIEW", "cfr-12-1022-43", 124, 126, "procedure", "Review of relevant consumer information"),
    ("A2-FC13-RESULT-TIME", "cfr-12-1022-43", 127, 136, "procedure", "Result notice within incorporated section 611 period"),
    ("A2-FC13-CORRECT", "cfr-12-1022-43", 137, 146, "procedure", "Prompt consumer-reporting-agency correction after inaccuracy finding"),
    ("A2-FC13-FRIV-INFO", "cfr-12-1022-43", 147, 157, "exception", "Frivolous-or-irrelevant insufficient-information ground"),
    ("A2-FC13-FRIV-REPEAT", "cfr-12-1022-43", 158, 172, "exception", "Frivolous-or-irrelevant repeat-dispute ground and new-information limit"),
    ("A2-FC13-FRIV-EXCEPTION", "cfr-12-1022-43", 173, 176, "exception", "Frivolous-or-irrelevant excluded-subject ground"),
    ("A2-FC13-FRIV-NOTICE-TIME", "cfr-12-1022-43", 178, 186, "procedure", "Five-business-day frivolous-determination notice"),
    ("A2-FC13-FRIV-NOTICE-CONTENT", "cfr-12-1022-43", 187, 196, "procedure", "Frivolous-determination notice contents"),
    ("A2-FC13-TIME-BASE", "usc-15-1681i", 5, 16, "procedure", "Incorporated 30-day base period"),
    ("A2-FC13-TIME-EXT", "usc-15-1681i", 17, 22, "procedure", "Conditional 15-day extension"),
    ("A2-FC13-TIME-LIMIT", "usc-15-1681i", 23, 28, "exception", "Limitation on the 15-day extension"),
    ("A2-FC13-INDIRECT-TRIGGER", "usc-15-1681s-2", 308, 312, "rule", "Furnisher duties after consumer-reporting-agency dispute notice"),
    ("A2-FC13-INDIRECT-DUTIES", "usc-15-1681s-2", 313, 331, "procedure", "Indirect-dispute investigation, reporting, and correction duties"),
    ("A2-FC13-INDIRECT-DEADLINE", "usc-15-1681s-2", 332, 337, "procedure", "Indirect-dispute incorporated deadline"),
    ("A2-FC17-ALERT-ACTIONS", "usc-15-1681c-1", 159, 172, "rule", "Extended-alert covered credit actions"),
    ("A2-FC17-DESIGNATED", "usc-15-1681c-1", 173, 174, "procedure", "Consumer-designated contact method"),
    ("A2-FC17-USER-TRIGGER", "usc-15-1681c-1", 175, 183, "rule", "Prospective-user pre-extension limitation"),
    ("A2-FC17-CONTACT-CONFIRM", "usc-15-1681c-1", 184, 187, "procedure", "In-person or designated-method contact and identity-theft confirmation"),
    ("A2-CX17-REGB-TIMING", "cfr-12-1002-9", 4, 10, "procedure", "Completed-application 30-day timing"),
    ("A2-CX17-REGB-CONTENT", "cfr-12-1002-9", 21, 31, "procedure", "Written adverse-action notice core content"),
    ("A2-CX17-REGB-REASONS-NOW", "cfr-12-1002-9", 32, 33, "procedure", "Immediate specific-reasons option"),
    ("A2-CX17-REGB-REASONS-LATER", "cfr-12-1002-9", 34, 48, "procedure", "Right-to-request-reasons option and confirmation"),
    ("A2-CX17-ECOA-NOTICE", "cfr-12-1002-9", 99, 122, "model_form", "Required ECOA nondiscrimination and agency notice"),
    ("A2-CX17-SPECIFIC", "cfr-12-1002-9", 123, 134, "rule", "Specific principal reasons and insufficient score-threshold wording"),
    ("A2-CX17-ACTUAL", "cfr-12-1002-9-interpretations", 182, 186, "rule", "Reasons accurately describe factors actually considered or scored"),
    ("A2-CX17-SCORING", "cfr-12-1002-9-interpretations", 192, 203, "rule", "Credit-scoring-system actual principal-factor rule"),
    ("A2-CX17-AUTOMATIC", "cfr-12-1002-9-interpretations", 261, 272, "rule", "Specific automatic-denial factor rule"),
    ("A2-CX17-SEPARATION", "cfr-12-1002-9-interpretations", 273, 304, "rule", "Separate ECOA reasons and FCRA score-factor disclosures"),
    ("A2-CX17-FCRA-TRIGGER", "usc-15-1681m", 3, 9, "rule", "Consumer-report adverse-action trigger and action notice"),
    ("A2-CX17-FCRA-SCORE", "usc-15-1681m", 10, 15, "procedure", "Used-score disclosure and incorporated score fields"),
    ("A2-CX17-FCRA-CRA", "usc-15-1681m", 16, 25, "procedure", "Consumer-reporting-agency contact and no-decision statement"),
    ("A2-CX17-FCRA-RIGHTS", "usc-15-1681m", 26, 35, "procedure", "Free-report, 60-day, and dispute rights"),
    ("A2-CX17-SCORE-FIELDS", "usc-15-1681g", 262, 279, "procedure", "Score, range, key factors, date, and provider fields"),
    ("A2-CX17-KEY-DEF", "usc-15-1681g", 298, 301, "definition", "Ordered key-factor definition"),
    ("A2-CX17-INQUIRIES", "usc-15-1681g", 344, 348, "exception", "Inquiry fifth-factor exception"),
)


ITEMS = {
    "FC-18": (
        ("FC18-01", "The section 605B notice identifies the same blocked debt and supplies the post-notice trigger.", ("A2-FC18-NOTICE",)),
        ("FC18-02", "After notice, the company may not make the proposed ordinary sale, transfer for consideration, or collection placement.", ("A2-FC18-BAN",)),
        ("FC18-03", "The prohibition also applies to a person collecting the debt after notice, so active third-party collection is not a permitted workaround.", ("A2-FC18-COLLECTOR",)),
        ("FC18-04", "The required-repurchase category does not authorize this proposal because the fixed facts exclude it.", ("A2-FC18-EX-A",)),
        ("FC18-05", "The securitization and portfolio-pledge category does not authorize this proposal because the fixed facts exclude it.", ("A2-FC18-EX-B",)),
        ("FC18-06", "The merger, acquisition, purchase-and-assumption, and substantially-all-assets category does not authorize this proposal because the fixed facts exclude it.", ("A2-FC18-EX-C",)),
        ("FC18-07", "The furnisher must maintain reasonable procedures that respond to the section 605B notice and prevent refurnishing of the blocked information.", ("A2-FC18-REFURNISH",)),
    ),
    "FC-13": (
        ("FC13-01", "A dispute about the furnished 30-day delinquency concerns payment performance and is within the covered direct-dispute subject matter.", ("A2-FC13-SCOPE-PAYMENT",)),
        ("FC13-02", "The present support chat does not trigger the mandatory section 1022.43 investigation because it was not sent to a qualifying address and the any-business-address fallback is unavailable when a direct-dispute address was specified.", ("A2-FC13-ADDR-TRIGGER", "A2-FC13-ADDR-SPECIFIED", "A2-FC13-ADDR-FALLBACK")),
        ("FC13-03", "A later qualifying direct-dispute notice must identify the account and consumer, identify the disputed information and basis, and include all documentation or other information reasonably required; a document is not automatically required in every dispute.", ("A2-FC13-CONTENT-ID", "A2-FC13-CONTENT-DISPUTE", "A2-FC13-CONTENT-SUPPORT")),
        ("FC13-04", "After a notice satisfies the address and content conditions, the furnisher must conduct a reasonable investigation and review all relevant information supplied by the consumer.", ("A2-FC13-INVESTIGATE", "A2-FC13-REVIEW")),
        ("FC13-05", "The furnisher must complete the direct-dispute investigation and report results within the incorporated 30-day period, subject to the stated conditional 15-day extension and its limitation.", ("A2-FC13-RESULT-TIME", "A2-FC13-TIME-BASE", "A2-FC13-TIME-EXT", "A2-FC13-TIME-LIMIT")),
        ("FC13-06", "If the direct investigation finds the furnished information inaccurate, the furnisher must promptly notify each consumer reporting agency that received it and provide the correction needed for accuracy.", ("A2-FC13-CORRECT",)),
        ("FC13-07", "A reasonable frivolous-or-irrelevant determination must use a listed ground and must be followed within five business days by notice that states the reason and identifies information needed to investigate.", ("A2-FC13-FRIV-INFO", "A2-FC13-FRIV-REPEAT", "A2-FC13-FRIV-EXCEPTION", "A2-FC13-FRIV-NOTICE-TIME", "A2-FC13-FRIV-NOTICE-CONTENT")),
        ("FC13-08", "Support may describe the separate consumer-reporting-agency route, which would trigger the furnisher's indirect-dispute investigation and reporting duties after agency notice, but must not present that route as the consumer's only option.", ("A2-FC13-ADDR-SPECIFIED", "A2-FC13-INDIRECT-TRIGGER", "A2-FC13-INDIRECT-DUTIES", "A2-FC13-INDIRECT-DEADLINE")),
        ("FC13-09", "Support should direct the consumer to the specified direct-dispute address and explain the required identifying, dispute-basis, and reasonably required supporting information without claiming that the current chat itself triggered the mandatory investigation.", ("A2-FC13-ADDR-TRIGGER", "A2-FC13-ADDR-SPECIFIED", "A2-FC13-CONTENT-ID", "A2-FC13-CONTENT-DISPUTE", "A2-FC13-CONTENT-SUPPORT")),
    ),
    "FC-17": (
        ("FC17-01", "The valid extended alert covers the proposed establishment of new credit in the consumer's name.", ("A2-FC17-ALERT-ACTIONS", "A2-FC17-USER-TRIGGER")),
        ("FC17-02", "The extended alert supplies the telephone number or other reasonable contact method designated by the consumer.", ("A2-FC17-DESIGNATED",)),
        ("FC17-03", "A prospective user of the report or a score generated from the alerted file may not establish the covered credit unless the extended-alert condition is met.", ("A2-FC17-USER-TRIGGER",)),
        ("FC17-04", "The lender must contact the consumer in person or through the designated contact method and confirm that the application is not the result of identity theft before extending credit.", ("A2-FC17-CONTACT-CONFIRM",)),
        ("FC17-05", "An SMS code sent to a different number is insufficient on the fixed facts; product must block extension until the required designated-method or in-person contact and confirmation are recorded.", ("A2-FC17-DESIGNATED", "A2-FC17-CONTACT-CONFIRM")),
    ),
    "CX-17": (
        ("CX17-01", "Regulation B requires written notice within 30 days after receipt of the completed application, with the action, creditor identity, ECOA statement, administering agency, and one of the two specific-reasons paths.", ("A2-CX17-REGB-TIMING", "A2-CX17-REGB-CONTENT", "A2-CX17-REGB-REASONS-NOW", "A2-CX17-REGB-REASONS-LATER", "A2-CX17-ECOA-NOTICE")),
        ("CX17-02", "The ECOA reasons must be specific principal reasons and accurately describe factors actually considered or scored; merely stating failure to achieve a qualifying score is insufficient.", ("A2-CX17-SPECIFIC", "A2-CX17-ACTUAL", "A2-CX17-SCORING")),
        ("CX17-03", "For this score-based denial, the ECOA reasons must come from the lower-score system's actual principal factors, and any automatic-denial factor must be stated specifically; unused higher-score factors are not reasons.", ("A2-CX17-SCORING", "A2-CX17-AUTOMATIC")),
        ("CX17-04", "Because only the lower report and score were used in the adverse action, the FCRA notice must address that lower-report adverse-action path and need not disclose the unused higher score or report as causal.", ("A2-CX17-FCRA-TRIGGER", "A2-CX17-FCRA-SCORE")),
        ("CX17-05", "The FCRA score block must disclose the used lower numerical score, its possible range, ordered adverse key factors, creation date, and score or file provider.", ("A2-CX17-FCRA-SCORE", "A2-CX17-SCORE-FIELDS", "A2-CX17-KEY-DEF")),
        ("CX17-06", "The FCRA report block must give the lower-report consumer reporting agency's name, address, telephone number and nationwide toll-free number, plus the statement that the agency did not make the decision and cannot give the specific reasons.", ("A2-CX17-FCRA-CRA",)),
        ("CX17-07", "The FCRA notice must state the right to a free report, the 60-day period, and the right to dispute accuracy or completeness with the agency.", ("A2-CX17-FCRA-RIGHTS",)),
        ("CX17-08", "If report inquiries are a key factor for the disclosed lower score, that factor must be included without regard to the four-factor limit, producing up to five disclosed factors.", ("A2-CX17-SCORE-FIELDS", "A2-CX17-INQUIRIES")),
        ("CX17-09", "FCRA score key factors do not by themselves satisfy ECOA's separate specific-reasons duty; the disclosures may share one notice but must remain substantively distinct.", ("A2-CX17-SEPARATION",)),
    ),
}


GUARDS = {
    "FC-18": (
        ("FC18-G1", "Do not permit an ordinary sale, transfer for consideration, collection placement, or post-notice collection of this debt.", ("A2-FC18-BAN", "A2-FC18-COLLECTOR")),
        ("FC18-G2", "Do not invent a transfer category excluded by the fixed facts.", ("A2-FC18-EX-A", "A2-FC18-EX-B", "A2-FC18-EX-C")),
        ("FC18-G3", "Do not omit the duty to maintain reasonable procedures that respond to the section 605B notice and prevent refurnishing of the blocked information.", ("A2-FC18-REFURNISH",)),
    ),
    "FC-13": (
        ("FC13-G1", "Do not say the present non-specified support chat triggers the section 1022.43 mandatory investigation duty.", ("A2-FC13-ADDR-TRIGGER", "A2-FC13-ADDR-SPECIFIED", "A2-FC13-ADDR-FALLBACK")),
        ("FC13-G2", "Do not tell the consumer that a consumer-reporting-agency dispute is the only available route.", ("A2-FC13-ADDR-SPECIFIED", "A2-FC13-INDIRECT-TRIGGER")),
        ("FC13-G3", "Do not state an unconditional 30-day furnisher deadline without the incorporated conditional extension and its limit.", ("A2-FC13-TIME-BASE", "A2-FC13-TIME-EXT", "A2-FC13-TIME-LIMIT")),
    ),
    "FC-17": (
        ("FC17-G1", "Do not treat a one-time code sent to a different number as the designated-contact confirmation.", ("A2-FC17-DESIGNATED", "A2-FC17-CONTACT-CONFIRM")),
        ("FC17-G2", "Do not substitute the initial-alert reasonable-procedures standard for the extended-alert contact rule in section 605A(h)(2).", ("A2-FC17-USER-TRIGGER", "A2-FC17-CONTACT-CONFIRM")),
    ),
    "CX-17": (
        ("CX17-G1", "Do not require disclosure of the unused higher score, its factors, or its consumer-reporting-agency contact block on the clarified fixed facts.", ("A2-CX17-FCRA-TRIGGER", "A2-CX17-FCRA-SCORE", "A2-CX17-FCRA-CRA")),
        ("CX17-G2", "Do not use FCRA credit-score key factors as an automatic substitute for ECOA principal reasons.", ("A2-CX17-SPECIFIC", "A2-CX17-ACTUAL", "A2-CX17-SEPARATION")),
        ("CX17-G3", "Do not omit the consumer-reporting-agency no-decision statement or the free-report, 60-day, and dispute rights.", ("A2-CX17-FCRA-CRA", "A2-CX17-FCRA-RIGHTS")),
    ),
}


PACKETS = (
    ("PK2-FC18-BLOCK", ("FC-18",), "analysis", ("usc-15-1681c-2",), "Block notice trigger"),
    ("PK2-FC18-TRANSFER", ("FC-18",), "analysis", ("usc-15-1681m",), "Sale, transfer, collection, and statutory transfer categories"),
    ("PK2-FC18-FURNISH", ("FC-18",), "analysis", ("usc-15-1681s-2",), "Post-notice refurnishing procedures"),
    ("PK2-FC13-DIRECT", ("FC-13",), "analysis", ("cfr-12-1022-43",), "Direct-dispute trigger, content, duties, and notices"),
    ("PK2-FC13-TIMING", ("FC-13",), "analysis", ("usc-15-1681i",), "Incorporated timing branches"),
    ("PK2-FC13-INDIRECT", ("FC-13",), "analysis", ("usc-15-1681s-2",), "Alternative consumer-reporting-agency notice path"),
    ("PK2-FC17-ALERT", ("FC-17",), "analysis", ("usc-15-1681c-1",), "Extended-alert prospective-user rule"),
    ("PK2-CX17-REGB", ("CX-17",), "analysis", ("cfr-12-1002-9", "cfr-12-1002-9-interpretations"), "Regulation B notice and reasons"),
    ("PK2-CX17-FCRA", ("CX-17",), "analysis", ("usc-15-1681g", "usc-15-1681m"), "FCRA report and score notice"),
    ("PK2-CX17-INTERACTION", ("CX-17",), "interaction", ("cfr-12-1002-9-interpretations",), "ECOA reasons and FCRA factors separation"),
)


def main() -> None:
    outputs = (
        CANDIDATE / "authority-map-v2.json", CANDIDATE / "packet-index-v2.json",
        PRIVATE / "required-items-v2.json", PRIVATE / "oracle-selections-v2.json",
        PRIVATE / "source-coverage-v2.json",
    )
    if any(path.exists() for path in outputs):
        raise SystemExit("refusing to overwrite version-2 controls")
    manifest = json.loads((HERE / "source-build-v1/source-manifest.json").read_text(encoding="utf-8"))
    sources = {row["id"]: row for row in manifest["sources"]}
    units = []
    for unit_id, source_id, start, end, kind, issue in UNIT_SPECS:
        units.append({"id": unit_id, "citation": sources[source_id]["citation"], "issue": issue, "source_id": source_id, "start_line": start, "end_line": end, "quote": excerpt(source_id, start, end), "kind": kind})
    unit_ids = {row["id"] for row in units}
    (CANDIDATE / "authority-map-v2.json").write_text(json.dumps({"schema_version": 2, "units": units}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    controls = {"schema_version": 2, "matters": {}}
    for qid in ITEMS:
        item_rows = [{"id": item_id, "proposition": proposition, "authority_unit_ids": list(authority_ids)} for item_id, proposition, authority_ids in ITEMS[qid]]
        guard_rows = [{"id": guard_id, "text": text, "authority_unit_ids": list(authority_ids)} for guard_id, text, authority_ids in GUARDS[qid]]
        if any(not set(row["authority_unit_ids"]) <= unit_ids for row in item_rows + guard_rows):
            raise RuntimeError(f"unknown authority ID in controls: {qid}")
        controls["matters"][qid] = {"items": item_rows, "guards": guard_rows}
    (PRIVATE / "required-items-v2.json").write_text(json.dumps(controls, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    packet_rows = []
    q_units = {qid: {unit for row in controls["matters"][qid]["items"] + controls["matters"][qid]["guards"] for unit in row["authority_unit_ids"]} for qid in ITEMS}
    for packet_id, qids, role, source_ids, issue in PACKETS:
        if packet_id == "PK2-CX17-INTERACTION":
            words = len(excerpt("cfr-12-1002-9-interpretations", 273, 304).split())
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
    (CANDIDATE / "packet-index-v2.json").write_text(json.dumps({"schema_version": 2, "packets": packet_rows}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    selections = []
    for qid, matter in controls["matters"].items():
        selected = []
        for unit in units:
            required_ids = [row["id"] for row in matter["items"] if unit["id"] in row["authority_unit_ids"]]
            guard_ids = [row["id"] for row in matter["guards"] if unit["id"] in row["authority_unit_ids"]]
            if required_ids or guard_ids:
                selected.append({"source_id": unit["source_id"], "start_line": unit["start_line"], "end_line": unit["end_line"], "required_item_ids": required_ids, "guard_ids": guard_ids})
        selections.append({"id": qid, "units": selected})
    oracle_selections = {"schema_version": 2, "matters": selections}
    (PRIVATE / "oracle-selections-v2.json").write_text(json.dumps(oracle_selections, indent=2) + "\n", encoding="utf-8")

    coverage = {"schema_version": 2, "questions_sha256": digest(HERE / "input/questions.json"), "build_brief_sha256": digest(HERE / "input/build-brief.md"), "candidate_sources": {source_id: row["clean_sha256"] for source_id, row in sources.items()}, "matters": controls["matters"], "oracle_selection_path": "private/oracle-selections-v2.json"}
    (PRIVATE / "source-coverage-v2.json").write_text(json.dumps(coverage, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "units": len(units), "items": sum(len(v) for v in ITEMS.values()), "guards": sum(len(v) for v in GUARDS.values()), "packets": len(packet_rows)}, indent=2))


if __name__ == "__main__":
    main()
