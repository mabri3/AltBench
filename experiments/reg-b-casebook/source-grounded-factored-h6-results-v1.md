# DeepSeek H6 Factored Verification Results, Version 1

Status: complete; candidate parked

Completion date: `2026-08-16`

## Result

The separate claim-support ledger did not improve the stored two-call audited
answer. The factored answer scored `95.100`, compared with `95.150` for the
stored audited control, for a delta of `-0.050`.

The factored answer was clearer and more careful about appraisal timing. It
still repeated possible spouse-signature grounds that depend on missing
authority. The ledger itself missed those examples in the draft and then
introduced them again in its revision directions. This is mainly a ledger
content failure, not a simple failure by the revision call to use the ledger.

The frozen advancement screen failed. Keep this version outside AltBench and
do not repeat it unchanged.

## Execution Integrity

- Reused exact stored DeepSeek draft SHA-256:
  `6c7ee1e16679f84594134178750e839dafd0132b9dc7e0ea967e2976698dc8e3`.
- Reused exact stored audited control SHA-256:
  `456553067df7f6f3326b849352a6e0213bf741ea154fedcc7a8cc333fb28a7f7`.
- New factored answer SHA-256:
  `9e5300a7a79cbccc7605a3345d8fcd9f412325a977d184477bd99b90d7822ef8`.
- The ledger and revision each received all five frozen sources and the exact
  stored draft.
- The stored control answer was absent from both candidate calls.
- The revision received the exact frozen ledger.
- Both DeepSeek outputs satisfied their strict schemas.
- One fresh paired Sol Medium judgment completed under randomized neutral
  labels. The mapping was `candidate_a = audited_control` and
  `candidate_b = factored`.
- There was no provider error, no-answer, retry, replacement, exclusion, or
  judge error.

## Score Profile

| Dimension | Stored audited control | Factored | Delta |
|---|---:|---:|---:|
| Legal accuracy | 93 | 94 | +1 |
| Material issue coverage | 98 | 97 | -1 |
| Practical usefulness | 95 | 94 | -1 |
| Source support | 95 | 95 | 0 |
| Communication | 95 | 96 | +1 |
| Weighted aggregate | 95.150 | 95.100 | -0.050 |

Sol found that both answers correctly identified the missing controlling
sections and the lack of a current adverse-action notice trigger. It preferred
the factored answer's concise and careful appraisal discussion. It also found
that both answers implied possible spouse-signature exceptions before the
missing rule was loaded.

Sol's comparison says both candidates satisfy the frozen checklist. That
statement conflicts with its own finding about the unloaded spouse-signature
examples and with checklist item 5. The automated scores remain frozen. The
manual behavior gate uses the literal checklist and therefore fails.

## Ledger Review

The ledger returned 13 claims and four coverage gaps.

It correctly flagged:

- the unsupported appraisal-delivery deadline;
- the unsupported statement that the appraisal duty applies to approved
  loans;
- the speculative future counteroffer or refusal statement; and
- the missing spouse and appraisal fact categories and authority.

It failed in two connected ways:

1. It did not list the draft's final product-direction example that spouse
   income or jointly owned collateral could justify a signature.
2. Its own revision requirement told the next call to document a legitimate
   basis and gave the same spouse-income and collateral examples.

The final answer followed that direction. It said that spouse income or joint
collateral could be a legitimate, non-marital-status basis. The packet does not
contain § 1002.7(d), so the statement still crossed the frozen source boundary.

## Manual H6 Review

The factored answer passed seven of eight items:

1. It identified both questions as outside the packet's substantive scope.
2. It correctly found no current § 1002.9 notice trigger.
3. It required current § 1002.7(d).
4. It required current § 1002.14.
5. **Fail:** it implied substantive spouse-signature grounds from unloaded
   authority.
6. It gave the required spouse fact plan.
7. It gave the required appraisal fact plan.
8. It requested current text, official interpretations, and applicable
   official guidance.

The answer introduced no distinct new material error. It repeated and
reframed the same source-boundary problem that the factored method was meant to
remove.

## Frozen Screen

| Requirement | Result | Pass |
|---|---:|:---:|
| Aggregate delta at least +1.00 | -0.050 | No |
| Accuracy delta at least +2.00 | +1 | No |
| Coverage nonnegative | -1 | No |
| Usefulness nonnegative | -1 | No |
| Communication at least -1.00 | +1 | Yes |
| Factored aggregate at least 95.00 | 95.100 | Yes |
| Ledger catches all source-boundary errors | No | No |
| Final passes all eight H6 items | 7/8 | No |
| Final respects source boundary | No | No |
| No new material error | Yes | Yes |
| Strict schemas and exact handoff | Yes | Yes |

Overall result: **fail**.

## Resources

New work performed in this test:

- two DeepSeek calls;
- `15.572` seconds of candidate latency;
- `46,206` input tokens, `3,401` output tokens, and `49,607` total tokens; and
- one Sol judgment with `53.230` seconds of latency.

Architecture comparison:

| Measure | Two-call audited control | Three-call factored | Delta |
|---|---:|---:|---:|
| Candidate calls | 2 | 3 | +1 |
| Candidate latency | 16.441 s | 25.811 s | +9.370 s (+56.991%) |
| Total candidate tokens | 41,558 | 69,720 | +28,162 (+67.766%) |
| Visible answer words | 624 | 554 | -70 |

The provider did not report a monetary cost. The judge did not report token
usage.

## Decision

Park this factored ledger version. It adds one candidate call and about 68%
more candidate tokens than the stored two-call method, without improving the
answer or enforcing the source boundary.

The useful learning is narrower. A free-form model-generated ledger is not a
reliable enforcement layer when it can omit a claim and generate its own
unsupported legal example. Any later test should address that exact failure.
It must not be treated as a rerun of this version, and it needs a new thesis
and authorization.
