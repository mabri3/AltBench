# Regulation B Playbook Smoke Test Results v1

Status: complete; positive directional signal; not promotion evidence

Completed: `2026-08-16`

Protocol: `playbook-smoke-test-v1.md`

## Result

The passive playbook improved the scored Luna answer in both frozen contrasts.
The stronger signal was after examples were already present:

- B minus A, playbook added to rules: aggregate `+3.95`, legal accuracy `+4`,
  and issue coverage `+2`.
- D minus C, playbook added to rules and casebook: aggregate `+9.35`, legal
  accuracy `+8`, and issue coverage `+17`.

Neither playbook condition added a material legal error. D also satisfied the
strict smoke-test rule by recovering material checklist items that C missed,
including the outside-deadline meaning of the 90-day rule and the complete
60-day/reasonable-time non-CRA request branch. This is enough evidence to run
the repeated multi-question composition suite if the user separately
authorizes it.

This is one observation per condition. It does not prove that the playbook
caused the gains, that the gains will repeat, or that another model will behave
the same way. The exact size of the gains is also uncertain because the judge
applied one conditional checklist item inconsistently, as explained below.

## Frozen design

- Held-out combined-issue question created after the playbook freeze.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Order: B, A, D, C.
- Raw, one Answer call, `full_context`, no Workspace, no research, no plugins,
  no routing, and no stage-note carry.
- One fresh isolated run per condition; no retry or exclusion.
- Paired Staged answers were unpooled application overhead.

## Scores

| Condition | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Authority + rules | 88.05 | 92 | 82 | 88 | 87 | 93 |
| B — A + playbook | 92.00 | 96 | 84 | 94 | 92 | 96 |
| C — Authority + rules + casebook | 86.10 | 88 | 78 | 91 | 86 | 91 |
| D — C + playbook | 95.45 | 96 | 95 | 96 | 94 | 96 |

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| B minus A | +3.95 | +4 | +2 | +6 | +5 | +3 |
| D minus C | +9.35 | +8 | +17 | +5 | +8 | +5 |

The B-minus-A checklist result was positive but mixed. B described the known
consumer-report duty and most of the non-CRA procedure more completely than A,
and it avoided A's potentially misleading suggestion that remediation depended
on whether the original deadline still permitted notice. B still omitted the
offer-open clarification and the detailed Regulation B reasons-request path.

The D-minus-C result was a clearer positive signal. D added or clarified:

- That 90 days is an outside notice deadline and not an offer-hold period.
- The known consumer-report FCRA branch.
- The separate non-CRA written-request right, 60-day request period, and
  reasonable-time response duty.
- More exact timing, source separation, and immediate remediation steps.

## Direct issue audit

`Pass` means the answer stated the needed point. `Partial` means it identified
the branch but omitted a detail. `Not selected` means the answer recommended
direct reasons and therefore did not select the alternative
right-to-request-reasons procedure. This audit uses the frozen checklist and
the Sol findings; it is not independent lawyer review.

| Material issue | A | B | C | D |
| --- | --- | --- | --- | --- |
| Application despite product label | Pass | Pass | Pass | Pass |
| Completed application | Pass | Pass | Pass | Pass |
| Counteroffer and nonacceptance | Pass | Pass | Pass | Pass |
| 30-day and 90-day notice framework | Pass | Pass | Partial | Pass |
| 90 days does not keep offer open | Miss | Miss | Miss | Pass |
| Main written Regulation B content | Pass | Pass | Pass | Pass |
| Optional reasons-request procedure | Partial | Not selected | Partial | Not selected |
| Actual principal reasons | Pass | Pass | Pass | Pass |
| Known consumer-report FCRA branch | Partial | Pass | Miss | Partial |
| No score disclosure because no score used | Pass | Pass | Pass | Pass |
| Vendor status and report status unresolved | Pass | Pass | Pass | Pass |
| CRA treatment if bank data is a report | Pass | Pass | Pass | Pass |
| Non-CRA request procedure | Miss | Partial | Partial | Pass |
| FCRA does not replace Regulation B | Pass | Pass | Pass | Pass |
| Concrete product and counsel actions | Partial | Pass | Pass | Pass |

