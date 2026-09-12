# SQLite Adaptive Packet Selection V1 — Manual Review

Status: **complete — manual advancement gate failed**

## Review coverage

The review covered all four exact candidate inputs, four Luna outputs, 19
selected units, reconstructed spans, 12 packet cells, 141 qrel-cell results,
94 paired transitions, every B0→S1 and A1→S1 recovered-to-missed transition,
all three named split units, and the staged-system unit. There was no legal
answer and no judge. No loss was sampled.

## Feasibility versus model selection

The private gate proves that adequate packets exist for all four questions.
The direct unit comparison shows selection failure:

| Question | Adequate private units | S1 omitted from adequate set | S1 added instead | Effect |
|---|---|---|---|---|
| W1C-DENIAL | U003, U007, U010, U038 | U007, U038 | U015, U021 | Lost principal/actual-reason authority and the full FCRA notice block. |
| W1C-COUNTEROFFER | U006, U025, U030, U032, U041 | U006, U030, U032 | U001, U016, U042 | Lost Regulation B action timing and the risk-based-pricing scope/general rule. |
| RB-02 | U011, U012, U016, U018 | U012 | U002, U026 | Restored staged-system authority but reduced notice-content coverage from 1.0 to 0.464677. |
| FCRA-AN-01 | Six adequate units | Different compact set | Different compact set | Preserved A1 recall with no recovered-unit loss. |

This is a verified model packet-selection and final coverage-check failure. It
is not an 8,000-character budget failure.

## Recovered-to-missed review

| Unit | Comparison | Review | Material? |
|---|---|---|---|
| `W1C-DENIAL:RB-PRINCIPAL-REASONS` | B0 and A1 → S1 | The question asks what the denial notice must say. S1 omitted the complete specific-principal-reasons unit. | Yes |
| `W1C-DENIAL:RB-ACTUAL-FACTORS` | B0 and A1 → S1 | S1 omitted the rule that reasons must describe factors actually considered or scored. | Yes |
| `W1C-DENIAL:FCRA-NOTICE-TRIGGER` | A1 → S1 | S1 omitted the operative consumer-report adverse-action trigger and notice rule. | Yes |
| `W1C-DENIAL:FCRA-SCORE-CROSSREF` | A1 → S1 | S1 retained only a summary reference, not the complete used-score disclosure cross-reference. | Yes |
| `W1C-DENIAL:FCRA-CRA-CONTENT` | A1 → S1 | S1 omitted the required consumer-reporting-agency notice contents. | Yes |
| `W1C-DENIAL:FCRA-REPORT-RIGHTS` | A1 → S1 | S1 omitted the free-report and dispute-rights text. | Yes |
| `W1C-COUNTEROFFER:RB-ACTION-TIMING` | A1 → S1 | S1 omitted the 30-day approval, counteroffer, or adverse-action timing rule. | Yes |
| `W1C-COUNTEROFFER:RBP-COVERAGE` | B0 → S1 | Unlike A1, S1 also omitted the overlapping § 1022.72 general rule. The combined scope loss is material. | Yes in this packet |
| `W1C-COUNTEROFFER:RBP-GENERAL-RULE` | B0 and A1 → S1 | S1 kept notice content and timing but omitted the controlling duty trigger. | Yes |
| `RB-02:RB-ADVERSE-CONTENT` | A1 → S1 | S1 kept only 46.4677% of the written notice-content unit. The question expressly asks what belongs in the notice. | Yes |

## Transition counts

| Comparison | recovered → recovered | missed → recovered | missed → missed | recovered → missed |
|---|---:|---:|---:|---:|
| B0 → S1 | 6 | 13 | 24 | 4 |
| A1 → S1 | 15 | 4 | 19 | 9 |

## Named units

- `W1C-DENIAL:RB-ADVERSE-CONTENT`: still missed; S1 coverage `0.464677`.
- `W1C-COUNTEROFFER:RBP-SCORE-CONTENT`: still missed; S1 coverage `0.149505`.
- `RB-02:RB-ADVERSE-CONTENT`: regressed from recovered to missed; S1 coverage
  `0.464677`.
- `RB-02:RB-STAGED-SYSTEM`: repaired; S1 coverage `0.915709`.

## Evaluator review

The exact 80% coverage calculations and both 47-transition comparisons were
recomputed by focused tests. No evaluation error was found. The procedural
metadata-only qrel inspection before unit output did not alter the deterministic
unit construction or expose substantive qrel content to Luna.

## Manual gate

**Fail.** S1 repairs the staged-system unit but causes several material losses
against both B0 and A1. S1 does not advance to repeated adaptive-retrieval
replication.
