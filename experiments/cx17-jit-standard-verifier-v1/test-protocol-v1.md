# CX-17 law-neutral verifier rerun — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Does a law-neutral verifier with a strict evidence threshold improve the six
exact stored CX-17-family JIT answers under blind paired Sol Medium scoring?

## Primary hypothesis and rivals

- Primary: a proof-before-change rule preserves strong answers and permits the
  source-proven N3 actor correction, producing a positive mean quality change
  without new material harm.
- Rival 1: the baseline is too close to the score ceiling for a second pass to
  add dependable value.
- Rival 2: Luna still makes incorrect legal judgments in the ledger despite
  the evidence threshold.
- Rival 3: the ledger is correct, but the final revision violates its narrow
  change authorization.

## Experimental unit and contrast

One question is one paired unit. The control is the exact stored JIT answer.
The treatment receives that answer, its exact stored JIT map, the frozen facts,
and the same official authority. It adds one Luna verifier call and one Luna
constrained-revision call.

No JIT map or JIT answer is regenerated. This holds all upstream sampling
constant and changes only the verifier and revision prompts.

## Frozen factors

- Questions: CX-17 and CX17-N1 through CX17-N5.
- Stored maps and JIT answers: exact artifacts from
  `experiments/cx17-jit-verifier-v1/run-v1/`.
- Processor: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Sources, reference answers, required items, guards, rubric, and schemas:
  exact prior frozen records.
- One sample per question. No adaptive prompt changes.

## Evaluation

Each Sol call scores the stored control and new treatment independently under
balanced neutral labels, then compares them. Report absolute aggregate,
absolute dimension scores, paired deltas, required-item transitions, guards,
material errors, calls, latency, and answer length.

The standard verifier advances only if:

1. mean aggregate delta is positive;
2. treatment wins at least four of six questions;
3. it causes no new material error or guard breach;
4. it causes no net loss of correct required items;
5. N3 removes the stored § 1681g(f)(5) actor error; and
6. N4 does not repeat the immediate-notice error from the broad verifier.

The observed leader remains the arm with the higher absolute aggregate even if
the treatment fails another gate.

## Failure rules and resources

Preserve every attempt. Retry up to twice only for an empty or retryable
technical failure. Never replace weak usable output. Do not score a missing
pair as zero and do not exclude a completed pair after results.

Expected successful calls: six Luna ledgers, six Luna constrained revisions,
and six paired Sol judgments, for 18 total.

Derived questions remain `experimental_coverage_only`. This run cannot prove
legal truth or cross-law transfer because it still uses one law family.