## What the playbook did and did not do

The recovered D issues correspond to explicit playbook steps:

- Module 4 separates the 90-day notice deadline from the offer period.
- Module 7 requires the known-report and uncertain-vendor branches to run
  independently.
- Modules 7 and 8 require source-status analysis and visible unresolved facts.
- Module 9 requires concrete product and counsel actions.

This supports an attention-and-execution explanation, but it does not prove
causation. The same substantive propositions were already present in the
matched rules, and most were also present in the casebook.

The playbook did not reliably force every step. B still omitted the offer-open
distinction. D also omitted the known consumer-report free-report period of 60
days. These omissions concern information present in the source packet, so
this smoke test does not identify a new source-content gap.

The judge applied the conditional Regulation B reasons-request checklist item
inconsistently. It faulted A, B, and C for incomplete alternative-procedure
details, but did not fault D even though D also recommended direct reasons and
only referred generally to the alternative procedure. Because all four answers
gave direct reasons, that alternative was not selected. This inconsistency may
inflate D's numerical advantage. It does not remove D's separate gains on the
offer-period distinction, the known-report branch, and the non-CRA request
period, but the `+9.35` value must not be treated as a stable effect size.

No Raw answer copied a foreign amount or fact from a casebook example.

## Resources

| Condition | Analyzed Raw calls | App candidate calls | Raw latency | Judge latency | Answer words | Source characters | Raw prompt characters |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 1 | 2 | 19.44 s | 49.72 s | 454 | 62,192 | 65,732 |
| B | 1 | 2 | 28.12 s | 59.50 s | 521 | 73,557 | 77,137 |
| C | 1 | 2 | 16.96 s | 42.71 s | 467 | 80,754 | 84,319 |
| D | 1 | 2 | 25.94 s | 43.46 s | 621 | 92,119 | 95,724 |

Adding the playbook added `11,405` Raw prompt characters in both contrasts. B
was 67 words longer than A and its Raw call took 8.68 seconds longer. D was 154
words longer than C and its Raw call took 8.97 seconds longer.

The Luna adapter reported no token or cost values, and the Sol runner reported
no usage values. Those values are therefore unavailable, not zero. Across the
four paired app runs, the application made eight candidate calls—four analyzed
Raw calls and four unpooled Staged calls—and four judge calls.

## Verification

- `4/4` Raw answers completed and `4/4` paired Sol evaluations completed.
- No run failed, retried, or was excluded.
- No source failure, Raw diagnostic, visible JSON wrapper, or judge error
  occurred.
- All conditions used the frozen Luna model, Sol judge, question, prompts,
  temporary Harness, authority hashes, and expected source packet.
- The two authority hashes were identical across all four runs.
- Run History contains four exact single-trial setup groups.
- The saved Harness remains unchanged at
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- The calls ran under the protocol's frozen application revision
  `b49db72445d793a61c09d324cdd1348f7c2c4c6d` with the existing dirty
  worktree. After all four calls completed, another local process advanced the
  repository HEAD to `a37cfefef91a39270017b24256004f1593546d25`; this did not
  alter the frozen run snapshots or trigger a rerun.

## Run IDs

| Condition | Run ID | Setup ID |
| --- | --- | --- |
| A | `c3d281ba0d30401b8c85ed5f23be2949` | `a556c64ff90e` |
| B | `39014dd876344531b017a1cf1fce9e8e` | `d5652d33b9e2` |
| C | `c114dc17cbbc4d66abe9a54982cd2e2f` | `d27ec655ca67` |
| D | `dddd5d449502422c980a79289114366a` | `9b910d89dd22` |

## Decision

The smoke test supports proceeding to a separately authorized repeated
multi-question A/B/C/D suite. Keep the playbook unchanged for that test so the
larger experiment measures the artifact that produced this signal. Include
close-match, changed-boundary, combined-issue, and out-of-scope held-out
questions. Use repetitions and more than one candidate model before considering
promotion.

Do not enable the playbook by default. Do not add Workspace, routing, research,
or an enforced worksheet to the content-format test.
