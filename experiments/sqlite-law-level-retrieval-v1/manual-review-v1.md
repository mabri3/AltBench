# Swappable SQLite law-level retrieval probe — Manual Review, Version 1

Status: **complete**

## Review coverage

Reviewed all 12 result sets, all 120 returned candidates, all 47 distinct
question-specific qrels, and all 141 question-arm qrel evaluations. Checked
every candidate against exact source ID, offset, text, and hash. Reviewed every
false positive, false negative, partial overlap, after-budget hit, and qrel that
crossed a deterministic plugin chunk boundary. There were no model answers or
judge outputs.

## Material answer findings

| Cell | Finding | Exact evidence | Cause class | Material to result? |
|---|---|---|---|---|
| W1C-DENIAL L0 | No qrel reached 80%; one combined-disclosure span reached 57%. | FULL02 `16867:17767` covered 900/1,584 characters. | Fixed 900-character window cut a long authority unit. | Yes. |
| W1C-DENIAL S0/S1 | Both retrieved the same three Regulation B units under budget; fifth-enquiries appeared only after budget. | Principal reasons, actual factors, and combined disclosures were complete; FULL07 enquiries ranked 10 or 7. | Ranking favored Regulation B and model-form material over FCRA duties. | Yes. |
| W1C-COUNTEROFFER L0 | Retrieved three Regulation V units and led SQLite primary recall by 5.56 points. | Scope, closed-end APR, and timing were complete; materially-less-favorable was 33%. | Current windows happened to cover three short target units. | Yes. |
| W1C-COUNTEROFFER S0/S1 | Both were byte-equivalent in source scope and retrieved only scope and general rule under budget. | The known-law route includes all three laws, so S1 used all 13 sources. | No law-filter contrast exists for this question; ranker favored pricing-method and exception noise. | Yes. |
| RB-02 L0 | No qrel reached 80%; staged-system authority reached 57%. | FULL02 `14750:15650` covered 749/1,305 characters. | Fixed-window boundary miss. | Yes. |
| RB-02 S0/S1 | Both retrieved three of five units: principal reasons, actual factors, and staged-system rule. | Complete exact spans in FULL02; timing and notice content were absent. | Ranker selected reason-specific text but omitted general notice duties. | Yes. |
| FCRA-AN-01 L0 | Retrieved score cross-reference and CRA content; notice trigger reached only 18%. | FULL08 `1971:2871` began inside the trigger/notice sequence. | Fixed-window boundary miss. | Yes. |
| FCRA-AN-01 S0 | Primary recall was zero; the fifth-enquiries unit was only 13% covered before budget and complete after budget. | FULL07 rank 5 was cut by the 8,000-character boundary. | Global-law noise plus long chunks. | Yes. |
| FCRA-AN-01 S1 | Primary recall rose to 22.22%; recall at 10 rose to 77.78%. | Score fields and enquiries were under budget; five more FCRA units ranked 7-10. | Correct law filtering removed non-FCRA noise, but long chunks exhausted the budget. | Yes. |

## Item transitions

| Contrast | Positive | Negative | Equal | Material examples |
|---|---:|---:|---:|---|
| S0 minus L0 primary recall | 2 | 2 | 0 | SQLite gained 60 points on RB-02 and lost 22.22 on FCRA-AN-01. |
| S1 minus S0 primary recall | 1 | 0 | 3 | FCRA-AN-01 gained 22.22 points; the other questions were equal. |

## Evaluator review

The 47 qrels are exact operative spans supported by the reviewed Oracle or
single-law packets. Every S1 source subset contains every qrel source for that
question. No qrel was ambiguous or missing. Three distinct qrels cross a
deterministic 1,800-character chunk boundary: Regulation B adverse-action
content for W1C-DENIAL and RB-02, and Regulation V score content for
W1C-COUNTEROFFER. This is a documented chunk-boundary risk. It does not explain
most misses, which had no returned overlap and are ranking or query-selection
misses.

Common false positives were Appendix C model forms, mortgage score-disclosure
text, tiered-pricing methods, adverse-action and disclosure-program exceptions,
identity-theft provisions, factoring, and neighboring-law commentary. The
precision rule correctly treated partial overlap as relevant even when the
80% recall rule did not count the authority unit.

## Manual gate

Integrity passes. Exact provenance is `120/120`, and all 12 cells are usable.
Retrieval adequacy fails. The observed leader has only `0.283333` primary
recall and is not consistent across questions. The plugin does not advance.
