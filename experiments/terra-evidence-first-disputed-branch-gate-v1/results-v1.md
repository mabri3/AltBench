# Terra Evidence-First Disputed-Branch Gate V1 — Results

## Decision

The gate fails. The unchanged shared start is the observed and consistent
quality leader at `95.188`. The gated treatment scores `88.500`; direct
critic-to-rewrite scores `88.312`. Both revision paths changed one correct
FC18-N2 answer into the same material error and breached the same critical
guard. Do not replicate or integrate this same-model gate.

## Integrity

All four shared objection packets and eight final arm cells completed. Nine
Terra Medium candidate calls and four Sol Medium judge calls ran. There were no
provider failures, retries, replacements, exclusions, missing cells, or
deviations. Exact hashes, candidate/evaluator separation, maps, source/fact
IDs, quote admission, and blind labels passed preflight.

| Frozen gate | Observed | Result |
| --- | --- | --- |
| Complete source/item coverage | Complete | Pass |
| No treatment-caused critical guard breach | One gated breach | **Fail** |
| No material correct-to-incorrect transition | One gated transition | **Fail** |
| Gated wins at least as many matters as it loses to direct | 1 nominal win, 0 losses, 3 ties | Pass, but no legal correction |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Shared start | **95.188** | **95.00** | **96.00** | **94.25** | **95.25** | **95.50** |
| Gated treatment | 88.500 | 83.75 | 90.50 | 86.00 | 94.00 | 94.50 |
| Direct control | 88.312 | 83.75 | 90.00 | 85.75 | 93.75 | 94.75 |

W1, CX-17, and FC-18 had no admitted objection, so all answers remained
identical and scored `94.70`, `92.00`, and `99.50`. FC18-N2 supplied the only
admitted objection. Its shared answer scored `94.55`; direct fell to `67.05`;
gated fell to `67.80`. Shared start led or tied on all four matters.

Across four pairs, gated minus direct is `+0.188` mean: one nominal win and
three ties. The difference is variation between two legally wrong FC18-N2
rewrites, not prevention of the error. Gated minus shared is `-6.688`: zero
wins, one loss, and three ties.

## Required items and critical errors

Each revision arm has 25 correct→correct items, three partial→partial items,
one correct→incorrect item, and one correct→partial item. Both breach
`FC18-N2-G2` by permitting direct collection after repurchase.

## What happened

The FC18-N2 critic quoted § 1681m(f)(1), then asserted that § 1681m(f)(2) adds
no direct-collection prohibition. The exact-quote gate admitted the objection
because the (f)(1) quote was literal. The decisive inference, however, depended
on (f)(2), which the critic did not quote.

The advocate assigned to defend the current answer conceded. The objection
advocate agreed with the critic. The adjudicator accepted the objection. The
gated revision then permitted direct collection, just as the direct revision
did. Sol and manual review found both answers materially wrong.

Exact-quote admission proved one premise's provenance. It did not prove that
the full legal inference was correct. Same-model advocates were not an
independent legal anchor. Rollback cannot protect an answer when the
adjudicator confidently chooses the wrong branch.

W1 and FC-18 critics also returned supported-objection verdicts, but their
quotes failed literal admission. Their shared answers were preserved. This is
a useful mechanical filter, but the benefit is fragile: the rejection arose
from quote mismatch, not a verified legal determination.

## Hypothesis disposition

| Hypothesis | Result | Evidence |
| --- | --- | --- |
| Evidence-first fork/adjudication prevents critic-induced regression | **Contradicted** | FC18-N2 gate accepted the known wrong objection and breached G2. |
| Same-model consensus can repeat the critic error | **Supported in this probe** | Current advocate conceded; objection advocate and adjudicator agreed. |
| Rollback is overly conservative | Not tested | The only admitted objection was accepted, so rollback did not activate. |

## Resources and limits

Candidate calls: four critics, one direct revision, two advocates, one
adjudicator, and one gated revision (`9` total). Judge calls: `4`. Provider
records did not expose complete token or monetary-cost totals, so none are
claimed.

This is one Terra Medium run on four previously tested matters with one
admitted objection and one Sol Medium judgment per matter. It proves that this
exact gate did not fix the known failure. It does not prove that cross-model,
human, or formally constrained review must fail.

## Next step

Stop adding same-model advocates to resolve material legal reversals. The
smallest safe product behavior is a non-autonomous material-change gate:
preserve the existing answer, show the disputed claim and exact authority to
counsel, and require an explicit user decision before overwriting it.

If autonomous adjudication remains important, compare a visibly configured
independent model-family adjudicator against that rollback-only control. Do not
repeat more same-model consensus or build a general agent orchestrator from
this result.
