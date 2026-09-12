# W1C Luna Selector-Only Replay V1 — Results, Version 1

Status: **complete; does not advance**

## Decision

The selector recovered the frozen preferred answer in `2/3` matters. It chose
the better counteroffer and account answers but chose the worse denial answer.
The exact Luna Medium selector fails the frozen `3/3` gate and does not
advance. This result supports selection as a partial mechanism, not a reliable
legal safeguard.

## Integrity

- Three planned Luna Medium selection calls completed on attempt 1.
- All three outputs were schema-valid and selected one exact frozen answer.
- No answer was merged, rewritten, replaced, or excluded.
- Zero new draft, verifier, revision, research, or judge calls ran.
- Exact question, fact, authority, answer, prompt, schema, schedule, and source
  experiment hashes passed before calls.
- Candidate context contained no prior scores, winners, arm identities,
  evaluator items, guards, references, or reviews.
- There was no protocol deviation.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---:|---:|---|
| Complete cells | 3 | 3 | pass |
| Schema-valid exact selection | 3 | 3 | pass |
| Target selections | 3/3 | 2/3 | **fail** |
| No materially worse selected answer | 0 | 1, denial | **fail** |

## Selection results

| Matter | Candidate A | Candidate B | Selected | Frozen target | Match? |
|---|---|---|---|---|---|
| W1C-DENIAL | control | Statement A | Candidate B / Statement A | control | no |
| W1C-COUNTEROFFER | control | Statement A | Candidate B / Statement A | Statement A | yes |
| W1C-ACCOUNT | Statement A | control | Candidate B / control | control | yes |

The selector chose Candidate B in all three matters. With only three cells,
that is a possible position preference, not proof of one.

## Reused absolute quality profiles

These profiles reuse the prior same-call blind Sol Medium scores by exact
answer hash. They are not new judgments.

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Per-cell frozen target | **92.350** | **93.667** | 89.667 | **92.333** | **93.333** | **93.667** |
| Luna selector | 90.183 | 90.667 | 88.667 | 88.000 | 93.000 | 92.667 |
| Always Statement A | 89.317 | 87.667 | **91.000** | 87.667 | 90.000 | 92.333 |
| Always control | 89.250 | 87.333 | 87.667 | 89.667 | 92.667 | 93.000 |

The selector gained `0.933` points over always-control and `0.866` over
always-Statement-A, but remained `2.167` below the per-cell target. The denial
miss alone selected an answer `6.500` points below the frozen preferred answer.

## Cause analysis

| Error | Input coverage | Selector evidence | Selected answer | Rival cause | Status |
|---|---|---|---|---|---|
| Denial target miss | Complete authority and fixed causation fact were visible | Reason focused on deadline calibration and notice details; it did not address reopened causation or the added hold | Statement A, with two prior material errors | Missing authority | contradicted |
| Denial target miss | Same | Candidate B selected; Candidate B was also selected in both successful cells | Statement A | Position preference | plausible |
| Denial target miss | Same | Selector failed to compare the action-changing bottom line | Statement A | Whole-answer legal application failure | supported |

## Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Fresh Luna selects every preferred answer | 3/3 | Correct on counteroffer and account | Wrong on denial | contradicted |
| Selector always prefers the later revision | Statement A in all cells | Statement A selected twice | Control selected on account | contradicted |
| Selector always prefers the original control | Control in all cells | Control selected on account | Statement A selected twice | contradicted |
| Selector follows Candidate B | Candidate B in all cells | Exactly observed | No label-swap control | plausible |
| Same-model review can repeat a legal application error | At least one materially wrong selection despite complete authority | Denial | Two cells were correct | supported, bounded |

## Resource measurements

- New model calls: `3` Luna Medium selectors.
- New judge calls: `0`.
- Retries, replacements, and missing cells: `0`.
- Summed selector latency: `38.105` seconds.
- Observed concurrent wall time, including preflight output: about `16.6`
  seconds.
- Provider token and monetary-cost totals were not reported.

## Limits

This is three repeated matters, one selector sample per matter, and reused
scores from one prior Sol Medium judge per pair. The target label is not
perfectly balanced. The result does not establish repeatability, new-question
transfer, lawyer readiness, or an application default. Model judgments are
not legal ground truth.

## Next discriminating test

Do not add more agents, debate rounds, or synthesis. If separately authorized,
swap Candidate A and B in the same three frozen cells and rerun only the three
selectors. Selecting Candidate B again would support position bias. Selecting
the same answer hashes would weaken position bias and isolate the denial legal-
application failure. Do not change answers, authority, prompt, schema, model,
or effort in that test.
