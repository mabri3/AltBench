# Swappable SQLite law-level retrieval probe — Source Coverage, Version 1

Status: **passed before retrieval**

## Coverage rule

Each required authority unit is an exact span in one of the 13 frozen
candidate-visible sources. Each span has exact offsets, text, SHA-256, and its
deterministic 1,800-character SQLite chunk mapping in
`private/qrels-v1.json`. The qrels were built after questions, sources, plugin
chunking, and settings were fixed and before retrieval.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1C-DENIAL | Regulation B classification, timing, content, principal and actual reasons, cross-law separation | Denial is adverse action; 30-day notice; written content; actual reasons differ from score factors. | FULL01-FULL02 | Six exact spans | Yes | No | Scored. |
| W1C-DENIAL | FCRA purpose, trigger, notice, score, CRA, report rights, factors | Report use triggers section 615(a); score and fifth-enquiries fields remain complete. | FULL05-FULL08 | Nine exact spans | Yes | No | Scored. |
| W1C-COUNTEROFFER | Regulation B accepted-counteroffer result and action timing | Express acceptance prevents Regulation B adverse action and preserves action notification timing. | FULL01-FULL02 | Two exact spans | Yes | No | Scored. |
| W1C-COUNTEROFFER | FCRA adverse-action and notice paths | The separate consumer-application branch and section 615(a) content apply. | FULL05, FULL07-FULL08 | Eight exact spans | Yes | No | Scored. |
| W1C-COUNTEROFFER | Regulation V scope, material terms, rule, content, timing, exception | Standard risk-based-pricing notice applies before consummation; requested-terms exception does not fit. | FULL09-FULL13 | Eight exact spans | Yes | No | Scored. |
| RB-02 | Regulation B timing, content, actual reasons, staged system | Use the failed cash-flow component; do not invent an unused bureau reason. | FULL02 | Five exact spans | Yes | No | Scored. |
| FCRA-AN-01 | FCRA purpose, trigger, notice, score, CRA, report rights, factors | Complete FCRA-only notice and permissible-purpose authority. | FULL05-FULL08 | Nine exact spans | Yes | No | Scored. |

## Candidate packet leakage check

- [x] Plugin receives only public question text and frozen source records.
- [x] Runner source contains no private path, qrel, required-item, guard,
  Oracle-packet, prior-answer, model, or network access.
- [x] Raw outputs freeze before the analyzer reads qrels.
- [x] The qrels and reviewed packet paths are absent from plugin code.

## Gate

Status: **pass**. All 47 question-specific authority units map to non-empty,
unambiguous exact spans in the frozen candidate sources. No evaluator-only law
is needed. A missing or changed span, hash, or chunk mapping is a failed setup.
