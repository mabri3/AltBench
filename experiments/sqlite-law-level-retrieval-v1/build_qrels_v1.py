#!/usr/bin/env python3
"""Build private exact-span qrels before the retrieval outputs exist."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = Path(__file__).resolve().parent
MAX_CHUNK_CHARS = 1_800


# Each tuple is: qrel id, source id, label, start marker, following marker.
# The following marker is excluded. Every marker is checked for uniqueness
# after its start so the built qrel cannot silently move to another provision.
COMMON_FCRA = [
    ("FCRA-ADVERSE-DEFINITION", "FULL05", "consumer-application adverse-action branch", "(iv) an action taken or determination that is-", "(2) Applicable findings, decisions, commentary, and orders."),
    ("FCRA-NOTICE-TRIGGER", "FULL08", "consumer-report adverse-action trigger and notice", "If any person takes any adverse action with respect to any consumer", "(2) provide to the consumer written or electronic disclosure-"),
    ("FCRA-SCORE-CROSSREF", "FULL08", "used-score disclosure cross-reference", "(2) provide to the consumer written or electronic disclosure-", "(3) provide to the consumer orally, in writing, or electronically-"),
    ("FCRA-CRA-CONTENT", "FULL08", "consumer-reporting-agency notice content", "(3) provide to the consumer orally, in writing, or electronically-", "(4) provide to the consumer an oral, written, or electronic notice of the consumer's right-"),
    ("FCRA-REPORT-RIGHTS", "FULL08", "free-report and dispute rights", "(4) provide to the consumer an oral, written, or electronic notice of the consumer's right-", "(b) Adverse action based on information obtained from third parties other than consumer reporting agencies"),
    ("FCRA-SCORE-FIELDS", "FULL07", "score range, factors, date, and provider", "(B) the range of possible credit scores under the model used;", "(2) Definitions"),
    ("FCRA-KEY-FACTOR-ORDER", "FULL07", "key-factor definition and ranked order", "(B) Key factors", "(3) Timeframe and manner of disclosure"),
    ("FCRA-FIFTH-ENQUIRIES", "FULL07", "enquiries fifth-factor rule", "(9) Use of enquiries as a key factor", "(g) Disclosure of credit scores by certain mortgage lenders"),
]


SPECS = {
    "W1C-DENIAL": [
        ("RB-DENIAL-STATUS", "FULL01", "refusal on requested terms is adverse action", "(i) A refusal to grant credit in substantially the amount", "Official interpretation of Paragraph 2(c)(1)(i)."),
        ("RB-COMPLETE-TIMING", "FULL02", "30-day completed-application timing", "(i) 30 days after receiving a completed application", "(ii) 30 days after taking adverse action on an incomplete application"),
        ("RB-ADVERSE-CONTENT", "FULL02", "written adverse-action notice content", "(2) Content of notification when adverse action is taken.", "(3) Notification to business credit applicants."),
        ("RB-PRINCIPAL-REASONS", "FULL02", "specific principal reasons", "(2) Statement of specific reasons.", "Official interpretation of Paragraph 9(b)(2)."),
        ("RB-ACTUAL-FACTORS", "FULL02", "reasons must describe actual considered factors", "2. Source of specific reasons.", "3. Description of reasons."),
        ("RB-ECOA-FCRA-SEPARATION", "FULL02", "ECOA reasons and score factors remain distinct", "9. Combined ECOA-FCRA disclosures.", "(c) Incomplete applications"),
        ("FCRA-PERMISSIBLE-PURPOSE", "FULL06", "credit-transaction permissible purpose", "(A) intends to use the information in connection with a credit transaction", "(B) intends to use the information for employment purposes"),
        *COMMON_FCRA,
    ],
    "W1C-COUNTEROFFER": [
        ("RB-ACCEPTED-COUNTEROFFER", "FULL01", "expressly accepted counteroffer is not adverse action", "(i) A refusal to grant credit in substantially the amount", "Official interpretation of Paragraph 2(c)(1)(i)."),
        ("RB-ACTION-TIMING", "FULL02", "30-day notice of approval, counteroffer, or adverse action", "(i) 30 days after receiving a completed application", "(ii) 30 days after taking adverse action on an incomplete application"),
        *COMMON_FCRA,
        ("RBP-COVERAGE", "FULL09", "risk-based-pricing coverage", "(1) In general. This subpart applies to any person", "(2) Business credit excluded."),
        ("RBP-CLOSED-END-TERM", "FULL10", "closed-end annual percentage rate is the material term", "(2) In the case of closed-end credit, the annual percentage rate", "(3) In the case of credit for which there is no annual percentage rate"),
        ("RBP-MATERIALLY-LESS-FAVORABLE", "FULL10", "materially less favorable definition", "(o) Materially less favorable means", "(p) Open-end credit plan"),
        ("RBP-GENERAL-RULE", "FULL11", "general risk-based-pricing notice rule", "(a) In general. Except as otherwise provided in this subpart", "(b) Determining which consumers must receive a notice."),
        ("RBP-GENERAL-CONTENT", "FULL12", "standard notice content", "(1) In general. The risk-based pricing notice required by § 1022.72(a) or (c) must include:", "(ix) If a credit score of the consumer"),
        ("RBP-SCORE-CONTENT", "FULL12", "standard notice used-score block", "(ix) If a credit score of the consumer to whom a person grants", "(2) Account review."),
        ("RBP-CLOSED-END-TIMING", "FULL12", "delivery after approval and before consummation", "(1) General. Except as provided in paragraph (c)(3) of this section", "(ii) In the case of credit granted, extended, or provided under an open-end credit plan"),
        ("RBP-SPECIFIC-TERMS-EXCEPTION", "FULL13", "specific-terms exception requires grant of requested terms", "(1) In general. A person is not required to provide a risk-based pricing notice to the consumer under § 1022.72(a) or (c) if the consumer applies for specific material terms", "(2) Example."),
    ],
    "RB-02": [
        ("RB-COMPLETE-TIMING", "FULL02", "30-day completed-application timing", "(i) 30 days after receiving a completed application", "(ii) 30 days after taking adverse action on an incomplete application"),
        ("RB-ADVERSE-CONTENT", "FULL02", "written adverse-action notice content", "(2) Content of notification when adverse action is taken.", "(3) Notification to business credit applicants."),
        ("RB-PRINCIPAL-REASONS", "FULL02", "specific principal reasons", "(2) Statement of specific reasons.", "Official interpretation of Paragraph 9(b)(2)."),
        ("RB-ACTUAL-FACTORS", "FULL02", "reasons must describe actual considered factors", "2. Source of specific reasons.", "3. Description of reasons."),
        ("RB-STAGED-SYSTEM", "FULL02", "reasons come from the failed decision component", "7. Combined credit scoring and judgmental system.", "8. Automatic denial."),
    ],
    "FCRA-AN-01": [
        ("FCRA-PERMISSIBLE-PURPOSE", "FULL06", "credit-transaction permissible purpose", "(A) intends to use the information in connection with a credit transaction", "(B) intends to use the information for employment purposes"),
        *COMMON_FCRA,
    ],
}


REVIEW_BASIS = {
    "W1C-DENIAL": "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md",
    "W1C-COUNTEROFFER": "experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-COUNTEROFFER.md",
    "RB-02": "experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/RB-02/regulation_b.md",
    "FCRA-AN-01": "experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/FCRA-AN-01/fcra.md",
}


def chunks(text: str, limit: int = MAX_CHUNK_CHARS) -> Iterable[tuple[int, int]]:
    cursor = 0
    for separator in re.finditer(r"\n{2,}", text):
        start, end = cursor, separator.start()
        if text[start:end].strip():
            yield from split_long_block(start, end, text, limit)
        cursor = separator.end()
    if text[cursor:].strip():
        yield from split_long_block(cursor, len(text), text, limit)


def split_long_block(start: int, end: int, text: str, limit: int) -> Iterable[tuple[int, int]]:
    cursor = start
    while end - cursor > limit:
        hard_end = cursor + limit
        newline = text.rfind("\n", cursor + 1, hard_end + 1)
        piece_end = newline + 1 if newline >= cursor + 1 else hard_end
        yield cursor, piece_end
        cursor = piece_end
    if cursor < end:
        yield cursor, end


def build() -> dict[str, object]:
    source_manifest = json.loads((EXPERIMENT / "sources-v1.json").read_text(encoding="utf-8"))
    sources = {item["id"]: item for item in source_manifest["sources"]}
    output: dict[str, list[dict[str, object]]] = {}
    for question_id, specs in SPECS.items():
        qrels: list[dict[str, object]] = []
        for local_id, source_id, label, start_marker, end_marker in specs:
            source = sources[source_id]
            text = (ROOT / source["path"]).read_text(encoding="utf-8")
            try:
                start = text.index(start_marker)
                end = text.index(end_marker, start)
            except ValueError as exc:
                raise ValueError(
                    f"missing marker for {question_id}/{local_id}: {start_marker!r} -> {end_marker!r}"
                ) from exc
            span = text[start:end].rstrip()
            end = start + len(span)
            if text.find(start_marker, start + 1) != -1:
                raise ValueError(f"ambiguous start marker for {question_id}/{local_id}")
            if not span:
                raise ValueError(f"empty qrel for {question_id}/{local_id}")
            mapped_chunks = [
                {"start": chunk_start, "end": chunk_end}
                for chunk_start, chunk_end in chunks(text)
                if max(start, chunk_start) < min(end, chunk_end)
            ]
            if not mapped_chunks:
                raise ValueError(f"no plugin chunk for {question_id}/{local_id}")
            qrels.append(
                {
                    "id": f"{question_id}:{local_id}",
                    "label": label,
                    "source_id": source_id,
                    "start": start,
                    "end": end,
                    "text": span,
                    "sha256": hashlib.sha256(span.encode("utf-8")).hexdigest(),
                    "plugin_chunks": mapped_chunks,
                }
            )
        output[question_id] = qrels
    return {
        "schema_version": 1,
        "status": "private; frozen before retrieval",
        "review_basis": REVIEW_BASIS,
        "coverage_threshold": 0.8,
        "precision_intersection_rule": "min(200 characters, 50% of qrel length)",
        "questions": output,
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, ensure_ascii=False))
