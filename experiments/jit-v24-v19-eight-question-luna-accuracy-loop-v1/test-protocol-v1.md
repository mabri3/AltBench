# JIT v24/v19 eight-question Luna accuracy loop — Test Protocol

Status: **ready for no-call preflight**

## Decision question

Can prompt wording alone produce one iteration in which all eight fixed Luna
Medium answers receive a Sol Medium legal-accuracy score of at least 95?

## Fixed endpoint and stop rule

- Selected score: `legal_accuracy` from the frozen five-dimension Sol profile.
- Success: every one of the eight question scores is `>= 95` in the same
  completed iteration.
- Limit: 100 completed iterations.
- Stop at the first successful iteration or after iteration 100.
- An average cannot satisfy the endpoint.

## Experimental unit

One iteration contains eight fresh JIT maps, eight fresh revisions of eight
fixed source-free drafts, and eight fresh absolute judgments. The questions
are previously tested. This is adaptive prompt training, not unseen transfer
or stability evidence.

## Fixed inputs

| Factor | Frozen value |
|---|---|
| Questions | `FC-18`, `FC-13`, `FC-17`, `CX-17`, `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, `FCRA-AN-01` |
| Drafts | Exact stored Luna source-free drafts used by the two parent experiments |
| Sources | Exact complete clean packets from each parent experiment |
| Candidate | `chatgpt / gpt-5.6-luna / medium` |
| Judge | `chatgpt / gpt-5.6-sol / medium` |
| Evaluation | Five frozen dimensions; exact parent required items and guards |
| Schema and component | Existing answer schema and `jit_branch_map.v3` |
| Retry | Up to three attempts only for empty or retryable technical failure |

## Editable inputs

Iteration 1 uses exact map v24 and revision v19. For a later iteration, use the
current observed prompt leader as parent and change one small general rule or
one tightly connected sentence in exactly one prompt. Both prompt families
are eligible. Create an immutable versioned file. Never overwrite an evaluated
prompt.

Reject wording that contains a question ID, current facts, parties, product
names, statutes, citations, source IDs, answer text, private controls, or an
instruction to optimize the score.

## Hypothesis and rivals

Primary hypothesis: the main low-tail errors arise when the map or revision
converts a related source concept into a legal requirement without verifying
the exact role and support for that proposition. One small general verification
rule can repair the error without new losses.

| Rival | Distinguishing evidence |
|---|---|
| Sampling variation | Unchanged v24/v19 passes in iteration 1. |
| Missing source input | A failed item lacks complete candidate-visible authority. |
| Map selection or application | The map omits or misstates the controlling rule before revision. |
| Revision transfer or new content | The map is correct but the final loses it or adds unsupported content. |
| Evaluator error | Manual source review disagrees with a stop-relevant Sol finding. |

## Iteration method

Iteration 1 is the fixed v24/v19 baseline. Later iterations use the current
observed prompt leader. After each iteration, preserve all outputs, report all
scores and resources, diagnose the largest loss from stored evidence, state
one hypothesis and falsifier, and create at most one general prompt change.

The observed leader is ranked first by the minimum legal-accuracy score, then
mean legal accuracy, then mean weighted aggregate. This rule serves prompt-
parent selection only; it does not replace the all-eight stop rule.

## Failure policy

- Preserve every attempt.
- Never retry or replace a weak usable answer.
- Preserve malformed but readable output.
- Do not score a no-answer as zero.
- Stop on an unrecoverable incomplete iteration.
- Do not change sources, questions, evaluator, model, effort, schemas, code,
  schedule, or stop rule after freeze.

## Resources

Each completed iteration has 24 successful logical calls. The maximum is 2,400
successful calls plus allowed technical retries. Record calls, retries, tokens,
latency, cost, answer length, and prompt hashes after every iteration. Resource
measures do not alter the quality stop rule.

## Scope

Authorized: this prompt-only loop, immutable prompt descendants, experiment-
local scripts and records, model calls under the frozen rules, analysis,
manual stop review, and control-plane updates. Not authorized: application
changes, source or evaluator repairs, promotion, commits, pushes, deployment,
or external communication.
