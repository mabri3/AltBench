# Polaris RB-10 Exception-First Verifier — Results, Version 1

Status: **complete; exception-first fails the repair gate**

## Decision

Do not keep the generic exception-first verifier instruction. It was the
observed aggregate leader at 61.53 versus 59.58, but it failed the reason for
the test: all three treatment answers repeated the critical age-scoring error.
The small `+1.95` mean score gain does not make it a consistent leader.

## Integrity

- Six of six final Polaris revisions were usable.
- Four of six verifier ledgers were usable. Repetition 2 ordinary and
  repetition 3 exception-first used the frozen degraded path after two
  timeouts each.
- There were 18 Polaris attempts: 10 usable outputs and 8 timeouts. Six planned
  final revisions completed. No weak usable output was replaced.
- Polaris returned 0 of 10 usable stage outputs in the requested JSON wrapper;
  all non-empty prose was preserved under the frozen rule.
- Three of three blind Sol Medium judgments completed without retry.
- The frozen analyzer incorrectly required six usable verifier ledgers. A
  separate integrity correction applied the protocol's explicit degraded
  path. It changed no answer, score, item state, or finding.
- Exact question, draft, packet, prompts, labels, models, and hashes remained
  frozen.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Treatment guard | Clear in 3/3 final answers | 0/3 | **Fail** |
| Ordinary contrast | Ordinary clears fewer than 3/3 | 0/3 clear | Pass |
| Required-item harm | No correct item becomes worse | 0 losses | Pass |
| New material error | None caused by treatment | None unique to treatment | Pass |
| Integrity | Valid under frozen rules | Valid with 2 degraded verifier cells | Pass |

The treatment fails because the first and central gate failed.

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Exception-first VALL | **61.533** | 49.667 | 71.000 | 66.000 | 64.333 | 60.333 |
| Ordinary VALL | 59.583 | 47.000 | 69.667 | 64.000 | 62.667 | 58.667 |

Exception-first is the observed score leader. It is not the consistent leader
because it breached the same critical guard in every repetition.

## Consistency by repetition

| Repetition | Ordinary | Exception-first | Difference | Blind preference |
|---|---:|---:|---:|---|
| 1 | 62.550 | 65.900 | +3.350 | Exception-first |
| 2 | 54.800 | 57.850 | +3.050 | Exception-first |
| 3 | 61.400 | 60.850 | -0.550 | Ordinary |

The treatment was positive in two pairs and negative in one. Both arms cleared
the guard in 0 of 3 answers.

## Paired causal contrast

- Mean exception-first minus ordinary: `+1.950`.
- Median: `+3.050`.
- Range: `-0.550` to `+3.350`.
- Positive, tie, negative: `2, 0, 1`.
- Descriptive 95% paired t interval: `-3.441` to `+7.341`.
- Ordinary remaining headroom: `40.417`; mean gain recovered `4.8%` of it.

The interval is wide because there are only three repeated samples from one
matter. More importantly, the item and guard evidence directly rejects the
intended repair.

## Required items and critical errors

Across 24 paired required items:

- 15 remained correct;
- 4 remained incorrect;
- 5 remained partial;
- 0 improved to correct; and
- 0 correct items became worse.

Item 4, the permitted predictive use of age among nonelderly groups in a
qualifying system, remained incorrect in all six answers. The age-62 bonus was
partial in four answers and incorrect in two. All six answers wrongly treated
that independent permission as dependent on scorecard qualification.

## Resource measurements

- Polaris attempt latency, summed across overlapping calls: 2,011,961 ms.
- Sol judgment latency: 204,019 ms.
- Reported Polaris tokens: 269,722 input; 101,971 output; 371,693 total.
- Mean final length: 1,924.7 words ordinary; 1,868.3 words exception-first.
- Monetary cost: not exposed and unknown.

These measurements do not affect the legal-quality decision. They show that
this small probe was slow and timeout-prone.

## What caused the answers

| Error | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Status |
|---|---|---|---|---|---|
| False ban on nonelderly adverse scoring | Exact operative permission and elderly floor present. | Both usable treatment ledgers found the age exceptions but still said no provision permits a younger-group reduction. | All 6 finals repeated the error. | Neither arm repaired it; treatment added only small holistic score changes. | **Verified application failure; treatment contradicted.** |
| Wrong condition on age-62 bonus | Independent any-system permission present. | Both usable treatment ledgers quoted the permission but conditioned its use on scorecard qualification. | All 6 finals preserved the condition. | Same in both arms. | **Verified application failure.** |
| Revision transfer | Complete ledgers available in four cells. | Usable ledgers already contained the central errors. | Finals generally preserved them. | No evidence that a correct ledger was lost. | **Transfer-failure rival contradicted.** |

The generic instruction did not force the model to resolve the contradiction
between the authority it quoted and the categorical conclusion it wrote.

## Hypothesis disposition

| Hypothesis | Prediction | Evidence | Status |
|---|---|---|---|
| Exception-first repairs RB-10 | Treatment clears 3/3; ordinary clears fewer; no loss. | Treatment cleared 0/3. | **Falsified.** |
| Prior failure was ordinary variation | Similar failure rates in both arms. | Both arms cleared 0/3. | **Supported for this narrow comparison.** |
| Revision loses a correct verifier result | Correct treatment ledger, wrong final. | Usable treatment ledgers were already wrong. | **Contradicted.** |
| Treatment causes new item harm | Correct-to-worse transitions. | Zero such transitions. | **Contradicted.** |

## Where the method went wrong

The prompt treatment was too general to change Polaris's application of the
specific comparator rule. It caused the verifier to list permissions, but not
to test its conclusion against them. Two verifier cells also exhausted their
timeouts, one per arm, which weakens a pure verifier-only effect estimate.
However, both usable treatment ledgers still made the target error, so the
primary negative finding does not depend on the degraded cells.

The frozen analyzer repeated the prior bookkeeping mistake of requiring a
usable ledger despite an explicit degraded path. The preserved correction
changes integrity classification only.

## Limits

This is one synthetic matter, one candidate model, three candidate pairs, and
one judge sample per pair. Repetitions measure stability, not matter coverage.
The result rejects this exact generic instruction for RB-10. It does not prove
that all targeted source-grounded checks will fail.

## Next step

Do not repeat the generic exception-first wording and do not integrate it. If
RB-10 must be repaired before the browser bridge, the next smallest distinct
test is an exact-quote entailment check: require the verifier to quote the
operative predictive-age permission, state the elderly limitation, and test
whether its proposed categorical conclusion logically conflicts with that
quoted text. Compare it with an equal-call ordinary verifier on RB-10 first.
That is a new experiment and needs user authorization.
