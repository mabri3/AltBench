# Luna four-question full-clean-context JIT prompt accuracy loop — Results, Version 1

Status: **complete; stop rule met at iteration 17**

## Decision

Stop at iteration 17. JIT branch-map prompt v24 is the observed quality leader
and the first configuration for which all four legal-accuracy scores are
strictly greater than `95` in one iteration. The fixed revision prompt remained
v19. This is a prompt-loop result, not evidence of repeatability, unseen-matter
transfer, cross-model transfer, or an application default.

## Winning scores

| Question | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| W1C-DENIAL | 96.050 | 96 | 98 | 93 | 97 | 96 |
| W1C-COUNTEROFFER | 93.000 | 96 | 88 | 92 | 96 | 94 |
| RB-02 | 98.250 | 98 | 100 | 98 | 99 | 94 |
| FCRA-AN-01 | 97.350 | 98 | 96 | 98 | 97 | 98 |
| **Mean** | **96.163** | **97.00** | **95.50** | **95.25** | **97.25** | **95.50** |

## Every completed iteration

The table reports the mean of the four question scores. Exact question-level
dimensions for every loop are preserved in `iteration-summary-v1.jsonl` and
each iteration's `analysis-v1.json`.

| Iteration | Map | Parent | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication | Minimum accuracy | Pass? |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | v8 | — | 95.513 | 95.25 | 97.25 | 94.75 | 95.00 | 94.25 | 89 | No |
| 2 | v9 | 1 | 91.512 | 88.75 | 94.25 | 93.75 | 88.00 | 93.75 | 72 | No |
| 3 | v10 | 1 | 90.362 | 87.00 | 94.50 | 91.50 | 87.25 | 92.50 | 76 | No |
| 4 | v11 | 1 | 93.825 | 92.50 | 94.50 | 95.50 | 92.00 | 95.50 | 82 | No |
| 5 | v12 | 1 | 96.063 | 95.50 | 97.50 | 96.75 | 94.25 | 95.50 | 90 | No |
| 6 | v13 | 5 | 89.638 | 87.00 | 89.50 | 92.25 | 89.25 | 93.25 | 62 | No |
| 7 | v14 | 5 | 93.313 | 92.25 | 96.00 | 90.75 | 93.75 | 94.25 | 78 | No |
| 8 | v15 | 5 | 92.838 | 90.00 | 93.75 | 92.00 | 96.50 | 95.25 | 66 | No |
| 9 | v16 | 5 | 91.838 | 90.00 | 93.25 | 94.50 | 87.50 | 95.00 | 74 | No |
| 10 | v17 | 5 | 95.112 | 94.25 | 97.25 | 96.00 | 91.50 | 96.00 | 88 | No |
| 11 | v18 | 5 | 93.425 | 92.00 | 95.00 | 92.50 | 94.50 | 94.00 | 84 | No |
| 12 | v19 | 5 | 96.000 | 95.75 | 96.50 | 96.50 | 95.00 | 96.00 | 94 | No |
| 13 | v20 | 5 | 94.788 | 93.75 | 96.25 | 96.00 | 92.50 | 95.25 | 84 | No |
| 14 | v21 | 12 | 93.388 | 91.00 | 95.25 | 93.25 | 93.50 | 96.00 | 76 | No |
| 15 | v22 | 14 | 92.050 | 90.00 | 92.50 | 92.50 | 93.00 | 94.75 | 67 | No |
| 16 | v23 | 15 | 88.463 | 86.25 | 89.25 | 88.75 | 89.00 | 91.75 | 55 | No |
| 17 | v24 | 5 | **96.163** | **97.00** | **95.50** | **95.25** | **97.25** | **95.50** | **96** | **Yes** |

## Paired diagnostic contrast

Iteration 17 used iteration 5's leading v12 prompt as its parent. It added one
general operation: for every enumerated legal definition, copy each supplied
alternative and its exact locator into a separate branch before application.

| Question | Aggregate delta | Accuracy delta |
|---|---:|---:|
| W1C-DENIAL | +0.800 | +1 |
| W1C-COUNTEROFFER | +0.900 | +6 |
| RB-02 | +0.350 | 0 |
| FCRA-AN-01 | -1.650 | -1 |
| **Mean** | **+0.100** | **+1.50** |

The important change was not a large mean gain. It was removal of the low
counteroffer tail while preserving accuracy above 95 on the other matters.
Because each prompt has one fresh model sample and one fresh judge sample,
these deltas are diagnostic and do not isolate prompt effect from sampling
variation.

## Cause analysis

The repeated counteroffer loss began in branch selection. Luna often omitted
or failed to apply the independent consumer-interest definition at 15 U.S.C.
§ 1681a(k)(1)(B)(iv). It then let the Regulation B accepted-counteroffer result
or the Regulation V notice path weaken the independent FCRA section 615(a)
duty. Full authority was present, so missing source text was not the cause.

Prompt v24 made the branch-construction operation concrete. The winning map
created and applied the `(B)(iv)` branch. The fixed revision then preserved it
in the final answer. The counteroffer answer correctly states that Regulation
B does not control the separate FCRA test, requires the section 615(a) notice,
and requires the Regulation V notice before consummation unless a compliant
section 615(a) notice supplies the specific regulatory exception.

## Required items, guards, and errors

- Winning required items: 25 correct and 5 partial.
- Winning critical guards: 14 passed and 0 breached.
- Sol-reported material legal errors: 0.
- Manual-review fatal errors: 0.
- Manual judge correction: the FCRA-only answer states the correct legal test
  but cites `§ 1681a(k)(1)(A)(iv)` instead of `(B)(iv)`. Sol missed this
  locator defect. It is a traceability error, not a wrong result.

Remaining gaps are narrow. Counteroffer coverage omitted the Regulation V
60-day phrase, the factual reason the specific-terms exception fails, and the
comparison-population record. Other answers had small release-control or
record-detail omissions.

## Integrity and resources

- 17 iterations completed 68 maps, 68 revisions, and 68 judgments.
- All 204 model calls produced usable output on attempt 1.
- No score retry or replacement occurred.
- Iteration 8 had one host-display detachment. The original calls completed;
  the diagnostic rerun made no model call and changed no output.
- Candidate wrapper latency totaled 6,207.9 seconds across map and revision
  calls; judge wrapper latency totaled 2,949.7 seconds. Calls ran in parallel
  waves, so these totals are not wall-clock elapsed time.
- Provider token and monetary-cost data were unavailable.
- Winning map prompt: `prompts/jit-branch-map-v24.md`, SHA-256
  `9553c142c0b468a837b7d1b8953bfa02d401d6143fa77e35be9f20230ee1a2b5`.
- Fixed revision prompt: `prompts/jit-branch-map-revision-v19.md`, SHA-256
  `22426b6e23899f93e22ac91ee5689028f43a237bf568a2e1e208580af573d594`.

## Limits and next step

The same four previously tested matters drove adaptive prompt selection. One
sample per prompt is not a stability test, and the counteroffer aggregate still
has coverage headroom. Do not add another rule under this stopped protocol.
Before promotion, freeze v24/v19 and run repeated samples on unseen matched
matters and at least one second candidate model. Keep full-clean and curated
context as separate experiment variables.
