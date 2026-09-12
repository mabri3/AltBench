# Wave 1C audit-addendum preservation hook — Results, Version 1

Status: **complete; hook parked**

## Decision

The exact audit-addendum hook fails. Control is the observed and consistent
leader at `92.417`; the hook scores `86.575`, a mean loss of `5.842` points.
Control wins every non-identical cell. The hook repairs no required item and
changes two correct Luna denial items to partial.

Do not add this hook to the application. The useful hook boundary is narrower:
preserve current atomic field records, not an earlier free-text correction
ledger.

## Integrity

The first no-call freeze is preserved as a failed setup because its passed-
audit detector disagreed with the protocol. No model or judge call ran under
that freeze. Version 2 corrected only that deterministic condition and passed
hash, leakage, schedule, schema, path, and count checks.

All six Sol Medium paired judgments completed on attempt 1. There were zero
candidate calls, retries, missing cells, replacements, or exclusions. Labels
were balanced three-to-three. Gemini denial was byte-identical between arms
and received a tie.

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Control | **92.417** | **93.833** | **89.833** | **91.833** | **93.500** | **94.167** |
| Hook | 86.575 | 90.333 | 88.833 | 84.167 | 91.333 | 67.333 |

The largest loss is communication: `-26.834` points. Usefulness loses `7.666`,
accuracy `3.500`, source support `2.167`, and coverage `1.000`.

## Consistency

| Model and matter | Control | Hook | Delta | Result |
|---|---:|---:|---:|---|
| Luna denial | 94.950 | 84.750 | -10.200 | Control |
| Luna counteroffer | 95.750 | 85.300 | -10.450 | Control |
| Luna account | 95.550 | 88.000 | -7.550 | Control |
| Gemini denial | 94.350 | 94.350 | 0.000 | Exact tie |
| Gemini counteroffer | 83.050 | 78.800 | -4.250 | Control |
| Gemini account | 90.850 | 88.250 | -2.600 | Control |

The hook has zero wins, five losses, and one tie. Mean Luna loss is `9.400`;
mean Gemini loss is `2.284`. Every matter mean is negative.

## Required items and guards

The 38 required-item comparisons contain 26 correct-to-correct, nine partial-
to-partial, one not-addressed-to-not-addressed, and two correct-to-partial
transitions. There is no positive transition. All 24 guards remain passed.

The hook therefore fails three frozen gates: it loses five cell aggregates,
repairs no item, and causes two item losses. The guard gate alone passes.

## Cause

The audit ledger describes defects in the pre-revision integrated answer. The
final revision had already repaired many of them. The hook then appended the
stale ledger to the repaired answer and declared that its findings remained
part of the advice. This created direct contradictions about notice content,
controls, citations, and timing qualifications.

The hook also could not turn a diagnosis into a repair. For example, the
account ledgers identified a permissible-purpose weakness but did not state
the required resolved conclusion. The Gemini counteroffer ledger identified
some dropped material but did not supply the missing specific-terms analysis
or full Regulation V content in a clean user-facing form.

## Resources

- Candidate calls: `0`.
- Judge calls: `6`, all on attempt 1.
- Summed judge latency: `391.910` seconds.
- Mean control length: `454.0` words.
- Mean hook length: `678.7` words.
- Mean increase: `224.7` words, or `49.5%`.
- Provider token counts and monetary cost: not reported.

## Limits

This is one stored answer per model and matter, one Sol Medium paired judge,
and no lawyer regrade. It tests raw preservation of free-text audit ledgers.
It does not test machine-readable field IDs, a final-state audit, field-local
replacement, or a deterministic renderer of already approved user-facing
claim text.

## Next discriminating test

Do not append a free-text audit or add another rewrite prompt. If hook work
continues, use a final-state field ledger with stable IDs. Each field must
contain current user-facing text and a state such as `present`, `missing`, or
`unresolved`. The hook may carry only current `missing` or `unresolved` fields
into a short addendum. It must reject stale field versions and must not create
legal text.

Support would require at least one positive item transition with no cell loss
or new legal harm. Another stale contradiction, no repair, or communication
loss would falsify that narrower hook.
