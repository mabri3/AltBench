# SQLite Adaptive Packet Selection Sol High V1 — Manual Review, Version 1

Status: **complete — manual gate failed**

## Review coverage

The review covered all four exact inputs, all four H1 outputs, 19 H1 selected
units, exact reconstructed spans, 16 packet cells, 188 qrel-cell results, all
141 transitions, and every H1 recovered-to-missed transition against B0, A1,
and L1. No loss was sampled. There was no legal answer or judge.

## Every unique H1 material loss

| Unit | Comparators | Exact selection evidence | Cause classification | Material? |
|---|---|---|---|---|
| `W1C-DENIAL:RB-PRINCIPAL-REASONS` | B0, A1 | Complete U007 was available and omitted. | Selection omission verified; whether Sol failed to identify the issue or identified it and chose no unit is unknown. | Yes |
| `W1C-DENIAL:RB-ACTUAL-FACTORS` | B0, A1 | The same omitted U007 completely covered this rule. | Selection omission verified; issue-identification state unknown. | Yes |
| `W1C-COUNTEROFFER:RB-ACTION-TIMING` | A1 | Complete U006 was available and omitted while definition and record-retention units were selected. | Complete authority was replaced by peripheral material. | Yes |
| `W1C-COUNTEROFFER:RBP-COVERAGE` | B0 | Complete U030 was available and omitted; H1 selected the narrower § 1022.72 general-rule unit U032. | Incomplete substitute verified. | Yes |
| `W1C-COUNTEROFFER:RBP-GENERAL-CONTENT` | A1, L1 | Complete U041 was available and omitted; H1 selected a later model-form unit U042. | Neighboring but incomplete substitute verified. | Yes |
| `RB-02:RB-COMPLETE-TIMING` | A1, L1 | Complete U011 was available and omitted. H1 selected reasons, record-retention, and FCRA material. | Complete authority was replaced by peripheral material. | Yes |
| `RB-02:RB-ADVERSE-CONTENT` | A1 | U011 and U012 together gave full coverage. Both were omitted. | Complete authority was replaced by incomplete reasons material. | Yes |
| `RB-02:RB-STAGED-SYSTEM` | B0, L1 | H1 selected U019, which covered only the final `0.084291`; it omitted U018, which covered `0.915709`. | Partial neighboring unit selected; complete available coverage omitted. | Yes |

The B0 staged-system result is exact for that packet even though A1 missed it.
L1 had recovered it. H1 therefore lost the named repair made by Luna.

## Transition counts

| Comparison | Recovered→recovered | Missed→recovered | Missed→missed | Recovered→missed |
|---|---:|---:|---:|---:|
| B0→H1 | 6 | 16 | 21 | 4 |
| A1→H1 | 18 | 4 | 19 | 6 |
| L1→H1 | 16 | 6 | 22 | 3 |

## Named units

- `W1C-DENIAL:RB-ADVERSE-CONTENT`: still missed at `0.464677`.
- `W1C-COUNTEROFFER:RBP-SCORE-CONTENT`: still missed at `0.000000`.
- `RB-02:RB-ADVERSE-CONTENT`: regressed from A1's `1.000000` to `0.000000`.
- `RB-02:RB-STAGED-SYSTEM`: missed at `0.084291`; L1 had `0.915709`.

## Cause status

- Verified: all losses are selection omissions with adequate candidate units
  available. Several use partial, neighboring, or peripheral substitutes.
- Supported: the unchanged free-form selection and coverage check remain
  inadequate. Greater model capability alone did not repair them.
- Unknown: the schema records IDs, not reasoning. It cannot distinguish a
  failure to identify an issue from identifying it and selecting no unit.
- Contradicted: budget failure. H1 packets were 6,934 to 7,899 characters, and
  adequate packets were already proven feasible.
- Contradicted: exact-duplicate removal. All H1 IDs were unique, and no lost
  authority was removed as an exact duplicate.
- Contradicted: wrapper or schema failure. All four outputs were valid on the
  first attempt with no retry.

## Manual gate

**Fail.** H1 caused material losses against B0 and A1, missed staged-system
authority, and scored below both A1 and L1 in mean recall.
