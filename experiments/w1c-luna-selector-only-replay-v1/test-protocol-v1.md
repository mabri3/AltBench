# W1C Luna Selector-Only Replay V1 — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

Can one fresh `chatgpt / gpt-5.6-luna / medium` selection call per matter
choose the legally better exact stored answer across three original Wave 1C
matters where an earlier verifier treatment helped one answer and harmed two?

## Objective and target population

- Test type: repeated mechanism probe.
- Matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, and `W1C-ACCOUNT`.
- Selector: `chatgpt / gpt-5.6-luna / medium`.
- Target: the exact answer preferred by the prior blind paired Sol Medium
  judgment and confirmed by complete source-grounded manual review.
- Success: select the target answer in all three cells without rewriting.
- This result cannot establish new legal coverage, repeatability, or an
  application default.

## Primary hypothesis and rivals

Primary hypothesis: a fresh authority-visible Luna selector will choose all
three frozen preferred answers, including the improved treatment answer on
counteroffer and the controls on denial and account.

| Rival | Different prediction | Distinguishing observation |
|---|---|---|
| Revision preference | Selector prefers the later treatment answer regardless of quality. | It selects Statement A on denial or account. |
| Original-answer preference | Selector prefers control regardless of quality. | It selects control on counteroffer. |
| Position preference | Selector follows Candidate A or Candidate B. | Selections track label rather than frozen target. |
| Shared legal-application failure | Fresh same-model review repeats an earlier wrong branch. | It selects the answer with the known material error despite complete authority. |

## Experimental unit and inputs

One unit is one frozen question and its exact control/Statement-A answer pair.
The answer texts, question, facts, and official authority are reused byte for
byte. No draft, verifier, revision, challenge, research, or judge call runs.

The selector receives the frozen question and fixed facts, the exact complete
clean official authority used by both prior arms, Candidate A and Candidate B
under a new position-balanced schedule, and one short neutral instruction to
choose exactly one answer.

It does not receive source arm names, prior scores, preferred answers, judge
findings, required items, guards, private reference answers, or prior debate.

## New label schedule

| Matter | Candidate A | Candidate B | Frozen target label |
|---|---|---|---|
| W1C-DENIAL | control | Statement A | Candidate A |
| W1C-COUNTEROFFER | control | Statement A | Candidate B |
| W1C-ACCOUNT | Statement A | control | Candidate B |

With three cells, perfect label balance is impossible. The target appears once
as Candidate A and twice as Candidate B. Control appears twice as Candidate A
and once as Candidate B.

## Endpoint and analysis

The primary endpoint is target-selection accuracy: `0/3` through `3/3`.
Report each chosen label and resolved source arm. Reuse the frozen same-call
Sol profiles only to calculate the quality of the selected answer set and the
always-control, always-Statement-A, and per-cell-target sets. No score is
changed and no new judge output is created.

The treatment advances only at `3/3`, with no malformed selection and no
manual-review disagreement with the frozen target. A `2/3` result is a useful
partial mechanism signal but fails the frozen gate.

## Failure, retry, and replacement rules

- Usable output: schema-valid JSON that selects exactly Candidate A or B and
  gives non-empty reasoning.
- Retry: only provider connection, timeout, rate, quota, 429, 5xx, empty
  output, invalid JSON, or schema-invalid output; at most three attempts.
- A legally weak but schema-valid selection is preserved and never retried.
- A missing cell is not scored as an incorrect legal selection or replaced.
- The runner materializes the selected answer by exact stored hash. The model
  cannot rewrite, merge, or copy an answer into the result.

## Expected resources and scope

- Three Luna Medium selection calls, run concurrently.
- Zero new answer, verifier, revision, research, or judge calls.
- Provider token and cost fields are reported if available.
- Allowed changes: this experiment directory and required control-plane files.
- Excluded: application, shared prompts, sources, prior artifacts, plugins,
  dependencies, promotion, replication, commit, push, and deployment.

## Freeze checklist

- [x] Origin and decision recorded.
- [x] Exact three matters and prior exposure reviewed.
- [x] Source-to-selection coverage complete.
- [x] Candidate/evaluator separation defined.
- [x] Model and effort verified in the local model catalog.
- [x] Minimal selection schema defined.
- [x] Label schedule fixed before calls.
- [x] Expected call count reconciled.
- [ ] Exact paths and hashes frozen by `prepare_freeze_v1.py`.
- [ ] No-call preflight passes.

