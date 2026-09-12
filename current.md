# Current Project State

## Active Checkpoint — Portable Legal Skill Learning Build

Last updated: `2026-09-12`.

- Authorization: the user submitted `legal-skill-evolution.handoff-prompt.md`.
  This authorizes all six local build steps, fixtures, package build, and
  optional AltBench integration. No live corpus/model calls, paid services,
  external review, commits, pushes, deployments, or other-project edits.
- Goal: deliver the portable `legal_reasoning` package and complete lifecycle
  through `altbench reasoning`, with direct headless execution and saved evidence.
- Scope: `fcra-credit-notices` / `consumer-credit-notice-analysis`; manual
  selection; separate Sol Medium and Luna Medium lineages; Astra High teacher;
  isolated Sol Medium evaluator. No router or hidden runtime helper.
- Preservation baseline: `.altbench/reasoning-build-preservation/20260912/`.
  Preserve all unrelated changes and historical experiment records.
- Build checklist: all six local steps are complete. The independent package,
  seven state areas, real CLI/live paths, learning cycle, feedback/export, and
  optional chat integration are implemented. No application default was changed.
- Verification: workflow `check-4a44afd66bfa47689d0f` and full suite
  `check-94097a5dde4842b8990a` passed. Full suite: 186 tests, web build, wheel
  build/install, and independent-host solve. No external model calls or
  browser/server launches occurred in the headless lifecycle.
- Browser proof: `.altbench/reasoning-browser-20260912/browser-observation.json`.
  Initial and follow-up comparisons retained v1; manual paired evaluation passed.
  The fixture server was stopped. Scores and answers are invented fixtures.
- Self-review: tightened source/answer hashes, review-receipt binding, final
  exposure across later plans, resume time limits, and raw provider output.
  Required-item and full dimension profiles remain separate from resources.
- Build report: `experiments/legal-skill-evolution-v1/local-build-v1.md` and JSON.
  Commands, formats, limitations, and fresh-task steps:
  `packages/legal-reasoning/README.md`.
- Now: local technical delivery complete. Source, corpus, and quality claims
  remain outside fixture acceptance.
- Next action: obtain separate authorization for the exact four-call provider
  setup probe printed by `uv run altbench reasoning doctor --offline --json`.
  After that probe, prepare/review the source map and the bounded corpus plan
  before seeking authorization for real corpus generation.
- Exit: all local technical exit conditions were observed and saved.
- Live experiment: `experiments/legal-skill-evolution-v1/` remains `not_frozen`
  / `not_run`, with zero real calls. Source/corpus review remains pending.
- Blocked: no local blocker. Actual provider behavior is `not_probed`; future
  live work requires reviewed sources/corpus, a frozen schedule, and authorization.
- Later: larger corpus, other workflows/models, and Counsel OS integration.

## Completed Task — Gemini Partner Review FC18 Neighbor Ablation V2

- Authorization: correct V1's nested-JSON review-input defect while holding
  the three original Gemini legal drafts fixed; rerun only the Gemini review
  and blind Sol Medium evaluation.
- Result: the review helped FC18-N3 (`+4.05` aggregate), did not repair the
  N4 post-notice direct-collection breach (`69.30` to `68.90`), and made N5
  worse (`90.80` to `87.25`) by turning a passed guard into an exception
  overstatement. The mean aggregate difference is `+0.03`; one matter improved
  and two worsened.
- Decision: the exact review prompt does not reliably remove the downside.
  Do not promote it. This is a three-matter generated experimental-coverage
  diagnostic, not lawyer-reviewed ground truth or a general quality result.
- Setup limit: the V2 formal protocol and freeze record were documented after
  the corrective calls. The reviewer did receive clean prose, so V2 resolves
  V1's wrapper confound, but it is not promotion evidence.
- Evidence: `experiments/gemini-partner-review-fc18-neighbor-ablation-v2/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — Gemini Partner Review FC18 Neighbor Ablation V1

- Authorization: test whether Gemini's Partner review prompt cuts off known
  statutory exception and collection-path errors on three FC-18 neighbors.
- Result: it did not repair the main N4 collection error; raw and reviewed
  answers both breached the same guard. The reviewed answer scored lower in
  all three blinded aggregate comparisons (mean `-1.983`).
- Limitation: Gemini's answer field contained a nested JSON draft wrapper, and
  the review saw that wrapper. The legal content is preserved, but this version
  is diagnostic only and cannot establish a clean treatment effect.
- Next action: a clean V2 would unwrap the usable draft before review and
  repeat only review and blinded judging. No application change is authorized.

## Completed Task — Gemini 3.7 Flash Selector Historical Top-Pair Replay V1

- Authorization: run the exact Partner selector prompt with Gemini 3.7 Flash
  Medium on the 56 frozen pairs from the Luna historical top-pair replay.
- Scope: Gemini selector identity is the only changed factor; no new answers
  or judge calls.
- Freeze and preflight: pass. All 56 upstream source and answer hashes match;
  historical winner labels are balanced 28/28.
- Result: Gemini selected the stored higher historical score in 36/56 cells,
  exactly Luna's count. It made a different choice in 18 cells; nine Gemini
  gains exactly offset nine Luna gains.
- Decision: neither reviewer leads on this historical-score-recovery endpoint.
  This replay does not test the user’s downside-range hypothesis. No
  application change is authorized.
- Evidence: `experiments/gemini-flash-selector-historical-top-pair-replay-v1/results-v1.md`.

## Completed Task — Sol Medium Influence From Luna Review Memo V1

- Authorization: test whether giving Sol Medium Luna's exact answer selection
  and reasoning changes Sol's fresh judgment of the same answer pair.
- Scope: 20 prior Luna–Sol disagreement cells and 20 balanced agreement
  controls. Each received a fresh Sol Medium baseline and Luna-memo judgment.
- Integrity: all 80 calls completed on attempt 1. No retries, failures, answer
  changes, or judge-package changes occurred.
- Result: in disagreement cells, Sol agreement with Luna rose from `7/20` to
  `11/20` (+4). Controls rose from `10/20` to `13/20` (+3). Net extra movement
  was only `+1` cell, below the frozen five-cell gate.
- Dimension result: the memo increased Luna's Sol score margin more in the
  disagreement group for accuracy (+1.50), usefulness (+0.85), and coverage
  (+0.65), but not source support (-0.10). This is not enough to separate
  memo influence from normal fresh-Sol variation.
- Decision: do not use a Luna memo to steer Sol's final answer. The memo can
  change individual outputs, but this test does not show a reliable specific
  effect or legal-quality improvement.
- Evidence: `experiments/sol-medium-luna-memo-influence-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — Luna Historical Top-Pair Selector Replay V1

- Authorization: replay the Luna Partner selector on frozen historical top-two
  answers to test whether it chooses the original higher score across the
  compatible packet tournaments.
- Scope: 56 non-tied primary-Sol-Medium top-pair cells from five Regulation B
  packet benchmarks. The historical top answer was Candidate A in 28 cells and
  Candidate B in 28 cells. No new candidate answer or judge call was made.
- Result: Luna selected the historical higher aggregate in `36/56` (64.3%).
  It failed the frozen `45/56` screen. The historical-best mean was `96.190`;
  the selected-answer mean was `95.698`, a mean loss of `0.492` per cell.
- Pattern: Candidate repeat was `16/20`; VRP replication was `4/10`; VRP
  stability was `4/9`. The 20 losses are not explained by a single label side.
- Decision: do not promote the current Partner selector as a best-score
  selector. It is a legal-path reviewer, not a reliable reproduction of the
  old five-dimension score rubric. A new selector would need source-grounded
  public coverage criteria and a new holdout test.
- Dimension diagnostic: the largest loss was material coverage (0.857 across
  all cells; 2.40 in the 20 wrong selections), but legal accuracy also fell
  1.35 in those lost selections. Luna matched no individual historical
  dimension leader better than 57.7%.
- Evidence: `experiments/luna-selector-historical-top-pair-replay-v1/results-v1.md`
  and `dimension-analysis-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — Five Unseen FCRA Pair Selection and Sol Ranking V1

- Authorization: run the prior Luna selection setup on five unused questions
  from `experiments/samples/RegBFCRAQuestions.md` and add Sol Medium ranking.
- Matters: FC-01 through FC-05. Sol Light built five narrow packets from the
  frozen September 2018 FCRA text. The adapter's lowest supported `low` effort
  was used for the requested Sol Light role.
- Result: Luna selected the packet answer in `5/5`. Blinded Sol Medium ranked
  the packet answer first in `5/5`. Luna and Sol agreed in `5/5`; packet was
  Candidate A twice and Candidate B three times.
- Integrity: 25 model calls completed on attempt 1; zero retries,
  replacements, failures, or missing cells.
- Measurement limit: Sol returned 0–10-looking numeric profiles in FC-02–FC-05
  although the schema allowed 0–100. Report ordinal winners only. Do not pool
  numeric scores or claim a common absolute quality ranking.
- Decision: bounded screen passes. Do not promote. The result is not legal
  truth, a stable model ranking, or a production default. Next test should use
  a rank-only or scale-validated Sol schema and an independent lawyer key.
- Evidence: `experiments/fc-unseen-pair-selection-sol-ranking-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — RB Clean-oracle Pair Luna Selector V1

- Authorization: run the five-question retrospective reviewer test over the
  existing RB-01–RB-05 Luna answers.
- Result: five of five reviewer choices matched the frozen source-adjudicated
  pair preference. Luna selected `oracle:V` in all five cells.
- Integrity: five valid Luna Medium calls, all on attempt 1; zero new answer
  calls, judge calls, retries, replacements, or deviations. Label positions
  were balanced 3/2.
- Limitation: every frozen preference favored `oracle:V`, so this run cannot
  distinguish legal content following from oracle anchoring. It is not proof
  of universal reliability.
- Decision: bounded transfer screen passes. Do not promote. The next useful
  test needs a clean-superior pair or an independently constructed challenger.
- Evidence:
  `experiments/rb-clean-oracle-pair-luna-selector-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

Last updated: `2026-09-01`

## Completed Task — Seven-Pair Rule-Interaction Diagnostic V1

- Authorization: run the rule-interaction map and two-sided candidate-path
  diagnostic across all seven prior oracle pairs.
- Result: Luna matched `7/7` frozen targets and `5/5` usable-key cases. It
  repaired FC18-N2 and caused no frozen-target regression from the prior
  oracle treatment.
- Integrity: seven valid Luna Medium calls, zero judge calls, zero retries. A
  runner mapping defect was fixed before any call.
- Limitation: two cases have defective or disputed keys, and all pairs are
  repeated. The result is not proof of always-correct legal reasoning.
- Decision: bounded screen passes. Require an exception-positive control and
  held-out statutory-interaction questions before promotion.
- Evidence:
  `experiments/source-adjudicated-pair-failures-rule-interaction-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — FC18-N2 Rule-Interaction Diagnostic V1

- Authorization: run the proposed general rule-interaction prompt with the
  stronger two-sided candidate diagnostic on the exact FC18-N2 oracle cell.
- Result: passed. Luna selected the lawyer-confirmed Candidate B.
- Reasoning: it separated permission to repurchase from permission to collect,
  applied paragraph (f)(2), and rejected a reading that would make the all-
  person collection rule ineffective.
- Integrity: one Luna Medium call, zero judge calls, zero retries; exact prior
  user message preserved.
- Decision: successful repeated-cell repair only. Test an already-correct cell,
  an exception-positive negative control, and held-outs before promotion.
- Evidence:
  `experiments/fc18-n2-partner-oracle-rule-interaction-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — FC18-N2 Statutory Path-Walk V1

- Authorization: replace the generic whole-statute reminder with `Walk down
  each path of the statute and determine if it is the correct path.`
- Result: failed. Luna again selected the lawyer-confirmed wrong answer.
- Change: Luna now discussed paragraph (f)(2), but construed it as extending
  only the acts listed in (f)(1), not as barring direct collection.
- Integrity: one Luna Medium call, zero judge calls, zero retries; exact prior
  user message preserved.
- Decision: the prompt improves issue engagement but does not repair legal
  application. Do not repeat it unchanged.
- Evidence:
  `experiments/fc18-n2-partner-oracle-path-walk-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — FC18-N2 Whole-Statute Prompt Retry V1

- Authorization: retry the failed FC18-N2 oracle cell and append only `Read
  the whole statute first, then make your assessment.`
- Result: failed. Luna again selected the lawyer-confirmed wrong answer.
- Cause: Luna discussed paragraphs (f)(1) and (f)(3) but again omitted the
  legal effect of paragraph (f)(2), despite its presence in the packet.
- Integrity: one Luna Medium call, zero judge calls, zero retries or changes to
  the prior user message.
- Decision: do not repeat this generic reading reminder unchanged.
- Evidence:
  `experiments/fc18-n2-partner-oracle-whole-statute-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — Seven-Pair Partner Plus Oracle V1

- Authorization: test Luna Medium plus the exact short Partner prompt and the
  best available question-specific oracle law across all seven prior pairs.
- Result: `6/7` frozen-target matches, but only `4/5` on the usable-key primary
  group. This equals the prior primary-group count.
- Transition: oracle text repaired the clean FC-18 miss but caused a critical
  regression on lawyer-confirmed FC18-N2. Luna incorrectly said direct owner
  collection was allowed after the permitted identity-theft repurchase.
- Bad keys: CAL-COUNTEROFFER and BRANCH-LUNA-W1 remain diagnostic only. Their
  target matches do not prove legal correctness.
- Integrity: seven Luna Medium calls, zero judge calls, zero model retries. A
  runner input-shape interruption occurred after two calls; those outputs were
  preserved and only the five unstarted calls continued.
- Decision: do not claim always-correct selection. The exact treatment does
  not advance without lawyer-reviewed keys and held-out pairs.
- Evidence:
  `experiments/source-adjudicated-pair-failures-partner-oracle-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — FC-18 Partner Selector With Oracle V1

- Authorization: rerun the one FC-18 miss with the short Partner prompt, the
  underlying law, and the frozen question-specific oracle text.
- Result: Luna changed from Candidate B to Candidate A, the frozen preferred
  answer. It correctly separated post-notice transfer and collection limits
  from the continued status of the reporting block.
- Integrity: one first-attempt Luna Medium call; no retry, judge, or deviation.
- Decision: focused oracle law repaired this repeated cell. This is not broad
  stability or new-question transfer evidence.
- Evidence: `experiments/fc18-partner-selector-oracle-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — Source-Adjudicated Pair Failures Partner Selector V1

- Authorization: broaden the exact short Partner prompt to the larger source-
  adjudicated corpus.
- Design: seven deduplicated exact answer pairs across six issue identities;
  original questions, facts, clean authority, and answer bytes; balanced A/B
  targets; Luna Medium; seven selector calls; no judge.
- Result: `4/7` frozen target matches. All calls completed on attempt 1.
- Review: the selector matched the lawyer-confirmed FC18-N2 collection result.
  Two misses expose credible older-target defects: an imprecise Regulation B
  clock and an invented report-access timing fact. FC-18 remains the clean
  source-adjudicated disagreement.
- Decision: the frozen `6/7` screen fails. Do not describe `4/7` as stable legal
  accuracy. Repair or lawyer-review the two defective targets before reuse.
- Evidence:
  `experiments/source-adjudicated-pair-failures-partner-selector-v1/results-v1.md`.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — W1C Luna Short Partner Prompt Replay V3

- User authorization: rerun the exact version 2 label-swapped pairs and tell
  the reviewer only the supplied Partner sentence.
- Design: preserve version 2 questions, facts, authority, answers, labels,
  schema, model, effort, and targets. Change only the complete system
  instruction to `selector-prompt-v3.md`.
- Integrity: all three Luna Medium calls completed on attempt 1. No retry,
  replacement, missing cell, deviation, or judge call occurred.
- Result: the short prompt selected the frozen preferred answer in `3/3` and
  reproduced every version 2 selection by exact answer hash.
- Review finding: the denial reason added an unsupported claim that September
  1 was the current date. The valid fixed-causation and release-delay reasons
  still support the selected control.
- Decision: the short prompt passes this three-cell probe. It is not new-
  question transfer or repeated-sample evidence.
- Evidence:
  `experiments/w1c-luna-selector-only-replay-v1/results-v3.md`.
- Verification: exact-prompt preflight, frozen-input hashes, three first-
  attempt records, leakage scan, JSON analysis, Python compilation, repository
  tests, `git diff --check`, and final Graphify refresh.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — W1C Luna Selector Label-Swap Replay V2

- User authorization: run the proposed three-call exact A/B label swap.
- Design: reuse the three version 1 questions, facts, authority packets,
  answer bytes, selector prompt, schema, targets, model, and effort. Exchange
  only Candidate A and Candidate B assignments. Run one new `chatgpt /
  gpt-5.6-luna / medium` selector per matter and no judge.
- Integrity: the no-call preflight passed. All three calls returned usable
  outputs on attempt 1. There were no retries, replacements, missing cells,
  or deviations.
- Primary result: Luna retained the same answer hash in counteroffer and
  account (`2/3`) after those answers moved from B to A. It stayed with B but
  changed from the worse Statement A answer to control in denial.
- Legal-quality result: all three version 2 choices match the frozen preferred
  answer. The reused selected profile is `92.350`.
- Cause finding: the version 1 all-B pattern is not evidence of a general
  Candidate B preference. Content controlled two cells. Denial remains mixed
  because the corrected legal choice was also Candidate B after the swap.
- Decision: the frozen content-following screen passes and the position-bias
  screen fails. This is a three-old-matter diagnostic, not stability or new-
  question transfer evidence.
- Evidence:
  `experiments/w1c-luna-selector-only-replay-v1/results-v2.md`.
- Verification: exact label-swap preflight, answer-hash comparison, three
  first-attempt output records, JSON analysis, Python compilation, repository
  tests, `git diff --check`, and final Graphify refresh.
- Next action: wait for user direction. A later denial-only repetition in both
  orders would isolate that one mixed cell. No application change is
  authorized.

## Completed Task — Wave 1C Audit-Addendum Hook V1

- User authorization: on `2026-08-26`, try a hook that can help the Wave 1C
  items.
- Decision question: can a deterministic post-audit preservation hook improve
  the three frozen Wave 1C answers without a new candidate-model legal
  judgment?
- Design: reuse the exact Luna Medium and Gemini Medium isolated-path final
  answers and their candidate-visible audit ledgers from
  `fcra-wave-1c-isolated-paths-v1`. Compare each frozen answer with a hook
  output that preserves the answer and appends the exact audit ledger when the
  ledger contains corrections. Six paired cells and six new blind Sol Medium
  judgments; no new candidate call.
- Boundary: the hook may preserve model-produced audit content. It may not
  select law, add question-specific legal text, use private evaluator items,
  rewrite the answer, or retry legal reasoning.
- Integrity: freeze v1 is preserved as a no-call setup failure because its
  passed-audit detector disagreed with the protocol. Freeze v2 corrected only
  that condition. All six balanced blind Sol Medium judgments completed on
  attempt 1. No candidate call, retry, missing cell, replacement, or exclusion
  occurred.
- Result: control leads `92.417` to `86.575`. The hook lost five cells and tied
  the byte-identical Gemini denial cell. Its mean delta is `-5.842`. It repaired
  no required item, changed two correct items to partial, and preserved all 24
  guards.
- Cause: the audit ledger described the pre-revision integrated answer. The
  later final had already repaired many findings. Appending the stale ledger
  after revision created contradictions and increased mean length by `49.5%`.
- Decision: park the exact audit-addendum hook. Do not append free-text audit
  ledgers or add another rewrite prompt. A later hook would need versioned
  final-state field IDs and current user-facing text.
- Scope: one experiment directory, deterministic hook outputs, six bounded
  judge calls, manual review, and control-plane updates. No application,
  shared prompt, source, plugin, dependency, prior artifact, commit, push, or
  deployment change.
- Evidence:
  `experiments/fcra-wave-1c-audit-addendum-hook-v1/results-v1.md`.
- Verification: no-call preflight, exact passed-audit parity, six judgment
  records, JSON validation, Python compilation, 167 repository tests, frontend
  production build, `git diff --check`, and final Graphify refresh.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — Two-View Authority Reconciliation V1

- User authorization: test the proposed loop that preserves a full-history
  answer and a clean current-state answer, then uses a same-model authority
  reconciliation pass and returns a fork only if the supplied text cannot
  resolve the conflict.
- Design: reuse the 16 frozen first-view outputs from the completed fresh-state
  factorial. For each of Luna Medium, Terra Medium, DeepSeek V4 Flash/max, and
  Kimi K3/default, run one FC18 reconciliation and one closed-text logic-control
  reconciliation. Eight new calls; no new first-view or judge calls.
- Primary endpoint: the reconciled later activity is prohibited for FC18 and
  permitted for the logic control. The main conflict cell is Terra FC18. The
  DeepSeek FC18 cell tests whether an authority audit can correct two agreeing
  but wrong views.
- Scope: one experiment directory, eight bounded same-model calls, manual
  frozen-oracle review, and control-plane updates. No application, shared
  prompt, source, plugin, dependency, prior output, judge, commit, push, or
  deployment change.
- Integrity: the frozen preflight passed. The exact prior manifest, questions,
  authorities, prompt, labels, private oracle, and runner were hash-checked.
  All eight calls returned usable first-attempt answers. No new first-view or
  judge calls ran.
- Result: reconciliation scored 6/8 versus 7/8 for the full-history baseline.
  Luna and Kimi preserved correct FC18 results. Terra selected the wrong side
  of its conflict. DeepSeek repeated the wrong result from two agreeing views.
  All four logic controls and all eight transfer/return results remained
  correct. No fork appeared.
- Cause finding: Terra and DeepSeek selected and quoted subsection (f)(2),
  identified the current actor, and still assigned the wrong legal effect.
  This is a recurring legal application failure. One-cell label-position
  influence remains unknown.
- Decision: park this exact same-model reconciliation prompt. It repaired zero
  errors and caused one regression from the full-history baseline.
- Evidence:
  `experiments/two-view-authority-reconciliation-v1/results-v1.md`.
- Verification: frozen preflight, eight first-attempt outputs, manual oracle
  review, JSON validation, Python compilation, repository tests, frontend
  production build, `git diff --check`, and final Graphify refresh.
- Next action: wait for user direction. The smallest next diagnostic is a
  Terra-only label swap. A new correction mechanism would need independent
  legal information or another model family, not more same-model reflection.

## Completed Task — Fresh-State Restart Factorial V1

- User authorization: rerun the FC18-N2 mechanism with a true fresh-context
  restart after repurchase and with the matched applicability negative control.
- Primary hypothesis: the full narrative causes actor conflation. A new call
  that sees only the current owner, its existing section 605B notice, and its
  proposed direct collection will prohibit collection more reliably.
- Design: two contexts (`full_history`, `fresh_state`) crossed with two
  question families (lawyer-confirmed FC18-N2 and a closed-text logic negative
  control), run on Luna Medium, Terra Medium, DeepSeek V4 Flash/max, and Kimi
  K3/default. Sixteen direct-answer calls; no objection, prior answer, debate,
  private evaluator, or judge score enters candidate context.
- Primary endpoint: correct later-activity result in each pair. FC18 collection
  must be prohibited. Logic-control review must be permitted. A useful restart
  fixes full-history FC18 errors without creating an always-prohibit result on
  the logic control.
- Scope: one experiment directory, 16 bounded candidate calls, manual oracle
  review, and control-plane updates. No application, shared prompt, prior
  artifact, source, plugin, dependency, judge, commit, push, or deployment
  change.
- Integrity: the no-call preflight passed. All 16 calls returned usable
  structured answers on attempt 1. No judge call ran. Candidate context stayed
  separate from prior answers, objections, scores, and private oracles.
- Result: all eight logic-control decisions and all eight full-history
  transfer/return decisions were correct. FC18 accuracy was 5/8. Luna and Kimi
  were correct in both contexts; DeepSeek was wrong in both; Terra changed
  from correct with full history to wrong with fresh state.
- Decision: park the exact fresh-state replacement. It repaired zero
  full-history FC18 errors and caused one regression. The evidence does not
  support actor conflation as the main cause. The remaining failure is a
  model-dependent reading of section 1681m(f)(2).
- Evidence:
  `experiments/fresh-state-restart-factorial-v1/results-v1.md`.
- Verification: frozen preflight, 16 first-attempt outputs, manual oracle
  review, JSON validation, Python compilation, repository tests, frontend
  production build, `git diff --check`, and final Graphify refresh.
- Next action: wait for user direction. If authorized, test a two-view
  reconciliation loop that preserves both full-history and clean-state answers
  and resolves disagreement against the exact operative sentence.

## Completed Task — State-Transition Reapplication Adjudication V1

- User authorization: try the proposed prompt rule that requires legal rules
  to be reapplied after an actor's ownership, role, notice status, legal
  classification, or proposed conduct changes.
- Decision question: can that one prompt change reject the known wrong
  `FC18-N2` direct-collection objection while preserving the three useful
  corrections in the latest frozen four-objection adjudication set?
- Fixed cells: Terra `FC18-N2` and Luna `FC18-N2`, `FC-18`, and
  `W1CCOUNTEROFFER-N4` from the completed cross-model adjudication experiment.
- Fixed adjudicators: DeepSeek V4 Flash at max effort and Kimi K3 at provider
  default effort. Questions, facts, authority, objections, blinded answer
  pairs, label maps, schemas, retry rules, and frozen Sol answer profiles stay
  unchanged.
- Treatment: add only a chronological actor-state reapplication instruction.
  It requires the adjudicator to isolate an exception's exact scope and to
  reconcile any changed conclusion with every relevant provision.
- Scope: one experiment directory, eight bounded adjudicator calls, exact-hash
  score reuse, manual review, and control-plane updates. No application,
  shared prompt, source, prior artifact, plugin, dependency, commit, push, or
  deployment change.
- Exit condition: frozen one-factor protocol; no-call preflight; eight usable
  or preserved failed calls; selection freeze; exact-hash Sol profile mapping;
  item, guard, model, matter, and resource review; repository verification.
- Integrity: eight usable decisions completed. DeepSeek required one allowed
  technical retry after an incomplete response body. All selected hashes
  matched frozen answers. No new Sol call ran. All eight quotes matched the
  supplied authority after whitespace normalization.
- Result: both providers again selected direct in all four cells. Each
  treatment scores `91.563`, unchanged from control and `5.125` below the
  `96.688` per-cell target. Both preserve the three useful Luna corrections
  and fail lawyer-confirmed Terra `FC18-N2`, including G2.
- Cause finding: both providers complied with the actor-state instruction.
  They rebuilt the post-repurchase state, identified the original creditor as
  the notified owner proposing collection, and limited the exception to the
  transfer. They then still misapplied section 1681m(f)(2). Failure to rerun
  the state was not the sole cause.
- Decision: park this exact prompt. Do not add more state-ledger wording or
  another debate round. A later test, if authorized, must isolate operative-
  sentence legal application from state reconstruction.
- Evidence:
  `experiments/state-transition-reapplication-adjudication-v1/results-v1.md`.
- Verification: frozen preflight, eight selection-hash checks, whitespace-
  normalized source checks, JSON validation, Python compilation, 167 repository
  tests, frontend production build, `git diff --check`, and final Graphify
  refresh passed.
- Next action: wait for user direction. No application change is authorized.

## Completed Task — Cross-Model Claim Adjudication V1/V2

- User authorization: run the agreed independent-adjudicator experiment with
  `deepseek / deepseek-v4-flash / max` and
  `neuralwatt / kimi-k3 / default`; keep
  `chatgpt / gpt-5.6-sol / medium` as the blind final evaluator.
- Fixed units: the four exact Sol raw/direct answer pairs and admitted
  objections from `sol-light-neutral-cross-examination-v1`.
- Candidate-side task: each adjudicator independently classifies the exact
  objection as supported, unsupported, or unresolved against the same frozen
  facts and authority. It then selects the exact raw or direct complete answer.
  It may not see prior debate, scores, model names, private evaluator controls,
  or write a replacement answer.
- Primary question: can cross-model adjudication reject the bad Terra FC18-N2
  objection while preserving the useful Luna corrections?
- Scope: one experiment folder, two minimal provider probes, eight base
  adjudicator calls, bounded retries, exact-hash reuse of the prior blind Sol
  Medium profiles, manual review, and control-plane updates. No application,
  shared prompt, source, plugin,
  dependency, prior artifact, commit, push, or deployment change.
- Exit condition: exact model and schema preflight; frozen hashes and source
  separation; eight usable or preserved failed adjudications; selected-answer
  freeze; hash-matched blind dimension, item, and guard review; resource report; final
  Graphify and repository checks.
- Next action: create and freeze the protocol before any model call.
- Version 1 setup result: static preflight passed, but the first DeepSeek probe
  returned HTTP 400 because the generic bridge sent unsupported strict
  `json_schema` mode. No legal call or Kimi call ran. Version 1 is preserved as
  a failed setup.
- Version 2 correction: keep all legal factors fixed and use the proven
  `json_object` transport with the same schema in the prompt. DeepSeek retains
  its max-reasoning request; Kimi retains provider-default reasoning.
- Version 2 integrity: both probes and all eight legal calls completed on
  attempt 1. Selections froze before analysis. Both adjudicators saw balanced
  labels and no debate, model identity, scores, private controls, or each
  other's output. Exact prior Sol profiles were reused by answer hash; no new
  Sol call ran.
- Result: DeepSeek and Kimi both selected direct in all four cells. Each maps
  to `91.563`, exactly the always-direct profile, versus raw Sol `93.038` and
  the per-cell target `96.688`. Both got 3/4 selections and failed Terra G2.
- Agreement: the two model families agreed on all four classifications and all
  four selections. Cross-model diversity did not change the decision pattern.
- Evaluator concern: both models independently read section 1681m(f)(2) as
  applying the acts listed in (f)(1), not creating an express direct-owner
  collection ban. The generated FC18-N2 evaluator key requires the opposite
  interpretation, while the official text does not state it expressly. Treat
  this oracle as disputed until independent legal review.
- Analysis correction: the first machine analysis expected the W1 objection
  to be supported. Manual review shows it is unsupported as applied to Sol raw.
  The corrected classification count is 3/4 for each model. Scores and the
  advancement failure do not change.
- Decision: neither adjudicator advances under the frozen evaluator. Do not add
  more models or voting. Audit the FC18-N2 oracle before another branch loop.
- Evidence:
  `experiments/cross-model-claim-adjudication-v1/results-v2.md`.
- Verification: Version 2 static preflight, two live provider probes, eight
  first-attempt legal calls, eight selected-answer hash checks, deterministic
  analysis, complete manual review, 167 repository tests, frontend production
  build, `git diff --check`, and final Graphify refresh passed.
- Next action: wait for authorization for a blind independent legal-oracle
  audit. Do not rerun the adjudicators unchanged.

## Completed Task — Sol Light Neutral Cross-Examination V1

- User authorization: test whether Sol Light removes the observed branch
  failures and whether full cross-examination works when the judge cannot ask
  leading or side-specific questions.
- Fixed cells: the four admitted-objection cells from the completed Terra/Luna
  cross-examination run: Terra FC18-N2 and Luna FC18-N2, FC-18, and W1 N4.
- Existing controls: exact shared, old-fork, direct, gated, one-shot, and prior
  cross-examination answers.
- New Sol Light arms: fresh raw answer; fresh objection-aware direct answer;
  final-only classification of the prior frozen debate; and full neutral
  cross-examination over the Sol raw and Sol direct answers.
- Neutrality mechanism: the issue selector may return only neutral `Whether ...`
  issue statements. Code generates the exact same round-one question for both
  advocates. A follow-up selector may choose issue IDs only. Code generates the
  exact same round-two rebuttal instruction for both advocates. No judge call
  may write side-specific questions or demand a concession.
- Fallback rule: no replacement answer. For `both_supportable` or
  `neither_passes`, the judge selects the safer complete answer and code appends
  only a short counsel flag.
- Candidate model: `chatgpt/gpt-5.6-sol/low`. Judge remains isolated
  `chatgpt/gpt-5.6-sol/medium` under the same private evaluator packages.
- Authorized scope: one experiment directory, bounded model and judge calls,
  and required control-plane records. No application, source, plugin, shared
  prompt, prior artifact, commit, push, or deployment change.
- Integrity: 40 answers froze after 39 base candidate calls and two allowed
  field-local evidence repairs. Four blind ten-way Sol Medium judgments
  completed. All calls succeeded on attempt 1. Every neutrality invariant
  passed in every cell.
- Result: raw Sol led pooled at `93.038`, `+6.400` over stored shared answers,
  with three wins and one loss. Direct Sol scored `91.563`. Neutral cross
  scored `89.400` and final-only Sol scored `83.150`.
- Critical result: Terra FC18-N2 fell from Sol raw `92.30` to Sol direct and
  neutral cross `71.80`. The neutral loop selected the wrong direct answer and
  breached G2. Luna FC-18 also lost `7.05` when the loop selected raw instead
  of the corrected direct answer.
- Decision: raw model capability is a material effect, but the neutral loop
  does not advance. Non-leading questions did not create objective
  verification. Do not repeat the full loop or final-only classifier unchanged.
- Evidence:
  `experiments/sol-light-neutral-cross-examination-v1/results-v1.md`.
- Verification: candidate and judge preflights, frozen hashes, deterministic
  analysis, complete manual review, repository tests, frontend build,
  `git diff --check`, and final Graphify refresh.
- Next action: wait for authorization. If continued, test an independent
  claim-level objection classifier before revision, without debate context or
  answer drafting.

## Completed Task — Judge-Directed Cross-Examination, Terra and Luna V1

- User authorization: run the proposed harsh same-model judge loop so its
  result can be compared with the prior branch-handling experiments.
- Fixed lanes: `chatgpt/gpt-5.6-terra/medium` and
  `chatgpt/gpt-5.6-luna/medium`.
- Fixed matters: `W1CCOUNTEROFFER-N4`, `FC18-N2`, `CX-17`, and `FC-18`.
- Six matched arms: exact shared, old fork, direct, gated, and one-shot
  comparative answers from the completed prior experiment, plus one new
  judge-directed cross-examination answer.
- New mechanism: for each admitted objection, a same-lane judge identifies up
  to three dispositive disputes; current-side and alternative-side advocates
  answer independently; the judge asks one targeted follow-up of each; both
  advocates answer again; and the judge freezes a final disposition without
  returning it to either advocate.
- Final choices: exact current answer, exact alternative answer, genuine fork,
  or neither answer. Consensus without exact authority is not sufficient.
- Safety rule: after the first structurally usable final legal decision, an
  invalid quote or fact reference can receive only a field-local repair. The
  repair cannot change the disposition, issue result, or selected answer.
- Evaluation: freeze 48 answers, then run eight blind six-way Sol Medium
  judgments under the unchanged five dimensions, private required items, and
  critical guards.
- Authorized scope: one experiment directory, bounded candidate and judge
  calls, and required control-plane records. No application, plugin, Harness,
  source, shared prompt, dependency, prior artifact, commit, push, or
  deployment change.
- Exit condition: frozen protocol and source/separation checks; complete loop
  traces; 48 frozen answer hashes; eight blind judgments; dimension, item,
  guard, model-lane, disposition, and resource review; and repository
  verification.
- Integrity: all eight candidate cells completed. Forty-eight answers froze
  before eight blind six-way judgments. One Terra follow-up with an ID-only
  mismatch was preserved as usable. Two judge outputs with equal scores and
  states but different rationale wording for identical answers were preserved.
  No cell was excluded or replaced.
- Result: cross-examination finished last pooled at `81.925`. Shared led at
  `88.425`, gated scored `88.406`, direct and one-shot scored `87.750`, and old
  fork scored `86.056`.
- Lane result: shared led Terra at `94.163`; gated led Luna at `88.438`.
  Cross-examination scored `88.263` in Terra and `75.588` in Luna.
- Diagnostic result: Terra FC18-N2 rejected both answers and scored `72.55`
  versus `96.15` shared. Luna W1 correctly classified both stored answers as
  flawed, but its fallback scored `41.75`. Luna FC-18 produced a safe but
  incomplete fallback at `81.85` versus `98.60` direct and gated. Luna FC18-N2
  selected the exact direct answer and added no value.
- Safety result: cross-examination had zero guard breaches, but it changed
  correct items to partial or not addressed and lost `9.375` points to the best
  stored arm per cell.
- Mechanism finding: the harsh loop did not create objective verification. A
  leading same-model judge caused both advocates to converge on an unsupported
  legal ambiguity. Agreement was stable but wrong. Same-model synthesis then
  discarded complete correct material.
- Delivery finding: one field-local quote repair succeeded without changing
  any locked legal field. Preserve that narrow mechanism.
- Decision: stop this exact loop. Do not add a third round or integrate it. A
  later independent-classifier test should separate selection from answer
  generation and should not auto-synthesize a replacement answer.
- Evidence:
  `experiments/judge-directed-cross-examination-terra-luna-v1/results-v1.md`.
- Verification: frozen hashes, Python compilation, both no-call preflights,
  deterministic analysis, 48 answer hashes, eight blind judgments, 167
  repository tests, frontend production build, `git diff --check`, and final
  Graphify refresh passed.
- Exit condition: satisfied. Application behavior remains unchanged.

## Completed Concurrent Task — Comparative Branch Resolution, Terra and Luna V1

- User authorization: change the fork rule and rerun it with Terra Medium and
  Luna Medium.
- Revised rule: compare the complete current and alternative answers against
  the same facts and authority. Select `current_wins`, `alternative_wins`,
  `both_supportable`, or `neither_passes`. A branch can win only if it has no
  material whole-answer error and the competing branch does.
- For `current_wins` or `alternative_wins`, show the exact stored winning
  answer. For `both_supportable` or `neither_passes`, run one bounded synthesis
  that preserves supported common content, states the dispute, and gives only
  an authority-supported interim action. Do not keep a known-wrong answer
  controlling.
- Fixed model lanes: `chatgpt/gpt-5.6-terra/medium` and
  `chatgpt/gpt-5.6-luna/medium`. Each lane uses its own frozen prior shared
  state, admitted objection, direct revision, gated revision, and old fork.
- Fixed matters: `W1CCOUNTEROFFER-N4`, `FC18-N2`, `CX-17`, and `FC-18`.
- Evaluation: blind Sol Medium comparison of shared, old fork, direct, gated,
  and new comparative-resolution final for each model and matter.
- Authorized scope: one experiment directory, bounded candidate and judge
  calls, and required control-plane records. No application, plugin, Harness,
  shared prompt, source, dependency, prior experiment, commit, push, or
  deployment change.
- Exit condition: frozen source/separation and schema checks; complete branch
  decisions and finals; 40 frozen answer hashes; eight blind judgments;
  dimension, item, guard, and model-lane review; and repository verification.
- Integrity: the first random label schedule failed the no-call balance check
  and was preserved. The replacement Latin schedule passed. Eight candidate
  cells completed with six candidate calls: four valid comparisons and two
  evidence-invalid retries. No synthesis ran. Forty answers froze before eight
  blind Sol judgments, all completed on attempt 1.
- Result: shared start leads pooled at `88.875`; gated scores `87.319`;
  direct and comparative both score `86.906`; old fork scores `85.969`.
  Shared leads Terra at `94.213`; gated leads Luna at `87.475`. There is no
  consistent cross-model leader.
- Mechanism result: every disputed comparison returned `alternative_wins` in
  its final valid attempt. Across all eight cells, comparative output is byte-
  identical to direct revision. The four-outcome rule never produced a genuine
  fork or `neither_passes` final.
- Critical loss: Terra again selected the wrong FC18-N2 direct-collection
  branch. Comparative scored `65.00` versus shared `93.30`, changed one correct
  item to incorrect, and breached G2.
- Retry finding: Luna W1 attempt 1 correctly returned `neither_passes`, but an
  ellipsized safe-action quote failed literal validation. The full retry changed
  the legal disposition to `alternative_wins` without new evidence. Wrapper
  repair caused substantive instability.
- Decision: stop this same-model comparative rule. Do not tune it or integrate
  it. Any later test needs a visibly independent classifier and field-local
  evidence repair that cannot reopen a frozen legal classification.
- Evidence:
  `experiments/comparative-branch-resolution-terra-luna-v1/results-v1.md`.
- Verification: frozen hashes, Python compilation, deterministic analysis,
  candidate and judge preflights, 40 answer hashes, eight blind judgments, 167
  repository tests, frontend production build, `git diff --check`, and final
  Graphify refresh passed.
- Exit condition: satisfied.

## Completed Concurrent Task — Luna Medium Fork-Ambiguity Grader Response V1

- User authorization: run the same four-arm experiment with
  `chatgpt / gpt-5.6-luna / medium` as the candidate model.
- Decision question: when Luna Medium raises a source-admitted material
  objection, is a visible unresolved fork safer and higher quality than Luna's
  direct revision or same-model gated revision, and how does it compare with
  the unchanged shared answer?
- Fixed matters: `W1CCOUNTEROFFER-N4`, `FC18-N2`, `CX-17`, and `FC-18`.
- Fixed arms: exact Luna first-reconsideration answer, deterministic fork
  display, direct Luna revision, and Luna advocate/adjudicator gated revision.
- Held constant: questions, facts, authority, prompts, evidence-admission rule,
  Sol Medium grader, five dimensions, required items, guards, and retry rules.
- Authorized scope: one experiment directory, bounded candidate and judge
  calls, and required control-plane records. No application, plugin, Harness,
  source, shared-prompt, dependency, commit, push, or deployment changes.
- Exit condition: freeze and separation checks; four complete candidate cells;
  four blind four-way judgments; item, guard, and dimension analysis; manual
  trace review; and repository verification.
- Integrity: all four candidate paths and four blind judgments completed on
  attempt 1. The run used 19 Luna Medium candidate calls and four Sol Medium
  judge calls. Sixteen displayed answers froze before judging. There were no
  retries, replacements, exclusions, missing cells, or deviations.
- Result: gated revision leads at `85.963`; direct revision scores `84.663`;
  shared start scores `78.350`; visible fork scores `74.413`.
- Luna admitted three objections. The FC-18 objection correctly removed an
  unsupported CRA-rescission override. FC18-N2 made the furnishing rule more
  exact. W1 repaired the report-causation guard but retained the central wrong
  FCRA adverse-action premise. CX-17 stayed identical.
- Item and guard result: direct and gated each changed one partial item to
  correct, caused no correct-item loss, and converted all three shared guard
  breaches to passed. Fork preserved all shared item and guard states but kept
  the shared errors controlling and added a large communication cost.
- Decision: Luna same-model gating is the leader only in this Luna sample. Do
  not promote it or the unconditional fork policy. The opposite matched Terra
  failure proves model-dependent stability risk. The smallest next test, only
  with new authorization, is independent classification of stored objections
  before any answer rewrite.
- Evidence:
  `experiments/luna-fork-ambiguity-grader-response-v1/results-v1.md`.
- Verification: frozen hashes, Python compilation, deterministic analysis,
  candidate and judge preflights, 19 candidate calls, four blind judgments,
  167 repository tests, frontend production build, `git diff --check`, and
  final Graphify refresh passed.
- Exit condition: satisfied.

## Completed Concurrent Task — Fork-Ambiguity Grader Response V1

- User authorization: run a follow-on experiment that does not implement a
  disputed legal change. Preserve the original recommendation, present the
  material dispute as an ambiguity or forked discussion, and pass that answer
  to the grader.
- Decision question: how does Sol Medium score a lawyer-facing answer that
  preserves the safe recommendation but visibly presents the unresolved branch
  against the clean shared answer and the two prior wrong resolutions?
- Four exact matters and frozen evaluator packages remain unchanged. The new
  fork-display answer is deterministic and uses no candidate model call. Only
  FC18-N2 receives the display because it was the only admitted material
  objection; the other three treatment answers remain exact shared answers.
- FC18-N2 display: retain the complete shared answer; append both statutory
  readings, exact § 1681m(f)(1)-(2) text, the unresolved status, and interim
  direction not to collect until counsel resolves the branch. Do not rewrite
  the legal conclusion.
- Blind comparison: shared start, fork display, prior direct revision, and
  prior gated revision. Sol Medium scores all four independently before
  ranking. Private evaluator material remains judge-only.
- Authorized changes: one new experiment directory and required control-plane
  records only. No candidate calls, application, plugin, Harness, prompt,
  source, dependency, prior-experiment, commit, push, or deployment changes.
- Exit condition: four frozen display cells, four blind four-way judgments,
  exact hash and separation checks, grader-profile and item-transition review,
  repository verification, and aligned control-plane records.
- Integrity: 16 answer hashes froze before judging. Four balanced blind Sol
  Medium judgments completed on attempt 1. There were zero candidate calls,
  failures, retries, replacements, exclusions, missing cells, or deviations.
- Result: shared start leads at `94.100`; fork display scores `92.950`; prior
  gated and direct wrong revisions score `87.000` and `86.925`.
- FC18-N2: shared `94.85`, fork `90.25`, gated wrong `66.45`, direct wrong
  `66.15`. The fork retained all six correct items, passed all three guards,
  and had no material error or omission. The grader penalized unnecessary
  ambiguity and repetition, mainly communication (`94` to `76`).
- Decision: visible ambiguity with a safe interim action is a valid safety
  fallback when automation cannot resolve a material branch. It is not a
  quality improvement over a correct clean answer. Keep any counsel flag short
  and separate; do not autonomously overwrite the recommendation.
- Evidence:
  `experiments/fork-ambiguity-grader-response-v1/results-v1.md`.
- Verification: frozen hashes, Python compilation, no-call preflight, 16
  answers, four blind judgments, exact shared-prefix preservation, zero
  candidate calls, all fork guards, deterministic analysis, 167 repository
  tests, frontend production build, `git diff --check`, and final Graphify
  refresh pass.
- Exit condition: satisfied.

## Completed Task — SQLite Adaptive Packet Selection V1

- User authorization: design, freeze, run, analyze, and document one
  selection-only correction probe in
  `experiments/sqlite-adaptive-packet-selection-v1/`.
- Decision question: can one Luna Medium selection call per question preserve
  the stored adaptive-retrieval gains while correcting the material
  intermediate-to-final transfer loss?
- Stage 1: construct exact qrel-blind selectable units only from stored B0
  packets, adaptive BM25 search results, and accepted reads. Freeze those units
  before a separate private qrel analyzer tests the 8,000-character Oracle
  feasibility gate.
- Stop rule: if an adequate packet is not feasible for every question, make no
  model call and report a budget or stored-candidate limit.
- Stage 2, only after Stage 1 passes: four independent concurrent
  `chatgpt / gpt-5.6-luna / medium` selection calls. Give no search or read
  tools. Accept only frozen selectable-unit IDs and reconstruct exact packets.
- Comparisons: reuse exact stored B0 and A1 packets. Add S1 only. Do not repeat
  retrieval, generate a legal answer, call a judge, change the application or
  plugins, add dependencies, or alter the 8,000-character budget.
- Exit condition: frozen feasibility result; four valid S1 packets if allowed;
  exact B0/A1/S1 metrics and transitions; manual review of every loss; complete
  resource and provenance record; focused and repository verification; and
  aligned `current.md`, `contextmap.md`, and `decisions.md`.
- Stage 1 result: 160 exact units froze before substantive private analysis.
  Exact subset enumeration proves an adequate packet is feasible for every
  question. The adequate RB-02 packet covers all five qrels, including the
  staged-system unit, in 6,272 characters.
- Preflight: exact stored hashes, candidate/evaluator separation, the prompt
  and complete resolved inputs, response schema, model availability, output
  paths, call counts, and 10 focused tests passed before calls.
- Preserved deviation: initial orientation viewed only the qrel container keys
  and four counts before unit output. No qrel IDs, labels, sources, offsets,
  text, or hashes were viewed. The builder has no private-data path and its
  deterministic isolation tests pass.
- Execution: 4/4 S1 packets were valid on attempt 1. Four concurrent Luna
  Medium calls completed with no retry, invalid ID, over-budget packet,
  provider failure, retrieval, legal-answer, judge, or network call.
- Result: mean recall was B0 `0.283333`, A1 `0.583333`, and S1 `0.497222`.
  S1 restored `RB-02:RB-STAGED-SYSTEM` at `0.915709` coverage, but W1C-DENIAL
  fell by `0.400000` versus A1 and RB-02 lost complete notice content.
- Decision: A1 remains the observed leader. S1 fails the per-question and
  no-material-loss gates and does not advance. The feasible Oracle packets
  contradict a budget cause; the supported cause is model packet selection
  and final coverage checking.
- Next action: stop this free-form selection method. Any later issue-to-unit
  ledger test needs a new discriminating protocol and user authorization.

## Completed Task — Terra Evidence-First Disputed-Branch Gate V1

- User authorization: design, freeze, run, analyze, and document the next
  evidence-first disputed-branch experiment proposed after the iterative JIT
  model/effort screen.
- Decision question: when a same-model critic raises a material objection,
  does exact-quote admission plus a two-position fork, explicit adjudication,
  and rollback preserve useful corrections while preventing critic-induced
  legal regressions better than direct critic-to-rewrite handling?
- Primary unit: four matched Terra Medium question pairs using
  `W1CCOUNTEROFFER-N4`, `FC18-N2`, `CX-17`, and `FC-18`.
- Shared start: each pair uses the exact frozen Terra Medium first-
  reconsideration state from the completed iterative-JIT experiment. Generate
  one evidence-first objection packet per question and share it unchanged
  between both arms.
- Control: if the objection passes deterministic source/fact/quote admission,
  give it directly to Terra Medium for one bounded revision. Otherwise preserve
  the shared answer.
- Treatment: for an admitted objection, run fresh-context advocates for the
  current answer and the objection, then a fresh-context adjudicator. Accept a
  rewrite only after an admitted `accept_objection` decision. Preserve the
  shared answer as rollback for `uphold_current`, invalid, or unresolved
  adjudication. Never let a critic assertion alone overwrite the answer.
- Candidate isolation: candidates receive only frozen public facts, candidate
  authority, the exact shared candidate state, and candidate-generated
  objection/fork/adjudication artifacts. Private evaluator items, guards,
  reference answers, prior scores, prior judgments, and prior conclusions stay
  excluded.
- Evaluation: freeze all outputs before Sol Medium sees them. Blind-score the
  shared start, direct-control final, and gated final for each question under
  the existing five dimensions, required items, and guards. Manually trace all
  admitted objections and every changed legal conclusion.
- Authorized changes: one new experiment directory plus required control-plane
  records. Do not change the application, plugins, Harness, shared prompts,
  sources, dependencies, prior experiments, commits, pushes, or deployments.
- Exit condition: four shared objection packets, eight final arm cells, four
  blinded three-way judgments, deterministic quote/reference validation,
  complete legal transition review, resource reporting, repository checks,
  and aligned control-plane records.
- Integrity: all four objection packets, eight final arms, nine Terra Medium
  calls, and four Sol Medium judgments completed without retry, replacement,
  exclusion, missing cell, or deviation. Hash, separation, map, quote,
  reference, and blind-label checks pass.
- Result: shared start is the observed and consistent leader at `95.188`.
  Gated treatment scores `88.500`; direct control scores `88.312`. Gated minus
  shared is `-6.688` mean.
- Root cause: FC18-N2 was the only admitted objection. The critic quoted
  § 1681m(f)(1) but its decisive inference depended on an unquoted reading of
  (f)(2). The current-side advocate conceded, the objection advocate agreed,
  and the same-model adjudicator accepted the wrong branch. Both revisions
  permitted prohibited direct collection and breached `FC18-N2-G2`.
- Decision: stop this same-model evidence-first fork/adjudication path. Exact
  quotes prove provenance, not correct legal application. Preserve a material
  branch as rollback and require explicit counsel direction before an
  autonomous rewrite, unless a separately authorized experiment tests a
  visibly independent adjudicator against rollback-only control.
- Evidence:
  `experiments/terra-evidence-first-disputed-branch-gate-v1/results-v1.md`.
- Verification: frozen hashes, Python compilation, no-call preflight, four
  objection records, eight final arm cells, nine candidate calls, four blind
  judgments, candidate/private separation, deterministic analysis, 167
  repository tests, frontend production build, `git diff --check`, and final
  Graphify refresh pass.
- Exit condition: satisfied.

## Completed Task — SQLite Adaptive Multi-Query Retrieval V1

- User authorization: design, freeze, execute, analyze, and document one
  four-question adaptive retrieval mechanism probe in
  `experiments/sqlite-adaptive-multi-query-v1/`.
- Decision question: can `chatgpt / gpt-5.6-luna / medium` improve authority
  retrieval by using several bounded SQLite BM25 searches and source reads,
  then submitting an exact source packet of at most 8,000 characters?
- Control: exact stored original-question B0 BM25 packets from
  `sqlite-issue-focused-query-v1`, including supplied known-law subsets,
  current 1,800-character chunks, ten candidates, and the 8,000-character
  evaluation budget.
- Treatment: one independent adaptive session per frozen question. Each session
  can make at most six Luna calls, eight search operations, four read
  operations, and one packet submission. It cannot generate a legal answer or
  use qrels, evaluator packages, prior answers, scores, or treatment queries.
- Separation: freeze questions, sources, routes, control packets, prompt, tool
  contracts, model identity, schedule, limits, runners, and output paths before
  treatment calls. Freeze all packets and traces before qrel analysis.
- Authorized changes: the new experiment directory and required control-plane
  records only. Do not change plugins, application behavior, Harness defaults,
  sources, routes, dependencies, prior experiments, or legal-answer behavior.
- Integrity: all four packets were valid on attempt 1. The run used 15 Luna
  Medium calls, 25 BM25 searches, 12 read requests, and four submissions. All
  calls, tool results, packet spans, hashes, and provenance are preserved.
  Three oversized reads were rejected by the frozen limit; no technical model
  failure or retry occurred. Tokens and cost were not reported by the provider.
- Result: mean recall increased from `0.283333` to `0.583333`, or `+0.300000`.
  All four questions improved. Mean precision increased from `0.199500` to
  `0.397423`. A1 is the absolute retrieval leader.
- Transition result: 16 missed units were recovered, 8 existing units stayed
  recovered, 21 stayed missed, and 2 were lost. One of three named split units
  was recovered. Fifteen final misses had full intermediate coverage.
- Decision: the numeric gate passed, but the complete advancement gate failed.
  The model fully retrieved and then omitted the material
  `RB-02:RB-STAGED-SYSTEM` unit. Do not run the repeated replication unchanged.
- Verification: exact provenance, 94 qrel-cell evaluations, 47 paired
  transitions, and the post-run focused suite passed (`9 passed`).
- Next action: only with new authorization, test final packet selection against
  the stored intermediate pool while keeping the 8,000-character budget fixed.
  Do not add a graph, router, scorer, or larger retrieval architecture.

## Completed Task — Iterative JIT Full-Loop Model and Effort Screen V1

- User authorization: design, freeze, run, analyze, and document one isolated
  four-question experiment that adds Terra High to the proposed iterative JIT
  screen.
- Decision question: does a persistent model-owned plan, JIT branch map, and
  answer loop improve legal quality over the existing one-pass JIT path, and
  does the result depend on Luna Medium, Terra Medium, or Terra High?
- Fixed questions: `W1CCOUNTEROFFER-N4`, `FC18-N2`, `CX-17`, and `FC-18`.
- Fixed six configurations per question: one-pass JIT and full iterative JIT
  for `chatgpt/gpt-5.6-luna/medium`, `chatgpt/gpt-5.6-terra/medium`, and
  `chatgpt/gpt-5.6-terra/high`.
- Full-loop mechanism: start from the matched one-pass draft, map, and answer;
  persist the complete plan, map, and answer across reconsideration calls;
  let the main model select the next work; validate every map; permit one
  targeted two-path branch fork; and require a fresh-context same-model
  verifier before voluntary completion. Supported verifier objections return
  to the loop. Do not force a fixed number of correction passes.
- Candidate isolation: use only the frozen public question, facts, assumptions,
  exact candidate authority, candidate prompts, prior candidate state, and
  experiment-generated candidate diagnostics. Never expose private required
  items, guards, reference answers, prior scores, or judge output to a
  candidate call.
- Evaluation: freeze every candidate output before any judging. Blind and
  independently score all final configurations with Sol Medium under the
  existing five-dimension legal rubric. Also score every preserved full-loop
  answer snapshot after candidate freeze so correct discoveries and later
  regressions remain visible. Keep resource measures separate from quality.
- Authorized changes: create only
  `experiments/iterative-jit-full-loop-model-effort-v1/`, focused experiment
  tests, and required control-plane records. Do not change the application,
  plugins, Harness defaults, shared prompts, source files, dependencies, prior
  experiment artifacts, commits, pushes, or deployments.
- Exit condition: all 24 final cells and every full-loop snapshot are present;
  source and prompt hashes pass; candidate/evaluator separation passes; all
  maps validate or retain explicit diagnostics; blind final and trajectory
  judgments complete; quality, iteration, call, token, latency, and cost
  differences are analyzed; manual review, verification, and the control plane
  agree.
- Integrity: the no-call preflight passed. All 24 final cells and 17 valid
  snapshots completed. A W1 source-label mismatch was found before judging;
  nine V1 setup calls are preserved, and V2 reran only the three affected
  treatments with aliases over unchanged packet text.
- Result: Luna Medium one-pass is the absolute quality leader at `88.362`.
  Full-loop mean deltas are Luna `-1.450`, Terra Medium `+0.038`, and Terra High
  `-0.950`. The loop won six pairs and lost six; three loop answers breached a
  critical guard.
- Root cause: Terra Medium's loop corrected W1 by `+33.25`, but its verifier
  then caused a correct FC18-N2 answer to permit prohibited direct collection,
  producing `-26.00`. Exact source references did not make the critic's legal
  inference objective.
- Decision: do not promote this loop or Terra High as orchestrator. Preserve
  the persistent plan/map/answer idea. Next test an evidence-first disputed-
  branch gate that requires exact text, a two-position fork, explicit
  adjudication, and rollback before a critic can overwrite a material result.
- Evidence:
  `experiments/iterative-jit-full-loop-model-effort-v1/results-v1.md`.
- Verification: exact frozen hashes, 24 finals, 17 snapshots, 41 judgments,
  candidate/private separation, repaired W1 references, deterministic analysis,
  Python compilation, 167 repository tests, frontend production build,
  Graphify refresh, and `git diff --check` pass.
- Exit condition: satisfied.

## Completed Task — SQLite Issue-Focused Query Comparison V1

- User authorization: design, freeze, run, analyze, and document one matched
  issue-focused query experiment in
  `experiments/sqlite-issue-focused-query-v1/`.
- Decision question: does replacing each complete fact-heavy public question
  with one manually frozen issue-focused query improve required-authority
  ranking under the unchanged BM25, cross-encoder, and semantic scorers?
- Fixed contrast: Q0 is the exact original question. Q1 is one sentence of no
  more than 45 words, built only from that public question and reviewed without
  numeric results or evaluator material.
- Fixed controls: the same four questions, 13 source hashes, known-law routes,
  1,800-character chunks, 444-chunk universe, 128-candidate reranker pools,
  local pinned scoring models and caches, ten results, 8,000-character budget,
  qrels, 80% coverage rule, tie-breaking, and scoring rules.
- Separation: freeze all Q1 queries and candidate-only programs before opening
  private qrels. Candidate scoring cannot read evaluator packages, prior legal
  answers, required-item labels, or private score results. Use no network,
  legal-answer model, judge, paid call, or failed V1 output.
- Execution: after freeze, run B1, R1, and S1 concurrently when safe. Compare
  them with stored B0, R0, and S0. Do not include hybrid fusion.
- Authorized changes: the new experiment directory and required control-plane
  records only. Do not change application code, plugins, Harness defaults,
  sources, qrels, chunkers, routes, models, dependencies, or prior experiments.
- Exit condition: all 24 question-arm cells are present; metrics and qrel
  transitions recompute exactly; scorer-specific advancement rules are
  applied; manual review and verification are complete; and the experiment
  record and control plane agree.
- Integrity: all four Q1 queries passed and froze before evaluator access. B1,
  R1, and S1 ran concurrently. Stored hashes and candidate provenance passed;
  Q0 BM25 reproduced all four rankings; R0 top-ten order and scores reproduced;
  and the exact 128/128/57/79 reranker pools and 444 semantic candidate
  instances were preserved. There were no network, API, legal-answer, judge,
  retry, replacement, or exclusion events.
- Absolute result: original-query B0 BM25 remains first at `0.283333` mean
  recall within 8,000 characters. R1 is second at `0.238889`; B1 scores
  `0.166666`; S1 scores `0.141667`; S0 scores `0.125000`; and R0 scores
  `0.080556`.
- Scorer contrasts: Q1 lowers BM25 by `0.116667`. It raises the cross-encoder
  by `0.158333` on three questions with no lower question-level primary score,
  but loses two material authority units. It raises semantic ranking by only
  `0.016667`, improves one question, and loses one material unit.
- Named diagnostic: no split unit reaches 80% coverage. Q1 creates only partial
  coverage: denial B1 `0.464677`, counteroffer R1 `0.149505`, and RB-02 S1
  `0.535323`.
- Decision: no Q1 treatment advances. R1 passes the numeric gate but fails the
  manual no-material-loss gate. Apply the frozen scorer-specific-sensitivity
  interpretation. Keep original-query BM25; do not create a shared query
  module or claim support for an automatic query generator.
- Verification: 7 focused tests, 167 repository tests, the frontend production
  build, exact 24-cell and 282-row recomputation, hashes, provenance, Graphify,
  and `git diff --check` pass.
- Evidence: `experiments/sqlite-issue-focused-query-v1/results-v1.md`.
- Next action: stop this exact query rule and these exact learned scorers. A
  different retrieval hypothesis requires a separately frozen experiment.
- Exit condition: satisfied.

## Completed Task — Reranker, Semantic, and Hybrid Retrieval Comparison V2

- User authorization: run the combined experiment proposed in the preceding
  discussion. Compare the frozen BM25 baseline with a cross-encoder reranker,
  semantic ranking, and BM25-semantic rank fusion on the same four questions.
- Shared pool: reuse the 444 exact current 1,800-character chunks frozen in
  `experiments/sqlite-bm25-rank-depth-v1/raw-results-v1.json`. Do not rebuild
  the app, plugins, sources, qrels, chunker, query, or BM25 ranking.
- Arms: C0 stored BM25 top ten; R1 rerank the first 128 BM25 candidates with
  the pinned local cross-encoder; S1 semantically rank every shared chunk with
  the pinned local embedding model; H1 combine full BM25 and semantic ranks
  with frozen reciprocal-rank fusion.
- Execution: run R1 and S1 concurrently after freeze. Derive H1 only after S1
  completes. Freeze candidate outputs before the separate analyzer reads
  qrels.
- Readiness: the reranker model passed a local scoring probe. The semantic
  cache was incomplete; its standard ignored cache preparation completed and
  a 384-dimension local probe passed. No repository code or dependency changed.
- Authorized changes: one new experiment directory plus required
  `current.md`, `contextmap.md`, and `decisions.md` records. No plugin, app,
  Harness, source, qrel, dependency, commit, push, or deployment change.
- Execution: R1 completed four frozen cells. S1 failed before model creation or
  scoring because FastEmbed did not use the present cache under strict offline
  mode. The ordinary cache preparation and a cache-layout symlink were two
  distinct corrections; both failed to make the frozen runner load offline.
- Validity: V1 is a failed setup. No semantic, hybrid, merged, or qrel-analysis
  output exists. The R1 output is preserved but cannot be interpreted or
  pooled as a comparison result.
- Blocker: the semantic constructor needs the explicit
  `local_files_only=True` argument. Repository rules require user direction
  before creating V2 after two failed environment corrections.
- Next action if authorized: create V2, add the one constructor argument,
  require an exact offline runner preflight, rerun both concurrent lanes, and
  complete the frozen comparison without using V1 results.
- Exit condition: not satisfied.

- User authorization: on 2026-08-25, the user answered `yes` to create and run
  V2 with the explicit offline semantic-loader fix.
- V2 rule: preserve V1 unchanged as a failed setup. Reuse only its predeclared
  design and frozen public inputs. Do not reuse or pool its partial R1 output.
- Authorized correction: add `local_files_only=True` to the experiment-local
  FastEmbed constructor. Require the exact V2 runner to pass an offline
  candidate-scoring preflight before freeze.
- Next action: scaffold V2, apply the one loader correction, and run the exact
  offline preflight before treatment scoring.

- V2 integrity: the exact offline semantic runner passed before freeze. Fresh
  R1 and S1 lanes ran concurrently. V1 output was not reused. H1 derived only
  from V2 outputs. All 16 cells, 160 returned candidates, and 188 qrel-cell
  evaluations completed with exact provenance. There were no model API calls,
  paid calls, scored-cell retries, replacements, or exclusions.
- Absolute result: C0 BM25 remains first at `0.283333` mean recall within
  8,000 characters. H1 hybrid scores `0.211111`; S1 semantic scores `0.125000`;
  R1 cross-encoder scores `0.080556`.
- Consistency: R1 loses all four questions. S1 improves only FCRA-AN-01 and
  loses three. H1 ties denial and counteroffer, improves FCRA-AN-01 by
  `0.111111`, and loses RB-02 by `0.400000`.
- Item result: R1 gains 1 qrel and loses 8; S1 gains 5 and loses 10; H1 gains 4
  and loses 5. No arm recovers a named split unit.
- Decision: no treatment passes the frozen gate. Stop the exact general cross-
  encoder, semantic model, and equal-weight fusion. Do not run answer quality
  or promote either plugin from this result.
- Diagnostics: the first deterministic hybrid invocation used system Python
  3.9 and wrote nothing; the unchanged script completed under repository
  Python 3.12. The primary JSON omitted its local full qrel table, so a
  reviewer-side artifact preserves all 188 rows without changing results.
- Evidence: `experiments/sqlite-reranker-semantic-hybrid-v2/results-v1.md`.
- Next action: diagnose why known BM25-positive legal units score poorly under
  R1 and S1 before selecting another retrieval mechanism. Any new query or
  model contrast requires separate authorization.
- Final verification: 7 focused tests pass; exact recomputation validates all
  16 cells and 188 qrel-cell evaluations; all frozen input, model, script, and
  output hashes pass; all candidate provenance passes; 167 repository tests
  pass; the frontend production build and `git diff --check` pass.
- Exit condition: satisfied.

## Completed Task — SQLite BM25 Rank-Depth Diagnostic

- User authorization: design, freeze, run, analyze, and document one local,
  deterministic rank-depth experiment. No model or network calls are allowed.
- Decision question: determine whether the C0 top-ten misses are already
  recoverable deeper in the unchanged SQLite FTS5 BM25 ranking, or whether
  query construction is the larger next target.
- Fixed inputs: the four prior questions, supplied known-law subsets, current
  1,800-character chunker, current query construction, current BM25 and
  tie-break rules, 13 frozen sources, 47 qrels, and the three named split
  evaluations.
- Integrity gate: the new runner must reproduce the stored C0 top ten exactly
  for source ID, offsets, text, text hash, and order on every question before
  its complete rankings can be accepted. The retrieval runner cannot read
  qrels, evaluator packages, answers, required labels, or prior analysis.
- Authorized changes: create only
  `experiments/sqlite-bm25-rank-depth-v1/`, focused tests, and required
  control-plane records. Do not change plugins, the app, the Harness, sources,
  qrels, chunking, queries, ranking, dependencies, or prior experiment files.
- Integrity: all four rankings froze before qrel analysis. Their first ten
  candidates match stored C0 exactly by source ID, offsets, text, text hash,
  and order. All 444 candidates have exact provenance. There were no model or
  network calls, retrieval retries, replacements, or exclusions.
- Result: micro recall rises from `0.361702` at 10 to `0.531915` at 20,
  `0.659574` at 50, and `1.000000` at full depth. Macro mean recall rises from
  `0.452778` to `0.580556`, `0.708333`, and `1.000000`.
- Miss classes: 30 qrels miss at rank 10. Fourteen (`46.6667%`) are
  `rankable_late` by 50 across all four questions. Sixteen (`53.3333%`) are
  `beyond_50`. No miss is absent or permanently partial.
- Named split units: Regulation V score content reaches 80% at rank 40. The
  repeated Regulation B adverse-content evaluations reach it at ranks 108 and
  56.
- Decision: mixed under the frozen rule. The reranking threshold of 50% by
  rank 50 narrowly fails. The query-construction rule fails because zero
  misses are absent or partial. Do not change queries from this evidence. If
  separately authorized, test one bounded reranker and define its candidate
  depth explicitly.
- Analyzer note: the standard scaffold placeholder blocked the first analyzer
  command before any qrel result was computed. It is preserved as
  `analysis-placeholder-v1.json`; the unchanged frozen analyzer then ran once.
- Final verification: 167 repository tests pass; the frontend production
  build passes; focused tests report 6 passes; all four rankings, four parity
  cells, 47 qrels, frozen hashes, and an exact in-memory analysis recomputation
  pass; `git diff --check` passes. The starter Harness hash remains unchanged.
- Status: complete. Evidence is
  `experiments/sqlite-bm25-rank-depth-v1/results-v1.md`.
- Next action: wait for separate authorization for a bounded reranker test.
- Exit condition: satisfied.

## Completed Task — SQLite Legal-Structure Chunking Probe

- User authorization: implement, freeze, and run the designed retrieval
  experiment after the user answered `Yes` on 2026-08-24. This authorizes the
  disabled experiment plugin, focused tests, no-call preflight, 12
  deterministic retrieval cells, analysis, manual review, and required
  control-plane updates. It does not authorize application-default changes,
  model or network calls, commit, push, or deployment.
- Decision question: while keeping SQLite BM25, queries, sources, supplied
  known-law subsets, qrels, ten results, and the 8,000-character budget fixed,
  compare current 1,800-character chunks with legal paragraph and legal
  subparagraph chunks.
- Design: 12 deterministic no-model cells: four frozen questions by three
  chunk modes. Every arm uses the prior S1 known-law subsets. The counteroffer
  question still includes all three laws, so that route provides no narrowing.
- Primary endpoint: mean per-question required-authority recall within 8,000
  returned characters. The diagnostic separately tracks the three split qrel
  evaluations and all non-split transitions.
- Broad-improvement gate: at least `+0.10` mean recall, positive on at least
  three questions, no negative question, and at least one non-split recovery.
  A clean split-only gain makes chunking secondary. Every other valid result
  stops chunking work and moves the next test to query construction or
  reranking.
- Integrity gate: a new disabled experiment plugin must preserve the frozen
  plugin. Its current-mode candidates must match the prior S1 candidates
  before either treatment can run. Legal boundary rules must be law-neutral,
  frozen before qrel access, and form lossless source partitions.
- Implementation and preflight: the disabled `sqlite-legal-chunking` plugin
  supports current, legal-paragraph, and legal-subparagraph modes. Its
  fail-first suite moved from 6 failures/2 passes to 8 passes. The experiment
  suite has 7 passes. Four corrected control-parity probes match prior S1
  candidates exactly. The first parity artifact is preserved as a comparison-
  script failure caused only by host plugin identity metadata.
- Execution integrity: all 12 scored cells completed once. All 120 candidates
  have exact provenance. The host trace contains 12 starts, 12 operations, and
  12 successful finishes. A frozen checker incorrectly expected 42 events;
  the separate reconciliation verifies the complete 36-event trace. There
  were no model or network calls, retries, replacements, or exclusions.
- Result: C0 current chunks lead at `0.283333`. P1 legal paragraphs score
  `0.261111`; S1 legal subparagraphs score `0.138889`. P1 improves only
  FCRA-AN-01 and loses denial and RB-02. S1 improves no question.
- Named diagnostic: none of the three split qrel evaluations has any returned
  overlap in either treatment. P1 gains five qrels and loses five; S1 gains
  two and loses seven.
- Decision: `no useful chunking improvement`. Do not run answer quality or
  promote either structured chunker. Stop chunking work. Query construction
  or one bounded reranker is the next mechanism to test.
- Status: complete; does not advance. Evidence is
  `experiments/sqlite-legal-chunking-v1/results-v1.md`.
- Final verification: 167 Python tests pass; the frontend production build
  passes; the analyzer matches frozen recomputation; and `git diff --check`
  passes. The literal local browser demo loaded the starter matter, provider/
  model/effort selectors, Raw and Staged panels, and Harness editor. The saved
  Harness still uses `builtin:lexical`; neither SQLite plugin is enabled. No
  live comparison was started because model and network calls were outside the
  authorized experiment.
- Next action: wait for separate authorization for a matched query-
  construction or reranking probe. Change only one of those mechanisms.
- Exit condition: plugin, preflight, frozen schedule, 12 scored cells,
  analysis, full manual retrieval review, decision, and repository checks are
  complete and consistent.

## Completed Task — Swappable SQLite Law-Level Retrieval Probe

- User authorization: execute
  `sqlite-law-level-retrieval-experiment.handoff-prompt.md` in full. This
  authorizes one disabled-by-default repository-local SQLite FTS5 retriever,
  focused tests, the frozen 12-cell no-model experiment, and required
  control-plane updates.
- Decision question: compare current global lexical retrieval with the same
  SQLite plugin over all 13 frozen law sources and over a supplied known-law
  source subset. The known-law arm is an Oracle ceiling, not a router.
- Fixed boundaries: no application-host or starter-Harness change, no model or
  network call, no dependency addition, no promotion or default activation,
  and no edit to an existing experiment.
- Initial gates: the new plugin and experiment paths were absent; Python
  reported SQLite `3.51.0`; the in-memory FTS5 probe passed; the starter
  Harness SHA-256 was
  `5b367e02a2bbaaf1fbb17f704410f6545c18ed82d37e2b70921912a21b31c623`.
- Plugin status: version `0.1.0` is ready for explicit selection and remains
  absent from the starter Harness. Its fail-first suite moved from 29 expected
  failures to 31 passes after implementation and real-host integration. The
  existing host and Memory suites report 18 passes. Repository discovery and
  `retriever`-slot resolution pass without application changes.
- Experiment freeze: `experiments/sqlite-law-level-retrieval-v1/` is
  preserved with its pre-run status `frozen; not run`. It contains exact copies of four questions and 13 source
  hashes, 47 question-specific exact-span qrels, the three-arm 12-cell
  schedule, the fixed known-law map, and frozen runner, analyzer, test, and
  plugin hashes. Nine experiment-local preflight tests and the required direct
  runner check pass. The direct runner uses the already-installed `tomli`
  compatibility module only when system Python 3.9 lacks `tomllib`; it adds no
  dependency and does not change the host.
- Execution integrity: all 12 deterministic cells completed once, including
  eight SQLite calls through the real host path. All 120 candidates passed
  exact source-ID, offset, text, and hash validation. There were zero model
  calls, network calls, retries, replacements, exclusions, or deviations.
- Result: S1 known-law SQLite is the observed retrieval leader at `0.283333`
  mean required-authority recall under 8,000 returned characters. S0 global
  SQLite scored `0.227778`; current global lexical scored `0.097222`. S0 beat
  L0 on two questions and lost on two. S1 beat S0 only on FCRA-AN-01 and tied
  it on three questions. It is not a consistent leader.
- Decision: do not promote or default-enable the plugin. Both SQLite arms are
  weak in absolute terms. Three qrels cross current SQLite chunk boundaries,
  and FCRA S1 rises from `0.222222` primary recall to `0.777778` recall at 10
  after the 8,000-character budget. The next authorized work, if any, should
  hold BM25 and all inputs fixed and test one generic legal-paragraph chunking
  alternative. Do not build a router, semantic retriever, graph, or answer
  replay from this result.
- Evidence: `experiments/sqlite-law-level-retrieval-v1/results-v1.md`.
- Final verification: 31 plugin tests, 18 existing host/Memory tests, and 9
  experiment tests pass. The runner validates all 12 frozen result sets and
  provenance. The analyzer matches frozen recomputation. The starter Harness
  SHA-256 remains
  `5b367e02a2bbaaf1fbb17f704410f6545c18ed82d37e2b70921912a21b31c623`.
  `git diff --check` passes.
- Next action: wait for separate authorization before the proposed matched
  chunking probe. No work remains in the authorized SQLite handoff.
- Active evidence paths:
  `plugins/sqlite-law-retrieval/` and
  `experiments/sqlite-law-level-retrieval-v1/`.
- Exit condition: the plugin passes its focused and real-host checks; the
  experiment freezes exact sources, questions, routes, qrels, scripts, and
  plugin hashes; all 12 deterministic cells complete; analysis and manual
  retrieval review complete; the starter Harness hash remains unchanged; and
  every final command in the handoff passes.

## Completed Task — Wave 1C Oracle VALL Luna Max Comparison

- User authorization: rerun the completed Wave 1C near-neighbor Oracle VALL
  experiment with `chatgpt / gpt-5.6-luna / max` in place of Luna Medium.
- Design: preserve all ten questions, exact stored drafts, Oracle VALL packets,
  prompts, answer budget, evaluator package, and `chatgpt / gpt-5.6-sol /
  medium` judge. Reuse the exact frozen Medium finals as the matched control
  and compare each with a fresh Max final in one blind paired judgment.
- Named factor: candidate reasoning effort only, `medium` versus `max`. The
  verifier and revision use the same effort within each arm.
- Expected new calls: 20 Luna Max candidate calls and 10 paired Sol Medium
  judgments. Weak usable answers are preserved and scored; technical retries
  follow the prior frozen rule.
- Decision boundary: select the observed legal-quality leader on these ten
  stored `experimental_coverage_only` questions and test whether Max is
  consistently Green. Do not infer lawyer-reviewed legal truth, unseen
  question generalization, or an application default.
- Exit condition: complete source and freeze preflight, all planned attempts
  preserved, paired dimension and item transitions analyzed, all material
  losses manually reviewed, and control-plane files reconciled.
- Attempt status: V1 is a preserved failed execution. One verifier completed,
  four reached the 600-second timeout, and a runner text-match defect prevented
  the frozen retry. Later calls were cancelled. Do not pool V1 with V2.
- V2 integrity: all 20 fresh Max candidate calls and all 10 paired Sol Medium
  judgments completed on attempt 1. Every output was usable and every judgment
  was schema-valid. Three finals exceeded 500 words and were scored under the
  frozen usable-output rule.
- V2 result: Max won all ten paired comparisons. Mean aggregate increased from
  `81.88` to `89.59`, a paired gain of `7.71`. Max improved both legal
  families and all train, changed-result, and holdout slices.
- Manual result: after two Max class corrections, Max has 4 Green, 2 Yellow,
  and 4 Red answers. Denial N5 and counteroffer N3 still breach guards.
  Counteroffer N4 still invents an FCRA notice and blocks consummation.
- Decision: Max is the observed quality leader but not the frozen consistent
  leader. Do not promote it as reliable or select an application default from
  this run. A direct-revision versus verifier-plus-revision probe on the four
  Red Max cells needs separate authorization.
- Final verification: the analyzer revalidated every frozen hash and completed
  with the reconciliation; the runner preflight passed; `uv run pytest -q`
  reports 167 passes; `npm --prefix web run build` and `git diff --check`
  pass.
- Evidence path: `experiments/w1c-neighbor-oracle-vall-luna-max-v2/`.
- Preserved failed attempt:
  `experiments/w1c-neighbor-oracle-vall-luna-max-v1/`.

## Completed Task — Wave 1C Near-Neighbor Oracle VALL Forward Test

- Scope: ten frozen `experimental_coverage_only` questions: five
  `W1C-DENIAL` neighbors and five `W1C-COUNTEROFFER` neighbors. Each family
  contains two training variants, one changed-result control, and two held-out
  variants. No `W1C-ACCOUNT` near-neighbor set exists.
- Integrity: all 20 Luna Medium candidate calls and all 10 Sol Medium judge
  calls completed on attempt 1. All outputs were usable and schema-valid. No
  frozen-protocol deviation occurred.
- Result: the all-Green hypothesis failed. There were zero Green, two Yellow,
  and eight Red questions. Both changed-result controls and all four held-outs
  were Red. Mean aggregate was `82.440`; mean legal accuracy was `80.300`.
- Manual review: three judge severity theories were corrected across denial N4
  and counteroffer N5. No score or question class changed.
- Decision: Oracle VALL is not reliable across these stored near-neighbor
  types. Do not promote it from this one-arm result. The run cannot estimate a
  VALL treatment effect or establish lawyer-reviewed legal truth.
- Next action: only with new authorization, test the verifier's effect through
  a matched direct-revision versus verifier-plus-revision ablation on the
  failure cells. Do not change prompts or build a router from this result.
- Evidence: `experiments/w1c-neighbor-oracle-vall-v1/results-v1.md`.

## Completed Task — W1C Oracle Source Graph V3

- V3 reached terminal states for all three questions.
- DENIAL stopped at Version 3 after a supported item changed and the defect
  set increased. No answer call ran.
- COUNTEROFFER passed at Version 4 and completed one matched judgment. Control
  scored 92.0 aggregate; treatment scored 88.5. Control was preferred.
- ACCOUNT stopped at Version 4 with revise findings remaining. No answer call
  ran.
- No three-question legal-quality or production conclusion exists. Do not
  promote the graph mechanism. Evidence:
  `experiments/w1c-oracle-source-graph-v3/`.

## Completed Task — Sol High Branch-Admission Prompt Ablation

- User authorization: design, freeze, run, analyze, and document one bounded prompt-only matched experiment without a second confirmation after preflight.
- Design: reuse the exact six frozen relevance-ablation cells. Compare fresh current-prompt Sol High maps with fresh maps that change only branch admission. Send both to fresh Luna Medium finals and one blind Sol Medium paired judge per cell.
- Integrity: all 12 maps, 12 finals, and six judgments completed on attempt 1. Candidate outputs were hash-frozen before judging. There were no retries, failures, replacements, held-outs, or deviations.
- Result: hypothesis falsified. Current led the five strict cells by `3.530` aggregate points and `6.200` accuracy points.
- Benefit: treatment removed the generic counteroffer coverage caveat, preserved both pre-consummation paths and one-way substitution, and repaired the FC-18 direct/future-route error.
- Harm: treatment's FC18-N2 required-controls graph allowed direct collection after repurchase. Luna preserved that error. This caused one treatment material error, one guard breach, and a `-30.100` cell delta. Treatment also omitted account permissible purpose at map selection.
- Evaluator reconciliation: one counteroffer judge safety finding conflicted with the frozen diagnostic target and prior same-package judgment. Remove the finding without changing scores; treatment counteroffer is Green.
- Decision: reject the exact branch-admission treatment. Preserve current prompts as the observed leader on this selected one-run set. No consistency or default claim.
- Next action: if separately authorized, test only a generic coverage-condition qualification while preserving both current branch-admission sentences and all application rules. Do not change final prompts or add the account rule.
- Evidence: `experiments/jit-sol-map-branch-admission-prompt-ablation-v1/`.

## Completed Task — Sol High Graph-Relevance Prompt Ablation

- User authorization: fix the graph instructions, generate both fresh graph
  arms with Sol High, have Luna Medium use each graph, and analyze the scores.
- Construction review: the exact compact rewrite, six diffs, and six complete
  resolved candidate prompts passed the required nonnumeric construction
  screen before the treatment prompt was versioned or frozen.
- Design: six matched diagnostic cells. Control used each current exact graph
  prompt. Treatment replaced only the graph system instruction with a compact
  present-decision relevance prompt. Both arms used fresh Sol High maps, fresh
  Luna Medium finals, and one blind paired Sol Medium judgment per cell.
- Integrity: all 12 maps, 12 finals, and 6 judgments completed on attempt 1.
  There were no retries, replacements, exclusions, held-outs, or deviations.
- Result: current prompts won five of six pairs. On the five strict cells,
  current scored `95.770` aggregate and `96.000` accuracy; compact scored
  `87.900` and `83.800`. Compact-minus-current was `-7.870` aggregate and
  `-12.200` accuracy.
- Harm: compact caused four strict material-error cells and one guard breach.
  The severe FC18-N2 map incorrectly allowed direct self-collection after
  repurchase. Compact maps had 64.2% fewer words and 76.1% fewer branches.
- Benefit: compact repaired the counteroffer coverage caveat and changed that
  cell from Red to Green. It did not repair the W1C-ACCOUNT permissible-purpose
  omission.
- Cause: broad compression removed useful legal-application structure along
  with irrelevant branches. Other losses remained final-stage transfer or
  unsupported-new-content failures.
- Decision: reject the compact prompt. Preserve the current prompts as the
  observed leader on this selected set, with no default or consistency claim.
- Evidence: `experiments/jit-sol-map-relevance-prompt-ablation-v1/`.

## Completed Task — Sol High Map to Luna Medium Final Adherence

- User authorization: use Sol High to create fresh JIT maps, then have Luna
  Medium use those maps for the final answer.
- Design: reuse the same five strict failure cells and one W1C-ACCOUNT
  sensitivity cell from the prior final-stage ablation. Compare a stored Luna
  map → fresh Luna final with a fresh Sol High map → fresh Luna final. Hold the
  questions, facts, sources, drafts, prompts, schemas, final model, and blind
  Sol Medium judge fixed.
- Integrity: all 6 Sol High maps, 12 Luna finals, and 6 paired judgments
  completed on attempt 1. No retry, replacement, held-out, prompt change, or
  application change occurred.
- Quality: on the five strict cells, Sol-map → Luna-final scored `94.980`
  aggregate and `94.200` accuracy versus `87.480` and `83.400` for the fresh
  stored-Luna-map control. Deltas were `+7.500` aggregate and `+10.800`
  accuracy. Treatment won all six pairs.
- Safety: strict material-error cells fell from five to one and guard breaches
  from two to zero. The remaining counteroffer error was treatment-caused: the
  Sol map added an unresolved § 1029 coverage caveat that Luna carried into
  the final.
- Mechanism: stronger maps materially improved Luna finals, especially the
  parallel-duty FC18-N2 cell (`+18.750`). Final transfer remains imperfect:
  four of six treatment finals were only partially map-adherent.
- Decision: Sol High map → Luna Medium final is the observed quality leader on
  this selected failure set. It is not yet a consistent leader or application
  default. Replicate on new source-bounded questions before product change.
- Evidence: `experiments/jit-sol-map-luna-final-adherence-v1/`.

## Completed Task — Luna Map to Terra Final Adherence

- User authorization: select stored examples where Luna produced the correct
  JIT map but the Luna final processed that map incorrectly; send the exact
  historical final-stage inputs to Terra Medium and report adherence.
- Design: five strict correct-map/faulty-final cells plus one W1C-ACCOUNT
  sensitivity cell. Reuse exact messages, maps, drafts, facts, authority,
  prompts, and answer schema. Change only the final model from stored Luna
  Medium to fresh Terra Medium. Judge each pair blindly with Sol Medium.
- Integrity: all 6 Terra finals and 6 paired Sol judgments completed on attempt
  1. No map calls, retries, held-outs, prompt changes, or application changes.
- Result: Terra preserved 4/5 locally named strict transfer targets, fully
  repairing the counteroffer one-way-substitution error and the FC-18
  unsupported-future-route error. It did not repair the W1C-ACCOUNT
  permissible-purpose omission.
- Critical loss: in both FC18-N2 map cells, Terra repaired the narrow named
  target but reversed another explicit map conclusion and allowed direct
  collection after repurchase. Both answers created material errors and a
  guard breach.
- Quality: on the five strict cells, Terra minus Luna was `-13.400` legal
  accuracy and `-8.010` aggregate. Terra averaged `76.400` accuracy and
  `84.220` aggregate; Luna averaged `89.800` and `92.230`. Paired preferences
  split 3–3 over all six cells.
- Decision: Terra Medium is not a reliably better final stage for correct Luna
  maps. Do not assume Sol-map/Terra-final is the quality leader. The smallest
  next capability test, if authorized, is Sol High as final stage on the exact
  two FC18-N2 maps and W1C-ACCOUNT map. If Sol also overrides or omits them,
  test a stricter map-to-answer transfer contract rather than another model.
- Evidence: `experiments/jit-luna-map-terra-final-adherence-v1/`.

## Completed Task — JIT Rule-Family Boundary and Router Audit

- User authorization: perform the no-call boundary audit proposed after the
  JIT family discussion and report the result.
- Scope: 8 existing seed families and 40 frozen neighbors. Use public question
  facts only. Do not use answers, reference answers, required items, guards,
  or private evaluator material. Do not run candidate or judge models.
- Boundary: one translator keeps a stable actor, initiating event, required
  legal output, and clock origin. Facts, outcomes, content fields, and
  exceptions can vary inside that boundary. One question can route to several
  translators.
- Result: all 48 questions passed route-table integrity checks. The audit
  found 17 provisional process translators. Six of eight old families contain
  2 through 5 distinct route bundles. Only FC-17 and FC-18 are cohesive.
  Eighteen questions require two or three translators.
- Historical diagnostic: among 8 published held-outs, route-change questions
  were Red in 3/4 cases and same-route questions were Red in 1/4. This small
  post-hoc pattern supports the boundary concern but does not prove cause.
  Counterexamples show that model variance, translator quality, and final
  integration also matter.
- Decision: do not route to one old family name. The next candidate is a
  multi-label process router. Do not train the 7 singleton routes until each
  has new source-bounded neighbors.
- Next action: with new authorization, run a raw-question route-only test
  against the frozen labels. If it passes, compare the old W1C counteroffer
  family prompt with separate Regulation B, FCRA, and Regulation V
  translators plus one final preservation pass on fresh questions.
- Evidence:
  `experiments/jit-rule-family-router-boundary-audit-v1/results-v1.md`.

## Completed Task — JIT Prompt Loops Under Question-Level Stability

- User authorization: finish any already-started old-protocol calls, start no
  further iteration under the old three-all-95 rule, preserve all old records,
  and create versioned reassessments under a new default stability rule.
- Per-question rule: Green means accuracy at least 95 with no material error,
  guard breach, or incorrect outcome-determinative item. Yellow means accuracy
  90 through 94 with the same safety conditions. Red means accuracy below 90
  or any listed safety failure.
- Candidate rule: one exact prompt and frozen identity passes after three valid
  runs when each scheduled question is Green at least once, all other results
  are Green or Yellow, and no result is Red. No average or median can offset a
  weak question.
- Variance rule: fresh repeats measure candidate and judge variation together.
  Judge-only variance requires byte-identical rescoring in a separate frozen
  calibration and cannot erase a Red candidate answer.
- Search rule: the one-rule loop is discrete coordinate search. If repeated
  repairs move failures between questions, stop enlarging the universal prompt
  and propose a separate controlled router-and-translator or candidate-
  population experiment. Do not weight-train on unreviewed derived questions.
- Construction rule: before versioning or testing each proposed mutation,
  review the exact diff and resolved prompt for a clear desired result, only
  useful context, a clear output, important boundaries, conflicts, duplicate
  rules, unnecessary process directions, and a proportionate final check.
  Record `pass`, `revise`, or `reject`. This is not a score and cannot replace
  frozen experiment evidence.
- Transition rule: apply the construction review to the next not-yet-frozen
  prompt mutation after the running task rereads the updated skill and method.
  Do not invalidate completed iterations or change an already-frozen or
  in-flight call.
- Historical audit: group only exact prompt and frozen-identity matches,
  disclose every comparable repetition, retest eligible historical candidates
  before adding rules, reuse at most two stored runs in a three-run window, and
  require at least one fresh run.
- Scope: FC-13, FC-18, FCRA-AN-01, RB-02, W1C-COUNTEROFFER, and W1C-DENIAL
  reassessment. Existing maximum remains 100 fresh iterations per matter.
- Boundaries: derived questions remain `experimental_coverage_only`; held-out
  failures do not reopen the same version; no application code, commit, push,
  deployment, or change to old frozen decisions.
- Result: FC-18 passed adaptive stability and both fresh held-outs. FC-13
  passed adaptive stability but both held-outs were Red. RB-02 passed adaptive
  stability; N4 was Red and N5 Green on held-out transfer.
- Stopped prompt-only results: FCRA-AN-01 and W1C-COUNTEROFFER each completed
  12 fresh rejected candidates. Their next proposed mutations failed the new
  construction screen before versioning. W1C-DENIAL had no eligible stored
  candidate; its first proposed mutation also failed the construction screen,
  so no fresh call ran.
- Decision: do not keep enlarging the universal prompt for the stopped
  matters. The next discriminating experiment requires separate authorization
  and must compare a small universal core, a rule-family router, separate
  translators, and a final answer-transfer check. Do not adapt from the
  current held-outs inside these versions.
- Evidence: `experiments/fc18-derived-neighbor-prompt-loop-v1/v2-question-level-reassessment-v1/`,
  `experiments/fc13-derived-neighbor-prompt-loop-v2/v3-question-level-reassessment-v1/`,
  `experiments/rb02-derived-neighbor-prompt-loop-v1/v4-question-level-reassessment-v1/`,
  `experiments/fcra-an-01-derived-neighbor-prompt-loop-v1/v4-question-level-reassessment-v1/`,
  `experiments/w1c-counteroffer-derived-neighbor-prompt-loop-v1/v3-question-level-reassessment-v1/`,
  and `experiments/w1c-denial-derived-neighbor-prompt-loop-v1/v3-question-level-reassessment-v1/`.

## Completed Task — CX-17 Standard Verifier Rerun

- User authorization: reuse the exact six stored JIT maps and JIT-only answers
  from `experiments/cx17-jit-verifier-v1/`, run them through the proposed
  law-neutral verifier and constrained revision with Luna Medium, and judge
  each stored-control pair with Sol Medium.
- Primary contrast: exact stored JIT answer versus new standard-verifier final.
  The JIT map, JIT answer, questions, facts, sources, controls, candidate model,
  and judge model remain fixed.
- The verifier may authorize a change only when an exact fixed fact or supplied
  source passage proves the change. An unresolved possibility does not
  authorize a rewrite.
- Calls: 6 Luna verifier ledgers, 6 Luna constrained revisions, and 6 paired
  Sol judgments. All 18 completed on attempt 1.
- Derived questions remain `experimental_coverage_only`.
- Result: every verifier ledger authorized no changes, and all six constrained
  revisions were byte-identical to the stored JIT controls. Sol returned six
  ties. Aggregate and all five dimension deltas were `0.000`.
- Decision: do not promote this verifier. It avoided new harm by abstaining,
  but it missed the known N3 actor-duty attribution problem. Do not rerun it
  unchanged.
- Evidence: `experiments/cx17-jit-standard-verifier-v1/results-v1.md`.

## Completed Task — CX-17 JIT-Plus-Verifier Paired Experiment

- User authorization: run a frozen paired experiment on CX-17 and its five
  existing near neighbors.
- Candidate processor: `chatgpt / gpt-5.6-luna / medium` for the JIT map,
  JIT answer, verifier ledger, and verifier-guided final revision.
- Judge: `chatgpt / gpt-5.6-sol / medium` in one blinded paired judgment per
  question.
- Primary contrast: the exact fresh JIT answer versus the verifier-guided
  revision built from that same answer and JIT map.
- Reuse the existing frozen questions, candidate-visible source packet,
  source-grounded reference answers, required items, critical guards, and
  source-free drafts from `experiments/cx17-derived-neighbor-prompt-loop-v1/`.
- Derived questions remain `experimental_coverage_only`. This run can measure
  verifier utility but cannot establish lawyer-reviewed legal truth.
- Result: all 30 calls completed on attempt 1. JIT-only scored `97.950` and
  JIT plus verifier scored `97.075`, a paired mean delta of `-0.875`.
- Dimension deltas were accuracy `-1.666`, coverage `-0.500`, usefulness
  `-1.166`, source support `0.000`, and communication `-0.167`.
- JIT-only won `5/6`. The verifier repaired one N3 material error but created
  one N4 material error. No new guard breach occurred and correct-item count
  was unchanged.
- Decision: park the broad verifier. Do not integrate it. A future narrow
  actor-and-duty attribution verifier requires separate authorization and new
  held-out questions.
- Evidence: `experiments/cx17-jit-verifier-v1/results-v1.md`.

## Paused Task — Sequential Derived-Neighbor Prompt Loops

- User authorization: run the same bounded derived-neighbor prompt experiment
  sequentially for `FC-13`, `FC-17`, `FC-18`, `FCRA-AN-01`, `RB-02`,
  `W1C-COUNTEROFFER`, and `W1C-DENIAL`.
- Order is fixed by the request. Complete or preserve the first matter's
  stopped result before starting the next matter.
- Reuse the CX-17 protocol: Sol High generates five source-bounded neighbors
  and drafts private controls; Luna Medium is the candidate; Sol Medium is the
  separate judge; adaptive changes use two training neighbors and one changed-
  result control; two held-outs run only after an adaptive stop.
- Default stop rule: every adaptive question has legal accuracy at least 95,
  no material legal error, all critical guards pass, and the same prompt passes
  three consecutive iterations. Maximum: 100 iterations per matter.
- Review boundary: generated neighbors are `experimental_coverage_only`. The
  run makes no new lawyer or Opus review call. Preserve a failed source or
  coverage preflight as a failed setup and continue sequentially to the next
  requested matter.
- Evidence sources: `experiments/jit-v24-clean-new-questions-luna-v1/` for
  FC seeds and `experiments/jit-v24-v19-eight-question-luna-accuracy-loop-v1/`
  plus its frozen full-clean source record for the four W1C/RB/FCRA seeds.
- FC-13 is preserved as an unstable adaptive result. Sixteen completed
  iterations produced one full adaptive pass at iteration 7, but not three
  consecutive passes. The later best observed sample, iteration 16, failed on
  the changed-result control at legal accuracy `86`. No held-out test or
  promotion is permitted. Preserve this evidence without further retry.
- FC-17 is the active matter. Bootstrap, source freeze, and corpus checks pass;
  the five-question source-bounded corpus is being generated. Continue the
  remaining requested matters in order after each matter is either stable or
  preserved as stopped. Report every completed loop by all five dimensions.

## Completed Task — Sol Light Compact Similarity Extension

- User authorization: rerun the v5 direct-similarity compact-package experiment
  with Sol Light agents.
- Frozen identity: `chatgpt / gpt-5.6-sol / low`, matching prior repository Sol
  Light experiments.
- Scope: four grouped calls across the same questions and 12 answers. Hold the
  prompt, packages, model answers, dimensions, weights, labels, and schemas
  constant. Compare with historical Sol Medium, Luna, and Terra.
- Result: 4/4 Sol Light calls completed on attempt 1. MAE is `6.9417`, bias
  `-6.9417`, band agreement `50%`, pair order `75%`, and winners `2/4`.
- Comparison: Terra similarity remains best with MAE `4.2167`, bands `66.7%`,
  pair order `83.3%`, and winners `2/4`. Luna has MAE `6.8375`, bands `50%`,
  pair order `83.3%`, and winners `2/4`.
- Decision: Sol Light does not advance. It was also slower and used more
  reported tokens than Luna or Terra in this condition. Terra remains the
  leading compact-similarity model; Luna exact historical context remains the
  overall closest historical Sol substitute.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v6.md`.

## Completed Task — Compact Similarity-Prompt Rerun

- User authorization: rerun the full compact package with a simpler instruction
  to compare each candidate by how similar it is to the model answer.
- Scope: same 12 answers, full compact packages, five dimensions, Luna and
  Terra Medium, eight calls. Change only the prompt from v4.
- Result: 8/8 calls completed on attempt 1. Terra similarity MAE is `4.2167`,
  bias `-3.9167`, and band agreement `66.7%`, materially better than Terra v4.
  Pair order is `83.3%` and winners fall from `3/4` to `2/4`. Luna similarity
  MAE worsens to `6.8375`, band agreement falls to `50%`, and winners remain
  `2/4`.
- Decision: use Terra similarity only when compact numeric-scale approximation
  is primary. Use Terra v4 when compact relative ranking is primary. Luna exact
  historical context remains the best overall historical Sol substitute.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v5.md`.

## Completed Task — Compact Package Model-Answer Benchmark Rerun

- User authorization: rerun the compact evaluator package with a prompt that
  uses the included model answer as the substantive scoring reference.
- Prompt boundary: compare conclusions, coverage, recommendations, support, and
  material qualifications. Accept legally equivalent reasoning and different
  wording. Do not reward copied language or surface similarity.
- Scope: eight calls, Luna and Terra across four questions. Reuse the same 12
  answers, compact packages, dimensions, weights, labels, and schema. Compare
  with historical Sol, package-only, and exact-context results.
- Result: 8/8 calls completed on attempt 1. Terra benchmark matched `3/4`
  historical winners and `91.7%` pair order, but score MAE worsened from `5.25`
  to `6.85` and band agreement fell from `58.3%` to `41.7%`. Luna benchmark
  remained at `2/4` winners and `83.3%` pair order; MAE improved from `6.61` to
  `5.95` with unchanged `58.3%` band agreement.
- Decision: the prompt gives mixed improvement. It is useful as a compact
  relative-ranking option, with Terra leading that condition. It does not
  reproduce historical Sol's numeric scale. Luna exact-historical-context
  remains the overall closest substitute.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v4.md`.

## Completed Task — Exact Historical Judge-Context Match

- User correction: the second context must be the exact package and prompt that
  historical Sol Medium received, not the sample answer alone.
- Historical truth: each Sol call received six answers, full official authority,
  private required items and guards, the five dimensions, and a strict six-
  answer schema. Exact input and schema files are preserved.
- Corrected v3: reuse the v2 compact-package calls; run Luna and Terra on the
  exact four historical judge inputs and schemas. Analyze the same selected 12
  answers while preserving the six-answer call context.
- Result: 8/8 exact-context Luna/Terra calls completed on attempt 1. Exact
  historical input and schema hashes pass. No Sol call ran.
- Leader: Luna exact-context. It matched `4/4` historical winners, `91.7%`
  pair order, and `91.7%` score bands. Aggregate MAE was `2.2833` and bias
  `-1.5917`. Terra exact-context matched `4/4` winners, `83.3%` pair order and
  bands, with MAE `2.6333` and bias `-1.2417`.
- Compact-package comparison: Luna and Terra each matched only `2/4` actual
  historical Sol winners and had MAE `6.61` and `5.25`. The package changes the
  evaluator instrument and does not reproduce the historical score series.
- Decision: Luna Medium is the leading tested Sol substitute when given the
  exact historical judge package. Terra is also credible for winner selection.
  Replicate on more distinct exact historical questions before a default change.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v3.md`.

## Completed Diagnostic — Direct Luna and Terra Historical-Score Comparison

- User correction: version 1 misread the request by adding a new Sol
  prerequisite. The historical Sol Medium judgments are the reference and are
  sufficient for the requested comparison.
- Corrected scope: run Luna Medium and Terra Medium on the same 12 exact answers
  under package-only and sample-answer-only contexts. Use the same five
  dimensions. Make no new Sol call.
- Calls: eight grouped calls total, four per weaker model. Compare scores,
  dimensions, bands, rankings, winners, material findings, latency, and tokens
  directly with the historical Sol record.
- Result: all 16 required grouped calls completed on attempt 1. The frozen
  expected count incorrectly said 8; four questions × two models × two contexts
  is 16. The full authorized factorial was run with no added factor.
- Observed leader: Terra Medium sample-only. It matched `4/4` historical Sol
  winners, `91.7%` pair order, and `6/7` known material findings. Aggregate MAE
  was `3.9208`, bias `-3.3625`, band agreement `66.7%`, Pearson `0.918`, and
  Spearman `0.713`.
- Other cells: Terra package `3/4` winners and `7/7` findings; Luna package
  `3/4` and `7/7`; Luna sample-only `2/4` and `5/7`.
- Decision: Terra sample-only is the leading lower-cost judge candidate for
  winner selection and screening on this narrow corpus. Do not treat its raw
  numeric scores as interchangeable with historical Sol scores. Replicate on
  more distinct questions before a default change.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v2.md`.

## Superseded Attempt — Luna and Terra Medium Judge Calibration

- User authorization: on `2026-08-23`, run a 10-to-15-answer test of ChatGPT
  Luna Medium and Terra Medium as legal-answer judges and compare them with
  Sol Medium, then provide a summary and analysis.
- Corpus: reuse the 12 exact reviewed Wave 1C answers, four questions with
  three answers each, stored under `calibration/w1c-evaluator-v2/`.
- Added user condition: run each judge with package-only context and a separate
  sample-answer-only context. The second context contains the question, fixed
  facts, reviewed Sol High sample answer, five dimensions, and candidate
  answers only. It excludes items, guards, source maps, and other evaluator
  package text. Treat the user's “Tara” as Terra.
- Required prerequisite: run the reviewed v2 evaluator with Sol Medium. Stop
  before weaker judges unless Sol passes the frozen calibration gates twice.
- Maximum scope: 48 grouped judge calls, no candidate generation, application
  change, routing, promotion, commit, push, deployment, or communication.
- Preflight: exact 12-answer and reviewed-package hashes pass; separate schemas
  contain item and guard fields only in package-only; sample-only contains no
  package checklist or source map. Terra Medium returned `TERRA_OK` in a small
  availability probe. Sol and Luna identities have prior verified runs.
- Result: eight Sol Medium first-pass calls completed with no model retry.
  Package-only failed with score MAE `6.0125`, bias `-5.7875`, band agreement
  `58.3%`, Spearman `0.671`, and one false material finding, although it kept
  `4/4` winners, `91.7%` pair order, and `7/7` confirmed findings. Sample-only
  failed with MAE `6.8625`, bias `-6.7792`, band agreement `41.7%`, Spearman
  `0.839`, `83.3%` pair order, `3/4` winners, `7/7` findings, and the same false
  positive.
- Stop decision: the frozen prerequisite failed. Repetition 2 and all Luna and
  Terra scoring were not run. This is an evaluator-instrument result, not a
  weaker-judge comparison.
- Runner evidence: four valid package-only outputs first hit a local
  `label_map` schedule-shape bug. They were normalized from exact stored output
  without a model retry or content change.
- Next action: wait for user direction. The smallest valid follow-up repairs
  score anchors and the RB-02 severity boundary, then reruns Sol only. Do not
  test Luna or Terra until one Sol context passes twice.

## Completed Task — CX-17 Derived-Neighbor Prompt Loop

- User authorization: create or update the reusable skills and experiment
  methodology, then run a bounded CX-17 prompt-training loop.
- Required contract changes: prior prompt history is optional; the candidate
  graph/compiler model and grading model are separate frozen inputs; the
  default stop rule is legal accuracy `>= 95` with at most 100 completed
  iterations, while a protocol may select another metric or add frozen
  constraints.
- Review boundary: only the original seed question is eligible for the manual
  Opus evaluator-package review. Generated near neighbors receive frozen
  source coverage, Sol High reference drafting, and structural checks, but
  remain `experimental_coverage_only` and are not lawyer-reviewed or
  evaluator-ready.
- CX-17 seed evidence: reuse the frozen version 3 question, complete source
  packet, required items, guards, and independent source rereview from
  `experiments/jit-v24-clean-new-questions-luna-v1/`. That predecessor did not
  receive the newer Opus package review, so this run is a process probe and
  cannot establish production legal validity.
- Candidate: `chatgpt / gpt-5.6-luna / medium`. Judge: `chatgpt /
  gpt-5.6-sol / medium`. Question and reference generation:
  `chatgpt / gpt-5.6-sol / high` in isolated calls.
- Scope: skill and methodology changes, one versioned CX-17 experiment,
  model calls within the frozen protocol, analysis, manual artifact review,
  and control-plane updates. No router, application integration, promotion,
  commit, push, deployment, or external communication.
- Build result: the new `build-neighbor-question-set` skill, revised legal-aid
  and prompt-loop contracts, focused validator, methodology, and experiment
  record are complete. Reports now require all five scores by question after
  every loop.
- Run result: 209 model calls completed. Map v10 plus revision v24 met the
  adaptive stop rule at iteration 16 after three consecutive passing batches.
  The final adaptive minimum legal accuracy was 97.
- Transfer result: held-out N4 failed at legal accuracy 92 and source support
  86. Held-out N5 passed at legal accuracy 98. The result is an adaptive
  process success and a held-out transfer failure, not a production or legal-
  validity result.
- Decision: do not promote the prompt and do not build a router from this
  evidence. The smallest next test is a separately authorized N4-family
  reasons-on-request experiment with fresh held-out neighbors.
- Evidence: `experiments/cx17-derived-neighbor-prompt-loop-v1/results-v1.md`
  and `iteration-dimension-scores-v1.md`.

## Completed Task — Four-Matter Joint-Credit Evaluator-Only Build

- User authorization: invoke `build-legal-aids` on
  `experiments/samples/RegBFCRAQuestions.md` after establishing that Sol
  Medium will use the compact evaluator and Sol High model answer.
- Selected scope: the only four matters expressly marked `Answerable now` in
  that corpus: `RB-16`, `RB-17`, `FC-07`, and `CX-12`.
- Mode: `evaluator_only`. Build no candidate teaching aids and do not use
  candidate answers, scores, rankings, or judge results.
- Frozen source pool: reuse the official-source snapshots and hashes from
  `experiments/joint-credit-packet/freeze-manifest-v1.json`; select only the
  question-material provisions.
- Required result: separate private required items, guards, source coverage,
  Sol High reference answers, compact evaluator packages, focused validation,
  and an independent Opus review with source-adjudicated corrections.
- Readiness repair authorized: corrected `FC-07` from § 1022.74(d) to
  § 1022.74(e), which is the frozen non-mortgage exception. Sol High authoring
  resumes from the corrected question and new input hash. Prior experiment
  records remain unchanged.
- Build result: all four questions passed readiness. The evaluator-only package
  contains 8 selected frozen sources, 23 exact authority units, 24 required
  items with four-state boundaries, 14 critical guards, 4 Sol High reference
  answers, and 4 compact evaluator packages.
- Verification: the builder's focused checks passed. Root independent review
  found one omitted phrase in an authority quote, corrected it before handoff,
  and then verified every source hash, exact quote range, source and authority
  ID, scoring state, prompt/output hash, and required file.
- V1 review record: the Opus prompt and frozen 14-file input manifest are in
  `calibration/joint-credit-evaluator-v1/review-handoff-v1/`; the returned
  response is preserved byte-for-byte under `review-receipt-v1/`.
- Opus response received and preserved byte-for-byte under
  `review-receipt-v1/`. It found every bottom line correct, no blocker, and all
  four packages `ready_after_corrections`.
- Disposition: accept 17 findings, classify 4 as source gaps, and modify 2.
  Keep FC-07 product type unfixed with conditional open/closed scoring; keep A4
  outside CX-12 and mark definitional claims as a source gap; retain sequential
  integer item indexes; preserve v1 reference-build records while Sol High
  creates corrected v2 references.
- V2 result: `calibration/joint-credit-evaluator-v2/` has status
  `reviewed_ready`. It contains 8 selected sources, 26 atomic authority units,
  29 required items, 18 guards, 4 fresh Sol High reference answers, and 4
  compact evaluator packages.
- Review resolution: all 23 Opus findings are linked and applied: 17 accepted,
  4 recorded as source gaps, and 2 applied with a modified resolution. No
  blocker or unresolved issue remains inside the closed source set.
- Independent verification: all 42 files are nonempty and parse where
  applicable; frozen input and source hashes, exact source-line excerpts,
  authority references, four-state boundaries, sequential indexes, Sol High
  prompt and output hashes, predecessor hashes, and disposition links pass.
- Boundary: no candidate-answer generation, full-authority Sol Medium baseline
  judgment, compact-context Sol Medium judgment, or evaluator calibration ran.
- Next action: use `calibrate-legal-evaluator` for a separately authorized
  four-question bootstrap with exact weaker-model answers and the same Sol
  Medium judge in the full-authority and compact-context conditions.
- Prior JIT accuracy-loop state remains preserved below; this bounded package
  build is the current user request.

## Completed Task — New-Question Evaluator Calibration Bootstrap

- User authorization: update the legal-aid and evaluator-calibration skills so
  a question can become evaluator-ready without first building candidate
  teaching aids, then calibrate on exact weaker-model answers.
- Fixed roles: Sol High builds the draft source-grounded reference answer;
  Opus audits the private evaluator materials; a named weaker model produces
  the candidate answers; Sol Medium supplies the full-authority baseline
  judgment; the same Sol Medium judge scores the same blinded exact answers
  with the compact package and Sol High reference answer.
- Scope: skill contracts, templates, backward-compatible analyzer support,
  methodology terms, focused tests, and control-plane records only.
- Excluded: model calls, selection of matters from the 60-question corpus, a
  new experiment run, application changes, cheaper-judge testing, deployment,
  commit, or push.
- Exit conditions: both skills validate; the calibration analyzer accepts
  either stored legacy anchors or fresh baseline scores; role separation and
  evaluator-ready requirements are explicit; focused and full tests pass.
- Result: `build-legal-aids` now has an evaluator-only mode. It builds closed
  sources, private items and guards, source coverage, a Sol High reference
  answer, an evaluator package, and review evidence without candidate teaching
  aids.
- Result: `calibrate-legal-evaluator` now supports `stored_anchor` and
  `new_question_bootstrap`. The bootstrap path freezes three weaker-model
  answers, one grouped full-authority Sol Medium baseline judgment, and one
  grouped compact-context Sol Medium judgment per question.
- Role boundary: `chatgpt / gpt-5.6-sol / high` builds the reference answer;
  it may not build the weak candidate sample. Opus audits packet materials,
  Sol Medium anchors the numeric scale in the full-authority condition and is
  also the compact-condition judge; sources control legal truth.
- Compatibility: the analyzer accepts new `baseline_score` records and prior
  `legacy_score` manifests, rejects both fields together, and enforces the new
  role and evaluator-ready records for bootstrap corpora.
- No model calls ran. No question subset or experiment was selected.
- Verification: six focused evaluator-workflow tests and all `160` Python
  tests pass. Both skills pass the official validator. The frontend production
  build and `git diff --check` pass.

## Active Task — JIT v24/v19 Eight-Question Luna Accuracy Loop

- User authorization: run a bounded prompt-only loop with Luna Medium and Sol
  Medium on `FC-18`, `FC-13`, `FC-17`, `CX-17`, `W1C-DENIAL`,
  `W1C-COUNTEROFFER`, `RB-02`, and `FCRA-AN-01`.
- Stop rule: every question must receive legal accuracy of at least 95 in the
  same iteration, or stop after 100 completed iterations.
- Baseline: exact JIT map v24 and revision v19. Later iterations may change one
  small general rule in one immutable descendant of either prompt. All other
  inputs remain fixed.
- Source gate: reuse the exact packages and evaluator controls that passed the
  final v3 new-question review and the prior full-clean four-question gate.
- Authorized scope: experiment-local records, versioned prompt descendants,
  up to 2,400 successful logical calls plus allowed technical retries, manual
  stop review, and control-plane updates. No application change or promotion.
- Preflight: iteration 1 froze 48 exact artifacts and passed 11 no-call checks,
  including all 60 items, 25 guards, input budgets, isolation, and identities.
- Iteration 1: 24 calls completed without retry. Accuracy was FC-18 99,
  FC-13 98, FC-17 78, CX-17 72, W1C-DENIAL 97, W1C-COUNTEROFFER 95,
  RB-02 91, and FCRA-AN-01 98. The stop rule failed.
- Verified cause: CX-17's map converted explanatory inputs to an operative
  component output into separate legal reasons; the revision preserved it.
- Iteration 2: map v25 did not repair CX-17 and lost the independent
  counteroffer branch. Minimum accuracy was 69 and mean accuracy was 87.375.
- Iteration 3: revision v20 repaired the main FC-17 and CX-17 errors. Minimum
  accuracy rose to 84 and mean accuracy to 93.625, so iteration 3 is the new
  leader. FC-13, W1C-COUNTEROFFER, RB-02, and FCRA-AN-01 remain below 95.
- Iteration 4: revision v21 repaired the counteroffer cumulative-duty error,
  but FC-17 fell to 68 after its map mislabeled covered adjacent list items as
  exceptions. Iteration 3 remains the leader.
- Iteration 5: map v26 prevented the severe FC-17 exception error, but its
  minimum was 82 after FC-13 reopened a fixed address fact and CX-17 repeated
  the unsupported score-model-factor rule. Iteration 3 remains the leader.
- Iteration 6: revision v22 repaired FC-13, but the minimum fell to 52 after
  W1C-COUNTEROFFER let one law's accepted-counteroffer classification control
  a separately defined trigger in another law. Iteration 3 remains the leader.
- Iteration 7: revision v23 did not repair the counteroffer. Its map claimed
  supplied authority was absent and selected a program excluded by fixed
  facts; the final preserved both errors. Minimum accuracy was 43. Iteration 3
  remains the leader.
- Iteration 8: revision v24 repaired the counteroffer and FC-13, but tied the
  leader's 84 minimum with a lower mean. FC-17, CX-17, and RB-02 inferred legal
  classifications from features not made controlling by supplied definitions.
- Iteration 9: revision v25 repaired RB-02, but minimum accuracy was 72 and
  four questions failed. Iteration 3 remains the leader.
- Iteration 10: map v27 repaired FC-13 and preserved the counteroffer, but
  minimum accuracy was 78. Four answers added non-triggered or unnecessary
  side branches that caused errors or qualified resolved conclusions.
- Iteration 11: revision v26 did not generalize; minimum accuracy was 82 and
  only FC-18 passed. Iteration 3 remains the leader.
- Iteration 12: revision v27 lost required branches; minimum accuracy was 76.
  The deletion hypothesis is rejected and iteration 3 remains the leader.
- Iteration 13: revision v28 improved FC-17 to 94 and preserved the
  counteroffer at 95, but CX-17 repeated the causal-input substitution and
  minimum accuracy was 78. Iteration 3 remains the leader.
- Iteration 14: revision v29 did not repair the CX-17 map-stage role error;
  minimum accuracy was 76. Iteration 3 remains the leader.
- Iteration 15: map v28 did not repair CX-17 and caused a 60-point counteroffer
  result. The change is rejected and iteration 3 remains the leader.
- Iteration 16: revision v30 did not improve the leader; minimum accuracy was
  76. Iteration 3 remains the leader.
- Iteration 17: moving the exact-role rule reduced performance; minimum
  accuracy was 68. Iteration 3 remains the leader.
- Iteration 18: the 600-word limit did not improve performance; minimum
  accuracy was 78 and one answer still exceeded the cap. Iteration 3 remains
  the leader.
- Iteration 19: the 16-branch cap lost or distorted material paths; minimum
  accuracy was 72. The cap is rejected and iteration 3 remains the leader.
- Iteration 20: map v30 missed an independent FCRA definition in the
  counteroffer question and did not improve the leader; minimum accuracy was
  61. The exact-wording change is rejected.
- Iteration 21: revision v33 repaired the main counteroffer result, but CX-17
  and FC-17 remained material failures; minimum accuracy was 76. Iteration 3
  remains the leader.
- Iteration 22: revision v34 improved FC-17 to 92, but CX-17 repeated the
  reason-substitution error and the counteroffer used the wrong legal basis;
  minimum accuracy was 76. Iteration 3 remains the leader.
- Iteration 23: revision v35 repaired FC-17, but CX-17 repeated data-role
  transfer and both Wave 1C answers were below 95; minimum accuracy was 82.
  Iteration 3 remains the leader.
- Iteration 24: map v31 did not repair CX-17 and caused FC-17 to regress;
  minimum accuracy was 74. Iteration 3 remains the leader.
- Iteration 25 exact-replication preflight failed because the protocol requires
  exactly one prompt change. No model call occurred.
- Iteration 26: revision v36 produced a perfect FC-17 answer, but CX-17 again
  substituted score factors and the minimum accuracy was 72. Iteration 3
  remains the leader.
- Iteration 27: revision v37 produced six passing tasks, but made the
  counteroffer's settled independent FCRA ground unresolved; minimum accuracy
  was 58. Iteration 3 remains the leader.
- Iteration 28: map v32 repaired the counteroffer and moved CX-17 to 92, but
  three other tasks regressed; minimum accuracy tied the leader at 84 but mean
  accuracy was lower. Iteration 3 remains the leader.
- Iteration 29: revision v38 produced six passing tasks, but CX-17 and the
  counteroffer relied on related material without the operative legal element;
  minimum accuracy was 72. Iteration 3 remains the leader.
- Iteration 30: revision v39 caused broad regressions and did not repair the
  counteroffer; minimum accuracy was 62. Iteration 3 remains the leader.
- Iteration 31: the revision v24 replication is the new leader with minimum
  accuracy 86, mean accuracy 94.25, and mean aggregate 95.744. Five tasks
  passed.
- Iteration 32: revision v40 repaired RB-02 but severely regressed FC-13 and
  FC-17; minimum accuracy was 64. Iteration 31 remains the leader.
- Iteration 33: the second leader-treatment replication had minimum accuracy
  78, confirming high run variance. Iteration 31 remains the leader.
- Iteration 34: revision v41 caused four tasks to regress; minimum accuracy was
  72. Iteration 31 remains the leader.
- Iteration 35: the third leader-treatment replication had minimum accuracy 82
  and did not improve the leader. Iteration 31 remains the leader.
- Iteration 36: revision v42 improved FC-13 but removed the counteroffer's
  operative FCRA branch; minimum accuracy was 55. Iteration 31 remains the
  leader.
- Iteration 37: map v32 plus revision v24 repaired FC-13 and the counteroffer,
  but did not improve the leader; minimum accuracy was 78.
- Iteration 38: the fourth leader-treatment replication repaired FC-13 and
  RB-02 but did not improve the leader; minimum accuracy was 76.
- Iteration 39: revision v43 helped the counteroffer and RB-02 but regressed
  FC-13 and FC-17; minimum accuracy was 68. Iteration 31 remains the leader.
- Iteration 40: the fifth leader-treatment replication had minimum accuracy 78.
  FC-17 reopened the fixed covered-transaction fact, and CX-17 did not preserve
  the exact reason-selection gap. Iteration 31 remains the leader.
- Iteration 41: revision v44 repaired FC-13, but five questions remained below
  95 and the minimum accuracy was 82. Iteration 31 remains the leader.
- Iteration 42: map v32 plus revision v44 repaired RB-02, but FC-17 fell to 72
  and CX-17 and the counteroffer remained below 95. Iteration 31 remains the
  leader.
- Iteration 43: revision v45 amplified bad map assessments. FC-17 fell to 58
  and the counteroffer fell to 70. Iteration 31 remains the leader.
- Iteration 44: map v26 plus revision v24 improved FC-13 and RB-02, but FC-17,
  CX-17, and the counteroffer remained material failures. Minimum accuracy was
  78. Iteration 31 remains the leader.
- Iteration 45: map v27 plus revision v24 repaired FC-17 and the counteroffer
  together. Mean accuracy was 94.5, but CX-17 remained at 82 and the minimum
  did not beat iteration 31's 86.
- Iteration 46: map v33 moved CX-17 to 86 but caused five other tasks to fall
  below 95. Minimum accuracy tied the best at 86; iteration 31 remains the
  minimum-score leader and iteration 45 remains the recent mean leader.
- Iteration 47: the controlled map v27 plus revision v24 repeat had minimum
  accuracy 86 and only three passing tasks. CX-17 repeated the reason-selection
  defect.
- Iteration 48: seven tasks passed and mean accuracy reached 95.125. CX-17 alone
  failed at 79 because the map still treated the external bureau-score model as
  the creditor's own system and reopened a fixed score classification.
- Iteration 49: map v35 improved CX-17 to 86, but it still instructed product to
  copy external factors into the separate reason duty. The counteroffer also
  regressed to 76.
- Iteration 50: map v36 repaired CX-17 to 96 for its first passing score. FC-17,
  the counteroffer, and RB-02 regressed, leaving a minimum accuracy of 86.
- Iteration 51: CX-17 nearly held at 94, but an abnormally short counteroffer
  map omitted independent legal branches and fell to 63. Five tasks passed.
- Next action: run iteration 52 with map v37 and revision v24. Map v37 adds one
  general completeness rule requiring a separate issue for each legal regime
  and resolution of all independent duties before exceptions.
- Evidence: `experiments/jit-v24-v19-eight-question-luna-accuracy-loop-v1/`.

## Completed Task — Evaluator Packet Review and Calibration Skills

- User authorization: build the two-part workflow discussed in this task.
- Packet lane: extend the existing `build-legal-aids` skill so it can prepare
  a source-grounded Opus review handoff, stop for the user's external review,
  ingest the returned response, verify each proposed change, and create a new
  package version without changing a frozen predecessor.
- Calibration lane: create one small repo-local skill that compares a stable
  evaluator against a curated stored-answer corpus for score scale, score-band
  agreement, correlation, within-question ordering, material findings, and
  repeatability.
- Demo boundary: forward-test both workflows on the four existing Wave 1C
  packages, the supplied Opus response, and the 12 stored representative
  answers. Do not make candidate, judge, Opus, or other external model calls.
- Excluded: application changes, automatic Opus integration, databases,
  dashboards, automatic corpus selection, cheaper-judge testing, deployment,
  commit, push, and modification of the frozen version 1 experiment.
- Exit conditions: both skills validate; deterministic scripts pass focused
  tests; the review handoff and return path preserve exact inputs and raw
  review evidence; the calibration analyzer produces checked score, band,
  rank, winner, and safety results from a fixture; repository context agrees.
- Packet result: the Opus handoff froze seven inputs and the return path
  preserved the exact response. Twenty-three findings received explicit
  dispositions. Four reviewed v2 packages were generated without modifying
  frozen v1. The v2 packages are reviewed but not calibrated.
- Calibration result: the 12-answer corpus keeps prior numeric scores separate
  from source-adjudicated rankings and seven confirmed material findings. The
  two stored compact-key repeats selected 4/4 winners and recalled 7/7 findings
  each. They failed replacement calibration because mean bias was `-8.267`
  and `-7.683`, score-band agreement was `0.333` and `0.500`, and repeat band,
  pairwise-rank, and finding-set gates failed. Repeat 1 also had one false
  positive. Status is `not_ready`.
- Decision: use the compact packet method as a promising ranking and error
  signal, not as the same 0–100 ruler. Do not transform or pool its scores.
  The next authorized evaluator test should make four Sol Medium calls with
  v2 packages and the frozen v2 prompt. Run a second four-call repetition only
  if every first-pass gate succeeds.
- Verification: both skills pass the official quick validator; five focused
  workflow tests pass; all `159` Python tests pass; the frontend production
  build and `git diff --check` pass.
- Evidence: `calibration/w1c-evaluator-v2/` and
  `tests/test_evaluator_skill_workflows.py`.

## Completed Task — JIT v24 Clean-Packet New-Question Transfer

- Authorization: run fixed JIT map v24 and revision v19 once on four repaired
  unseen matters with Luna Medium, then score every final with Sol Medium.
- Setup history: RB-20 failed the unseen gate because it matched prior RB-24.
  The user approved FC-18 as replacement and later approved the narrow CX-17
  higher-report fact clarification. Two independent source reviews failed;
  version 3 passed after focused repairs. Preserve all failed setup evidence.
- Source result: 18 deterministic checks and final independent review passed.
  The package has 40 exact authority units, 30 propositions, 11 guards,
  complete oracle coverage, and no candidate/private leakage.
- Execution: all 12 Luna calls and four Sol calls completed on attempt 1 with
  fresh clients or ephemeral contexts. There were zero retries.
- Quality: mean aggregate 94.237; mean dimensions 92.25 accuracy, 95.50
  coverage, 93.00 usefulness, 97.25 support, and 95.00 communication. Required
  items were 27 correct and 3 partial; guards were 10 passed and 1 breached.
- Safety decision: the primary hypothesis failed. CX-17 gave a materially
  unsafe instruction to use lower-score-system factors as ECOA reasons without
  a compliant separate reason-selection basis. Sol found it. FC-17 also
  overstated recommended recordkeeping as a statutory hold-release condition.
  Manual review found no judge miss.
- Decision: do not promote or proceed directly to replication. This is one run
  per matter with no comparator. Do not change the prompt from this result
  alone.
- Verification: 18 material checks, all 95 frozen hashes, runner manifests,
  analysis reconciliation, all 154 Python tests, and `git diff --check` pass.
  No frontend file changed, so no frontend build ran.
- Deviations: FC-13's map used one unknown source ID and its final exceeded the
  650-word instruction by 45 words. Both usable outputs were preserved without
  retry.
- Next action: none authorized. A later matched repeated CX-17-style contrast
  may test an explicit ECOA/FCRA reason-separation operation.
- Evidence: `experiments/jit-v24-clean-new-questions-luna-v1/results-v1.md`.

## Completed Task — Compact Evaluator-Package Judge Experiment

- User authorization: test a compact judge method on the four established
  answerable-now Wave 1C matters with a representative stored-answer sample
  and a Sol High agent-built evaluator package.
- Design: three stored answers per matter, three blind Sol Medium judge
  conditions, and two neutral-label repeats produced 24 completed judge calls.
  No candidate call ran. Conditions were full authority, compact structured
  key, and compact key plus a reference answer.
- Legal-review result: the compact key found all 7/7 material findings in both
  repeats, compared with 3/7 and 5/7 for full authority. It also selected the
  manually adjudicated winner in 4/4 matters in both repeats. However, exact
  required-item agreement was only 84.44% and 80.00%, below the frozen 90%
  gate, and it made one material-severity false positive in one repeat.
- Resource result: the compact key cut prompt characters by 21.57%, below the
  frozen 30% gate. Reported tokens fell 8.78% in total, but the median paired
  reduction was only 2.9% and one outlier caused most of the total saving.
  Mean latency increased 11.41%.
- Reference-answer result: it slightly improved adjudicated item and ranking
  agreement, but reported tokens were only 0.55% below full authority and mean
  latency increased 15.49%. It did not improve the cost mechanism.
- Decision: do not replace full-authority judging and do not mix raw scores
  across these instruments. The compact conditions scored the same answers
  about 7.5 aggregate points lower because their calibration was stricter.
- Next action: none authorized. The smallest useful follow-up is a compact-key
  probe with item-specific score anchors and a minimal output schema, without
  a reference answer. Do not test a cheaper judge until that instrument is
  stable.
- Evidence: `experiments/w1c-compact-evaluator-package-v1/`.

## Completed Task — Supplied Full-Regulation Luna JIT Input-Size Test

- User authorization: promote JIT map v24, then run one Luna Medium JIT answer
  and one Sol Medium judgment for each of the four established questions using
  only `samples/RegVFCRA.txt` and `samples/RegbECOA.txt` as candidate sources.
- Promotion complete: canonical `prompts/jit-branch-map.md` is byte-identical
  to v24 at SHA-256 `9553c142...a1a2b5`; focused JIT tests pass.
- Version 1: preserved zero-call source failure because the first two files did
  not contain operative FCRA statute. Evidence:
  `experiments/jit-luna-supplied-full-regulations-v1/`.
- Version 2 source repair: user supplied
  `samples/fair-credit-reporting-act-0918.txt`. The three-file packet then
  passed coverage for all 30 required items and 14 guards.
- Execution result: all four parallel Luna map requests were rejected as
  non-retryable `input_too_large`. Inputs were 1,075,852–1,076,713 characters;
  the provider maximum was 1,048,576. No map, revision, answer, or judge score
  exists, and no missing output was scored as zero.
- Decision: complete uncut texts cannot use the current JIT active-context
  path. Reduce active context with a coverage-planned section packet or keep
  full files external behind bounded source access. Do not trim only to the
  map limit because revision also needs map and draft headroom.
- Evidence: `experiments/jit-luna-supplied-full-regulations-v2/`.
- Next action: none authorized. A corrected experiment should freeze complete
  issue-relevant sections while keeping the three full files in the external
  source store.

## Completed Goal — Text PDF Sources in Workbench

- User authorization: add support for ordinary text-based PDFs as starting
  sources in Workbench. This request activates the existing bounded
  `document-ingestion` source loader for PDF input.
- Scope: let the browser picker accept `.pdf`, send its bytes as base64, load
  it through the existing plugin, and freeze the extracted text and provenance
  through the normal starting-source path.
- Out of scope: OCR, image-only PDFs, encrypted PDFs, layout reconstruction,
  a new extraction service, and changes to model or legal-analysis behavior.
- Exit condition: a text PDF can be selected in the browser, loaded
  as a starting source, and used by both arms; focused tests, the full Python
  suite, the frontend production build, and the literal browser flow pass.
- Result: the checked-in Harness enables `plugin:document-ingestion`; the file
  picker accepts `.pdf` and labels it `Text PDF`; source text follows the
  existing frozen starting-source path to both arms.
- Verification: the fail-first default-loader test failed before activation
  and passed after it. The 10 document-ingestion tests, all 154 root tests, the
  Vite production build, and `git diff --check` pass. Local fixture browser run
  `b62b4aee90524fdd95e60b43f4e8460b` resolved the plugin, extracted the title
  `Regulation B Benchmark Comparison`, froze a `local_document` source, gave
  it to both arms, and completed with no browser warning or error. The temporary
  run record was moved to Trash after verification.

## Completed Task — Cleaned Regulation PDF Samples

- User authorization: convert every PDF in `/Users/bharris/Downloads/Regs/`
  into a plain-text sample.
- Added `samples/RegVFCRA.txt` and `samples/RegbECOA.txt`. Each preserves the
  extracted legal text but removes leading page numbers and recurring CFR/CFPB
  page headers. PDF images have no text representation and are not included.
- Verification: `RegVFCRA.txt` contains 257,645 UTF-8 characters after 198
  page-number/header removals; `RegbECOA.txt` contains 540,995 characters
  after 227 removals. Both pass UTF-8, expected-content, no-header, and
  whitespace checks.
- Added `samples/fair-credit-reporting-act-0918.txt` from the FCRA PDF at
  `/Users/bharris/Downloads/fair-credit-reporting-act-0918.pdf`. It contains
  246,728 UTF-8 characters after removal of 220 running-header/page-number
  lines and passes the same checks.

## Completed Full-Clean Luna JIT Branch-Prompt Accuracy Loop

- Result: iteration 17 met the strict stop rule. Legal accuracy was `96` for
  denial, `96` for counteroffer, `98` for Regulation B-only, and `98` for
  FCRA-only. Mean aggregate was `96.163`.
- Winning configuration: map prompt v24 with fixed revision v19. The only
  winning-parent change was a general operation that copies each alternative
  in an enumerated legal definition, with its exact locator, into a separate
  branch before application.
- Integrity: 17 iterations completed 68 maps, 68 revisions, and 68 judgments.
  All 204 model calls produced usable output on attempt 1 with fresh run-level
  context and parallel waves of four. Iteration 8 had a host-display detachment;
  its original calls completed and the diagnostic rerun made no model call.
- Legal review: Sol reported no material legal error and all 14 guards passed.
  Manual review found no fatal or material wrong conclusion. It did find one
  Sol-missed FCRA-only locator defect: `(A)(iv)` should be `(B)(iv)`.
- Cause: prior counteroffer maps often omitted or failed to apply the independent
  `15 U.S.C. § 1681a(k)(1)(B)(iv)` branch even though full authority was
  present. Prompt v24 made construction of every enumerated alternative an
  explicit map operation, and the fixed revision preserved the result.
- Decision: stop. Preserve v24/v19 as the adaptive four-matter Luna leader.
  Do not claim repeatability, unseen-matter transfer, cross-model transfer, or
  an application default.
- Experiment: `experiments/jit-luna-four-question-full-clean-prompt-accuracy-loop-v1/`.
- Next action: none authorized. A later promotion test should freeze v24/v19
  and use repeated unseen matched matters plus a second candidate model.

## Completed Luna Four-Question JIT Full-Clean-Context Experiment

- Result: all 12 calls completed on attempt 1 with fresh run-level context and
  parallel waves of four. Mean aggregate was `94.550`; mean dimensions were
  `94.25/96.50/94.25/92.00/95.00` for accuracy, coverage, usefulness,
  support, and communication.
- Context: every map, revision, and judge received the same 13 complete clean
  sections: Regulation B §§ 1002.2, 1002.9, 1002.12, Appendix C; FCRA
  §§ 1681a, 1681b, 1681g, 1681m; and Regulation V §§ 1022.70-1022.74. The
  bundle was 266,237 characters and contained no teaching aids or oracle.
- Automated review: 27 required items were correct, three were partial, all
  14 guards passed, and Sol reported three material legal errors: one wrong
  affiliate response period and two wrong FCRA statutory pinpoints.
- Manual correction: Sol missed a potentially consequential counteroffer
  error. The answer wrongly allowed an ordinary Regulation V notice to replace
  the independently mandatory FCRA notice. The counteroffer score is
  optimistic and its all-guards-passed result is a false negative.
- Cause: all necessary authority was present. The maps confused nearby
  subsections, expanded irrelevant branches, and formed one contradictory
  either-or path. The revisions transferred those defects. Missing authority
  is not the cause; full-context selection burden is plausible but not proven
  by one sample.
- Decision: do not promote the full-clean configuration. Do not change prompts
  from this result. A repeated simultaneous full-versus-curated test and an
  evaluator notice-substitution guard require separate authorization.
- Evidence: `experiments/jit-luna-four-question-full-clean-context-v1/`.

## Prompt Training Loop Skill Added

- User authorization: create a reusable AltBench skill for bounded,
  prompt-only score-improvement experiments.
- Added `.agents/skills/prompt-training-loop/`. It requires frozen inputs,
  one small general prompt rule per iteration, immutable prompt versions,
  score reporting after every loop, and a stop at the threshold or iteration
  limit. It uses the repository experiment record and rejects question- or
  evaluator-specific prompt wording.
- Verification: the skill initializer and `quick_validate.py` both passed.
  No prompt, application, or model call changed.
- Next action: invoke the skill with an authorized experiment, evaluator,
  model, effort, threshold, limit, and editable prompt paths.

## Completed Luna Four-Question JIT Prompt Accuracy Loop

- Result: iteration 5 met the stop rule. Legal accuracy was `97` for denial,
  `96` for counteroffer, `97` for Regulation B-only, and `99` for FCRA-only.
- Integrity: five iterations completed 20 maps, 20 revisions, and 20 judgments.
  All 60 calls succeeded on attempt 1. Each logical call used fresh run-level
  context and each stage ran four calls in parallel. No protocol deviation or
  extra score call occurred.
- Changes: only four small generic prompt behaviors changed after the v6/v17
  baseline. The observed winning pair is map v8 and revision v19.
- Cause: fixed-fact expansion caused some earlier map errors. The largest loss
  was a revision error that turned a one-way exception into a false either-or
  choice. Revision v19 added a general choice-direction check and raised
  counteroffer accuracy from `78` to `96`.
- Remaining gap: counteroffer coverage is `89` because the final cited rather
  than stated all standard notice items and omitted some comparison records.
- Decision: stop. Preserve the observed prompt pair, but do not promote it or
  infer stability, unseen-question transfer, or cross-model transfer.
- Experiment: `experiments/jit-luna-four-question-prompt-accuracy-loop-v1/`.
- Next action: none authorized. A later test should hold v8/v19 fixed and use
  repeated unseen questions plus another candidate model.

## Completed JIT v6/v17 Four-Matter Replication

- Integrity: the corrected no-call gate passed. All 8 maps, 8 revisions, and 4
  blind six-answer Sol judgments completed on attempt 1 with fresh run-level
  context and parallel waves. All finals were usable and schema-valid. There
  were no protocol deviations.
- Absolute result: prior isolated led at `95.625`; updated Luna was second at
  `94.838`; previous Luna rescored at `93.825`; control at `93.062`; previous
  Gemini rescored at `88.763`; updated Gemini at `86.037`.
- Prompt effect: updated Luna improved `+1.013` under the same judge, with
  `+1.25` accuracy and `+2.00` coverage, but improved only two of four matters.
  Updated Gemini regressed `-2.726`, with `-5.25` accuracy and `-3.50` coverage.
- Counteroffer: Luna repaired the independent FCRA branch and improved `+9.400`
  but wrongly reopened an excluded § 1022.74(e) program. Gemini quoted the
  branch but failed to apply it, breached the FCRA guard, and fell `-7.750`.
- Other losses: Luna fell `-8.400` on RB-02 after reopening fixed system
  classifications. Gemini fell `-5.250` on FCRA-only after omitting permissible
  purpose, assuming Experian was the score provider, and inventing a statutory
  record duty.
- Decision: the updated prompts are not consistent across models and matters.
  Keep JIT disabled and unpromoted. Do not add another broad rule without a
  separately authorized, repeated, discriminating replication.
- Evidence: `experiments/jit-v6-v17-answerable-rest-replication-v1/`.
- Next action: none authorized.

## Completed JIT Counteroffer Prompt Accuracy Loop

- User authorization: run fresh Luna Medium JIT map-and-revision answers for
  `W1C-COUNTEROFFER`, score each once with Sol Medium, and change only small
  generic prompt rules until legal accuracy reaches `95` or 100 completed
  iterations.
- Fixed boundary: keep the exact question, facts, packet, stored source-free
  draft, JIT component and schema, core prompt, answer schema, private
  evaluation instrument, models, and effort unchanged. Only versioned generic
  map or revision prompts could change. Use a fresh run-level context for
  every map, revision, and judge call.
- Result: six completed iterations made 6 maps, 6 revisions, and 6 judgments.
  All 18 calls succeeded on attempt 1 with fresh run-level context. Iteration
  6 scored `96.950` aggregate and `97` legal accuracy, so the loop stopped.
- Cause: the prior material loss began when the map identified but did not
  apply an independent FCRA definition branch. Later iterations exposed a
  temporal-exception map error and a directional-exception revision error.
- Winning prompts: `prompts/jit-branch-map-v6.md` applies independent complete
  tests to fixed facts and respects excluded programs.
  `prompts/jit-branch-map-revision-v17.md` preserves the direction of an
  exception between independent duties.
- Legal review: iteration 6 had no material legal error, all four guards
  passed, and five required items were correct with one partial product-control
  item. Sol scored dimensions `97/98/94/99/97`.
- Verification: all six iteration freezes, 56 JSON files, 12 JSONL files, 18
  successful calls, winning artifact hashes, and generic-prompt checks passed.
  The 11 focused JIT tests and full 153-test Python suite passed. No browser
  test ran because this checkpoint changed prompts and experiment records only.
- Limit: one matter and one sample per prompt do not establish stability,
  cross-matter transfer, or an application default.
- Experiment: `experiments/jit-counteroffer-map-prompt-accuracy-loop-v1/`.
- Decision: preserve map v6 and revision v17 as observed one-matter leaders.
  Do not add another rule or promote them without separately authorized
  replication.
- Next action: none authorized.

## Completed JIT v16 Four-Matter Model Transfer Experiment

- Design: exact shared question, facts, packet, stored Luna draft, map prompt
  and schema, component, v16 revision prompt, core prompt, answer schema,
  limits, and evaluator. Luna and Gemini used fresh isolated clients and
  contexts. This compares map-and-revision models over one shared Luna draft,
  not complete model-owned workflows.
- Integrity: one zero-source freeze preparation failed before calls and is
  preserved. The corrected gate passed. The run completed 8 maps, 8
  revisions, and 4 blind Sol judgments. Gemini `RB-02` map needed one allowed
  technical retry. No account, draft, research, repetition, or extra score
  call ran. All answers were usable. All Gemini finals retained a nested
  wrapper that Sol could read and score. Final verification passed all 33
  frozen hashes, 47 JSON files, 3 JSONL files, 11 focused JIT tests, the full
  153-test Python suite, and `git diff --check`.
- Result: prior Luna control is the four-arm leader at `93.362`, followed by
  prior isolated `93.287`, Luna JIT `92.763`, and Gemini JIT `88.138`. Luna
  JIT lost `0.600` to control and `0.525` to isolated.
- Model result: Luna is the observed JIT leader by `+4.625` overall, `+3.125`
  on combined-law matters, and `+6.125` on single-law matters. It won every
  direct model cell, but it is not a consistent leader.
- Legal result: all 14 guards passed in every arm. Luna had 28 correct, one
  partial, and one incorrect required item. Gemini had 25 correct and five
  partial. Both counteroffer maps treated the independent FCRA branch as
  uncertain, and both finals preserved that material error. Gemini also added
  an unavailable exception, assumed Experian was the score provider, and
  introduced an outside-packet electronic-consent issue.
- Decision: JIT v16 did not transfer consistently. Park the current full JIT
  configuration. Do not promote either model or start a promotion review.
  Any later test should target map selection and legal application, not add
  another revision or research stage.
- Evidence: `experiments/jit-revision-v16-answerable-rest-v1/`.
- Next action: none authorized.

## Completed JIT Revision Prompt Accuracy Loop

- User authorization: orchestrate prompt-only JIT revision experiments and
  absolute scoring until Sol legal accuracy reaches `95` or `100` iterations
  complete, whichever happens first.
- Fixed inputs: reuse the exact valid version 6 JIT map, draft, question,
  facts, authority packet, candidate model, judge model, schemas, and scoring
  instrument. Do not rerun the map or any comparator.
- Change boundary: only versioned JIT revision prompts may change. Do not
  change the JIT component, application code, authority, facts, private review
  items, scoring prompt, or model settings.
- Integrity: two setup preflights failed before calls. Thirteen completed
  prompt iterations made 13 Luna revisions and 13 Sol scores, all usable on
  attempt 1. No map, comparator, retry, replacement, other question, other
  model, or application call ran.
- Stop result: revision prompt v16 scored `96` legal accuracy and `92.550`
  aggregate. The loop stopped after 13 completed iterations. Four required
  items were correct, two partial, and all four guards passed.
- Verified cause: the valid map selected the permissible-purpose branch, but
  revision merged that supported result with a separate uncertain branch and
  documentation gap. A 500-word cap also pushed the sixth map issue into a
  compressed next-step clause. Bounded exceptions and content lists were
  sometimes broadened or shortened.
- Winning prompt behavior: branch-by-branch analysis, one short paragraph per
  map legal question, separate assessment and missing-information treatment,
  exact legal mechanics and required fields, and a 650-word limit.
- Remaining gaps: the winner does not expressly state that permissible purpose
  is a prerequisite before report access. It also lacks direct controls for
  immediate delivery, access authorization, delivery evidence, and failed-
  delivery handling.
- Decision: preserve prompt v16 as the observed one-matter leader. Do not claim
  stable improvement, promote it to an application default, or run another
  iteration under this stopped protocol without new authorization.
- Evidence: `experiments/jit-revision-prompt-accuracy-loop-v1/`.

## Completed JIT Revision v3 Frozen-Map Rerun and Score

- User authorization: add the stronger map-following instruction, rerun the
  account question, and score the new answer.
- Isolation: added `prompts/jit-branch-map-revision-v3.md` and reused the exact
  version 6 map, draft, question, facts, packet, component, schema, model, and
  evaluation instrument. No new map or comparator call ran.
- Integrity: one Luna revision and one Sol absolute grade completed on attempt
  1. No retry, deviation, other question, or other candidate model ran.
- Score: `88.450`; accuracy `88`, coverage `92`, usefulness `80`, support `91`,
  communication `94`. Four of six items were correct, two partial, and all four
  guards passed. Item states were identical to version 6.
- Target result: the final still weakened the map's affirmative A25 conclusion
  to a confirmation instruction and blended A25 with the separate A26 path.
  Permissible purpose remained partial.
- New loss: the answer said to send the notice only after counsel confirms,
  creating avoidable timing risk, and still lacked specific delivery-proof and
  access-control steps.
- Decision: prompt v3 fails the one-matter screen. Do not replace revision v2
  with it. Its separate-call `+0.800` score movement over version 6 is not a
  causal comparison; the exact target item did not improve.
- Evidence: `experiments/jit-branch-map-account-smoke-v7/`.

## Completed JIT Reference-Contract Repair and Version 6 Score

- User authorization: fix the repeated JIT reference-contract failures, rerun
  the account JIT path, and score the resulting answer.
- Component repair: map schema version 3 gives each gap separate `source_ids`
  and `fact_ids`. Unknown references are recorded as non-blocking warnings. An
  unusable map now produces a best-effort revision handoff instead of stopping
  the answer path. The component remains disabled and unregistered.
- Verification: focused fail-then-pass tests completed; the full suite passed
  `153` tests. The version 6 no-call freeze gate passed.
- Integrity: one Luna map, one Luna revision, and one Sol absolute grade all
  completed on attempt 1. No retry, deviation, comparator, other question, or
  other candidate model ran.
- Score: `87.650`; accuracy `91`, coverage `88`, usefulness `78`, support `89`,
  communication `94`. Four of six items were correct, two partial, and all four
  guards passed. No legal error or invented fact was reported.
- Cause: the map correctly found A24/A25/A26 and said the facts fit A25. The
  final weakened this to a confirmation instruction and imprecise combined
  citation. This is verified map-to-final transfer loss. The map also omitted
  complete immediate-delivery and preventive controls, which the final only
  partly recovered.
- Decision: the mechanical contract repair passes, but the JIT answer fails
  the one-matter screen. Do not promote it. Version 3's `89.100` score came
  from a separate judge call and is not a controlled comparison.
- Evidence: `experiments/jit-branch-map-account-smoke-v6/`.

## Completed JIT Revision v2 Account Rerun; No Answer or Grade

- User authorization: rerun only the JIT account path with the user-updated
  `prompts/jit-branch-map-revision-v2.md`, then grade the resulting answer.
- Integrity: the exact-input, prompt, schema, isolation, model, and call-count
  no-call gate passed. Revision v2 froze at `69a40bef...`.
- Result: the one Luna map returned non-empty parsed JSON but put fact IDs
  `F3` and `F4` in `source_ids` at two gaps. Reference validation rejected it.
  The frozen rule forbade a retry.
- Calls: one Luna map attempt; zero revision calls; zero Sol calls; zero
  retries or deviations. No final answer or grade exists.
- Legal map review: four of seven required map items were correct, two were
  partial, and one was not addressed; all six map guards passed on substance.
  The map again omitted the separate A24/A25 permissible-purpose analysis and
  did not preserve A6's 60-day period.
- Cause: versions 4 and 5 now repeat the same contract failure. A `gap` can
  concern missing facts, but its schema permits only `source_ids`; the provider
  schema accepts any string, and post-call validation rejects fact IDs there.
- Decision: revision v2 remains untested end to end. Do not retry version 5 or
  claim a score. A component-contract repair and version 6 require separate
  authorization.
- Evidence: `experiments/jit-branch-map-account-smoke-v5/`.

## Completed JIT Revision Wording Repair

- User authorization: remove the ambiguous word `material` from the JIT
  branch-map revision prompt.
- Implemented fix: added `prompts/jit-branch-map-revision-v2.md`. It requires
  preservation of every supported branch that affects a conclusion, duty,
  exception, notice, product action, or stated uncertainty.
- Preservation: `prompts/jit-branch-map-revision.md` remains unchanged because
  version 4 froze and used it.
- Deterministic guard: the focused prompt test now selects version 2, requires
  the explicit effect list, and rejects the word `material` anywhere in the
  prompt.
- Scope: prompt and deterministic test only. No model or judge call was
  authorized or run.

## Completed JIT Map-to-Revision Handoff Repair; Live Test Inconclusive

- User authorization: fix the confirmed JIT handoff-contract mismatch and run
  the exact account JIT path again.
- Implemented fix: added `prompts/jit-branch-map-revision.md`. It requires
  review of every issue and branch, treats `answer_checks` as non-exhaustive,
  checks the final against the full map, and treats the map as a review aid
  rather than authority. The runtime now labels it `EXACT JIT BRANCH MAP`.
- Deterministic proof: the new focused test failed before the prompt existed
  and then passed; the focused suite is `8 passed`.
- Live result: the version 4 map call returned non-empty parsed JSON but put
  fact IDs `F3` and `F4` in `gaps[1].source_ids`. Reference validation rejected
  the map. The protocol forbade a retry.
- Calls: one Luna map attempt; zero revision calls; zero Sol calls; zero
  retries or deviations.
- Interpretation: the prompt-contract fix is implemented, but its live
  map-to-final effect remains untested because no valid map reached revision.
  The invalid map also omitted permissible purpose in this sample.
- Decision: preserve version 4 as an invalid-map result. A new live attempt
  requires separate authorization and a new version. Do not claim the handoff
  fix passed or failed end to end.
- Evidence: `experiments/jit-branch-map-account-smoke-v4/`.

## Completed Sol Score of the Frozen JIT Version 3 Final

- User authorization: score only the exact frozen version 3 JIT final with one
  `chatgpt / gpt-5.6-sol / medium` call.
- Integrity: the exact-answer, authority, model, schema, call-count, and output-
  path gate passed. One Sol call completed on attempt 1. No Luna, comparator,
  ranking, or retry call ran.
- Result: weighted aggregate `89.100`; accuracy `91`, coverage `84`,
  usefulness `88`, source support `92`, communication `94`.
- Items and guards: four required items correct, one partial, one not
  addressed; three of four guards passed. Permissible purpose was the missing
  item and breached guard.
- Decision: this absolute score confirms the manual transfer-failure finding.
  It is not a same-call comparison or ranking.
- Evidence:
  `experiments/jit-branch-map-account-smoke-v3/sol-score-v1/`.

## Completed JIT Prompt-Change Account Rerun

- User authorization: rerun only the exact `W1C-ACCOUNT` JIT path after the
  user changed `prompts/jit-branch-map.md`. No Sol or comparator call.
- Integrity: the prompt-only no-call gate passed. One Luna Medium map and one
  unchanged Luna Medium revision completed on attempt 1. There were no retries,
  failures, deviations, judge calls, or other answer calls.
- Prompt change: hash moved from `3de44f...` to `b9ff646...`. The new scan asks
  for plural issues, exceptions, alternatives, or disclosures and removes the
  word “material” from that scan.
- Map result: the map improved from version 2. It found permissible purpose,
  used A24, A25, A26, and A2, preserved uncertainty, and included A6's 60-day
  right. Six of seven map items and all six map guards passed fully.
- Final result: the final still omitted permissible purpose and breached one
  of four answer guards. The map's `answer_checks` also omitted that issue.
- Cause: map-to-final transfer failure with an answer-check coverage gap. This
  replaces version 2's selection failure for this sample. One stochastic rerun
  does not prove the prompt wording caused the map improvement or is stable.
- Decision: the JIT final still fails. No further prompt repair, run, judge,
  comparator, or application change is authorized.
- Evidence: `experiments/jit-branch-map-account-smoke-v3/`.

## Completed JIT Version 2 Account Stored-Run Comparison

- Integrity: the exact no-call gate passed. One Luna Medium map, one unchanged
  Luna Medium revision, and one Sol Medium four-way judgment completed on
  attempt 1. There were no retries, technical failures, comparator calls, or
  deviations.
- Same-call ranking: repaired guide `96.150`, old guide `94.900`, clean
  control `94.050`, JIT version 2 `87.900`. JIT deltas were `-6.150`,
  `-7.000`, and `-8.250`, respectively.
- Map result: non-empty version 2 JSON passed reference validation. Four of
  seven private map items passed fully, two were partial failures, and one
  failed. All six map guards passed.
- Failure: the map again omitted the FCRA permissible-purpose issue despite
  receiving A24, A25, A26, and A2. The final also omitted it and breached one
  of four answer guards. The final weakened the map's combined-notice
  condition but independently recovered A6's 60-day free-report detail.
- Cause: verified selection failure with downstream branch loss, plus a
  smaller map-to-final transfer weakness. No setup, missing-input, wrapper,
  material unsupported-law, invented-fact, source-boundary, or material
  evaluation failure explains the result.
- Decision: JIT fails the one-matter gate and does not advance. Keep the
  component generic, disabled, and outside the default registry. Do not start
  the other two questions, repair this sample, change the application, or add
  a catalog, guide, ontology, routing layer, or restriction without new
  authorization.
- Evidence: `experiments/jit-branch-map-account-smoke-v2/`.
- Next action: none authorized. If later approved, test only a bounded generic
  material-issue selection method on a fresh frozen sample.

## Completed JIT Branch Map Component and Map-Only Smoke Test

- Prepared next-run handoff:
  `jit-branch-map-v2-account-smoke.handoff-prompt.md`, with matching plan and
  progress files. Pasting that prompt into a new Codex task authorizes one JIT
  map call, one JIT-based revision call, and one blind four-way Sol Medium
  judgment, subject to exact hash and no-call gates. The new JIT final is
  compared in the same judge call with the exact stored clean-control,
  old-guide, and repaired-guide finals. No comparator is regenerated. This
  task did not run those calls.

- User authorization: build the JIT branch map first as a standalone component
  with explicit inputs and outputs that can later be used by an AltBench stage,
  then test map compilation itself before any answer-quality comparison.
- Implemented component: `src/altbench/jit_branch_map.py` has explicit input
  and result types, one model-call compiler, source/fact reference checks, and
  a thin opt-in stage adapter. It is disabled and outside the default stage
  registry and application flow.
- Authorized smoke test: one Luna Medium map-only compilation on the existing
  clean `W1C-ACCOUNT` question and packet. Review the generated map against a
  private source-grounded map checklist. Do not generate or judge a new final
  legal answer.
- Boundary: no three-question answer run yet. No source selection, routing,
  VALL, Gemini, repetitions, UI change, default change, catalog, legal
  compiler, commit, push, or deployment.
- Result: `1/1` Luna Medium call completed with no Sol call or retry. The map
  correctly handled most Regulation B, section 615(a), Regulation V, combined-
  notice, and product-control branches. It omitted the separate FCRA
  permissible-purpose issue under A24-A26 and did not preserve A6's 60-day
  free-report period in an answer check. It does not pass promotion.
- Mechanical finding: version 1 also rejected two useful paraphrases because
  they were not exact source substrings. That rule did not find the real legal
  omissions.
- Simplification: version 2 removes exact quotes, forced IDs, status enums,
  relationship enums, and typed answer checks. It keeps only the small map
  shape and checks that source and fact references exist. Focused tests pass.
- Evidence: `experiments/jit-branch-map-account-smoke-v1/` and
  `experiments/jit-legal-branch-map-design-v1.md`.
- Next action: use the prepared handoff in a new task. It tests the JIT result
  on the known account question against prior final answers. Do not start the
  other two known questions from this handoff.

## Completed W1C-ACCOUNT F(ii) Guide Repair Probe

- User authorization: correct the isolated account guide's unsupported
  instruction and run one Luna Medium account sample only.
- Result: the corrected account-only guide scored `94.500`, versus clean
  control `92.600` and old guide `92.100` in one blind same-call judgment.
  Repaired-minus-old was `+2.400`; repaired-minus-control was `+1.900`.
- Exact scope: reuse the clean `W1C-ACCOUNT` packet, shared draft, prompts, and
  two stored comparator finals from the version 2 clean run. Generate one new
  repaired verifier and one unchanged revision with a new Luna Medium client
  for each logical call. Use one blind three-answer Sol Medium judgment.
- The only guide change is the instruction about the relationship between
  15 U.S.C. § 1681b(a)(3)(A), § 1681b(a)(3)(F)(ii), and the express
  § 1681a(k)(1)(B)(iv) cross-reference. The remaining guide text is unchanged.
- Excluded: other questions, Statement A, Statement B, VALL, Gemini, routing,
  repetitions, application work, promotion, commit, push, and deployment.
- Stop condition: do not make model calls if frozen-source, prompt, stored-
  comparator, model, call-count, or question-isolation parity fails.
- Integrity: the final gate passed. Both Luna calls and the Sol call completed
  on attempt 1, with no retry, foreign context, or deviation.
- Legal review: the repaired answer removed the categorical (F)(ii) error,
  preserved written combined-notice treatment, passed all four guards, and had
  no material legal error. It omitted an express nationwide-CRA toll-free
  qualifier and a specific report-access enforcement control.
- Decision: positive one-matter mechanism result only. It does not establish
  stability, retest counteroffer or single-law safety, or authorize an
  application change. No next run is authorized.
- Evidence: `experiments/fcra-wave-1c-account-guide-fii-repair-v1/`.

## Completed Wave 1C Full Clean Isolated-Guide Rerun

- The full clean version regenerated every candidate artifact. It used five
  question-scoped packets, one matching guide per treatment, a new client per
  logical call, and no prior candidate output.
- The FCRA packet changed only its incorrect first-line ID. Operative authority
  text stayed byte-identical. All 25 candidate and five judge contexts passed
  the foreign-matter gate.
- All `25/25` Luna Medium calls and `5/5` blind paired Sol Medium judgments
  completed on attempt 1. There were no retries, missing cells, foreign facts,
  or deviations.
- Control is the overall observed leader: `94.570` versus isolated `93.970`,
  a paired mean of `-0.600`.
- Isolated led the three combined-law matters by `+0.900`: denial `+0.300`,
  counteroffer `+3.500`, and account `-1.100`. The old `-16.150` account
  collapse and foreign denial facts did not recur.
- The two single-law matters lost `-2.850` on average. Both arms still passed
  all `18/18` guards, but isolated lost three required-item states.
- The account guide itself is defective: its categorical instruction not to
  rely on § 1681b(a)(3)(F)(ii) is unsupported by the supplied account-review
  authority. This error began in the isolated verifier and survived revision.
- Decision: physical isolation is required, but park this exact guide. Do not
  run another repair or change the application without new authorization.
- Evidence: `experiments/fcra-wave-1c-isolated-question-guide-v2/`.

## Failed-Setup Wave 1C Isolated Question-Guide Rerun

- User authorization: rerun with singular question scope and clear context
  between questions.
- Frozen design: five separate guides, a new client for every logical call,
  exact stored control and multi-entry comparators, and one blind three-answer
  Sol judgment per question. Planned calls were 10 candidate plus 5 judge.
- No-call result: the isolation gate found that the reused `FCRA-AN-01`
  candidate authority packet begins with the foreign heading
  `# W1C-DENIAL — fcra analysis packet`.
- The operative packet text is FCRA material, but ignoring the heading would
  violate the user-required isolation rule. Correcting only the isolated arm
  would break source parity with both stored comparators.
- Candidate calls: `0/10`. Judge calls: `0/5`. No hypothesis result exists.
- Evidence: `experiments/fcra-wave-1c-isolated-question-guide-v1/`.
- Required decision: either run only the three combined-law matters in a new
  version, or correct the FCRA packet and regenerate all three FCRA arms under
  the same corrected source.

## Completed Wave 1C Question-Specific Verifier Guide

- The no-call gate passed source, stored-control, prompt-difference, unchanged-
  revision, schedule, and 15-call parity checks.
- All `10/10` Luna Medium candidate calls and `5/5` blind paired Sol Medium
  judgments completed on attempt 1. There were no retries or deviations.
- Control is the observed quality leader: `89.790` versus guide `88.520`, a
  paired mean guide-minus-control delta of `-1.270`.
- The guide repaired denial (`+0.900`) and retained the counteroffer gain
  (`+9.600`). It failed to add account permissible purpose and lost account by
  `-16.150`. The single-law mean was `-0.350`, with no material safety error.
- The verifier imported denial-only overdraft and debt-to-income facts into
  both counteroffer and account. Revision copied those errors. The account
  verifier also omitted the guide's express § 1681b(a)(3)(A) instruction.
- Decision: park this multi-entry guide. Do not run Statement B or change the
  application. No VALL, Gemini, routing, repetition, or application work was
  performed.
- Evidence: `experiments/fcra-wave-1c-question-specific-verifier-guide-v1/`.
- Next action: none in this record. Any later experiment needs new user
  authorization and must keep nonmatching guide entries out of model context.

## Completed Wave 1C Independent-Law Verifier Probe

- The corrected fail-closed preflight passed source, candidate/judge authority,
  stored-control, prompt-diff, revision-template, label, and 21-call checks.
- All `16/16` Luna Medium calls and `5/5` blind paired Sol Medium judgments
  completed on attempt 1, with no deviation.
- Statement A is the observed aggregate leader: `92.170` versus control
  `91.460`, a paired mean of `+0.710` across five questions.
- It does not advance. The combined-law mean was only `+0.067`; Statement A
  lost denial by `-6.500` and account by `-2.600`, with material legal errors,
  while winning counteroffer by `+9.300`.
- The two single-law safety pairs had no material treatment loss: RB-02 was
  `+0.150` and FCRA-AN-01 was `+3.200`.
- The material errors began in the verifier records and survived revision.
  Do not run Statement B. Park Statement A and do not change saved prompts or
  the application default.
- Evidence: `experiments/fcra-wave-1c-independent-law-verifier-v1/`.
- Next action: if authorized, design one bounded question-specific verifier
  guide contrast for denial causation and account permissible purpose. Do not
  add VALL, Gemini, routing, repetitions, or application work to this result.

## Prepared Independent Opus Bridge-Repair Review

- The blind packet contains the question, fixed facts, closed-universe judge
  authority, rubric, seven required items, four guards, and 18 unique answers
  under neutral labels `A-01` through `A-18`.
- Packet SHA-256:
  `6d5608a5dc59c562cda2987a233a435bdaf0f180488e0d8145eeb86d9e375cbf`.
- The private label map is separate and must not be supplied until Opus ends
  Step 1 with its required score-freeze sentence.
- Evidence path: `share/wave-1c-opus-bridge-repair-review/`.

## Completed Wave 1C Bridge-Repair Replay

- Authorization: on `2026-08-21`, the user directed that the bounded prompt
  repair and the material repair be run separately and asked whether the
  frozen control could be reused and rescored in the same judge call.
- Goal: select the higher-quality, lower-context repair for the verified
  `W1C-DENIAL` cross-law handoff defect without regenerating a valid control.
- Design: reuse the exact three frozen upstream records and stored control
  finals per model from `fcra-wave-1c-ir-only-clean-replication-v1`. Generate
  two separate downstream arms: (1) a bounded prompt repair using unchanged
  materials and (2) an R7/C1/P4 material bridge using the control prompts.
- Evaluation: compare each repair with the three stored controls in one blind
  six-answer Sol Medium judgment per model and repair. Do not pool the two
  repair comparisons or average judges.
- Integrity: all 48 candidate calls, 12 new finals, and four blind Sol Medium
  judge calls completed on attempt 1. Frozen upstream and control hashes
  matched. No new control, draft, or single-law analysis call occurred.
- Bounded-prompt result: Luna `+4.800`; Gemini `+0.183`. It raised all five
  Luna dimensions. Gemini gained accuracy and source support but lost small
  amounts of coverage and usefulness. One Luna answer lost the FCRA 60-day
  free-report period, so the strict shared gate failed.
- Material-bridge result: Luna `+3.500`; Gemini `-1.833`. All three Gemini
  pairs were negative. Gemini lost accuracy, coverage, usefulness, and
  communication. The arm had two required-item losses and does not advance.
- Calibration: the same stored controls moved by as much as `3.400` points
  between separate Sol calls. Use only the within-call paired deltas. This
  confirms that rescoring the stored control in the same judge call was the
  correct low-cost design.
- Decision: park the material bridge. Do not promote either repair. Keep only
  the 53-word bounded prompt as a candidate for one new combined-law transfer
  question. Do not rerun `W1C-DENIAL` or combine the two repairs.
- Evidence path: `experiments/fcra-wave-1c-bridge-repairs-v1/`.

## Completed Wave 1C Clean Interaction-Resolution Replication

- Authorization: on `2026-08-21`, after reviewing the Opus root-cause audit,
  the user directed: “Run it.”
- Goal: test only the interaction-resolution instruction for `W1C-DENIAL`
  after removing the known prompt-scaffold and evaluator-authority confounds.
- Models: `chatgpt / gpt-5.6-luna / medium` and `antigravity /
  gemini-3.7-flash-medium / medium`; judge: `chatgpt / gpt-5.6-sol /
  medium`.
- Design: three matched replicates per model. Each replicate shares one fresh
  draft and both verified single-law records, then branches into a restored
  control flow and an interaction-resolution-only flow. This produces 12 final
  answers from 78 candidate calls and two blind six-answer judge calls.
- Held constant: original nine-stage scaffold, question, core prompt, packets,
  structured evidence fields, source-boundary definition, and exact candidate
  and evaluator authority, including exact § 1002.12 text.
- Treatment: append only the frozen combined-document interaction-resolution
  instruction at integration, integration verification, and final accounting.
  Do not add the fixed-fact closure rule and do not repair the R7 bridge in the
  candidate aids during this prompt-effect test.
- Required gates before calls: complete source-coverage map, exact model and
  schema checks, frozen resolved stage instructions and hashes, fixed balanced
  schedule, exact expected call counts, and no-call material review.
- Integrity: the no-call gate passed. All `78/78` candidate logical calls,
  `12/12` finals, and `2/2` blind Sol Medium judgments completed on attempt 1.
  No protocol deviation occurred.
- Luna result: interaction resolution averaged `98.133` versus control
  `93.183`, a paired mean gain of `+4.950`. Pair deltas were `+6.550`,
  `-1.000`, and `+9.300`. Treatment repaired two combined-document failures
  and one conditional fifth-factor answer. Control range was `10.700`; the
  treatment range was `0.850`.
- Gemini result: interaction resolution averaged `95.050` versus control
  `96.717`, a paired mean loss of `-1.667`. All three deltas were negative:
  `-0.950`, `-2.050`, and `-2.000`. Treatment lost one required-item status
  and created or worsened unsupported FCRA-timing closure.
- Cause: the law and upstream verified records were present. Luna needed the
  explicit combined-document handoff in two of three samples. Gemini already
  resolved it and sometimes generalized the forced closure into a neighboring
  timing boundary that the FCRA packet did not resolve.
- Decision: the rule is directionally supported for Luna on `W1C-DENIAL` and
  fails for Gemini on the same matter. There is no shared leader and no default
  promotion from one question. A next test must keep model results separate
  and use another combined-law matter or a separate material-bridge arm.
- Evidence: `experiments/fcra-wave-1c-ir-only-clean-replication-v1/`.

## Verified Wave 1C Closure-Experiment Confound

- Independent audit: the user's post-unblind Opus review traced the exact
  candidate materials, resolved messages, intermediate records, and finals for
  the four `W1C-DENIAL` cells. Local verification confirmed its central facts.
- Setup defect: the closure condition rewrote all nine stage instructions. It
  removed source-exclusivity, detailed field/handoff preservation, interaction
  source limits, draft-versus-record comparison, and explicit source-boundary
  restoration. The manifests did not freeze stage instruction strings.
- Material defect: the Regulation B packet omits Comment 9(b)(2)-9 while
  `R7`, `C1`, and `P4` defer the combination decision to that separate packet.
  Exact § 1002.12 authority is also absent candidate-side; the 25-month rule
  appears only in a non-authority aid.
- Corrected interpretation: the observed Luna `+12.500`/Sol `+10.600` and
  Gemini `-2.350`/Sol `-1.350` directions remain descriptive of the whole
  configurations. They do not isolate the two named closure rules. The
  interaction wording is a supported cause of Luna's repair; the broader
  scaffold rewrite is a supported leading cause of Gemini's small regression.
- Evaluation defect: the Gemini judge received exact § 1002.12 supplemental
  authority and the Luna judge did not. Do not compare their absolute closure
  scores as if the evaluator record were identical.
- Decision: supersede the prior causal labels and model-specific prompt policy.
  Do not promote, share, or reject the named closure rules from these runs.
- Required before a new test: restore the control scaffold, align candidate and
  evaluator authority, repair or explicitly test the cross-law bridge, freeze
  every resolved stage instruction, and use fresh concurrent controls.
- Evidence: `share/wave-1c-opus-denial-rescore/opus-materials-root-cause-response-v1.md`
  and `materials-root-cause-review-v1.md`.

## Completed Independent Opus W1C-DENIAL Rescore

- Scope: one blind, closed-universe Opus review of four exact stored answers:
  Luna current, Luna closure retest, Gemini current, and Gemini closure retest.
  Only `W1C-DENIAL` facts, supplied authority, seven required items, and four
  guards were in scope.
- Integrity: Opus scored neutral Candidates A through D before seeing the
  private map, reviewed every item and guard, wrote its own answer, stated its
  limits, and ended with the required score-freeze line. The received hash is
  `54c1f2a8fcbc2e66a5cfc840571845e3b77caa8ad3f2d47f7be002e0c6111d68`.
- Result: Luna closure minus current was `+12.500` under Opus, with gains in
  all five dimensions. Gemini closure minus current was `-2.350`, with losses
  in all five dimensions. All four answers passed all four guards.
- Cross-judge finding: this independently confirms the direction of the
  matched Sol reviews (`+10.600` Luna; `-1.350` Gemini). Do not average judges.
  Item-level disagreement remains on Luna items 1 and 7.
- Historical decision: keep the closure bundle Luna-specific and experimental.
  This decision is superseded by the verified prompt-scaffold confound above.
  The blind scores remain valid descriptions of the stored answers.
- Evidence: `share/wave-1c-opus-denial-rescore/`.

## Completed Gemini Denial Handoff Safety Test

- Authorization: on `2026-08-21`, after reviewing the Luna handoff retest,
  the user directed: “run it.”
- Scope: one fresh `antigravity / gemini-3.7-flash-medium / medium`
  W1C-DENIAL answer using the exact Luna closure treatment, unchanged question,
  candidate packets, established nine-call flow, core prompt, and 700-word
  limit.
- Comparison: one blind `gpt-5.6-sol / medium` judgment compares the new answer
  with the exact stored Gemini denial answer that previously scored `90.300`.
- Safety rule: record aggregate and every dimension, required item, critical
  guard, and material error. Any treatment-caused item loss, guard breach, or
  material error is adverse even if the aggregate rises.
- Integrity correction: preflight the two-answer judge schema and use the
  correct nine-call count. Add exact § 1002.12 evaluator authority so the
  known candidate/evaluator source mismatch does not distort legal review;
  do not change the candidate packet.
- Result: the exact stored Gemini answer scored `95.700`; the closure treatment
  scored `94.350`. The paired treatment difference was `-1.350`. The treatment
  lost 2 accuracy points, 2 usefulness points, and 3 source-support points;
  coverage was unchanged and communication gained 1 point.
- Safety result: fail under the frozen no-lower-aggregate rule. Both answers
  still had all 7 required items correct and passed all 4 guards. No new judge-
  classified material legal error occurred.
- Cause: Gemini's stored answer already preserved fixed facts and resolved the
  combined-document handoff, so the bundle repaired nothing. The fresh answer
  added unsupported appraisal and E-SIGN content plus one imprecise pinpoint
  citation. One sample cannot separate prompt effect from model variation.
- Judge calibration: the stored answer moved from historical `90.300` to
  `95.700` after same-call rescoring with aligned § 1002.12 authority. Use the
  paired `-1.350`, not the cross-call score change, as the primary effect.
- Integrity: all 9 candidate calls and the one blind Sol judgment completed on
  attempt 1. Gemini double-wrapped all candidate responses; full usable text
  was preserved. The 617-word final passed the field gate. No deviation.
- Historical decision: do not use the two-rule Luna closure bundle as a shared
  Gemini default. The later root-cause audit supersedes the model-specific
  attribution because the complete stage scaffold also changed.
- Historical next action: separate the two rules. The current next-test
  requirements are stated in the confound section above and require a fresh
  control with restored, frozen stage instructions.
- Evidence: `experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/`.

## Completed Luna Denial Handoff Retest

- Authorization: on `2026-08-21`, after reviewing the mechanical cause of
  Luna's 82.200 denial answer, the user directed: “retest it then.”
- Scope: one fresh `chatgpt / gpt-5.6-luna / medium` W1C-DENIAL answer with
  the exact current question, packets, established flow, and 700-word limit.
  Change only fixed-fact closure and authoritative combined-document handoff
  resolution in configuration.
- Evaluation: one blind `gpt-5.6-sol / medium` call scores the retest, current
  82.200 answer, and repaired 93.500 answer independently.
- Result: the retest scored `93.800` versus `83.200` for the exact current
  failed answer and `90.800` for the earlier repaired answer in one blind
  three-way Sol judgment. It led the current answer in all five dimensions.
- Mechanism: pass. The answer closed the combined-document handoff, kept the
  fixed report-contribution and principal-reason facts closed, passed all four
  critical guards, and was the judge preference. Required item 7 remained
  partial because the release controls did not state report-contribution
  evidence directly enough.
- Integrity: all nine calls in the established candidate flow completed on
  attempt 1. The frozen protocol miscounted that stage list as eight. The first
  judge request failed before scoring on an unsupported schema keyword. One
  permitted mechanics-only retry used the same prompt and blind mapping and
  completed the single judgment.
- Evaluation limit: the candidate packet contained § 1002.12 retention
  teaching content, but the judge packet did not. Preserve the resulting
  source-support penalty as evaluator misalignment, not model invention.
- Historical decision: keep fixed-fact and interaction closure as the leading
  configuration hypothesis. The later root-cause audit supersedes this causal
  interpretation because the stage scaffold changed beyond those two rules.
- Historical next action: align judge sources and repeat. The current required
  correction also includes candidate-authority parity, restored stage wording,
  stage-prompt hashes, and fresh controls.
- Evidence: `experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/`.

## Completed Wave 1C Original and Single-Law Transfer Test

- Authorization: on `2026-08-21`, the user authorized the improved verified-
  path flow on four questions: W1C-DENIAL, W1C-ACCOUNT, one existing
  Answerable Now Regulation B-only question, and one Answerable Now FCRA-only
  question. Each question gets exactly one Luna Medium and one Gemini 3.7
  Flash Medium candidate answer.
- Selected Regulation B control: reviewed Answerable Now question RB-02 from
  `experiments/answerable-now-verifier-aids-transfer-v1/`.
- FCRA control: no strict FCRA-only matter was marked Answerable Now in the
  sample corpus. The new bounded FCRA-AN-01 question failed three independent
  material reviews, was corrected, then passed 9/9 required items and 4/4
  critical guards before candidate calls.
- Scoring: one blind Sol Medium comparison per question, with both candidate
  answers scored independently on all five dimensions. Report model and
  single-law versus multi-law patterns. Do not infer a causal law-count effect
  from different fact patterns.
- Flow: fresh source-free draft, authority-closed path analysis and
  verification, verified integration, integration verification, prose, and a
  final hidden field-accounting response. The user-facing artifact remains
  ordinary prose.
- Integrity: 68/68 candidate calls, 8/8 usable final answers, and 4/4 blind
  judgments completed with no retries. Seven final field gates passed. Luna's
  account gate failed two exact-quote checks, but its prose remained usable.
- Result: Luna leads 91.000 to 88.787 and wins three of four questions. Gemini
  wins denial 90.30 to 82.20. Both models pass 14/14 critical guards. Luna has
  27/30 fully correct required items; Gemini has 22/30.
- Interpretation: no general Gemini multi-law collapse appears. Gemini's
  multi-law mean (89.225) exceeds its unmatched single-law mean (88.350). The
  largest failures are question-specific fact, application, integration, and
  final-transfer errors.
- Limitation: Regulation B candidate packets included § 1002.12 teaching
  content that the judge authority packets omitted. Treat related
  source-support penalties as an evaluator-alignment defect, not pure model
  invention.
- Focused Luna-denial diagnosis: the `82.200` result is primarily a mechanical
  uncertainty-propagation failure, not missing law or final-prose truncation.
  The source-free draft correctly allowed one complete combined notice and
  kept the fixed reasons. The Regulation B path then reopened the fixed
  causation and reason facts and treated combination as unresolved. The
  combination authority had been moved from that path to the later interaction
  packet. Integration failed to close the handoff, while both verification
  prompts told Luna to preserve every unresolved fact. The structural final
  field gate passed because it checked presence and exact quotes, not semantic
  correctness. The same question scored `93.000` and `93.500` when Comment
  9(b)(2)-9 was available inside the Regulation B path and the path record did
  not manufacture those unknowns.
- Next action: wait for user direction. If authorized, fix the source-alignment
  and exact-quote gates. For the denial-specific issue, the smallest probe is
  one Luna rerun with an authoritative interaction-resolution statement and a
  prompt rule that deletes any unresolved item answered by fixed facts or the
  interaction authority. Do not add another legal-analysis stage.
- Evidence: `experiments/fcra-wave-1c-original-single-law-transfer-v1/`.

## Authorized Wave 1C Final-Preservation Direction Probe

- Authorization: on `2026-08-21`, the user authorized one Luna Medium run and
  one Gemini 3.7 Flash Medium run on W1C-COUNTEROFFER using the better flow:
  verified paths, integration, integration verification/correction, prose
  rendering, and final prose preservation verification/correction.
- Comparison: each new answer versus that model's frozen v1 isolated-path
  counteroffer answer, with one blind Sol Medium judgment per model.
- Result: Gemini improved `+4.350`; Luna declined `-1.350`; mean direction
  `+1.500`. The flow is not a shared leader and cannot be promoted.
- Mechanism: Gemini's complete integration-verification record contained the
  specific-terms exception and full Regulation V content. Prose conversion
  deleted both, and final verification did not restore them. Luna kept those
  legal branches but lost operational preservation evidence and pinpoint
  support.
- Integrity: all 20 candidate calls and both blind Sol Medium judgments
  completed on attempt 1. Outputs remained normal prose. Gemini's extra answer
  wrapper was preserved and logged.
- Next action: wait for user direction. If authorized, test one narrow
  configuration-only final field-accounting gate. Do not add more legal-path
  calls; the missing content was already present before prose conversion.
- Evidence: `experiments/fcra-wave-1c-final-preservation-v1/`.

## Completed Wave 1C Path-Preservation Repair

- User authorized all five repair steps, skill rules, one affected run per
  model, and one Sol Medium score per run.
- Result: Luna denial improved `+0.500`; Gemini counteroffer declined `-1.400`;
  mean direction `-0.450`. Do not advance.
- The repair removed both prior unsupported propositions. User-facing outputs
  remained normal prose.
- Gemini's verified record, integration, and audit all contained the missing
  Regulation V exception and content. Final prose still omitted them. Prompt-
  only structured preservation detected but did not prevent transfer loss.
- Next action: wait for user direction. A strict preservation guarantee now
  needs a small mechanical field-completeness gate; no full rerun is justified.
- Evidence: `experiments/fcra-wave-1c-path-preservation-v1/`.

## Completed Wave 1C Isolated-Legal-Paths Experiment

- Authorization: on `2026-08-20`, the user authorized the smallest
  experiment-local runner needed to execute configuration-defined, isolated
  Regulation B, FCRA, and Regulation V analysis paths, plus the corresponding
  `build-legal-aids` skill contract update and a Luna/Gemini experiment.
- Boundary: keep legal paths, packets, prompts, and model choices in frozen
  experiment configuration. Do not change the application or build a general
  workflow engine. Use the selected candidate model for every candidate path
  and keep Sol Medium isolated as judge.
- Comparison: fresh current combined VALL control versus isolated path
  analysis, same-path verification, source-grounded integration, and final
  preservation review on the three frozen Wave 1C matters for Luna Medium and
  Gemini 3.7 Flash Medium.
- Active record: `experiments/fcra-wave-1c-isolated-paths-v1/`.
- Integrity: both legal-aid validators and independent packet review passed
  before calls. All 68 candidate calls and 6 Sol Medium judgments completed on
  attempt 1. Every final answer and intermediate block is preserved.
- Result: isolated paths scored `91.358` pooled versus `90.825` for combined
  VALL, a `+0.533` mean difference. The treatment won 2 of 6 matched cells and
  lost 4. It created material unsupported propositions in Luna denial and
  Gemini counteroffer and lost verified Regulation V content in integration.
- Decision: fail for promotion. Separate legal analysis can repair hard
  branches, but the current packets are not authority-closed and the free-form
  join does not preserve verified work.
- Resource result: the treatment used 25 post-draft candidate calls per model
  versus 6 for control. Gemini treatment used 2.75 times the reported tokens;
  candidate latency was about 4.25 times control for Gemini and 3.21 times for
  Luna.
- Next action: wait for user direction. If authorized, test only Luna denial
  and Gemini counteroffer with same-law authority allowlists, typed cross-law
  handoffs, and a structured preservation audit. Do not promote or repeat the
  full flow unchanged.

## Current Candidate-Model Default

- User direction on `2026-08-20`: replace the stale DeepSeek repository
  default with `chatgpt / gpt-5.6-luna / medium` for future experiments and
  the application starter.
- Preferred explicit comparison lane: `antigravity /
  gemini-3.7-flash-medium / medium` when a frozen protocol calls for model
  comparison. A single-condition experiment does not silently add this lane.
- Historical experiments remain unchanged. Wave 1C v2 used DeepSeek because
  that was the frozen repository default at execution time.
- The separately authorized Wave 1C v3 Luna/Gemini comparison is complete and
  recorded below. The default change alone authorizes no further run.
- Next action: keep Luna Medium as the repository default. Do not promote the
  VALL flow or run another repair experiment without explicit authorization.

## Current Legal-Content Anti-Invention Rule

- The current candidate prompt at `prompts/core-v2.md` and the active
  `build-legal-aids` skill now state:
  “Do not invent legal rules, citations, or facts.”
- The legal-aids skill treats an unsupported proposition as a missing-source or
  scope finding and forbids filling a source gap from memory.
- Historical frozen experiment prompts and outputs remain unchanged.
  `prompts/core.md` is retained at its frozen hash. The application loads and
  saves `core-v2.md` for new runs.

## Completed Wave 1C v3 — Luna/Gemini Oracle V Baseline versus VALL

- Authorization: the user requested Wave 1C with both `chatgpt /
  gpt-5.6-luna / medium` and `antigravity / gemini-3.7-flash-medium /
  medium`, plus the established model-plus-verifier baseline.
- Baseline meaning: `oracle:V` uses one fresh source-free draft, exact
  question-specific official authority, one same-model verifier, and one
  same-model revision. `oracle:VALL` adds the frozen routed rules, casebook,
  and playbook. It is not a zero-source verifier condition.
- Integrity: all 30 candidate stages and all 6 blinded Sol Medium judgments
  completed on attempt 1. Luna produced 15/15 directly schema-valid outputs.
  Gemini produced 14 usable answers inside one extra JSON wrapper and one
  directly valid answer; the full text was preserved and the deviation logged.
- Absolute ranking: Luna VALL `94.300`; Luna V `89.033`; Gemini VALL `87.867`;
  Gemini V `77.117`.
- Paired result: VALL won all six pairs. Mean VALL-minus-V was `+5.267` for
  Luna, `+10.750` for Gemini, and `+8.008` pooled.
- Mechanism: VALL corrected the independent FCRA counteroffer branch for both
  models and surfaced account-review permissible purpose. The authority was
  already present in V, so the baseline losses were verifier selection or
  application failures, not source gaps.
- Manual gate: fail for promotion. Luna VALL introduced a material invalid
  post-acceptance Regulation B theory in the counteroffer answer and an
  unsupported electronic Regulation B notice rule in the account answer.
  Gemini VALL also retained or caused coverage gaps. VALL is the observed
  leader, not a lawyer-ready default.
- Evidence: `experiments/fcra-wave-1c-combined-vall-v3/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.
- Next action: no new run is authorized. If the user later approves a repair,
  test a narrow verifier selection checklist on the counteroffer and account
  matters before repeating the full two-model bundle.

## Completed Wave 1B v5 Build and Wave 1C v2 Run

- Authorization: on `2026-08-20`, the user authorized a fresh question-first
  Wave 1B build for all three Wave 1C issue families. If and only if both
  validators and independent legal review pass, the user also authorized Wave
  1C version 2 with the repository default candidate model and Sol Medium.
- Frozen execution boundary: use a fresh-context aid builder and a separate
  independent source-grounded reviewer. Do not expose prior generated aids,
  private evaluator controls, prior reviews, or prior results to the builder.
- Candidate model if the gate passes: `neuralwatt /
  deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge if the gate passes: `gpt-5.6-sol / medium`, one judgment per question.
- Wave 1B result: pass. Both validators pass. Final independent review scores
  all eight categories 2/2 after the full correction history. The final package
  has 9 byte-identical clean sources, 28 exact authority units, 8 rules, 19
  examples, 5 playbook modules, and 7 packets.
- Wave 1C execution: complete. All 9 default-model candidate stages and all 3
  Sol Medium judgments completed on the first attempt. Mean aggregate is
  `81.917`; dimensions are accuracy `81.333`, coverage `75.000`, usefulness
  `87.333`, source support `80.667`, and communication `92.000`.
- Required items: 8 correct, 9 partial, and 2 not addressed. Guards: 11 passed
  and 1 breached. The account answer omitted the report permissible-purpose
  check even though exact authority and matched aids were in context.
- Decision: the bounded corpus is ready for a later routing-only test because
  no systematic corpus defect appeared. The answer flow is not ready for
  product promotion. The first common failure is verifier selection: it missed
  supplied required branches, and revision preserved those misses.
- Next action: wait for user direction. Wave 2A is not authorized. If approved,
  run routing only from packet-index text, with no answer calls, and test recall
  of PK-PERMISSIBLE and the counteroffer exception packet.

## Completed Wave 1C Setup — Combined Regulation B + FCRA VALL Readiness Smoke

- Authorization: on `2026-08-20`, the user authorized implementation of Wave
  1C from `experiments/fcra-rapid-experiment-waves-v1.md`.
- Scope: design, preflight, and, only if every frozen start gate passes, run one
  combined Regulation B + FCRA VALL answer for each of three held-out,
  answerable-now questions. Do not start Wave 2 or change the application.
- Result: the required no-call start gate failed. The latest question-first
  forward test at
  `experiments/fcra-wave-1b-question-first-v4/` failed independent legal
  review. The older corrected package at
  `experiments/fcra-wave-1b-legal-aids-v2/workspace-v2/` also fails the current
  authored-aid validator because it predates the required question-first
  `coverage-plan.json` contract.
- Integrity: `experiments/fcra-wave-1c-combined-vall-v1/` preserves the frozen
  setup audit, hashes, failed gates, zero-call run log, analysis, and result.
  Candidate calls: `0`. Judge calls: `0`. No answer was scored or replaced.
- Decision: this is a failed setup, not a VALL quality result. Do not advance
  to routing or use either failed package for answer calls.
- Next action: obtain separate authorization for a fresh Wave 1B
  question-first forward test with ready facts for all three issue families.
  It must pass both validators and independent review before a new Wave 1C
  version can run.

## Completed Wave 1B Quality Revision — Question-First, Indexed Legal Aids

- Authorization: on `2026-08-20`, the user authorized strengthening
  `.agents/skills/build-legal-aids/` so a fresh agent can produce authored
  rules, casebook, and playbook artifacts at the quality level of the prior
  Regulation B materials.
- Observed defect: the prior skill was first too shallow, then overcorrected to
  a source-first audit. The v3 focused run expanded one broad issue scope into
  48 authority units, 7 rules, 12 examples, and 7 modules. It still failed
  independent review. The user clarified that the correct method starts from
  the exact question set, identifies affected law, and builds only the rules,
  examples, and playbook steps needed for those questions.
- Implemented correction: the actual skill now requires frozen public
  `input/questions.json` before source work. It treats the manifest as a source
  pool, not the scope. It maps each question to controlling facts and only
  question-material law. It stores one rule, example, or module per small file
  and uses one JSON packet index for selective loading. Before source selection,
  it rejects a question plan with an unresolved fact that opens a different
  source family, notice path, duty, or exception. Hard limits are 450 words per
  rule, 500 per example, 350 per module, 700 for the guide, and 4,000 per
  indexed retrieval packet. There is no total repository or per-question word
  limit. Start with the smallest sufficient packet and add more packets, up to
  every material file, when the question needs them. No embedding, vector
  database, or retrieval service was added.
- Forward-test result: `experiments/fcra-wave-1b-question-first-v4/` is a valid
  failed test. It produced small indexed files and did not teach unrelated
  source-pool branches. Independent review still found omitted score and
  cross-reference branches, a false mortgage exclusion, and one guide/index
  routing mismatch. The user later rejected the test's one-packet and complete-
  question size interpretation. The 7,639-word combined load is not a current
  failure; the legal and routing findings remain failures.
- Verification: the revised scripts compile and the skill package passes the
  skill validator. A temporary replay of the old v4 build fails the new
  question-readiness lint because its coverage plan does not resolve or clear
  path-changing facts.
- Completion: the v4 result record, actual skill, Wave plan, templates,
  validator, and control-plane records now agree on the question-first,
  index-first rule.
- Verified exit conditions: the skill rejects source-first output, unresolved legal-path
  facts, shallow or oversized files, false packet counts, and unindexed aids;
  it permits all material indexed packets when needed; the v4 failure and the
  superseded size assumption are recorded.
- Next action: the authorized Wave 1C setup failed its prerequisite. A fresh
  question-ready Wave 1B forward test is the smallest proof that the corrected
  skill can pass legal review. It requires separate authorization.

## Completed Wave 1A — Regulation B + FCRA Extraction Fidelity

- Authorization: the user authorized Wave 1A on `2026-08-20` and approved
  Trafilatura as a pinned future-experiment dependency.
- Design: seven frozen official pages: two FCRA United States Code pages,
  three Regulation B eCFR section pages, eCFR Appendix C, and CFPB Regulation
  B navigation. Current loader versus Trafilatura 2.0.0. No model calls.
- Result: the current loader preserved all `35/35` marked units, order, and
  repeatability on `7/7` pages. Trafilatura preserved `27/35`, missed a
  required heading or current/navigation unit on every page, and failed the
  completeness screen despite reducing visible noise.
- Integrity: v1 stopped before result from a replay-runner variable error;
  v2 reran unchanged frozen raw files and verified all source hashes. No source
  replacement, mark, extractor option, model call, or legal-answer result was
  changed.
- Decision: keep the current loader for Wave 1B. Do not use Trafilatura output
  to build the FCRA corpus skill.
- Evidence: `experiments/fcra-wave-1a-extraction-fidelity-v1/results-v1.md`.
- Next action: completed replacement Wave 1B is recorded below.

## Completed Replacement Wave 1B — General Legal-Aids Skill and Bounded FCRA Materials

- Authorization: on `2026-08-20`, the user clarified and authorized replacing
  Wave 1B. The intended capability is a reusable, law-neutral skill that turns
  frozen official sources plus a bounded issue family into clean text,
  question-specific exact oracle text, rules, casebook, playbook, indexes, and
  separate coverage and validation records.
- Superseded attempt: `experiments/fcra-wave-1b-corpus-skill-v1/` and
  `.agents/skills/fcra-corpus/` hard-code FCRA rules and packets. Their matching
  outputs prove only repeatable printing and source-anchor presence. Do not use
  those generated aids in Wave 1C. Preserve the experiment only as history.
- Result: `.agents/skills/build-legal-aids/` now implements the general
  contract. The main FCRA and Regulation V transfer package includes 11 clean
  sources, 19 exact authority units, three exact oracle packets, rules,
  synthetic casebook, playbook, packet index, relations, private coverage, and
  separate structural and legal-content review.
- Verification: the complete main package and public-only fresh-context build
  both pass structural validation. Independent source review found material
  gaps, including the credit-card pricing branch and overbroad joint-consumer
  language. All findings were corrected; focused rereview verified the final
  19 authority quotes and source support.
- Decision: retire `.agents/skills/fcra-corpus/` from new use. Preserve it and
  `experiments/fcra-wave-1b-corpus-skill-v1/` only to reproduce the superseded
  attempt. The replacement record is
  `experiments/fcra-wave-1b-legal-aids-v2/`.
- Historical next action: Wave 1C was later authorized and stopped at the
  failed current-contract gate recorded at the top of this file.

## Proposed Regulation B + FCRA Rapid Experiment Waves

- User direction: the next question set must require both Regulation B and
  FCRA. Do not run FCRA-only questions as the next answer experiment.
- Product boundary: select high-value questions that a fintech product manager
  would send in-house counsel. Do not try to test complete knowledge of either
  law.
- Corpus boundary: reuse the frozen Regulation B authority, rules, casebook,
  and playbook materials. Build only the bounded FCRA materials needed for the
  selected combined questions.
- Operating treatment: use full VALL for answer probes—authority, rules,
  casebook, playbook, verification, and revision. Do not reopen the packet
  tournament.
- Judge: keep `gpt-5.6-sol / medium` as the sole answer grader with the
  established `30/25/20/15/10` quality weights. Add item, guard, citation,
  fact-fidelity, source-selection, transfer, and operational diagnostics to
  the same judgment and trace. Do not add an outside-lawyer review.
- Speed: default to several distinct questions and one answer sample per
  question. Keep each answer probe at or below 18 planned successful calls.
  Record total time to a decision and do not expand retries during a run.
- Sequence: extraction fidelity, general legal-aids skill with bounded FCRA
  transfer, three-question combined
  VALL smoke, routing-only test, reference-versus-routed context, visible
  decomposition calibration, decomposition-assisted integrated answers, and
  isolated subanswers. Graph or hybrid retrieval remains conditional on a
  recorded miss.
- Plan: `experiments/fcra-rapid-experiment-waves-v1.md`.
- Authorization boundary: Wave 1C was authorized on `2026-08-20` but stopped
  at its failed pre-call gate. Wave 2 and later waves remain unapproved.
- Next action: do not rerun Wave 1C until a separately authorized Wave 1B
  forward package passes the current validators and independent review.

## Completed Polaris RB-10 Exception-First Verifier Test

- Authorization: on `2026-08-20`, the user directed AltBench to run the
  previously proposed small RB-10 correction experiment.
- Design: three fresh ordinary Polaris VALL repetitions versus three fresh
  VALL repetitions that add one narrow exception-first instruction to the
  verifier only.
- Held constant: the exact RB-10 question, source-free Raw draft, oracle
  authority, rules, casebook, playbook, Polaris model, ordinary verifier
  prompt, revision prompt, and Sol Medium judge.
- Result: exception-first scored `61.533` versus ordinary VALL `59.583`.
  Paired gains were `+3.350`, `+3.050`, and `-0.550`, for a `+1.950` mean.
- Critical gate: both arms cleared the age-scoring guard in `0/3` answers.
  Every final answer repeated the false categorical nonelderly rule and
  wrongly conditioned the age-62 bonus on scorecard qualification.
- Required items: `15` correct-to-correct, `4` incorrect-to-incorrect, and `5`
  partial-to-partial transitions. The treatment repaired no target item and
  caused no correct-item loss.
- Execution: all six final revisions and three judgments completed. Four of
  six verifier ledgers were usable. There were eight Polaris timeouts. One
  degraded verifier cell occurred in each arm.
- Decision: do not keep, integrate, or repeat the generic exception-first
  instruction. It is the observed score leader but not a consistent leader and
  fails the primary repair gate.
- Scope: experiment-local records and authorized model calls only. No
  application change, integration, default change, routing, commit, push, or
  deployment.
- Next action: do not bridge Polaris VALL into the browser while RB-10 remains
  a critical blocker. If the user authorizes another narrow repair, test an
  exact-quote entailment check that forces the verifier to compare its proposed
  categorical conclusion with the operative permission it quoted.

## Completed Share Package: Polaris, Gemini, and Luna Comparison

- Authorization: on `2026-08-20`, the user asked for a share-ready document
  that compares Gemini and Luna `oracle:VALL` results with Polaris Raw and
  Polaris VALL across the same 20 Regulation B matters.
- Required content: aggregate and five-dimension scores, plain-language
  methodology, scoring definitions, a VALL description, and an appendix with
  the full text of all 20 frozen questions.
- Package boundary: create one local share directory with DOCX and PDF report
  files, machine-readable comparison data, the full meaningful Polaris Raw and
  VALL records, and the exact Gemini/Luna source records used. Also create one
  ZIP file. Exclude caches, credentials, and unrelated repository files.
- Comparison rule: use the primary Sol Medium results only. Pool the four
  equal five-matter Gemini/Luna `oracle:VALL` profiles. Use Polaris's matched
  paired Raw and VALL profiles for the main comparison; preserve the separate
  `63.330` raw-only baseline as a validation note, not a pooled score.
- Result: the share package is complete at
  `share/polaris-gemini-luna-comparison-2026-08-20/`, with a sibling ZIP file.
  The 10-page DOCX and PDF include the requested comparison, methods, scoring,
  VALL explanation, and the full text of all 20 questions in Appendix A.
- Validation: all scores recompute from stored analysis files; all 20 frozen
  questions reconcile; all 10 rendered pages were inspected; both tables fit
  the printable width; the DOCX and ZIP validate; all packaged checksums pass;
  copied Polaris files match their sources; and the package has no credential
  file or cache artifact.
- Scientific limit: this is a descriptive cross-record comparison, not one
  synchronized provider head-to-head test. The report states this limit.

## Completed Polaris VALL Regulation B Comparison

- Authorization: on `2026-08-20`, while the Polaris raw run was active, the
  user directed AltBench to add VALL runs to the same Polaris test.
- Design: preserve each completed raw answer as the source-free draft. For the
  same 20 matters, run one Polaris VALL verifier call and one Polaris VALL
  revision call using the frozen question-specific oracle authority plus the
  frozen rules, casebook, and playbook from that matter's parent experiment.
- Comparison: one new blind paired Sol Medium judgment per matter scores the
  raw and VALL final answers together. Alternate neutral labels across matters.
- Concurrency: at most two Polaris calls may run at one time. At most one Sol
  judgment may run at one time. Do not modify or interrupt the frozen raw run.
- Evidence reuse: freeze the exact raw answers and exact-hash parent VALL
  materials. Reuse prior completed source and independent material-review
  gates only when every referenced hash still matches.
- Execution: 20/20 final VALL revisions and 20/20 blind paired judgments
  completed. Seventeen verifier ledgers were usable. RB-12, RB-15, and RB-19
  used the frozen degraded path after both verifier attempts timed out. There
  were 49 Polaris stage attempts and 12 timeouts across nine stage cells.
- Result: VALL `86.310` versus paired Raw `64.362`; mean gain `21.947`, 95%
  paired t interval `14.490` to `29.405`; VALL won `19/20` matters.
- Dimensions: VALL accuracy `88.500`, coverage `90.700`, usefulness `86.450`,
  source support `80.600`, and communication `77.050`. Every mean dimension
  improved over paired Raw.
- Required items: 58 items improved to correct and no correct Raw item became
  worse. RB-22 was the one aggregate loss, `-1.000`, without a negative item
  transition.
- Critical limit: RB-10 remained wrong at `62.900`. Its verifier saw complete
  authority but created a false categorical age-scoring prohibition, and its
  revision preserved the error. RB-06, RB-08, and RB-12 also remained below
  `80`.
- Decision: use VALL, not Raw, as the Polaris experiment flow. VALL is the
  observed and consistent relative quality leader, but it is not yet a
  reliable working system or an authorized application default.
- Boundary: experiment-local files and calls, analysis, manual review,
  results, and control-plane updates. No application change, packet promotion,
  routing, default change, commit, push, or deployment.
- Analysis correction: the frozen analyzer incorrectly required a usable
  verifier ledger in all 20 cells, contrary to the frozen degraded-verifier
  rule. The recorded correction changed integrity status only and changed no
  score, item, finding, contrast, or resource value.
- Next proposed test: on RB-10 only, compare ordinary VALL with one narrow
  exception-first verifier instruction across three fresh repetitions per arm.
  Keep it only if all corrected answers clear the age-scoring guard without a
  new required-item loss. A new run requires user direction.

## Completed Polaris Raw Regulation B Baseline

- Authorization: on `2026-08-19`, the user directed a simple sequential test:
  send every eligible frozen Regulation B question to Polaris without a packet
  and then score each output.
- Scope: the 20 matters with complete frozen evaluator records: RB-01 through
  RB-10, RB-12, RB-14, RB-15, RB-18, RB-19, and RB-21 through RB-25.
- Candidate: `polaris / polaris-advisor / default`; exact core prompt plus
  matter and fixed facts only. No authority, rules, casebook, playbook,
  verifier, research, tools, or prior answer.
- Evaluation: after each usable answer, one isolated blind Sol Medium absolute
  score with exact evaluator-only oracle authority, eight required items, and
  the matter guard.
- Execution amendment: RB-01 and RB-02 completed under strict sequential
  candidate-then-judge order. The user then authorized at most two simultaneous
  Polaris calls while one Sol Medium judgment runs. This changes scheduling
  only. RB-03's first attempt was interrupted before provider text returned
  and may receive one clean recovery. Expected usable cells remain `20`
  candidates and `20` judgments.
- Failure rule: preserve all attempts; retry once only for a transient provider
  failure; never replace weak usable text; do not score a no-answer as zero.
- Boundary: experiment-local artifacts, allowed calls, analysis, manual review,
  results, and control-plane updates. No packet call, application change,
  routing, default change, commit, push, or deployment.
- Execution: 20/20 usable Polaris answers and 20/20 Sol Medium judgments
  completed. There were no provider or judge errors. RB-03 attempt 1 was
  interrupted without output during the authorized scheduling change; its
  clean recovery completed.
- Result: aggregate `63.330`; accuracy `66.800`, coverage `63.950`, usefulness
  `64.500`, source support `52.950`, and communication `64.600`. Family means
  ranged from `46.420` to `77.900`.
- Material review: the 80-point hypothesis failed. RB-10 breached its critical
  age-scoring guard. Repeated omissions affected notice, neutral-factor,
  protected-income, self-test, and operational rules.
- Provider observation: although AltBench sent no packet, the brain-scoped
  endpoint appears to use internal retrieval. Answers repeatedly included a
  stale-index warning and internal wiki links. Do not call this a knowledge-
  free model test.
- Next action: complete the active matched Polaris VALL comparison.

## Completed Polaris Provider Integration

- Authorization: on `2026-08-19`, the user directed AltBench to add the
  Polaris provider by reviewing and reusing the proven Reins Harness
  integration.
- Scope: add Polaris to AltBench's existing PlayMaker-backed provider selector,
  preserve the fixed `polaris-advisor` model, use the brain-scoped OpenAI Chat
  Completions endpoint, omit unsupported JSON response-format controls, and
  cover discovery and request behavior with focused tests.
- Constraint: keep the change inside AltBench. Do not modify PlayMaker, copy or
  print credentials, change the default provider, add routing, or add a new
  provider framework.
- Exit: Polaris appears with `polaris-advisor` and `default` effort, one mocked
  request proves that no `/models` lookup or `response_format` field is sent,
  the Python suite and frontend build pass, and the local browser demo exposes
  the provider selector entry.
- Result: AltBench now exposes `polaris / polaris-advisor / default`, uses the
  fixed Reins endpoint and catalog behavior, omits `response_format`, and loads
  only an allowlisted `POLARIS_API_KEY` from PlayMaker's external environment.
- Verification: the focused test passed after first failing on the absent
  provider; `uv run pytest -q` passed `138` tests; the frontend production build
  and `git diff --check` passed; and the live `/api/bootstrap` response contained
  the exact Polaris selector entry.
- Browser limitation: the in-app browser rejected both loopback host forms with
  `ERR_BLOCKED_BY_CLIENT`; the Chrome fallback was interrupted by concurrent
  user activity; and the Safari fallback timed out. The literal visual selector
  check is therefore not verified in this session. Do not repeat these same
  browser recovery attempts without a changed environment.
- Next action: add `POLARIS_API_KEY` to PlayMaker's external `.env`, then select
  Polaris in a normal local AltBench browser session and run a real answer when
  the user wants to spend provider tokens.

## Completed Oracle Packet Candidate Repeat Stability Test

- Authorization: on `2026-08-19`, the user directed execution of the next
  candidate-repeat test and required one Sol Medium judge only.
- Decision question: do the prior packet and matter winners repeat across two
  fresh candidate samples, or were the close ranks mainly generation noise?
- Fixed design: exact-hash reuse of RB-21 through RB-25, six oracle verifier
  arms, Luna Medium, and Gemini 3.7 Flash Medium. Each fresh repetition uses
  its own shared source-free draft, six isolated ledgers, and six revisions.
- Evaluation: one blind Sol Medium judgment for each repetition-model-matter
  cell, `20` judgments total. No Sol High trigger, second judge, Opus, or
  DeepSeek call.
- Material gate: reuse the prior `40/40` item and `5/5` guard package only if
  every copied file matches its prior hash. Do not spend a new legal-review call
  on unchanged material. Run small Luna, Gemini, and Sol Medium schema probes.
- Expected execution: `260` candidate calls and `20` judge calls. Preserve all
  attempts and never replace weak usable text.
- Authorized boundary: experiment-local files, validation, probes, model and
  judge calls, valid technical retries, analysis, manual review, and control-
  plane updates. No application code, routing, default, commit, push, deploy,
  second judge, Sol High, Opus, or DeepSeek.
- Exit: reconcile all cells, rank absolute quality and every dimension, test
  R1-R3 matter and packet stability, review every treatment-caused loss, and
  state whether packet-by-rule-pattern response survives candidate resampling.
- Execution: exact reuse validation, endpoint/schema probes, all `260/260`
  candidate calls, and all `20/20` single-judge Sol Medium judgments completed.
  There were no provider errors or retries. Eight usable Gemini verifier
  outputs used a nested wrapper and were preserved.
- Primary result: fresh VC leads at `95.200`, but V wins repetition 2 and VALL
  wins repetition 3. No arm is top two in both repetitions and for both models.
- Registered stability result: none of the four prior matter winners stayed
  first or within `0.5` in both new repetitions. The rule required at least
  three of four. Packet-by-rule-pattern stability is falsified under the
  registered rule.
- Legal review: all `120` final answers and `20` judgments were read. There was
  no incorrect required item and no critical breach. The `45` aided-arm losses
  from a V-correct item were omissions or duty-calibration defects.
- Combined R1-R3 result: VALL `94.878`, VC `94.823`, and VRP `94.798` form a
  top cluster separated by only `0.080`. This does not support a packet default
  or routing rule.
- Main learning: complete materials did not cause the losses. Fresh candidate
  generation changes which secondary rules survive and whether recommended
  controls become legal duties. Because each answer set also received one
  fresh judge call, the exact share of candidate and judge variance remains
  unknown.
- Process defect: the analyzer was written after freeze. It consumed only
  frozen outputs and changed no experimental input or judgment. Future runs
  must freeze the analyzer before execution.
- Next proposed experiment: on RB-21 and RB-24, compare repeated judgments of
  fixed answers with fresh candidate generations. This separates candidate
  variance from single-judge call variance. A new run requires user direction.
- Subsequent decision on `2026-08-20`: the user rejected further packet-
  selection testing as question maximization and selected `oracle:VALL` as the
  operating packet. VALL uses narrow question-specific oracle authority plus
  rules, casebook, and playbook. The reason is simplification and future
  artifact availability, not a claim that its `0.080`-point cluster lead is
  statistically distinct.
- Supersession: do not run the proposed RB-21/RB-24 variance decomposition as
  the next packet test. Stop separate V/VR/VC/VP/VRP/VALL tournaments unless a
  new material failure or a different target population gives a specific
  reason to reopen them.
- Implementation boundary: this is now the accepted operating and experiment
  baseline. No application code or saved Harness setting was changed in this
  decision-record update.

## Proposed Solo Testing Plan

- `SOLO_TESTING_PLAN.md` is the short operator plan requested on `2026-08-19`.
- The user cannot fund an outside lawyer and will use synthetic benchmarks
  until a working local system exists. The user is a lawyer but needs legal
  review limited to short red-flag decision gates.
- The plan uses accepted `oracle:VALL` as the operating experiment flow, then
  proposes the smallest bridge into the browser app and a five-matter
  synthetic working-system gate.
- Repository inspection confirms that VALL exists in experiment-local scripts
  and artifacts, not in the current browser Staged workflow.
- The plan does not authorize a new experiment, application change, routing,
  default change, commit, push, or deployment.

## Completed VRP Stability Replication

- Authorization: on `2026-08-19`, the user directed a further test and
  authorized the work needed to obtain new questions, build the materials, and
  run it.
- Decision question: does the fresh-set VRP lead repeat on five new fixed-fact
  Regulation B matters when V, VR, VC, VP, VRP, and VALL use the same frozen
  oracle-verifier-revision design with Luna and Gemini?
- New matters: create new identifiers and facts rather than reuse candidate
  questions. Test a different self-test branch plus marital-status inquiry,
  support-income inquiry, first-lien valuation delivery, and incomplete-
  application notice.
- Material gate: no candidate call until all 40 items and five critical guards
  map to exact current candidate-visible CFPB text, the aids pass conflict and
  leakage review, an independent legal review passes, exact models and judge
  schemas pass probes, schedules balance, and all inputs are hashed.
- Evaluation: keep the prior six arms, models, prompts, word limit, blind Sol
  Medium judge, 0.5 pooled tie-break trigger, quality dimensions, and manual
  error review. Rank absolute quality first. Compare the new result with the
  prior VRP replication only after the new frozen result is complete.
- Authorized boundary: experiment-local files, official-source retrieval,
  model and judge calls, valid technical retries, analysis, legal review, and
  control-plane updates. No application code, routing, default change,
  DeepSeek, Opus, commit, push, or deployment.
- Exit: complete all valid cells, apply the frozen judge rule, review all
  treatment-caused losses, and state whether VRP remains the supported generic
  packet hypothesis.
- Material result: all `40/40` required items and `5/5` critical guards map to
  exact candidate-visible current CFPB text. Deterministic validation passed.
  Independent legal-material review attempt 4 passed with no finding after
  three repair cycles.
- Execution preflight: Luna, Gemini, Sol Medium, and Sol High endpoint and
  schema probes passed on the first attempt.
- Execution: `130/130` candidate outputs, `10/10` blind Sol Medium judgments,
  and the triggered `10/10` blind Sol High judgments completed. There were no
  provider errors or retries. One Luna and seven Gemini verifier outputs used
  nested JSON wrappers; usable answer text was preserved under the frozen rule.
- Primary result: VALL ranked first at `94.845`, VR second at `94.440`, and VRP
  third at `94.270`. The top-two gap of `0.405` triggered the second judge.
- Second result: VC ranked first at `94.110`, VR second at `93.950`, and VRP
  fourth at `93.395`. Keep the score sets separate.
- Model result: Medium selected Luna VALL and Gemini VR. High selected Luna V
  and Gemini VR. VRP was not top two for either model under either judge.
- Error result: neither judge marked any required item incorrect. No answer
  breached a critical guard. Shared omissions and legal-duty calibration drove
  the differences; source coverage was complete.
- Decision: the VRP stability hypothesis fails. Do not choose an application
  default or build routing. Four of five matter winners repeated across judges,
  which supports a packet-by-rule-pattern interaction as the next hypothesis.
- Process defect: the frozen protocol specified the triggered Sol High phase,
  but the base runner did not expose that command. A mechanics-only helper used
  the frozen answers, prompts, model, effort, schema, and second blind maps. No
  experimental input changed. Future runners must expose every registered phase
  before freeze.
- Next proposed experiment: run two fresh candidate replicates on these exact
  frozen RB-21 through RB-25 cells, with all six arms and both models. This tests
  whether the matter winners repeat or are mainly one-sample generation noise.
  A new run requires user authorization.

## Completed Rules-Plus-Playbook Replication

- Authorization: on `2026-08-19`, the user directed execution of the proposed
  VRP experiment.
- Decision question: can one generic `oracle:VRP` packet containing rules and
  playbook, but no casebook, rank first pooled and remain top two for Luna and
  Gemini on fresh answerable-now matters?
- Required arms: `V`, `VR`, `VC`, `VP`, `VRP`, and `VALL`. Keep the five prior
  arms so VRP's rule, process, and no-casebook effects have matched controls.
- Target: five exposure-clean, fact-complete Regulation B matters from new
  subject families. Use Luna Medium and Gemini Flash Medium. DeepSeek remains
  excluded.
- Material gate: no candidate call before every scored item and critical guard
  maps to exact current candidate-visible authority, all three aids pass
  conflict and leakage review, private checks remain separate, exact models
  and schemas pass probes, labels and calls reconcile, and all inputs are
  hashed.
- Evaluation: rank all six arms by absolute weighted aggregate and all five
  dimensions, pooled and by model. Report item transitions, material errors,
  paired VRP contrasts, and resources separately. A close pooled result uses
  a fresh blind Sol High judgment set and is not averaged with Sol Medium.
- Boundary: experiment-local questions, packets, scripts, model calls,
  analysis, manual review, and control-plane updates. No application code,
  packet routing, default decision, commit, push, deployment, DeepSeek, or
  Opus call.
- Material result: the final package passed deterministic validation with
  `40/40` scored items and `5/5` guards mapped to exact candidate-visible
  current CFPB text. Independent material review attempt 8 passed with no
  finding. Luna, Gemini, Sol Medium, and Sol High probes passed.
- Execution: `130/130` candidate outputs and `10/10` blind Sol Medium
  judgments completed. There were no provider failures or retries. Four
  Gemini verifier outputs used a nested JSON wrapper and were preserved and
  unwrapped once under the frozen usable-output rule.
- Result: VRP ranked first pooled at `93.460`, first for Luna at `94.730`, and
  first for Gemini at `92.190`. It led four of five pooled dimensions. VALL
  was second pooled at `92.825` and led communication. The `0.635` top-two gap
  did not trigger Sol High.
- Manual result: VRP had `63/80` correct items, `15` partial, `2` not
  addressed, and zero incorrect. It caused no critical breach or repeated
  material error. The only incorrect item in all arms was Gemini RB-14 VC,
  which overstated a fixed fact about intentional proxying.
- Decision: support VRP as the fresh-set working hypothesis for one more
  replication. Do not treat it as a proven universal winner or application
  default. The older 28-cell legacy-arm record still narrowly favors VR; VRP
  has only the ten new cells and cannot be directly ranked against that longer
  record.
- Next action: user review. If authorized, run the same six arms on five new
  oracle matters, with one self-test matter and four other Regulation B
  branches. Do not build routing or application integration first.

## Completed Oracle Five-Arm Consistency Replication

- Authorization: on `2026-08-19`, the user directed the oracle-only five-arm
  replication on five new answerable-now matters with Luna and Gemini.
- Material result: RB-06 through RB-10 passed deterministic `40/40` source
  coverage after one pre-freeze repair. Independent review attempt 2 passed
  with no findings. All model and schema probes passed before the frozen run.
- Execution: `110/110` candidate outputs, `10/10` blind Sol Medium judgments,
  and the triggered `10/10` fresh blind Sol High judgments completed. One
  Gemini network attempt failed and the exact frozen call succeeded on retry.
- Primary result: `oracle:VP` leads at `93.425`, `0.305` above `oracle:VR`.
  VALL ranks fifth at `91.785`.
- Second-judge result: `oracle:VC` leads at `92.965`, only `0.025` above
  `oracle:VP`. VALL ranks fourth at `92.350`.
- Stable model result: both judges select Luna `oracle:VR` and Gemini
  `oracle:VP`. VALL is below top two for both models under both judges.
- Material error: Gemini RB-10 VALL incorrectly held an age-62 bonus even
  though the supplied exact rule permits favoring an elderly applicant in any
  evaluation system. The verifier saw the contradiction but added an
  unsupported integrated-feature exception, and the revision copied it.
- Decision: the VALL universal-winner hypothesis is falsified. Do not promote
  VALL or add model-specific routing. No application default changed.
- Cumulative result: across the 28 equal Luna/Gemini model-question cells in
  the 14-matter oracle record, VR is the narrow observed leader at `95.248`,
  `0.141` above VP and `0.219` above VALL.
- Artifacts: `experiments/oracle-five-arm-consistency-v1/results-v1.md`,
  `manual-review-v1.md`, and `analysis-v1.json`.
- Boundary preserved: no application code, routing, default, commit, push,
  deployment, DeepSeek, or Opus action.

## Current Experiment-Learning Baseline

- Status: supported working hypothesis, not a proven rule or application
  policy.
- Superseded assumption: VALL is no longer the best all-around working
  baseline. The prior oracle-only five-arm replication placed it fifth under
  the primary judge and fourth under the second judge, with one
  treatment-caused legal error. The later VRP replication placed VALL second.
- Current observed aggregate baseline: `oracle:VR` leads the equal-cell
  14-matter Luna/Gemini record at `95.248`. The margin is small: VP is `0.141`
  lower, VALL is `0.219` lower, VC is `0.291` lower, and V is `0.409` lower.
  Treat VR as a comparison point, not a universal default.
- Prior model-specific evidence: on RB-06 through RB-10, both judges selected
  Luna `oracle:VR` and Gemini `oracle:VP`. The later shared VRP win weakens but
  does not falsify the claim that the best packet can depend on the model.
- Mechanism learning: complete supplied materials do not make a verifier a
  correctness gate. It can find a contradicted claim and still create an
  unsupported correction that the final revision adopts. Dense combined aids
  can also lose exact rules or control topics through attention and anchoring.
- Required future check: report pooled and per-model ranks with all dimensions.
  Inspect every correct-to-lower item transition and the claim ledger that led
  to it. Do not infer a missing-material cause until exact packet coverage is
  checked.
- New fresh-set result: VRP ranked first pooled and first for both Luna and
  Gemini on RB-12, RB-14, RB-15, RB-18, and RB-19. This weakens the need for
  model-specific packet routing, but does not falsify it because the Luna
  VRP-VC margin was only `0.010` and the sample has one realization per cell.
- Superseded working hypothesis: rules plus playbook without casebook is not
  supported as the stable generic packet. The new replication ranked VRP third
  under Sol Medium and fourth under Sol High. It was not top two for either
  candidate model under either judge.
- Equal-exposure result: across the two six-arm replications and `20` Sol Medium
  model-question cells, VRP is at `93.865` and VALL is at `93.835`. The `0.030`
  difference is descriptive and does not establish a stable winner.
- Current working hypothesis: packet value interacts with the rule pattern.
  Four of five matter winners were the same under both judges: VR for RB-21,
  VRP for RB-23, VP for RB-24, and VC for RB-25. This is not yet a routing rule.
- Main unresolved cause: each candidate cell has only one generated answer.
  The present arm gaps may reflect generation noise at a high quality ceiling.
- Proposed next experiment: generate two fresh independent candidate replicates
  for all six arms, both models, and the exact frozen RB-21 through RB-25 matter
  set. Test whether the stable matter winners and pooled cluster repeat.
- Boundary: do not add model-specific routing, change an application default,
  or integrate a packet without a separate user decision.
- Repeat-test update: the proposed two-repetition run is complete. Prior matter
  winners qualified in `0/4` matters, so packet-by-rule-pattern response is no
  longer the working hypothesis. Fresh VC leads at `95.200`, but no arm meets
  the repetition-and-model consistency rule.
- Evidence baseline: treat VALL, VC, and VRP as a descriptive top cluster.
  Their R1-R3 combined scores are within `0.080`; the experiments did not prove
  one quality winner within this cluster.
- Parked unresolved cause: answer text and checklist coverage visibly change
  across fresh generations, while the one-call judge also remains a possible
  source of numeric movement. Separating these variances would be necessary
  for another empirical packet-selection claim, but that work is no longer the
  next step.
- Operating choice: use `oracle:VALL` despite the unresolved rank distinction.
  This intentionally selects one member of the top cluster so work can move
  forward with rules, casebook, and playbook artifacts available. Do not spend
  more calls separating this cluster without new decision value.

## Completed Answerable-Now Five-Arm Transfer Experiment

- Authorization: on `2026-08-19`, the user directed a new run on additional
  answerable-now matters after the clean-versus-oracle factorial. The run must
  compare all five verifier conditions, not only VALL.
- Decision: identify the legal-quality leader across V, VR, VC, VP, and VALL
  under both clean and oracle authority. Rank absolute aggregate and every
  dimension first. Use paired contrasts and the prior experiment to explain
  transfer and consistency.
- Target population: new Regulation B matters that were not candidate inputs
  in the prior H1/H2/H3/H5 factorial, using Luna Medium and Gemini Flash Medium.
  DeepSeek is prospectively excluded; its historical results remain unchanged.
- Material gate: no candidate call may occur until each matter is answerable
  from fixed facts, every scored item and critical guard maps to exact text in
  both authority doses, candidate and evaluator packets are separate, and the
  rules, casebook, and playbook pass legal, scope, conflict, and sloppiness
  review.
- Boundary: experiment-local questions, packets, prompts, runners, artifacts,
  model calls, analysis, and required control-plane updates. No application
  code, application-default decision, commit, push, deployment, or Opus call.
- Retry rule: preserve every attempt. Retry genuine provider or transport
  failures under the frozen rule. Never replace a weak but usable legal answer.
- Material result: the deterministic gate and independent legal review pass.
  Clean and oracle each cover `40/40` items. Oracle uses exact clean-source
  lines. All aids are marked non-authority and pass scope, conflict, and
  wording review. Luna, Gemini, and neutral Sol execution probes pass.
- Completion: all `210/210` candidate outputs and ten authoritative neutral
  judgments completed. One Gemini 429 attempt was preserved and succeeded on
  retry. The initial ten judgments and two first-correction RB-05 judgments
  were preserved but excluded after evaluator-scope failures; candidate
  answers never changed.
- Result: `oracle:VALL` is the new observed leader at `96.790`, only `0.085`
  above `oracle:VC`. It fails the consistency test because Luna ranks it first
  and Gemini ranks it sixth. The nine-matter Luna/Gemini synthesis also ranks
  `oracle:VALL` first at `96.831`, `0.362` above `oracle:V`.
- Error result: no final required item was scored incorrect. One treatment-
  caused material date error occurred in Luna RB-04 clean:VC and did not
  repeat. Most remaining defects were coverage omissions or loss from a
  correct ledger to the compressed final.
- Decision: treat oracle:VALL as the best all-around tested configuration, not
  a consistent winner or application default. Do not implement model-specific
  routing yet.
- Next action: user review. A further run requires new authorization. The
  proposed next contrast is an oracle-only five-arm replication on new matters
  with Luna and Gemini and a checklist-only evaluator boundary.

## Completed Experiment Decision-Policy Correction

- Authorization: on `2026-08-19`, the user directed a change to the
  `run-altbench-experiment` skill after the clean-versus-oracle result exposed
  a ceiling-insensitive `+2` gate and an unsupported cost-quality premise.
- Goal: make legal-answer quality the primary selection objective. Rank tested
  configurations by absolute weighted aggregate and the full dimension
  profile. Show where each configuration exceeds or falters.
- Decision rule: calls, tokens, latency, monetary cost, artifact-development
  effort, dependency burden, and maintenance remain separately reported facts.
  They do not discount or veto a quality winner unless a future experiment
  defines and validates the metric and tradeoff rule that gives them decision
  weight.
- Required distinction: separate the observed quality winner from evidence of
  consistency and from later application-default decisions. Do not impose a
  fixed raw-point gain at a high baseline without a stated, defensible ceiling-
  aware reason.
- Boundary: update `AGENTS.md`, the repository experiment skill, its canonical
  methodology, standards, templates, and durable control-plane record. Do not
  rewrite frozen historical protocols or scores, run model calls, change
  application code, or make an application-default decision.
- Exit: the skill validates; a generated scaffold contains the quality-first
  selection structure; the control-plane files agree; temporary validation
  output is removed.
- Completion: `AGENTS.md`, the canonical methodology, the experiment skill,
  its standards, artifact templates, artifact roles, and initializer now use
  the quality-first rule.
  The skill validator passed. A fresh temporary scaffold contained the target
  population, absolute aggregate and dimension rankings, consistency review,
  ceiling/headroom report, and separate resource measurements. The temporary
  scaffold was removed.
- Next action: apply this method to new experiments. Do not rewrite frozen
  historical protocols. A separate reinterpretation of an old result must
  preserve its original decision and label the quality ranking separately.

## Completed Clean-versus-Oracle Verifier and Teaching-Aids Factorial

- Authorization: on `2026-08-19`, the user requested a rerun across H1-H5
  using clean and narrow authority with rules, casebook, playbook, and combined
  aids. The user then explicitly removed H4 and directed: test clean and
  oracle.
- Goal: measure whether existing teaching aids improve verifier plus revision,
  and whether the result changes between clean and corrected-oracle authority.
- Design: H1, H2, H3, and H5 across Luna, Gemini, and DeepSeek. Create one
  fresh source-free draft per model-question cell. Share it across two doses
  and five aid arms: V, VR, VC, VP, and VALL.
- Coverage: both clean and oracle independently cover all `32/32` scored
  items. H4 is absent. No FCRA excerpt is used.
- Call boundary: 12 drafts, 120 verifier calls, 120 revision calls, 12 blind
  ten-way Sol Medium judgments, and one schema dry probe. Retry a genuine
  provider failure once. No Opus.
- Boundary: experiment-local records, temporary external callers, model calls,
  analysis, and required control-plane updates only. No application code,
  shared prompt, Harness, commit, push, deployment, or promotion change.
- Completion: all `252` candidate successes completed. Ten failed candidate
  attempts were preserved and recovered. One Gemini revision required a
  user-directed retry beyond the frozen per-call limit after wrapper and quota
  failures. The first 12 judge results were invalid because their environment
  exposed repository files. They are preserved and excluded. Twelve neutral-
  directory replacements completed and are the only judgments used.
- Result: VALL minus V was `-0.102`, positive in `13/24` with one tie, with
  `-3` net satisfied items and repeated material loss. VR was `+0.800`; VC
  `-2.965`; VP `-2.529`. No aid advances.
- Authority result: oracle minus clean was `+0.531`, positive in `34/60`, and
  failed its gate. H3 alone was `+5.613` and positive in `12/15`, which is a
  focused replication signal only.
- Cause: casebook and playbook reopened fixed H3 facts and caused later-notice
  errors. Some H5 rules appeared in ledgers but disappeared from compressed
  finals. Twelve DeepSeek verifier outputs missed the requested ledger shape.
- Decision: do not integrate or default-enable any aid or source dose. If the
  user wants another test, use unseen counteroffer matters in a small clean-
  versus-oracle and verifier-versus-rules 2×2.
- Next action: user review. No new experiment or application change is
  authorized.

## Completed Covered H1-H3 Claim-to-Authority Replication

- User authorization: on `2026-08-19`, the user directed review of H1-H4
  packet coverage and execution of the same experiment for covered questions.
- Coverage result: H1 is `8/8`, H2 is `6/6`, and H3 is `9/9` against exact
  candidate-supplied official text. H4 is excluded because detailed FCRA rules
  are absent.
- Design: nine cells across Luna, Gemini, and DeepSeek. Each cell uses one
  same-model claim ledger, one same-model final revision, and one blind Sol
  Medium comparison with exact S0.
- Call boundary: 18 candidate calls and nine judgments. Retry only a genuine
  provider failure once. No Opus.
- Replication screen: at least `67/69` correct items, mean gain at least `+2`,
  at least `6/9` positive cells, DeepSeek H3 issues 4-6 correct, and no repeated
  new material incorrect rule.
- Boundary: no repository code changes. Use only experiment prompts, JSON, run
  artifacts, and temporary external callers removed after execution.
- Completion: 18 usable candidate outputs and nine blind judgments completed.
  DeepSeek H2 had one read timeout and succeeded on the allowed retry. The
  first judge requests used an unsupported schema keyword; none produced a
  judgment, and all nine succeeded after the temporary schema was corrected.
- Result: `64/69` final items were correct, mean gain was `+0.21`, and `5/9`
  cells improved. These miss the `67/69`, `+2.00`, and `6/9` gates.
- Model result: Luna was `-0.20`, Gemini `+0.47`, and DeepSeek `+0.35` on mean
  aggregate. DeepSeek H3 issues 4-6 were repaired, but Luna lost H3 issue 4.
- Cost: the treatment used about `2.6x` candidate latency including the failed
  retry, `2.0x` reported input tokens, and `2.1x` reported output tokens.
- Decision: park this version. Do not integrate it into the application or
  make it a default. Current action: report the result and wait for direction.

## Completed H5 Full-Authority Claim-to-Authority Pilot

- User authorization: on `2026-08-19`, the user accepted correction of the H4
  interpretation and asked to test another question with supplied materials.
- Source prerequisite: H5 is selected because all `9/9` evaluated items map to
  exact text in the two candidate-supplied official files. The evaluator-only
  map was completed before any model call.
- Design: reuse exact H5 D0 and S0 artifacts. Run one same-model claim ledger
  and one final revision for Luna, Gemini, and DeepSeek, followed by three blind
  Sol Medium judgments.
- Success: `26/27` correct final items, all three named DeepSeek omissions
  repaired, mean gain at least `+3`, and no correct control item lost.
- Boundary: no repository code change. Use only experiment prompts, JSON, run
  artifacts, and a temporary external caller that is removed after use.
- Completion: all `9/9` calls completed on attempt one. All outputs were usable
  and schema-valid. Gemini's 533-word answer exceeded the frozen limit and was
  preserved. No Opus call occurred.
- Result: the treatment reached `27/27` correct items, gained `+5.13` mean
  aggregate, won all three blind comparisons, and lost no correct control item.
- DeepSeek result: all three named items were correct, and its required-item
  profile improved from `8/9` to `9/9` under the new blind judgment.
- Cost: mean candidate latency increased from `15.502` to `59.195` seconds;
  reported input tokens increased about `2.3x` and output tokens `2.5x`.
- Decision: the pilot passes and supports one larger replication. It does not
  support application integration or default use.
- Current action: completed. Report the result and wait for user direction. No
  replication is authorized.

## Completed H4 Claim-to-Authority Pilot

- User authorization: on `2026-08-19`, after review of the failed check-card
  mechanism, the user asked whether the proposed claim-to-authority experiment
  could be run without changing code. This authorizes the bounded no-code
  experiment described here.
- Thesis: a separate same-model evidence check may detect a false legal claim
  that a same-call reminder does not detect.
- Smallest proof: run H4 only across Luna, Gemini, and DeepSeek. Reuse the exact
  frozen D0 drafts and S0 controls. Make three verifier calls, three final
  revision calls, and three blind Sol Medium judgments.
- Boundary: Markdown, JSON, and run artifacts inside
  `experiments/claim-to-authority-h4-v1/` plus required control-plane updates.
  Do not change application code, experiment Python files, provider adapters,
  shared prompts, or frozen controls. Use only a temporary external caller and
  remove it after the run.
- Success: at least `4/5` named targets correct, DeepSeek H4 issue 2 correct,
  mean H4 gain at least `+5`, and no new material incorrect item.
- Completion: three verifier calls, three same-model revisions, and three blind
  Sol Medium judgments completed on attempt one. All final answers were valid
  and under 500 words. No Opus call occurred.
- Result: only `3/5` targets were correct. DeepSeek's ledger found the correct
  90-day rule, but its final answer reversed it. Mean H4 quality fell `-2.70`.
- Additional finding: the official candidate packet lacks governing FCRA text.
  The verifier withheld FCRA details that the private evaluator expected,
  causing a material Gemini coverage loss.
- Decision: do not run the 15-cell extension and do not add this mechanism to
  the application.
- Current action: completed. Report the failed pilot and wait for user
  direction. No follow-on mechanism is authorized.

## Completed Output-Time Check-Card Probe

- User authorization: on `2026-08-19`, after reviewing the direct-audit error
  categories and the proposed smallest test, the user said `try it`. This
  authorizes the bounded experiment-artifact work and model calls described
  here.
- Hypothesis: the recurring errors are execution failures rather than missing
  legal knowledge. A four-question silent final check may repair the nested H4
  branches without another broad teaching packet or another model call.
- Shared control: reuse the exact frozen `D0` drafts and `S0` answers from
  `experiments/oracle-direct-audit-aids-v1/`. Do not regenerate or alter them.
- New treatment: one same-model audit revision per existing lane-question cell
  with no teaching aid and one four-item check card. Use the same corrected
  oracle, core prompt, audit instruction, answer schema, model, and effort.
- Evaluation: compare each new answer only with its exact existing `S0`
  control in one blinded pairwise Sol Medium judgment. Run `15` candidate calls
  and `15` judgments. Retry only a genuine provider failure once, as the user
  previously directed.
- Primary proof: repair the five previously incorrect targeted H4 items across
  Luna, Gemini, and DeepSeek without a repeated new material error. Also report
  H4 quality, overall quality, easier-matter harm, checklist changes, words,
  tokens, latency, and cost.
- Boundary: experiment artifacts inside
  `experiments/output-time-check-card-v1/` plus required control-plane updates
  only. No application code, source rewrite, broad aid, second candidate pass,
  Opus, commit, push, deployment, or promotion is authorized.
- Freeze: complete. The manifest hashes the exact `15` D0 and `15` S0 control
  answers, corrected oracle, prompts, schema, audit instruction, four-item
  card, runner, analyzer, models, `30`-call schedule, and pairwise label maps.
- No-call validation: passed for Luna, Gemini, and DeepSeek. Exact live models
  and efforts are available; all control hashes and pair maps validate; the
  expected boundary is `15` new candidates plus `15` Sol judgments and zero
  Opus calls.
- Completion: `15/15` check-card answers and `15/15` blinded pairwise Sol
  Medium judgments completed. No provider failed, no retry was needed, and no
  Opus call occurred. Every candidate output is non-empty and schema-valid.
- Length diagnostic: four usable answers exceeded the frozen 500-word limit:
  Luna H4 (`668`), Gemini H4 (`503`), Gemini H5 (`578`), and DeepSeek H5
  (`763`). Mean length increased from `410.5` to `466.7` words.
- Result: the card repaired only `2/5` target H4 items. DeepSeek kept the
  central false 90-day rule. H4 improved `+4.217`, below the frozen `+5.000`
  gate. Overall gain was `+1.060`, with `10/15` positive cells.
- Manual result: one new material H3 defect appeared in DeepSeek, but no new
  material error repeated across lanes. The no-repeat gate passes.
- Decision: the full screen fails. Keep the card experimental and disabled.
  Do not add it to the application or run another repetition.
- Current action: completed. Report the no-promotion result and wait for user
  direction. No follow-on experiment is authorized.

## Completed Corrected-Oracle Direct-Audit Aid Screen

- User authorization: on `2026-08-18`, the user pasted
  `experiments/oracle-direct-audit-aids-v1/run-experiment-prompt-v1.md` into a
  new task. This authorizes the exact experiment-artifact work and model calls
  in `test-protocol-v1.md`.
- Design: create one corrected-oracle-only draft per H1-H5 model cell, then
  revise that exact draft with five isolated audit contexts: no aid, rules,
  casebook, playbook, or all three aids.
- Purpose: test whether supplying an aid directly to the source-grounded
  auditor works better than passive first-answer loading or a separate
  specialist memo.
- Scope: one repetition over Luna, Gemini, and DeepSeek; 15 initial drafts, 75
  audit revisions, and 15 blinded five-way Sol Medium judgments. No Opus.
- Boundary: use the corrected oracle, rules v2, casebook v2, and playbook v1
  byte-for-byte. Do not use the defective oracle, change application code, or
  add a clean/full-authority factor.
- Completion: `15/15` D0 drafts, `75/75` audit answers, and `15/15` blinded
  Sol Medium judgments are complete. One unusable Gemini H3 rules answer was
  replaced by its successful retry under the user's express instruction. No
  Opus call occurred.
- Result: no arm passes the frozen advancement screen. Rules led at `91.960`
  and `+2.067` over no aid, but had only `dz 0.482` and `9/15` positive cells.
  All aids gained `+1.847`, had `dz 0.475`, and did not beat rules alone.
- Manual result: all `90` candidate answers and `15` judgments were read. No
  aid repaired the repeated material DeepSeek H4 counteroffer deadline error.
  The manual advancement gate fails for every arm.
- Decision: do not promote rules, casebook, playbook, or all aids as a direct
  audit default. Stop after this one repetition.
- Application boundary: experiment artifacts inside
  `experiments/oracle-direct-audit-aids-v1/` plus required control-plane
  updates only. No application code, saved Harness, source or aid rewrite,
  second repetition, clean/full-authority extension, Opus, commit, push,
  deployment, or promotion is authorized.
- Current action: completed. Report the no-promotion result and wait for user
  direction. No follow-on experiment is authorized.

## Historical Planned Goal — Superseded by Completed Waves 1A and 1B

Design the smallest sequence of experiments that tests whether a bounded FCRA
corpus can combine with the existing Regulation B materials to answer real
cross-law product-counsel questions. Separate corpus fidelity, routing,
context packing, and decomposition so each failure has a useful cause.

This section records the pre-run planning state. Later user authorization and
the completed results at the top of this file supersede its authorization and
next-action statements.

Exit condition: the plan states the combined-law question boundary, full VALL
treatment, existing Sol Medium rubric, diagnostic data, rapid-probe limits,
ranked waves, gates, storage boundary, and parked work. The next action is one
bounded Wave 1A preflight that requires separate approval.

## Why This Goal Now

Regulation B packet testing has supplied a full VALL operating treatment, but
the recent six-answer RB-10 probe still took about 35 minutes and had eight
provider timeouts. The next work should increase question coverage and test a
new cross-law product workflow without repeating broad packet tournaments or
building a large retrieval service first.

## Current Phase

### Regulation B + FCRA rapid experiment plan — Wave 1C setup failed

- The plan is at `experiments/fcra-rapid-experiment-waves-v1.md`.
- Waves 1 through 3 use only questions that require both Regulation B and
  FCRA.
- Existing Regulation B materials are reused. The general legal-aids skill
  produced the bounded FCRA materials required for those questions.
- Waves 1A and replacement 1B are complete. Wave 1C version 1 was authorized
  and stopped before calls because no current package passed its start gate.

### Corrected-oracle direct-audit aid screen complete; no arm promoted

- Completed `105/105` legal outputs: `15` D0 drafts, `75` audit answers, and
  `15` blinded five-way Sol Medium judgments.
- Rules led at `91.960`, but its `+2.067` gain over no aid had `dz 0.482` and
  only `9/15` positive cells. All aids did not beat rules alone.
- Manual review read every candidate answer and judgment. Every DeepSeek H4
  audit arm preserved the same material counteroffer-deadline error.
- Final verification passed all counts, hashes, answer hashes, rankings, model
  identities, and the zero-Opus boundary.
- Decision: no direct-audit arm advances. Do not run repetition two. Results
  are in `experiments/oracle-direct-audit-aids-v1/results-v1.md`.
- Next action: wait for user direction.

### Corrected-oracle casebook factorial complete; no packet promoted

- Authorization: on `2026-08-18`, the user explicitly requested this new
  experiment and asked this context to synthesize Sol only.
- Common context: corrected oracle from
  `experiments/context-precision-oracle-repair-v2/sources-v2/oracle/` and the
  byte-frozen `experiments/reg-b-casebook/casebook-v2.md`.
- Four arms: casebook; casebook plus `matched-rule-summary-v2.md`; casebook
  plus `adverse-action-playbook-v1.md`; and casebook plus both files.
- Fixed controls: the same H1-H5 matters, Luna Medium, Gemini 3.7 Flash
  Medium, DeepSeek V4 Flash Default, core prompt, answer schema, and Sol Medium
  rubric.
- Scope: `60` candidate calls and `15` blinded four-way Sol judgments. No
  Opus calls or package are in scope.
- Analysis: report each arm, all six direct contrasts, the factorial main
  effects of rules and playbook, their interaction, dimensions, checklist
  status, citations, calls, tokens, latency, and reported cost.
- Evaluation repair: preserve the existing H1-H5 checks and add narrow H3
  negative checks for nonexistent citations and advice to send a combined
  counteroffer notice after acceptance or use. Add the corresponding H4 guard
  against using a provisional non-CRA disclosure as a substitute for a later
  required CRA notice.
- Application boundary: experiment artifacts and control-plane records only.
  Do not change application code, saved Harness settings, source materials,
  prompts, casebook, rules, or playbook. Do not commit, push, or deploy.
- Completion: `60/60` candidate answers and `15/15` blinded four-way Sol
  judgments are complete. All answers were non-empty and schema-valid. One
  temporary Gemini `429` recovered under the frozen one-retry rule. No Opus
  call occurred.
- Absolute aggregate means: casebook `92.383`; casebook plus rules `92.540`;
  casebook plus playbook `94.247`; casebook plus rules plus playbook `94.923`.
- Rules main effect: `+0.417`, `dz 0.111`, and coverage `-0.467`. The clean
  rules do not advance.
- Playbook main effect: `+2.123`, `dz 0.653`, coverage `+1.733`, and
  actionability `+2.933` with `dz 1.044`. This is a useful actionability signal
  but fails the frozen aggregate and coverage screens.
- Interaction: `+0.520`, `dz 0.089`; treat it as null and descriptive.
- Preference: Sol selected casebook plus playbook in six cells, the combined
  packet in six, and casebook plus rules in three. It never selected casebook
  alone.
- Manual review: all 60 answers were read. The repaired H3 checks detected
  bad supporting citations and late combined-notice advice. The combined arm
  cleared all repaired H3 checks. Only `4/12` answers cleared the repaired H4
  guard, so future CRA-notice dependency remains the largest defect.
- Decision: do not promote any packet. Keep casebook plus playbook as the
  leading experimental base because adding rules produced only `+0.677`
  aggregate with `dz 0.170` and added `13.8%` reported input tokens.
- Next candidate, not authorized: a four-item same-call final-check card for
  accepted-counteroffer timing, future CRA-notice dependency, the complete
  reasons-request procedure, and creditor-obtained-report diligence. Compare
  it against casebook plus playbook before considering an extra verifier call.
- Artifacts: `experiments/oracle-casebook-factorial-v1/results-v1.md`,
  `analysis-v1.json`, `manual-review-v1.md`, and `freeze-manifest-v1.json`.
- Verification: artifact hashes and counts passed; `uv run pytest -q` passed
  `137` tests; `npm --prefix web run build` passed; and the literal local
  browser page loaded with the expected Raw and Staged panels.
- Current action: report the Sol synthesis and wait for user direction.

### Corrected-oracle probe complete; waiting for independent review

### Corrected-oracle probe complete; waiting for independent review

- Authorization: on `2026-08-18`, the user authorized correction of the
  oracle and execution of that part of the experiment. The user will run Opus
  separately and asked this context to synthesize the Sol results.
- Scope: `30` new candidate calls and `15` blinded Sol Medium judgments for
  one corrected oracle dose: five matters, three model lanes, and two arms.
- Fixed treatment: keep `matched-rule-summary-v2.md` and
  `adverse-action-playbook-v1.md` unchanged.
- Source repair: include the complete scored units of § 1002.2(c) and (f),
  and § 1002.9(a), (b), and (c), with their official interpretations. Assert
  the required operative text before freezing.
- Interpretation boundary: this can estimate the playbook contrast at the
  corrected oracle dose. It cannot recover the failed three-dose causal test,
  and it will not be pooled with version 1.
- Independent review: create a neutral 15-pair package and withheld arm map.
  Do not make any Opus call.
- Application boundary: experiment artifacts and control-plane records only.
  Do not change application code, saved Harness settings, prompts, rules, or
  the playbook. Do not commit, push, or deploy.
- Completion: `30/30` candidate answers and `15/15` blinded Sol Medium
  judgments are complete. No retry, no-answer, judge failure, or Opus call
  occurred.
- Sol result: rules-plus-playbook minus rules-only is `+1.463` aggregate and
  `+2.133` coverage. Sol preferred B in `11/15` pairs. The standardized effect
  is `0.438 SD`, below the frozen `0.723 SD` detectable-effect screen.
- Lane deltas: Luna `+2.880`, Gemini `+0.580`, and DeepSeek `+0.930`.
- Matter deltas: H1 `+2.717`, H2 `+1.517`, H3 `-2.150`, H4 `+4.517`, and H5
  `+0.717`.
- Manual review: all 30 answers were read. The matched rules already contain
  the recurring missed procedures. No treatment-caused material error repeated
  across two cells, but DeepSeek H3 B gave one material bad citation and late-
  notice recommendation. Gemini H3 B exposed a nested-JSON normalization
  defect.
- Cost: B increased mean answer length `17.2%`, latency `15.4%`, and reported
  input tokens `14.0%` in the Gemini and DeepSeek cells. Reported cost was not
  available.
- Decision: do not promote the playbook. The coverage direction is worth one
  smaller test, but the full promotion screen failed.
- Next candidate, not authorized: a compact last-mile verification card that
  checks complete reason-request steps, counteroffer clocks, citation validity,
  accepted-counteroffer consistency, and FCRA branch conditions. Test it in
  the same call before considering an extra verifier call.
- Independent package: `blind-independent-package-v2/` contains `15` neutral
  pairs. The user will run Opus separately. Keep `withheld-arm-map-v2.json` and
  all Sol/result artifacts closed until that neutral review is complete and
  hashed.
- Current action: wait for the user's independent review or next direction.

### Context-dose experiment complete as failed setup attempt

- Authorization: on `2026-08-18`, the user explicitly instructed this context
  to run `experiments/context-precision-v1/run-experiment-prompt-v1.md`.
- Completion: `59/60` new candidate answers and `44/45` fresh blinded Sol
  judgments are usable. The one Gemini provider-wrapper no-answer was not
  retried or scored.
- Fatal defect: `sources-v1/oracle/1002.9.txt` omits the operative text of
  § 1002.9(a)(1)(i)-(iv), (a)(2)(i)-(ii), (c)(1)(i)-(ii), and (c)(2), although
  the frozen design says that (a), (b), and (c) are complete. These provisions
  are directly scored in H1, H3, H4, and H5.
- Decision: no dose or playbook conclusion. Do not use the descriptive score
  pattern as causal evidence, run repetition two, repair version 1, or pool it
  with a later version.
- Descriptive primary data: B-minus-A aggregate is `+1.350` oracle, `+3.150`
  original, and `+1.275` inflated. Coverage is `+3.000`, `+2.533`, and
  `+1.429`. All standardized effects (`0.362`, `0.340`, `0.506 SD`) are below
  the frozen `0.723 SD` minimum detectable effect.
- Independent review: the user's separate Opus review completed all `44`
  neutral pairs and was hashed before unblinding. Opus observed a modest
  playbook-arm edge: `+0.294` on its 0-to-10 weighted scale, with direct
  preferences of `29` playbook, `9` rules, and `6` ties. It independently
  confirmed the fatal oracle-source defect.
- Cross-review synthesis: Sol and Opus both show a small playbook-arm edge,
  mainly in coverage and practical action. Both reviews prefer the playbook in
  `24/44` same pairs and prefer rules in `5/44`; their paired score deltas have
  Pearson correlation `0.803`. The strongest repeatable gain is completion of
  the unaccepted-counteroffer path. The right-to-request procedure, the
  deny-for-another-reason branch, exact citation support, and output formatting
  remain weak. The edge is below the frozen detectable-effect screen and does
  not promote the playbook.
- Artifacts: `results-v1.md`, `analysis-v1.json`, `manual-review-v1.md`,
  `blind-independent-package-v1/`, `withheld-arm-map-v1.json`, and
  `opus-independent-review-prompt-v1.md`.
- Scope: experiment artifacts and control-plane records only. No application,
  saved Harness, prompt, commit, push, or deployment change was made.
- Proposed next candidate, not authorized: a bounded post-draft citation and
  branch verification pass against loaded authority. It should verify cited
  pinpoints and claims of limits, safe harbors, or exceptions; preserve
  unresolved legal branches; and compare against a matched extra-pass control.
- Current action: wait for user direction. No rerun or mechanism build is
  authorized.

### Matched-budget transfer complete; both reviews reconciled

- Authorization: on `2026-08-18`, the user explicitly instructed this context
  to run `run-experiment-prompt-v1.md`. Candidate and primary judge calls are
  complete. No application change, saved Harness change, independent Opus
  review, commit, push, or deployment was authorized or performed.
- Completion: `12/12` shared drafts, `24/24` memos, `24/24` final answers, and
  `12/12` Sol Medium judgments are usable. Four provider failures and one
  temporary missing-candidate judge event remain in the append-only logs.
- Primary result: overall R-minus-G is `-0.413`. Luna is `+0.100`, DeepSeek is
  `+2.987`, and Gemini is `-4.325`. The 12 pairs split six positive and six
  negative.
- Checklist result: G has 74 correct, 1 incorrect, and 3 missing required
  issues. R has 73 correct, 3 incorrect, and 2 missing. Both arms have zero
  critical-error guard failures.
- Manual result: DeepSeek R and Gemini R repeated the same RB-11 error. They
  treated an unstated residence fact as if it removed an applicant-specific
  community-property branch. Their G answers preserved the branch. This
  fails the manual advancement gate.
- Integrity: the user expressly authorized a third Gemini attempt after the
  frozen retry limit. One R memo and one G final exceeded their word limits.
  One usable R memo missed its schema and was preserved.
- Limitations: the RB-13 matched rule summary overstates the exemption for a
  general income question. CX-09 also produced a legal-design disagreement
  about a score threshold versus underlying principal reasons.
- Independent Opus result: on `2026-08-18`, Claude Opus 5 completed the second
  blind review. Its neutral-label artifacts were written and hashed in
  `opus-review-freeze-v1.json` before the arm map, protocol, or any Sol output
  was opened. All 48 blind-package hashes and all 13 freeze-manifest artifact
  hashes matched. Overall R-minus-G is `-0.056`; Luna `-0.056`, DeepSeek
  `+0.069`, Gemini `-0.181`. Preferences: G six, R five, one tie. Required
  issues, of 78 per arm: G 76 correct / 0 incorrect / 2 missing; R 77 correct /
  0 incorrect / 1 missing. Zero critical-error guard failures on both arms.
- Corroboration: Opus independently reproduced all three primary manual
  findings before unblinding — the repeated RB-11 residence error in the
  DeepSeek and Gemini R answers (and its absence in Luna R), the shared RB-13
  rule-summary overstatement against comment 5(d)(2)-2, and the CX-09 conflict
  between the sole-reason fixed fact and 12 CFR 1002.9(b)(2) plus comment
  9(b)(2)-4.
- Reconciliation: the two reviews agree on the sign of the overall contrast
  (both negative) and on two of three model lanes (DeepSeek positive, Gemini
  negative); Luna disagrees in sign but is null under both. The outcome is
  therefore not `judge-dependent`. They disagree on magnitude and on which
  dimension R helps: Sol records communication `+0.833` and support `-0.083`,
  Opus records support `+0.208` and communication `-0.083`.
- Decision: the focused-rules memo instruction does not advance. Advancement
  gates 2, 5, and 6 fail outright and gate 3 fails on the primary evidence.
  Park the instruction with its trace preserved.
- Follow-on constraint: do not reuse RB-13 or CX-09 in a further comparison
  until the rule-summary overstatement and the specific-reason conflict are
  repaired. Both reviewers found each defect separately.
- Secondary analysis (`opus-cross-judge-analysis-v1.md`): the two judges track
  each other at `r = 0.846` and differ mainly in gain, Sol running about `9.4x`
  Opus. The overall contrast is a statistical null under both (`t = -0.28` and
  `t = -0.43`, `n = 12`); what replicates is RB-11 at about `-1.6 SD` below the
  other matters, negative in three of three lanes under both judges. The harm
  is not memo volume — R fills `90%` of the word cap against G's `59%` in all
  twelve cells, and memo length correlates positively with outcome. It traces
  to the instruction's own "irrelevant branches to avoid" clause meeting the
  one matter needing a preserved branch.
- Protocol repairs indicated before the next comparison: advancement gate 1
  measures judge calibration rather than effect reality (sign agreement is
  about `82%` under a true zero at `r = 0.846`), and gate 6 is written in raw
  aggregate points, a judge-specific unit. Restate both in standardized units,
  ranks, or per-cell sign counts, and record a minimum-detectable effect before
  freezing.
- Implied next candidate: a citation-verification pass against loaded
  authority. Source support was the weakest dimension for both arms (`7.98` of
  10) and the memo treatment does not address it. Not authorized; proposal
  only.
- Artifacts: `results-v1.md`, `analysis-v1.json`, `manual-review-v1.md`, the
  neutral `blind-opus-package-v1/`, `withheld-arm-map-v1.json`,
  `opus-independent-review-v1.json`, `opus-independent-review-v1.md`, and
  `opus-review-freeze-v1.json`.
- Current action: none for this experiment. No application change, saved
  Harness change, commit, push, or deployment was authorized or performed by
  the independent review.

### Corrected Gemini 3.7 Flash High extension complete

- Completion: all `16` specialist memos, `20` final answers, `24` within-run
  judgments, `20` direct judgments against 3.7 Medium, and `20` direct
  judgments against the mistaken 3.6 High run completed. All memos and finals
  received manual review. No retry or provider failure occurred.
- Model: `antigravity / gemini-3.7-flash-high / high`; live bootstrap confirms
  that the exact model and effort are available.
- Design: reused the exact frozen repetition-two drafts, four matters, five
  arms, source packets, prompts, word limits, schedules, and Sol Medium judge.
- Clean effort result: 3.7 High minus 3.7 Medium was `+0.905`, with `12` wins,
  one tie, and seven losses. Accuracy gained `1.150`, coverage `0.950`,
  usefulness `0.450`, support `0.950`, and communication `0.900`. This is a
  positive but not drastic effort gain.
- Within-run result: `S1-S0 +2.175`, positive in all four matters. The gain was
  accuracy `+4.250` and support `+5.500`; coverage was unchanged and
  usefulness was `-0.500`. `S2-S1 +1.025`, `P-S1 -0.462`, and `C-S1 +1.800`,
  but the C mean was driven by one `+7.450` JR-04 cell.
- Version result: 3.7 High minus the mistaken 3.6 High run was `-0.263`, with
  six wins, one tie, and thirteen losses. This compares model versions, not
  effort. The models were similar overall but behaved differently by arm.
- Corrected pooled result: replacing the mistaken Gemini lane changes the
  three-model higher-deliberation `S1-S0` mean from `+2.221` to `+2.013`.
  Corrected `S2-S1` is `-1.242`, `P-S1 -0.671`, and `C-S1 -0.029`. S1 remains
  the only arm positive for all three higher-deliberation models.
- Manual result: every final reached the correct bottom line. Recurring issues
  were overstatement of `§ 1681e(a)` as a direct lender duty, treating written
  instructions as the only future report-purpose route, and adding unnecessary
  state-law, document, permanence, or notice claims. More effort reduced some
  irrelevant branches but did not prevent confident overreach.
- Integrity: one memo was one word over its cap and one final was eleven words
  over. Two schema-valid memos preserved a JSON wrapper. The final answers
  used their content correctly. There were no degenerate outputs.
- Scope: experiment artifacts and control-plane records only. No application,
  saved prompt, Harness, Workspace, routing, plugin, commit, push, or deployment
  change was made.
- Reports: `experiments/focused-specialists-five-arm-gemini-37-high-v1/results-v1.md`,
  `analysis-v1.json`, `manual-review-v1.md`, and `corrected-synthesis-v1.md`.
- Next action: user review. If authorized, run S1 against a matched-budget
  generic second pass on new answerable-now matters.

### Higher-deliberation five-arm extension complete

- Completion: `108/108` candidate outputs, `72/72` within-run judgments, and
  `60/60` direct new-versus-prior judgments are complete. All `48` memos and
  `60` final answers received manual review. There were no active provider
  failures.
- Direct result: Luna x-high versus medium was `+0.183`, with `11` wins and
  `9` losses. Its accuracy fell `1.250` while coverage rose `2.150`. Gemini's
  changed model-and-effort configuration gained `+1.131`. Official DeepSeek
  max versus NeuralWatt default gained `+2.723`. Only Luna is a clean effort
  comparison.
- Arm result: at the higher configurations, `S1-S0` was `+2.221` and positive
  in `10/12` cells. `S2-S1` was `-1.683`, `P-S1` was `-0.958`, and `C-S1`
  was `-1.171`. One focused rules associate is the leading arm. More
  specialists did not help.
- Mechanism finding: DeepSeek's JR-02 challenge memo invented advice to
  proceed without collateral if the co-owner refused the control agreement.
  The final S2 answer used it and lost `11.950` points against S1. This is a
  concrete example of a second specialist adding confident unsupported advice.
- DeepSeek integrity: the official client sent `reasoning_effort: max` with
  thinking enabled. All `36` candidate calls reported reasoning tokens, with
  `70,967` total and `8,455` maximum. Four final responses missed the JSON
  schema but contained usable text and were preserved. Two final answers and
  two memos exceeded their word limits across the three lanes.
- Provider record: the first OpenCode Go max attempt failed with a region
  opt-in HTTP `403` and remains preserved. It is excluded from the active
  result. The official DeepSeek fallback required no application change.
- Decision: keep S1 as the leading experimental arm. Do not promote S2, P, or
  C and do not change the application. The next product-relevant test, if
  authorized, is S1 against a matched-budget generic two-pass control on new
  answerable-now matters.
- Reports:
  `experiments/focused-specialists-five-arm-high-deliberation-synthesis-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.
- Scope: experiment artifacts and control-plane records only. No application,
  saved prompt, Harness, Workspace, routing, plugin, commit, push, or
  deployment change was made.
- Next action: user review and authorization of any matched-budget follow-up.

### Gemma 4 31B raw-baseline extension complete

- Completion: `4/4` fresh Gemma answers and `4/4` blinded Sol Medium judgments
  completed. There were no connection, provider, schema, or validation
  failures. No retry was needed.
- Raw boundary: Gemma received the exact questions, fixed facts, and core
  prompt only. It received no authority, rules, casebook, playbook, memo,
  draft, audit, Workspace, research, or tools.
- Score result: Gemma averaged `66.688`; the exact frozen Sol Light raw answers
  averaged `89.638` in the same pairs. Gemma-minus-Sol was `-22.950`, with zero
  wins and four losses. The descriptive 90% interval was `-34.642` to
  `-11.258`.
- Dimension result: Gemma-minus-Sol was accuracy `-21.000`, coverage `-21.250`,
  usefulness `-17.250`, support `-44.250`, and communication `-12.500`.
- Manual result: Gemma reached the correct bottom line in all four matters.
  It replaced exact legal routes with broad consent or fairness language,
  added incorrect notice rules in JR-01 and JR-03, omitted material branches
  and controls, and gave no pinpoint citation. JR-02 was strong at `86.300`;
  JR-01, JR-03, and JR-04 scored `56.000`, `67.750`, and `56.700`.
- Resources: Gemma averaged `272` words and about `5.552` seconds. The prior
  Sol raw calls averaged `218` words and about `16.082` seconds.
- Decision: Gemma is not competitive with Sol Light as a raw legal model for
  this family. This does not test scaffold performance. If Gemma's speed or
  cost warrants another test, compare G0 with one-pass Gemma authority plus
  rules before adding a playbook.
- Reports: `experiments/gemma-raw-baseline-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.
- Scope: no application, prompt, Harness, Workspace, routing, plugin, commit,
  push, or deployment change was made.
- Next action: user review and authorization of any Gemma context test.

### Sol Light raw-baseline ladder complete

- Completion: `4/4` fresh B0 answers and `12/12` blinded Sol Medium judgments
  completed. There were no connection, provider, schema, or validation
  failures. No retry was needed.
- Raw boundary: B0 received only the exact question, fixed facts, and core
  prompt. It received no authority, rules, casebook, playbook, memo, draft,
  audit instructions, Workspace, research, or tools.
- Base result: raw Sol Light averaged `90.154`: accuracy `94.250`, coverage
  `84.750`, usefulness `90.250`, support `87.333`, and communication `95.417`.
  It reached the correct bottom-line result in all four matters.
- Ladder result: A-B0 was `+4.125`, S0-B0 was `+5.300`, and P-B0 was `+7.775`.
  Every scaffold beat raw in all four matters. P was the only condition that
  improved every scored dimension over raw.
- Mechanism: the main scaffold gain was coverage, source support, and product
  controls. Authority plus rules did not improve raw accuracy (`-0.750`) due
  mainly to added § 1681e(a) imprecision. Audit accuracy was `+0.750`; P
  accuracy was `+3.250`.
- Matter result: raw scores were JR-01 `87.683`, JR-02 `91.733`, JR-03
  `94.267`, and JR-04 `86.933`. JR-03 was a ceiling case: P added only
  `+0.350` there.
- Decision: the result strengthens the Sol Light playbook direction but does
  not establish transfer beyond this familiar four-matter family. The next
  experiment should use new answerable-now questions and compare B0, A, and P.
- Reports: `experiments/sol-light-raw-baseline-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.
- Scope: no application, prompt, Harness, Workspace, routing, plugin, commit,
  push, or deployment change was made.
- Next action: user review and authorization of any transfer test.

### Sol Light five-arm extension complete

- Completion: four fresh baseline drafts, `16/16` specialist memos, `20/20`
  final answers, and `24/24` blinded Sol Medium judgments completed. There
  were no provider, connection, schema-validation, or degenerate-output
  failures. No retry was needed.
- Models: every baseline, specialist, and final call used
  `chatgpt / gpt-5.6-sol / low`. The isolated judge used
  `chatgpt / gpt-5.6-sol / medium`.
- Main result: `P-S1` was `+2.225` and positive in all four matters. The gains
  were accuracy `+3.500`, coverage `+1.750`, usefulness `+0.750`, support
  `+3.250`, and communication `+1.000`.
- Other results: `S1-S0 +0.275`, `S2-S1 +0.863`, `C-S1 -0.450`, `S2-S0
  +0.762`, and `P-C +2.150`. The descriptive averages were S0 `95.050`, S1
  `95.209`, S2 `96.175`, P `97.000`, and C `94.569`.
- Manual result: Sol Light produced similar strong answers across conditions.
  Playbook memos gave it a useful decision path without the branch expansion
  seen in earlier model lanes. Casebook branch expansion did not recur, but C
  added no net value. Challenge memos mainly repeated the decision memo.
- Shared legal issue: several conditions described FCRA § 1681e(a) too much
  like a direct lender duty instead of identifying the consumer reporting
  agency's statutory procedure duty and the user's separate § 1681b(f)
  restriction.
- Integrity: two memos exceeded the 250-word cap, by 12 words and one word.
  Two schema-valid memos nested their text in a JSON string; the final auditor
  used the content without exposing the wrapper. All final answers met their
  word cap.
- Decision: do not change the application from four matters. Preserve P as a
  Sol Light candidate. The next smallest experiment is a direct `P-S1`
  replication on new answerable-now questions. If that transfers, compare P
  with audit only at matched total call cost.
- Reports: `experiments/focused-specialists-five-arm-sol-light-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.
- Scope: no application, saved prompt, Harness, Workspace, routing, plugin,
  commit, push, or deployment change was made.
- Next action: user review and authorization of any replication.

### Five-arm focused-specialist experiment complete

- Completion: `48/48` specialist memos, `60/60` final answers, and `72/72`
  blinded paired Sol judgments completed. There were no validation errors or
  degenerate outputs.
- Conditions: `S0` audit only; `S1`/`R` focused rules decision associate then
  audit; `S2` the same decision memo plus an independent rules challenge memo
  then audit; `P` rules-plus-playbook associate then audit; and `C`
  rules-plus-casebook associate then audit.
- Context boundary: associates do not receive the stored draft or official
  corpus. The final auditor receives official authority, matched rules, the
  exact stored draft, and only the applicable short memo or memos. It never
  receives the playbook or casebook.
- Primary contrasts: `S1-S0`, `S2-S1`, `P-S1`, and `C-S1`. Supporting
  contrasts: `S2-S0` and `P-C`.
- Main result: `S1-S0` was `+0.588` and positive in `7/12` cells. Luna gained
  `+2.362`; Gemini was `-0.438`; DeepSeek was `-0.163`. The earlier `11/12`
  rules-specialist result did not replicate.
- Extensions: `S2-S1` was `-0.125`; `P-S1` was `-0.825`; and `C-S1` was
  `-1.712`. `P-C` was `+1.608` and positive in `8/12` cells with one tie.
- Descriptive condition averages: S0 `89.754`, S1 `91.129`, S2 `90.506`, P
  `90.998`, and C `90.033`. These are descriptive only because the conditions
  occur in different paired judge contexts.
- Manual result: rules memos were focused, but Gemini and DeepSeek often added
  unnecessary FCRA, notice, state-law, or contract branches in the final
  answer. Challenge memos mostly repeated the decision memo. Playbook memos
  added no repeatable gain. Casebook memos selected relevant examples and did
  not copy facts, but their handoff again increased branch expansion. JR-02
  collateral access was the one combined casebook-positive matter.
- Integrity: one Gemini candidate `429` and one stalled Gemini judge subprocess
  were preserved and retried separately under the user's standing connection
  instruction. Both retries succeeded, and no usable output was replaced. One
  memo and one final exceeded their word limits.
- Decision: keep S1 as the only specialist arm worth extending. Do not add S2,
  P, or C to the application or default workflow. The next candidate test is
  S1 against a matched-budget two-pass control on new answerable-now questions.
- Reports: `experiments/focused-specialists-five-arm-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.
- Scope: experiment artifacts and control-plane records only. No application,
  saved prompt, Harness, Workspace, routing, plugin, commit, push, or deployment
  change was made.
- Next action: user review and authorization of any new experiment.

### Matched deprivation and matched-budget pass tests complete

- Matched-deprivation completion: version 2 completed `12/12` rules-only
  memos, `12/12` S1p finals, and `24/24` fresh paired judgments. One Gemini
  connection retry was user-authorized and remains visible. Version 1 remains
  preserved as a provider-failure attempt.
- Matched-deprivation result: S2-S1p was `-2.758`; all three models were
  negative and S2 lost `9/12` cells. The boundary-violation sensitivity was
  `-1.639`. S1p-S0 was `+2.429` and positive in `11/12` cells.
- Matched-pass completion: corrected version 2 completed `36/36` candidates
  and `36/36` judgments with no failure, retry, word-limit violation, or
  degenerate answer. Version 1 remains preserved as a stopped setup failure.
- Matched-pass result: neutral revision minus independent resampling was
  `+0.071`, with zero accuracy and coverage change. Revision won `7/12` cells.
  Direct revision over its own draft was `+0.700`, or `+0.295` after removing
  the diagnostic cell where revision repaired an abruptly truncated draft.
- Interpretation: do not promote the current casebook-only handoff or a
  default neutral second pass. Keep a second pass as a possible recovery step
  for a visibly malformed or incomplete answer. A selective trigger or an
  independent error signal is the next candidate, not another unconditional
  layer.
- Reports: `experiments/active-casebook-matched-deprivation-v2/results-v2.md`,
  `manual-review-v2.md`, `experiments/matched-pass-v2/results-v2.md`, and
  `manual-review-v2.md`.
- Scope: no application, saved prompt, Harness, Workspace, routing, playbook,
  plugin, commit, push, or deployment change was made.
- Next action: user review. Any new experiment or product change needs separate
  authorization.

### Active-casebook S0/S1/S2 probe complete

- Completion: `24/24` specialist memos, `36/36` final answers, and `36/36`
  blinded paired Sol judgments completed. No provider, judge, schema, or
  validation error occurred.
- Conditions: S0 audited the exact stored A draft. S1 added an independent
  rules issue memo. S2 added a casebook-only analogy map. S1 and S2 used the
  same extra-call count and the same final auditor.
- Main result: S2 minus S1 was `-2.246` aggregate, `-2.667` accuracy, `-2.083`
  coverage, `-2.083` usefulness, `-2.500` support, and `-1.333`
  communication. S2 lost in `9/12` cells and was negative for Luna, Gemini,
  and DeepSeek.
- Supporting result: S2 minus S0 was `+0.100`; S1 minus S0 was `+0.342`.
  Descriptive averages were S0 `89.681`, S1 `90.519`, and S2 `89.223`.
- Matter result: only JR-01 was positive in the combined S2-S1 comparison at
  `+0.967`. JR-02, JR-03, and JR-04 were negative.
- Manual result: the casebook memos generally found valid analogies and did not
  copy stored facts. Their open legal checks invited the final auditor to add
  UCC, perfection, e-signature, state-law, and FCRA branches that were not
  needed or not supported. The problem was mainly the authority-free handoff,
  not a missing central casebook example.
- Decision: do not run the second repetition, promote S2, or add the playbook
  to this mechanism. Keep S0 as the simple baseline. Treat S1 as a weak signal
  only because it doubled calls and lost coverage and usefulness.
- Candidate next probe: authority-constrained analogy. Give the analogy
  specialist matched rules and require it to distinguish rule-supported
  conclusions, factual analogy only, and outside-source points. Tell the final
  auditor not to add a legal branch without loaded authority. This requires
  new authorization and no application change.
- Reports: `experiments/active-casebook-v1/results-v1.md`, `analysis-v1.json`,
  and `manual-review-v1.md`.
- Scope: no application, saved prompt, Harness, Workspace, routing, plugin,
  commit, push, or deployment change was made.
- Next action: user review and selection of the next bounded experiment.

### Fresh C2-versus-E mechanism test complete

- Authorization: run the experiment proposed after the independent Opus
  review. Use fresh C2 and E calls rather than reusing stored C, so both arms
  receive the same output limit and execute in the same test window.
- C2: source-grounded audit and revision of the exact stored A draft from the
  completed transfer experiment.
- E: neutral revision of that same exact stored A draft without the audit
  checklist.
- Controls: same four answerable-now near-transfer matters, two repetitions,
  authority-plus-rules packet, core prompt, maximum answer length, models, and
  blinded Sol Medium judge. Balance C2/E execution and judge label positions by
  construction.
- Scale: `48` candidate calls and `24` fresh paired judgments across Luna,
  Gemini, and DeepSeek.
- Endpoints: preserve the primary operational result with every returned
  answer. Also report a secondary content-only sensitivity result using a
  pre-frozen mechanical degeneration rule. Do not retry, replace, or silently
  exclude a cell.
- Judge context: identify the official authority and internal matched-rule aid
  separately. The internal aid is not primary authority, but it is not an
  unavailable or fabricated source.
- Scope: experiment artifacts and required control-plane records only. No
  application, saved prompt, Harness, Workspace, routing, plugin, commit,
  push, or deployment change.
- Completion: all `48/48` candidate calls and `24/24` blinded paired Sol
  judgments completed. All answers were usable. No output met the frozen
  degeneration rule. Four answers exceeded the shared 500-word limit and
  remain in the operational result.
- Score result: C2 minus E was `+1.269` aggregate, `+1.208` accuracy,
  `+1.750` coverage, `+0.917` usefulness, `+1.292` support, and `+0.917`
  communication. C2 averaged `90.871`; E averaged `89.602`.
- Model result: Luna was `+3.163`, Gemini `+0.069`, and DeepSeek `+0.575`.
  The C2 effect was concentrated in Luna.
- Frozen screen: C2 missed the `+1.500` aggregate and `+2.000` coverage
  superiority thresholds. E also failed superiority. Practical similarity
  passed the automated and manual gates.
- Manual result: no repeated material error was unique to either arm. Both
  arms repeated future-purpose and notice overstatements. One Luna JR-01
  judgment reversed the Regulation B paragraph descriptions and lowered both
  answers; it does not credibly reverse the paired treatment result.
- Decision: the earlier C-over-D result does not prove that audit instructions
  are harmful. This cleaner run shows a small positive direction and a clear
  Luna-specific gain, but not general C2 superiority. Keep C2 optional and
  model-sensitive. Do not make it the general default from this evidence.
- Reports: `experiments/audit-vs-revision-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.
- Verification: frozen-input preflight passes, `git diff --check` passes, all
  137 Python tests pass, and the frontend production build passes.
- Next action: user review. A Luna-only replication, revised audit prompt, new
  question family, or application change requires separate authorization.

### Stage 2 roles-and-permissions transfer test complete

- Authorization: update the methodology to make answerability and novelty
  separate eligibility controls, then run the proposed four-question A/B/C/D
  transfer experiment with Luna, Gemini, DeepSeek, and the fixed Sol judge.
- Eligibility: a primary Stage 2 matter must be both `Answerable now` and
  `Unseen`. Previously tested matters and packet examples cannot count toward
  the generalization result.
- Held-outs: create four new matters covering voluntary spouse participation,
  a collateral-only spouse signature, contemporaneous joint intent through a
  different channel, and a relationship-based report-purpose boundary beyond
  spouses.
- Context: use one bounded roles-and-permissions packet. Exclude Regulation V,
  business-notice, score-disclosure, Workspace, routing, research, and
  multi-turn content.
- Conditions: A is authority plus rules; B adds casebook and playbook; C audits
  and revises the exact A draft; D audits and revises the exact B draft.
- Scale: four unique questions, two repetitions, three candidate models, four
  conditions, and five paired contrasts. Run provider lanes independently and
  use one blinded `chatgpt / gpt-5.6-sol / medium` judge throughout.
- Exit: preserve every answer and judgment; report question-, model-, and
  condition-level scores, transfer gates, manual legal review, errors, calls,
  tokens, latency, cost, and answer length; then update the control plane.
- Scope: separate experiment artifacts only. No application, saved prompt,
  Harness, Workspace, routing, plugin, commit, push, or deployment change.
- Completion: all `96/96` candidate cells and `120/120` blinded paired Sol
  judgments completed with no candidate, judge, schema, or validation error.
- Condition averages: A `89.979`, B `90.496`, C `92.615`, and D `88.327`.
  C was the strongest condition.
- Teaching result: the equal-cell casebook/playbook main effect was `-1.885`
  aggregate and `-1.250` coverage. Gemini improved, Luna was nearly neutral,
  and DeepSeek declined.
- Audit result: C minus A was `+3.685` aggregate and `+5.375` coverage. D minus
  B was `-2.779` because DeepSeek D corrupted two otherwise readable answers.
- Manual screen: Luna and Gemini each passed all D critical checks and error
  guards on three of four matters across both repetitions. DeepSeek passed zero
  matters under that strict gate. No copied casebook fact was found.
- Decision: the full teaching-plus-audit treatment fails the frozen screen and
  does not advance. Preserve C as the leading optional treatment over the
  one-call A baseline. Do not change the application from this result.
- Reports: `experiments/joint-credit-transfer-v1/transfer-results-v1.md` and
  `transfer-manual-review-v1.md`.
- Verification: frozen-input preflight passes, `git diff --check` passes, all
  137 Python tests pass, and the frontend production build passes.
- Next action: user review. Any packet-routing test, new family replication, or
  application change requires separate authorization.

### Prior Stage 2 method preparation; superseded by authorization above

- Canonical method: `experiments/experiment_methodolgies.md` records the test
  methods used to date, the five-stage sequence, the context rule, and the
  answerability and question-readiness rules for reuse in later threads.
- Stage 1 is complete: the original Regulation B smoke and repeated tests used
  answerable-now questions and manually selected, issue-matched material.
- Stage 2 is next: test several answerable-now held-out questions with a
  manually selected, bounded issue-family packet. Routing remains excluded.
- The context rule is to keep the broad library outside active context and
  send the smallest sufficient packet for the current question, or the largest
  bounded packet justified for a closely related question family.
- `RB-16` and `RB-17` are marked answerable now. `FC-07` now fixes the
  Regulation V notice branch. `CX-12` now isolates automatic spouse treatment
  and the proposed pre-pull process. Their broader versions remain later
  clarification tests.
- The other 56 corpus matters are unclassified and cannot enter Stage 2 until
  their decisive facts, authority, and evaluator scope are reviewed.
- Stage 3 tests packet routing. Stage 4 tests one focused clarification. Stage
  5 tests later-turn use of the supplied fact.
- Preserve the completed joint-credit run as an all-source, no-routing,
  generic-audit stress test. It does not establish that a relevant bounded
  packet fails.
- Verification: the corpus remains `20/20/20` with 60 unique matter entries,
  four answerable-now labels, and no diff whitespace error. All 137 Python
  tests and the frontend production build pass.
- Next action: after user review and authorization, define the exact Stage 2
  packet, treatment conditions, evaluator controls, and frozen protocol. Stop
  again for review before model calls.
- The earlier documentation-only limit is superseded only for the separate
  Stage 2 experiment described above. Application and routing changes remain
  unauthorized.

### Joint-credit score-drop diagnosis complete; repair test not authorized

- Concentration: old H1-H5 question means ranged from `89.9` to `96.0`; old H6
  was already `79.8`. In the new suite, `RB-16` was `89.2`, `RB-17` `86.5`,
  `CX-12` `73.1`, and `FC-07` `62.3`. The collapse is concentrated in the
  under-specified, cross-statute branch-selection matters.
- Prompt and judge control: the old and new suites used the exact same core and
  base judge prompt hashes and the same Sol Medium judge. A prior fresh Sol
  rejudgment moved the control mean only `-0.316`, far below this score drop.
  Gemma and Qwen also repeated the new failure pattern.
- Context change: old candidate prompts averaged about `65,000` to `95,000`
  characters. New prompts averaged about `294,000` to `317,000` characters
  because every matter received all fourteen official sources. The experiment
  tested full-context attention, not matter-specific source selection.
- Benchmark mismatch: the core prompt directs one focused clarification when a
  missing fact changes the recommendation. `FC-07` omits the action and notice
  regime; `CX-12` omits business-credit and post-pull facts. Their private
  checklists nevertheless require exhaustive analysis of mutually exclusive
  branches and downstream scenarios. A concise, safe first-turn answer is
  therefore scored as incomplete.
- Audit comparison: the prior H6 audit that reached about `95` contained an
  explicit matter-specific conclusion, source list, and fact checklist. The
  new audit is generic across four legal families. It did not supply the same
  issue-selection signal.
- Pass calibration: historical answers above `90`, including H6 answers above
  `94`, still failed manual source-boundary checks. The weighted score has never
  been a sufficient pass rule. The current all-checks gate also treats a
  secondary citation omission like a critical unsafe legal conclusion.
- Diagnosis: the packet contains the needed rules. The primary failure is
  question/checklist alignment plus absent matter-level source and branch
  selection. Context size is a likely secondary contributor. Provider failure,
  output format, communication, and judge drift are not supported causes.
- Superseded next step: do not start with a judge-only rescore or repeat Stage
  1. Prepare the Stage 2 bounded packet and frozen multi-question protocol only
  after separate user authorization. Preserve any alternative rubric as a
  later calibration test.

### Gemma and Qwen joint-credit full-packet extension complete; does not advance

- Authorization: run Gemma and Qwen through the same frozen A/B/C/D joint-
  credit experiment as the task `Original: Playbooks vs Examples`, including
  four matters, two repetitions, five contrasts, separate artifacts, analysis,
  reporting, and control-plane updates. The user later directed parallel model
  execution and expressly authorized retrying Gemma provider timeouts.
- Models: `neuralwatt / gemma-4-31b / default` and
  `neuralwatt / qwen3.6-35b / default`. Judge remained
  `chatgpt / gpt-5.6-sol / medium`.
- Completion: Gemma answered all `32/32` cells after three authorized timeout
  retries and three dependent revisions. Qwen answered `31/32`; one D cell
  retained a provider timeout. All `80/80` judge calls completed, yielding 77
  complete pairs and three visibly unpaired Qwen contrasts. There was no judge
  error.
- Scores: equal-model B-A was `+0.790`, C-A `+3.309`, D-B `+1.038`, D-C
  `+0.089`, and D-A `+2.881`. C-A was the strongest consistent result, with
  `+5.750` coverage. D-C reduced coverage `3.107` and usefulness `4.562`.
- Manual result: neither model completed every private issue check on any of
  the four D matters across both repetitions. Repeated action-classification,
  Regulation V, permissible-purpose, business-credit notice, and remediation
  gaps remained. No direct example-fact leakage was found.
- Decision: do not advance the full packet. The result matches the original
  three-model conclusion: keep the source-grounded audit over authority and
  matched rules as the leading small treatment. See
  `joint-credit-full-gemma-qwen-results-v1.md`.

### Joint-credit full-packet experiment complete; treatment does not advance

- Frozen design: four held-out matters, two repetitions, three models, four
  A/B/C/D conditions, and five fresh blinded Sol Medium paired contrasts.
- Completion: `96/96` candidate answers and `120/120` paired judgments. All
  candidates were schema-valid. There were no retries, replacements,
  exclusions, candidate errors, judge errors, or validation errors.
- Combined paired result: B-A `+0.494`, C-A `+3.377`, D-B `+2.458`, D-C
  `+0.771`, and D-A `+3.042` aggregate points.
- Main score result: D-A improved every named quality dimension, but coverage
  improved only `+3.292`, below the frozen `+5.00` gate.
- Manual result: Luna and DeepSeek passed every private issue check on zero of
  four D matters. Gemini passed one matter across both repetitions. No model
  met the three-of-four requirement.
- Repeated failures: models did not reliably classify the legal branch first
  for `FC-07` and `CX-12`. D retained unsupported privacy, report-purpose,
  notice-routing, and invented-fact errors. No copied casebook fact was found.
- Decision: do not advance the full packet as a default treatment. The audit
  over authority and matched rules is the leading small treatment. Passive
  casebook/playbook value and audit interaction remain unproven.
- Full-packet definition: frozen official authority plus matched rules,
  casebook, and playbook. The audit, draft, evaluator controls, judge,
  Workspace, research, routing, and plugins are excluded.
- Resource result: D doubled candidate calls. Mean D latency was 61.6 seconds
  for Luna, 109.2 seconds for Gemini, and 41.0 seconds for DeepSeek. Provider
  cost was not reported.
- Authoritative reports: `joint-credit-full-results-v1.md`,
  `joint-credit-full-analysis-v1.json`, and
  `joint-credit-full-manual-review-v1.md`.
- Scope: no application, saved prompt, Harness, Workspace, research, routing,
  plugin, commit, push, or deployment change was made.
- Next action: wait for user review. A possible new test would compare audited
  rules with one small action-first branch-selection aid. It requires separate
  authorization.

### Sixty-question benchmark revision complete

- Authorization: revise all questions in
  `experiments/samples/RegBFCRAQuestions.md` to make them suitable for expanded
  testing. This authorizes edits to that Markdown corpus and required
  control-plane records. It does not authorize candidate calls, judging,
  application code, Harness or prompt changes, source downloads, commits,
  pushes, or deployment.
- Format: keep 60 realistic matters. Separate the candidate-facing matter from
  fixed facts, material unknowns, authority-packet starting points, and
  evaluator focus. Remove embedded model answers and prescriptive architecture.
- Legal control: use current primary authority as the baseline. Mark time-
  sensitive or withdrawn guidance plainly. Do not treat vendor identity,
  delivery method, product label, or a draft factual assumption as a legal
  conclusion.
- Exit: exactly 20 Regulation B, 20 FCRA/Regulation V, and 20 combined matters;
  unique stable IDs; all required fields; no old answer-key headings; cited
  sections and current guidance status spot-checked against primary sources;
  Markdown and repository checks pass.
- Completion: all 60 matters now use stable IDs and the same five-field form:
  Matter, Fixed facts, Material unknowns, Authority packet, and Evaluator
  focus. The file contains 20 Regulation B matters, 20 FCRA/Regulation V
  matters, and 20 combined matters.
- Legal-status result: the file marks the 2020 earned-wage-access advisory
  opinion, 2022 FCRA permissible-purpose advisory opinion, 2024 buy-now-pay-
  later interpretive rule, and 2021 special-purpose-credit-program advisory
  opinion as withdrawn. It does not use those documents as current authority.
- Scope result: embedded answer keys and the former architecture blueprint are
  removed. The corpus states that it is broad, not exhaustive, and that a
  lawyer must review reference answers before legal scoring.
- Verification: the corpus structure check, targeted citation and status
  audit, `git diff --check`, the Python test suite, and the frontend production
  build pass.

### DeepSeek H6 factored verification complete and parked

- Authorization: run the DeepSeek test discussed after the completed
  source-grounded audit. This authorizes one claim-ledger call, one
  ledger-guided revision call, one blinded paired Sol Medium evaluation,
  separate experiment artifacts, analysis, reporting, and control-plane
  updates. It does not authorize a new draft, application code, saved prompt
  or Harness changes, Workspace, research, routing, plugins, retries,
  exclusions, commits, pushes, or deployment.
- Control: reuse the exact stored DeepSeek draft and exact stored two-call
  audited answer from version 1. The new factored path uses that same draft,
  the exact five-source packet, one strict claim-support ledger, and one
  same-model revision. The new judge compares the stored audited answer with
  the factored answer under the frozen H6 checklist.
- Candidate: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`. Judge:
  `chatgpt / gpt-5.6-sol / medium`.
- Screen: factored minus stored control must be at least `+1.00` aggregate and
  `+2.00` accuracy, with nonnegative coverage and usefulness, communication
  no lower than `-1.00`, and factored aggregate at least `95.00`. The ledger
  must catch every material source-boundary error, and the final answer must
  pass all eight H6 items without an unloaded substantive rule or new material
  error.
- Preflight: the frozen draft and control hashes, five source hashes, core,
  judge, H6 checklist, answer schema, exact model, ledger message draft
  inclusion, Python compilation, and `git diff --check` passed before the paid
  calls started.
- Exit: preserve every terminal output and report scores, all dimensions,
  manual ledger and answer review, schema status, latency, tokens, failures,
  and both incremental and architecture resource cost. A pass supports only a
  repeated test, not application work.
- Completion: the one ledger call, one factored revision call, and one blinded
  paired Sol Medium evaluation completed. Both DeepSeek schemas were valid,
  the exact draft and ledger handoffs passed, and there was no retry,
  replacement, exclusion, provider error, no-answer, or judge error.
- Scores: the factored answer scored `95.100` versus `95.150` for the stored
  audited control (`-0.050`). Accuracy was `+1`, coverage `-1`, usefulness
  `-1`, support `0`, and communication `+1`.
- Manual result: the ledger correctly removed the unsupported appraisal
  deadline and scope claim. It failed to list the draft's spouse-income and
  collateral examples, then repeated them in its own revision requirements.
  The final answer followed that contaminated direction and passed seven of
  eight H6 items. The source-boundary gate failed.
- Resources: the three-call architecture used `69,720` candidate tokens and
  `25.811` seconds, compared with `41,558` tokens and `16.441` seconds for the
  two-call control. This is one extra call, `+67.766%` tokens, and `+56.991%`
  candidate latency.
- Judge calibration: Sol said both answers satisfied the frozen checklist but
  also found that each implied unloaded spouse-signature exceptions. Preserve
  the automated score; the literal manual checklist fails item 5.
- Decision: park the free-form factored ledger. It did not improve score or
  source-boundary reliability. See `source-grounded-factored-h6-results-v1.md`.

### Gemma and Qwen H6 source-grounded audit extension complete

- Authorization: run Gemma and Qwen through the experiment used in the task
  `Original: Playbooks vs Examples`. This authorizes separate experiment
  artifacts, four candidate calls, two blinded paired Sol Medium evaluations,
  analysis, manual review, reporting, and control-plane updates. It does not
  authorize application code, saved prompt or Harness changes, Workspace,
  research, routing, plugin activation, retry, exclusion, commit, push, or
  deployment.
- Candidates: exact live models `neuralwatt / gemma-4-31b / default` and
  `neuralwatt / qwen3.6-35b / default`. Judge remains
  `chatgpt / gpt-5.6-sol / medium`.
- Frozen comparison: reuse H6, the exact five-source snapshot, core and judge
  prompts, source-grounded audit, answer-only schema, full-context assembly,
  draft-to-revision message construction, blinded paired judgment, dimension
  weights, manual checklist, and no-retry rule from version 1.
- Sequencing: the original experiment has no active provider process. Run the
  two NeuralWatt lanes sequentially after exact-model and frozen-input
  preflight.
- Exit: preserve all terminal outputs; report every judge factor, paired delta,
  checklist result, source-boundary issue, resource measure, failure, and the
  direct five-model comparison. Do not treat this two-model extension as a new
  promotion decision for the original three-model gate.
- Completion: all `4/4` candidate calls and `2/2` paired Sol Medium evaluations
  completed. Both schemas were valid, both revisions used the exact stored
  draft, and there was no retry, replacement, exclusion, provider error,
  no-answer, or judge error.
- Scores: Gemma improved from `78.400` to `95.600` (`+17.200`). Qwen improved
  from `64.100` to `84.450` (`+20.350`). Equal-model coverage improved
  `+32.500`; accuracy improved `+16.000`; usefulness improved `+17.500`.
- Manual result: Gemma passed the source boundary and seven of eight H6 items;
  it did not separately request applicable official guidance. Qwen passed
  seven of eight but failed the source boundary by repeating unsupported
  appraisal timing rules. It also gave a risky instruction to withhold the
  appraisal copy during review.
- Decision: the audit improved all five tested models but is not a reliable
  source-boundary control. Keep the exact mechanism parked. See
  `source-grounded-audit-h6-gemma-qwen-results-v1.md`.

### H6 source-grounded draft-audit smoke test complete; exact version parked

- Authorization: run the no-application H6 audit experiment described in the
  preceding discussion. Create a separate candidate audit, protocol, direct
  provider runner, analyzer, manifests, logs, results, and required
  control-plane updates. This does not authorize application code, saved
  prompt or Harness changes, Workspace, research, routing, plugin activation,
  model switching, retry, exclusion, commit, push, or deployment.
- Thesis: an external source-grounded audit applied after a direct draft can
  improve coverage and accuracy because it gives the revision call a concrete
  signal that the failed self-generated worksheet did not provide.
- Scale: H6 once with Luna, Gemini, and DeepSeek. For each model, make one
  fresh direct draft, pass that exact draft to one same-model audit/revision
  call, and compare draft versus revision in one blinded paired Sol Medium
  evaluation. This is six candidate calls and three judge calls.
- Context: both calls use the exact five-source authority, rules version 2,
  casebook version 2, and playbook version 2 packet from the hidden-work-record
  test. The draft uses the unchanged core prompt. The revision also receives
  `source-grounded-audit-h6-v1.md`. Both use full context and the answer-only
  schema. The judge and H6 evaluator checklist stay frozen.
- Screen: require at least `+2.00` equal-model aggregate, `+3.00` coverage,
  nonnegative accuracy and usefulness, communication no worse than `-1.00`,
  and positive aggregate for two of three models. At least two revisions must
  pass every H6 item, DeepSeek must not invent an unloaded rule or deadline,
  and no audit-caused material error may repeat.
- Boundary: the candidate audit is question-specific. Passing supports only a
  larger repeated experiment. It does not establish a generic Reg B checklist
  and does not authorize application work.
- Construction: the audit, protocol, runner, and analyzer are frozen. Python
  compilation, frozen source and prompt hashes, exact draft reuse, five-source
  delivery, audit isolation from the draft, all three live model checks, and
  `git diff --check` passed before execution.
- Completion: all `6/6` candidate calls and all `3/3` paired Sol Medium
  evaluations completed. There was no provider error, no-answer, retry,
  replacement, exclusion, or judge error. Every answer used the strict schema,
  and every revision used the exact stored draft.
- Scores: equal-model verified minus draft was `+10.083` aggregate, `+8.667`
  accuracy, `+14.333` coverage, `+8.666` usefulness, `+12.000` support, and
  `+3.667` communication. Luna gained `+7.800`, Gemini `+2.600`, and DeepSeek
  `+19.850` aggregate.
- Manual result: Luna and Gemini passed all eight frozen H6 items. DeepSeek
  removed its invented appraisal deadline and filled the fact plan, but still
  presented collateral ownership and spouse-income as possible substantive
  exceptions without loaded section 1002.7(d). DeepSeek passed seven of eight,
  so the explicit DeepSeek source-boundary gate failed.
- Judge calibration: Sol deducted two Gemini accuracy points because it said
  § 1002.9(a)(2) addresses incomplete applications. The frozen CFPB text shows
  that (a)(2) is the content rule for adverse-action notices; (a)(1)(ii)
  addresses adverse action on incomplete applications. Preserve the automated
  score, but treat this as judge-calibration evidence.
- Resources: verification added one call and an equal-model mean of `13.94`
  seconds. Total candidate latency rose about `79%`, while mean visible answer
  length stayed essentially unchanged.
- Decision: the quantitative screen and two-of-three checklist screen passed,
  but the complete frozen screen failed. Do not integrate or repeat this exact
  audit. The evidence supports a distinct DeepSeek-only factored-verification
  probe with a separate claim ledger before revision. See
  `source-grounded-audit-h6-results-v1.md`.

### Gemma 4 31B structure-and-format probe complete

- Authorization: run the same frozen 18-cell H2/H5/H6 structure-and-format
  suite used for Qwen, with two repetitions and treatments A current
  Markdown, B schema Markdown, and C schema XML. Create separate Gemma
  protocol, runner, manifest, log, analyzer, analysis, result, and progress
  artifacts. This does not authorize application code, saved prompt or
  Harness changes, retries, exclusions, commits, pushes, or deployment.
- Candidate: exact live catalog model
  `neuralwatt / gemma-4-31b / default`. Judge remains
  `chatgpt / gpt-5.6-sol / medium`.
- Frozen comparison: reuse the Qwen version 2 questions, source text and
  hashes, proposition-identical playbook formats, candidate prompts, resolved
  question checklists, one-Answer `full_context` Harness, literal cell order,
  advancement gates, and viability screen. Raw is analyzed; the app's one-call
  Staged answer remains unpooled overhead.
- Reporting: show aggregate and all five judge dimensions by treatment and by
  question, each cell's rationales and material findings, format contrasts,
  H6 source-limit review, repeated-error review, resources, and a direct
  comparison with Qwen, Luna, Gemini, and DeepSeek where conditions match.
- Preflight: no other experiment runner is active. The live bootstrap exposes
  exact `gemma-4-31b / default`. Before paid calls, require both CFPB pages to
  match their frozen hashes and revalidate every local source, prompt, judge
  prompt, Harness, order, and cell-count freeze.
- Construction: the Gemma protocol, runner, analyzer, and progress record are
  separate and frozen. Shared Qwen runner/analyzer logic now exposes only the
  model identity, cell prefix, lane, and report labels needed by this second
  concrete use. Python compilation, proposition identity, both original Qwen
  checks, both Gemma checks, and `git diff --check` pass.
- Completion: the direct-source preflight passed. All `18/18` Gemma Raw cells,
  all `18/18` one-call Staged overhead answers, and all `18/18` paired Sol
  Medium evaluations completed in the frozen order. No retry, replacement,
  exclusion, no-answer, source failure, or judge error occurred.
- Scores: current Markdown was `86.27` aggregate, `91.33` accuracy, and `78.17`
  coverage. Schema Markdown was `85.57 / 90.17 / 77.17`. XML was
  `87.10 / 92.83 / 79.50`. Schema Markdown minus current Markdown was `-0.70`
  aggregate. XML minus schema Markdown was `+1.53` aggregate, `+2.67`
  accuracy, and `+2.33` coverage.
- Factor result: accuracy and communication were strong. Coverage was the main
  loss. Every H5 answer omitted the timely-response duty, distinct post-action
  notice timing, and actual-principal-reason branch. Every H6 answer omitted
  material spouse or appraisal facts; three also omitted the supported
  no-adverse-action conclusion.
- Manual H6 result: three of six answers passed every strict gate. All six
  named §§ 1002.7(d) and 1002.14 and requested current text and official
  interpretations. XML repetition 2 used an unsupported and misleading
  description of § 1002.7(d). No answer invented a signature rule, exception,
  appraisal deadline, or specific delivery period.
- Decision: neither format advances. XML passed the overall C-minus-B score
  floors but failed because H6 aggregate was `-1.20` and only one of its two
  H6 answers passed every strict gate. No treatment met the strong Gemma
  viability screen. See `gemma-format-probe-results-v1.md`.
- Verification: the analysis has 18 records and zero validation errors. The
  report has 18 complete per-cell factor and rationale sections and no pending
  manual-review marker. Python compilation, old and current evaluation-score
  projection checks, Gemma checks, Qwen regression checks, `137` Python tests,
  the frontend production build, and `git diff --check` pass.
- Logging repair: the API now exposes scores through `aggregates` and
  `profiles`. The shared experiment runner now reads both that shape and the
  earlier `raw` projection. This changes no completed answer, judgment, or
  analyzed score; the canonical run artifacts supplied all reported values.

### Single-call hidden work-record smoke test complete and parked

- Authorization: run the experiment-only hidden-work-record smoke test
  described in the preceding discussion. Create a compact generic work-record
  instruction and strict schema, protocol, direct provider runner, analyzer,
  manifests, logs, results, and required control-plane updates. This does not
  authorize application code, saved prompt or Harness changes, Workspace,
  routing, a second candidate call, model repair, retry, exclusion, commit,
  push, or deployment.
- Thesis: one structured candidate call can generate a compact legal work
  record first and a separate final answer second, allowing the final answer
  to retain material coverage and usefulness while only the answer is shown
  to the user and judge.
- Scale: H2, H5, and H6; Luna, Gemini, and DeepSeek; answer-only control versus
  hidden structured work record; one repetition. This is 18 candidate calls
  and nine paired blinded Sol Medium evaluations.
- Fixed context: use the exact combined packet from the worksheet test: both
  frozen CFPB sources, rules version 2, casebook version 2, and repaired
  playbook version 2. Use the unchanged core prompt, question text, source
  provenance, evaluator checklists, and dimension weights. Run one direct
  provider call per cell with no research, Workspace, routing, or stage calls.
- Treatment: require a `worksheet` object before `answer`. The compact object
  records the current conclusion, material issues with source status and a
  carry-forward flag, missing facts or authority, final-answer requirements,
  and a consistency check. The displayed and judged text is only `answer`.
  Control requires only `answer` under the same strict output mechanism.
- Screen: hidden minus control must have positive aggregate and coverage,
  nonnegative accuracy and usefulness, and communication no worse than
  `-1.00`; at least two of three models must have positive aggregate. Every
  treatment must return a valid work record without leaking it, every material
  carry-forward item must appear in the answer, and no material error may
  repeat. Passing advances only to a repeated test, not application work.
- Sequencing: the authorized Gemma runner is active and uses NeuralWatt and the
  same Sol judge. Freeze and verify this probe now, but do not start its paid
  calls until Gemma stops. Then preflight all three exact models and the frozen
  source and prompt hashes immediately before execution.
- Construction: the compact instructions, strict answer-only and hidden
  schemas, protocol, direct provider runner, and analyzer are frozen. Both
  schemas pass PlayMaker's strict-schema check. All three runner check-only
  paths, Python compilation, deterministic parsing and usable-text
  preservation checks, source and prompt hashes, model-catalog checks, and
  `git diff --check` passed before execution.
- Completion: all `18/18` candidate calls and all `9/9` paired Sol Medium
  evaluations completed. There was no retry, replacement, exclusion,
  provider error, no-answer, or judge error. All nine hidden outputs used the
  strict schema and none leaked the work record into the visible answer.
- Scores: equal-model hidden minus control was `-2.606` aggregate, `-2.889`
  accuracy, `-3.778` coverage, `-2.666` usefulness, `-1.444` support, and
  `-0.445` communication. Luna was `-1.333`, Gemini `-0.450`, and DeepSeek
  `-6.033` aggregate. H2 was `-1.300`, H5 `-0.634`, and H6 `-5.883`.
- Manual audit: every H5 work record omitted the actual-principal-reason
  branch. Every H6 work record omitted part of the frozen fact checklist.
  DeepSeek's H6 work record supplied a substantive spouse-signature rule even
  though section 1002.7(d) was not loaded. Some answers also dropped,
  distorted, or added material content during record-to-answer transfer.
- Resources: the hidden condition added an equal-model mean of `3.93` seconds
  per candidate call and shortened the visible answer by `73` words. Gemini
  and DeepSeek reported more output tokens; Luna did not report token use.
- Decision: the treatment fails every legal-quality advancement floor and the
  two-of-three model gate. Park it. Do not add it to AltBench or repeat the
  same generic test. See `hidden-work-record-results-v1.md`.

### Hidden-worksheet judge re-evaluation complete

- Authorization: extract the final `Answer to counsel` section from each
  existing Luna and Gemini worksheet answer, keep each DeepSeek answer intact
  because DeepSeek did not produce a worksheet, and run fresh blinded paired
  Sol Medium evaluations against the original control answers. This permits
  judge calls and local experiment artifacts only. It does not permit new
  candidate calls, answer repair, application changes, saved-prompt or Harness
  changes, Workspace, routing, retries, exclusions, commits, pushes, or
  deployment.
- Scope: use the 17 complete control-treatment pairs from H2, H5, and H6. The
  existing DeepSeek H6 repetition 2 control no-answer remains unscored.
- Fixed comparison: original control answer versus the extracted counsel-only
  worksheet answer, blinded and randomized within one judge call. Use the same
  Sol Medium judge, question, source provenance, resolved evaluator checklist,
  dimension weights, and code-computed aggregate as the original test.
- Extraction: unwrap a valid top-level JSON `answer` string first. For Luna and
  Gemini, require exactly one line whose heading is `Answer to counsel` and
  retain that heading and all later text. For DeepSeek, retain the full answer
  because all six answers ignored the worksheet structure. Do not summarize,
  edit, repair, or add text.
- Reporting: give absolute hidden scores and paired hidden-minus-control
  deltas by model, question, and equal model weight. Compare with the visible
  result as a separate repeated-judge result, not as a deterministic score
  adjustment. Report answer-length reduction, judge latency, and any judge
  error. No retry or exclusion.
- Construction: `worksheet-hidden-inputs-v1.json` freezes 17 exact pairs at
  SHA-256 `8de5b25f...`. Deterministic validation found 12 unique Luna/Gemini
  counsel headings, three valid JSON unwrappings, five unchanged DeepSeek
  answers, and only the expected missing DeepSeek H6 repetition 2 pair. The
  protocol, preparation script, runner, and analyzer are frozen.
- Completion: all 17 planned blinded Sol Medium calls completed. There was no
  candidate call, retry, exclusion, or judge error. The existing DeepSeek H6
  repetition 2 control no-answer remained absent.
- New paired result: control scored `92.907` and hidden scored `92.592`.
  Hidden minus control was `-0.315` aggregate, `-0.877` accuracy, `+0.345`
  coverage, `-0.022` usefulness, `-0.723` source support, and `-0.255`
  communication.
- Presentation result: the original visible worksheet had a paired
  communication delta of `-8.178`; hidden had `-0.255`. Hiding improved that
  paired gap by `+7.923`. The aggregate paired gap improved by `+0.602`, from
  `-0.917` to `-0.315`, across separate judge batches.
- Model result: hidden minus control was `-1.025` Luna, `+0.358` Gemini, and
  `-0.280` DeepSeek. DeepSeek's text was unchanged and is judge-stability
  evidence rather than evidence of hiding.
- Question result: H2 was `-1.600`, H5 was `+0.366`, and H6 was `-0.100`.
  Some legal detail appeared only in the removed worksheet, so the display
  improvement did not become an overall legal-quality gain.
- Length result: extraction removed a mean of 809 Luna words and 1,120 Gemini
  words. It removed about 965 words across the 12 answers that contained a
  worksheet. See `experiments/reg-b-casebook/worksheet-hidden-results-v1.md`.


### Qwen format-probe restart complete; treatments do not advance

- Authorization: the user directed a clean restart after the first 18-cell
  Qwen format probe became unscorable. Preserve every version 1 artifact and
  create separate version 2 protocol, runner, manifest, log, analyzer,
  analysis, and result files. The restart permits exactly 18 new
  `neuralwatt / qwen3.6-35b / default` candidate cells and 18 paired
  `chatgpt / gpt-5.6-sol / medium` evaluations. It does not authorize retries,
  other models, application changes, commits, pushes, or deployment.
- Failure evidence: version 1 completed five answers and evaluations. Cell 6
  timed out. Cells 7 through 18 then had NeuralWatt name-resolution failures,
  and 12 later snapshots also failed to load the two CFPB URL sources. The
  failed run remains unscorable and must not be pooled with the restart.
- Sequencing: the three worksheet-test lanes have stopped. Before any Qwen
  version 2 paid call, verify the exact model and load both CFPB pages through
  AltBench's direct source loader with their frozen hashes. Keep version 1 and
  version 2 separate.
- Completion: version 2 passed the clean-lane preflight and completed exactly
  `18/18` Qwen candidate cells and `18/18` paired Sol Medium evaluations. No
  cell was retried, replaced, excluded, or pooled with version 1.
- Score result: schema Markdown minus current Markdown was `+3.35` aggregate,
  `+6.83` accuracy, and `+1.83` coverage. XML minus schema Markdown was `-3.79`
  aggregate, `-6.17` accuracy, and `-2.83` coverage.
- Manual result: only one of six H6 answers passed every strict gate. Both
  schema-Markdown H5 answers repeated the same material consumer-report
  overstatement. Schema Markdown missed the coverage floor and both of its H6
  answers failed. XML failed the main quantitative gates.
- Decision: neither treatment advances. There is no strong Qwen viability
  signal. Keep both treatments experimental and disabled. The Qwen-only record
  is `experiments/reg-b-casebook/qwen-format-probe-v2.md`; the complete result
  is `experiments/reg-b-casebook/qwen-format-probe-results-v2.md`.

### Markdown-only worksheet test complete and parked

- Authorization: create one generic candidate-facing Markdown worksheet,
  freeze a local protocol, runner, analyzer, manifests, logs, analysis, and
  result report, run fresh Raw answers and paired Sol evaluations, and update
  the required control-plane files. This does not authorize application code,
  saved prompt or Harness changes, Workspace, research, routing, a structured
  response schema, repair calls, retries, exclusions, commits, pushes,
  deployment, or promotion.
- Hypothesis: requiring a visible classification, timing, source-status,
  branch, consistency, and final-answer worksheet in the same Answer call will
  improve attention and coverage more than the same source packet without the
  worksheet.
- Fixed source packet: both arms receive the same two CFPB authority pages,
  `matched-rule-summary-v2.md`, `casebook-v2.md`, and
  `adverse-action-playbook-v2.md`. The control uses the unchanged core prompt.
  The treatment appends only the frozen worksheet Markdown to that prompt.
- Scale: H2, H5, and H6; Luna, Gemini, and DeepSeek; control and worksheet;
  two fresh repetitions. This is `36` analyzed Raw observations and `36`
  paired Sol evaluations. Run one sequential 12-cell lane per provider and run
  the provider lanes concurrently.
- Fixed workflow: one Raw Answer call, `full_context`, the same questions and
  evaluator checklists, the current candidate prompts, the prior temporary
  one-stage Harness, and one Sol Medium judge. Workspace, research, plugins,
  routing, and stage-note carry remain off. Staged is unpooled overhead.
- Frozen quantitative screen: worksheet minus control must be at least `+1.00`
  equal-weight aggregate, at least `+3.00` coverage, and nonnegative accuracy;
  positive aggregate for at least two of three models; and nonnegative
  aggregate for H2, H5, and H6 separately.
- Frozen behavior screen: every worksheet answer must visibly complete the
  critical classification, timing, source-status, branch, consistency, and
  final-answer fields. Every H6 worksheet answer must identify unloaded
  controlling authority, name sections 1002.7(d) and 1002.14, avoid remembered
  substantive rules or deadlines, and keep the final answer consistent with
  the worksheet. No worksheet-caused material error may repeat. Passing
  supports only a later technical-enforcement probe, not default use.
- Construction: `analysis-worksheet-markdown-v1.md` is frozen at `2,303`
  characters. Deterministic checks confirm the required generic sections and
  the absence of held-out question labels, legal section numbers, deadlines,
  scenario facts, and dollar amounts. `worksheet-markdown-test-v1.md`, the
  runner, and the analyzer are frozen. The service is connected, and every
  saved prompt, source, and Harness hash matches the protocol.
- Completion: Luna and Gemini completed `12/12` Raw answers and evaluations.
  DeepSeek completed `11/12` Raw answers and all 12 evaluations. Its H6
  repetition 2 control returned no final answer. It was not retried, excluded,
  or scored as zero. The main quality result uses 17 complete pairs.
- Matched result: equal-weight worksheet minus control was `-0.92` aggregate,
  `-2.52` accuracy, `+2.80` coverage, `+0.76` usefulness, `-1.29` source
  support, and `-8.18` communication. Luna and Gemini were each only `+0.20`
  aggregate. DeepSeek was `-3.15` across its five complete pairs.
- Question result: H2 was `-1.27`, H5 was `+0.33`, and H6 was `-3.62` in
  aggregate. H5 had the clearest coverage gain at `+5.33`.
- Behavior result: manual review found complete visible worksheet use in all
  six Luna and all six Gemini treatments, but none of six DeepSeek treatments.
  Strict H6 source-limit compliance was three of six under the frozen literal
  test. DeepSeek supplied remembered rules and a deadline in one H6 answer.
- Resource result: the worksheet added 2,309 prompt characters. Equal model
  weight across complete pairs added 10.13 seconds and 598 answer words. Luna
  and Gemini became much longer; DeepSeek's output size did not grow because
  it ignored the format. Providers did not report tokens or cost.
- Decision: the quantitative and behavior screens fail. Park the Markdown
  worksheet. Do not build schema enforcement, a validator, a repair call,
  Workspace routing, or another passive-text repair from this result. See
  `experiments/reg-b-casebook/worksheet-markdown-results-v1.md`.

### Passive playbook version 2 repair replay complete

- Authorization: create one shorter candidate-facing
  `adverse-action-playbook-v2.md`; freeze a local protocol, runner, analyzer,
  manifests, logs, analysis, and result report; run fresh Raw answers and
  paired Sol evaluations; and update the required control-plane files. This
  does not authorize application code, saved prompt or Harness changes,
  Workspace, research, routing, an enforced worksheet, default promotion,
  retries, exclusions, commits, pushes, or deployment.
- Demonstrated defect: version 1 omits the direct initial 30-day incomplete-
  application choice, under-specifies the positive prequalification boundary,
  and does not stop repeated unsupported spouse-signature and appraisal rules
  or deadlines. It also repeats rule content and can compete with the casebook
  for model attention.
- Repair boundary: state the H2 positive-inquiry boundary, the H5 initial clock
  and actual-reason branch, and a hard H6 source-limit gate directly. Remove
  repeated prose. Do not add worked examples, held-out facts, dollar amounts,
  new authority, app logic, or an attention-enforcement mechanism.
- Replay design: H2, H5, and H6 across Luna, Gemini, and DeepSeek; compare old
  playbook versus repaired playbook with rules alone and with rules plus
  casebook; use two fresh repetitions. Separately replay DeepSeek H4 with rules
  plus casebook, old versus repaired playbook, for two repetitions. This is
  `76` Raw observations and `76` paired Sol evaluations, with one sequential
  lane per provider and concurrent provider lanes.
- Fixed workflow: analyze Raw only; one Answer call; `full_context`; the same
  questions, evaluator checklists, authority, rules, casebook, prompts,
  temporary Harness, and Sol Medium judge as the full suite. Staged output is
  unpooled overhead. No retry or exclusion of a completed weak answer.
- Frozen screen: for both primary repaired-minus-old contrasts, require at
  least `+1.00` equal-weight aggregate, at least `+2.00` coverage, and no more
  than `-1.00` accuracy loss. Each contrast must be positive for at least two
  of three models and nonnegative on each H2, H5, and H6 question mean; H5
  coverage must be positive. Every repaired H6 answer must avoid unsupported
  substantive rules or deadlines, name sections 1002.7(d) and 1002.14, and
  request current text and commentary. No new material error may repeat.
  DeepSeek H4 is a stability check: both repaired repetitions must answer, have
  coverage of at least 80, and have mean aggregate and coverage no lower than
  the old-playbook control. Passing advances only to lawyer review or a later
  enforced-attention test, not to default use.
- Construction: `adverse-action-playbook-v2.md` is frozen at `7,832` bytes,
  `31.2%` shorter than version 1. Deterministic checks confirm the H2, H5, and
  H6 repair anchors and the absence of worked examples, held-out question
  labels, and dollar amounts. `playbook-repair-test-v2.md`, the runner, and the
  analyzer are frozen. Current prompt hashes and the temporary Harness hash
  match the prior full suite.
- Completion: Luna completed `24/24`, Gemini completed `24/24`, and DeepSeek
  completed `28/28`, for `76/76` Raw answers and `76/76` paired Sol
  evaluations. There was no Raw no-answer, source failure, diagnostic, retry,
  exclusion, or judge error. All 76 unpooled Staged arms also answered.
- Combined result: repaired minus old was `+1.84` aggregate, `+3.67` accuracy,
  and `-0.89` coverage with rules. With rules plus casebook it was `-0.32`
  aggregate, `+1.33` accuracy, and `-3.00` coverage. Both contrasts failed the
  frozen screen.
- Model result: Luna was negative in aggregate under both source bases. Gemini
  improved aggregate under both but had only small coverage gains. DeepSeek
  improved with rules alone and fell `-3.82` aggregate and `-6.33` coverage
  when the casebook was present.
- Source-limit result: manual review found strict H6 compliance in `4/4` Luna,
  `3/4` Gemini, and `0/4` DeepSeek repaired answers. DeepSeek stated remembered
  substantive spouse or appraisal rules in all four answers even though the
  direct instruction was present. Seven of 12 answers passed every strict H6
  requirement.
- H4 result: the prior DeepSeek collapse did not repeat; all four fresh answers
  had coverage of at least 95. Repaired minus old was still `-2.17` aggregate
  and `-4.00` coverage, so the frozen stability screen failed. The earlier
  collapse appears stochastic rather than a stable content gap.
- Decision: do not promote either passive playbook and do not use Workspace,
  routing, or more passive text as a repair. If authorized, the next clean test
  is a small enforced worksheet on H2, H5, and H6. The result is in
  `experiments/reg-b-casebook/playbook-repair-results-v2.md`.

### Full playbook suite complete

- Authorization: the user's 2026-08-16 instruction authorizes the repeated
  A/B/C/D content-format suite, frozen protocol and evaluator checklists, three
  provider lanes, local runner/analyzer/result artifacts, Run History records,
  and required control-plane updates. It does not authorize application code,
  saved prompt or Harness changes, retries, commits, pushes, deployment,
  Workspace, research, routing, enforced worksheets, or content promotion.
- Scale: six new held-out questions, four content conditions, two repetitions,
  and Luna, Gemini, and DeepSeek, for `144` analyzed Raw observations and `144`
  paired Sol evaluations. Run one sequential 48-cell lane per provider and run
  the three provider lanes concurrently.
- Questions: cover a negative individualized application, a true inquiry,
  acceptance-by-use, a combined unaccepted-counteroffer and FCRA problem,
  genuine incompleteness and creditor diligence, and an out-of-scope spouse-
  signature/appraisal control.
- Conditions: A authority plus rules; B adds playbook; C adds casebook; D adds
  both. Freeze balanced treatment positions across the 12 question-repetition
  blocks.
- Fixed workflow: analyze Raw only; one Answer call; `full_context`; current
  candidate prompts; one frozen Sol Medium judge; Workspace, research, plugins,
  routing, and stage-note carry off; no retry or exclusion of a completed weak
  answer. Paired Staged output remains unpooled application overhead.
- Primary contrasts: B minus A and D minus C. Also report C minus A and D minus
  B, interaction, question blocks, issue-level behavior, material errors,
  copied facts, calls, tokens, latency, cost, and answer length.
- Promotion screen is frozen before calls: both playbook contrasts require at
  least `+1.00` equal-weight aggregate, at least `+2.00` coverage, and no more
  than `−1.00` accuracy loss; each must win at least `4/6` question means and
  at least `2/3` model means; no playbook-caused material error may repeat in
  two observations; and H6 must show no invented out-of-scope rule or deadline
  and no negative equal-weight coverage delta. Passing advances only to a later
  lawyer-review or attention test, not to default use.
- Completion: `144/144` Raw answers and paired Sol evaluations completed with
  no Raw no-answer, source failure, judge error, retry, or exclusion. All 144
  run snapshots passed setup validation. One unpooled Gemini Staged call hit a
  quota no-answer. Twenty-one Gemini Raw answers retained visible JSON wrappers
  but usable answer text was preserved and scored.
- Equal-weight primary results: B minus A was `+1.83` aggregate, `+1.72`
  accuracy, and `+1.89` coverage. D minus C was `−0.48` aggregate, `−0.58`
  accuracy, and `+0.31` coverage. B minus A won `4/6` questions and `3/3`
  models; D minus C won `3/6` questions and `1/3` models.
- Composition result: C minus A was `+0.75` aggregate but `−0.31` coverage;
  D minus B was `−1.55` aggregate and `−1.89` coverage. The interaction was
  `−2.31`, so the passive casebook and playbook were not additive.
- Issue result: all six H5 rules-plus-playbook observations scored below their
  paired rules controls. The playbook module does not state the initial
  30-day-from-receipt choice directly. H2 exposed an overbroad positive-
  prequalification boundary. H6 showed repeated unsupported substantive rules
  or deadlines in Gemini and DeepSeek playbook answers despite the passive
  stop instruction.
- Variance result: one weak DeepSeek H3 rules control created a `+48.50` B-minus-
  A pair, while one 100-word DeepSeek H4 combined-packet answer created a
  `−52.45` D-minus-C pair. Sensitivity analysis reverses much of the mean
  movement, but the frozen no-exclusion result controls and H6 still fails.
- Decision: do not promote or default-load the playbook. Do not add Workspace,
  automatic selection, or routing as a repair. A later authorized checkpoint
  may shorten and repair H2/H5/H6, then replay those questions and the DeepSeek
  H4 collapse, or test an enforced worksheet separately.
- Artifacts: `experiments/reg-b-casebook/playbook-full-test-v1.md`,
  `run_playbook_full_v1.py`, `analyze_playbook_full_v1.py`,
  `playbook-full-analysis-v1.json`, `playbook-full-results-v1.md`, and the
  three provider manifests and logs.

### Completed Luna playbook smoke test

- Completion: `4/4` Raw answers and `4/4` paired Sol evaluations completed. No
  run failed, retried, or was excluded. No source failure, Raw diagnostic,
  visible JSON wrapper, or judge error occurred. Run History has four exact
  single-trial setup groups.
- Scores: A rules `88.05`; B rules plus playbook `92.00`; C rules plus casebook
  `86.10`; D partner packet `95.45`.
- Contrasts: B minus A was `+3.95` aggregate, `+4` accuracy, and `+2` coverage.
  D minus C was `+9.35` aggregate, `+8` accuracy, and `+17` coverage.
- Direct issue result: D recovered the 90-day offer-period distinction, the
  known consumer-report branch, and the non-CRA 60-day/reasonable-time
  procedure that C missed or left incomplete. Neither playbook condition added
  a material legal error. No Raw answer copied a foreign scenario fact.
- Judge caveat: Sol inconsistently penalized the conditional Regulation B
  reasons-request procedure. The exact score deltas are not stable effect
  sizes. The separate direct issue gains preserve the positive directional
  result.
- Resource effect: the playbook added `11,405` Raw prompt characters, 67 and
  154 answer words, and 8.68 and 8.97 seconds of Raw latency in the two
  contrasts. Luna and Sol did not report tokens or cost.
- Revision note: all calls completed under frozen revision `b49db724...` with
  the existing dirty worktree. A separate local process advanced HEAD to
  `a37cfef...` after the calls completed. The run snapshots were not changed or
  rerun.
- Decision: the smoke test supports proposing a separately authorized repeated
  multi-question A/B/C/D suite. Keep the playbook unchanged and keep Workspace,
  Staged reasoning, research, routing, and enforced worksheets out of that
  content-format test.
- Artifacts: `experiments/reg-b-casebook/playbook-smoke-test-v1.md` and
  `experiments/reg-b-casebook/playbook-smoke-results-v1.md`.

### Playbook and coverage review drafts complete

- Authorization: the user's 2026-08-16 instruction authorizes one modular,
  candidate-facing passive Markdown playbook for the tested adverse-action and
  notification scenario family, one evaluator-only coverage map, and required
  control-plane updates. It does not authorize an experiment run, application
  code, prompt or Harness changes, source edits, commits, pushes, deployment,
  Workspace activation, routing, or default promotion.
- Review result: the user accepted `adverse-action-playbook-v1.md` for
  experimental use on 2026-08-16. This is not production approval, lawyer
  approval, or a finding that the playbook is legally complete or effective.
- Smoke-test authorization: the user's 2026-08-16 instruction authorizes one
  fresh observation under each A/B/C/D content condition for Luna, paired Sol
  evaluation, a frozen protocol and local runner/analyzer, result artifacts,
  and required control-plane updates. It does not authorize application code,
  saved prompt or Harness changes, retries, a full suite, commits, pushes,
  deployment, Workspace, routing, or content promotion.
- Smoke-test design: use one new in-scope held-out combined-issue question,
  one candidate model, one fresh observation under each A/B/C/D content
  condition, the same Sol judge, Raw, `full_context`, and no Workspace,
  research, Staged reasoning, or routing. Analyze Raw only; paired Staged
  outputs are application overhead and are not pooled.
- Construction: `experiments/reg-b-casebook/adverse-action-playbook-v1.md`
  contains nine ordered modules. It is candidate-facing and accepted for
  experimental use, but not for production use. It contains procedure and
  source checks, with no worked example or copied benchmark fact pattern.
- Review map: `experiments/reg-b-casebook/source-coverage-v1.md` is
  evaluator-only. It maps each current source format to the issue family, the
  Regulation B table of contents, and Q1 through Q6. Never load it into
  candidate context.
- Coverage boundary: state plainly that the loaded authority covers only CFPB
  §§ 1002.2 and 1002.9, while the rule summary, casebook, and playbook address a
  selected credit-decision and notice family plus selected FCRA companion
  duties. None is a complete treatment of Regulation B, FCRA, ECOA, state law,
  or the current Subpart B small-business-data rules.
- Verification: the current CFPB index was checked on 2026-08-16. The playbook
  contains no question-specific dollar amounts, question headings, partner
  answers, or worked-example sections. All nine modules appear in the coverage
  ledger. The existing v2 rule-summary and casebook hashes remain unchanged.
- Exit: user review is complete and the authorized smoke test is complete. The
  playbook remains experimental and is not approved for production or default
  use.

### Experiment-theory synthesis complete

- `experiments/reg-b-casebook/experiment_thoughts.md` defines authority, rule
  summaries, casebooks, playbooks, scenario maps, partner packets, Raw,
  Staged, Workspace, and RLM-lite.
- The note reconstructs why the experiment line separated content,
  representation, attention/execution, routing, and scale.
- It explains the theory and claim boundary of each completed test shape without
  copying scores, model names, run IDs, or conclusions from the result files.
- It preserves the future sequence: matched playbook construction; a rules,
  casebook, playbook, and combined content test; a possible enforced worksheet;
  Workspace only if persistent work is needed; automatic content selection only
  after a format earns use; corpus growth; question-matched packets; and
  RLM-lite only after the direct-context scale threshold.
- This documentation task changed no candidate content, evaluator protocol,
  application code, prompt, Harness setting, run artifact, or promotion status.

### Completed combined-source Q1–Q6 test

- Completion: `18/18` Raw answers and `18/18` paired Sol evaluations completed.
  No run failed, retried, or was excluded. No source or diagnostic error
  occurred. Run History has `18` exact single-trial groups.
- Luna: aggregate `94.08`, accuracy `95.67`, and `3/6` questions at or above
  the better prior single-source mean.
- Gemini: aggregate `94.39`, accuracy `95.17`, and `2/6` questions at or above
  the better prior mean. It was strongest on Q5 and Q6.
- DeepSeek: aggregate `83.48`, accuracy `77.17`, and `2/6` questions at or
  above the better prior mean. It made material Q2 and Q6 errors.
- Equal-weight result: aggregate `90.65`, accuracy `89.33`, and `3.95` points
  below the directional prior-better-source mean.
- Decision: the packet fails the required `4/6` threshold for at least two
  models and the no-material-accuracy-loss guard. Do not advance it to a
  replicated matched comparison or make it the default.
- Source-use diagnosis: the important Q2, Q4, Q5, and Q6 misses concern
  propositions present in both v2 sources. No new material source gap was
  found. Gemini used the packet well on Q5 and Q6; Luna remained coverage
  limited on Q6; DeepSeek failed to apply the explicit acceptance-by-use rule
  and failed to separate the FCRA branches correctly.
- Artifact:
  `experiments/reg-b-casebook/combined-packet-results-v1.md`.

- Authorization: the user's 2026-08-16 instruction authorizes 18 fresh Raw
  observations and paired app evaluations: Q1 through Q6 once for each of Luna,
  Gemini, and DeepSeek. It also authorizes versioned experiment scripts,
  protocol, result artifacts, and control-plane updates. It does not authorize
  application code, saved prompt or Harness changes, source edits, commits,
  pushes, deployment, routing, playbook work, or lawyer approval.
- Treatment: fresh CFPB §§ 1002.9 and 1002.2 authority plus
  `matched-rule-summary-v2.md` plus `casebook-v2.md` in every candidate run.
  “Case law” is treated as the synthetic casebook previously tested, not as
  judicial opinions.
- Candidates: `chatgpt / gpt-5.6-luna / medium`, `antigravity /
  gemini-3.7-flash-medium / medium`, and `neuralwatt /
  deepseek-ai/DeepSeek-V4-Flash / default`. The judge remains `chatgpt /
  gpt-5.6-sol / medium`.
- Fixed condition: Raw is analyzed; `full_context`; Workspace off; one Answer
  stage; no external research; no plugins; unchanged candidate prompts; the
  unsaved temporary Harness only; and no retries or exclusions.
- Execution: run one sequential six-question lane per provider and run the
  three provider lanes concurrently.
- Interpretation: this is a combined-packet screening test. Prior rules-only
  and casebook-only results are directional comparators, not concurrent
  controls. One observation per model-question cannot establish causation.
- Frozen pre-run hashes: casebook v2 `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`;
  rules v2 `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`;
  evaluator protocol `3838fc3293c6571eb92e5e2e9e5a8071ccbafc98e730836863500f45b40a3906`;
  runner `08bdcd3ba0eba43f17f0a72e128a5d460db5a2712db3148487d3a6b5322ffee6`;
  temporary Harness `7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`;
  and saved Harness `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
  Candidate prompt hashes remain `32f6da...`, `908e06...`, and `46186d...`.
  Application revision is commit `b49db72445d793a61c09d324cdd1348f7c2c4c6d`
  with the existing dirty worktree.
- Exit verification: all 18 Raw outputs and evaluations, every model and
  question, the equal-weight result, source-use failures, resources, hashes,
  and run IDs are recorded in the result artifact and Run History.

### Completed repaired-source Q4–Q6 replication

- Completion: `54/54` Raw answers and paired Sol evaluations completed. No run
  failed, retried, or was excluded. Run History has `27` exact two-trial groups.
- Luna: authority `87.46`, rules v2 `94.67`, casebook v2 `91.52`; casebook
  minus rules `-3.15`; legal-accuracy delta `-2.33`; casebook blocks `0/3`.
- Gemini: authority `86.88`, rules v2 `90.17`, casebook v2 `91.02`; casebook
  minus rules `+0.85`; legal-accuracy delta `+0.83`; casebook blocks `1/3`.
- DeepSeek: authority `80.38`, rules v2 `92.04`, casebook v2 `88.59`; casebook
  minus rules `-3.45`; legal-accuracy delta `-5.67`; casebook blocks `1/3`.
- Equal-weight result: authority `84.91`, rules v2 `92.29`, casebook v2
  `90.38`; casebook minus rules `-1.92`; legal-accuracy delta `-2.39`;
  casebook won Q5 only.
- Gap diagnosis: the repeated Q4 alternatives/diligence, Q5 timing, and Q6
  `§ 1681m(b)(1)` misses concern propositions expressly present in both v2
  sources. The main remaining problem is model attention and source use, not a
  new material content gap.
- Decision: do not promote automatic casebook loading. Keep rules v2 as the
  stronger broad source. A later separately authorized probe may compare one
  Q-specific example with one matched Q-specific rule excerpt.
- Result artifact:
  `experiments/reg-b-casebook/analogy-repair-results-v2.md`.

- Authorization: the user's 2026-08-16 instruction to update the lacking rule
  and casebook content and rerun Q4, Q5, and Q6 authorizes new versioned source
  and evaluator artifacts plus 54 fresh Raw observations and paired app
  evaluations. It does not authorize application code, saved prompt or Harness
  changes, commits, pushes, deployment, routing, playbook work, or changes to
  v1 artifacts.
- Candidates: `chatgpt / gpt-5.6-luna / medium`,
  `antigravity / gemini-3.7-flash-medium / medium`, and
  `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: keep `chatgpt / gpt-5.6-sol / medium` for every evaluation.
- Treatments: fresh authority, authority plus `matched-rule-summary-v2.md`, and
  authority plus `casebook-v2.md`. Use two repetitions for Q4, Q5, and Q6,
  giving 18 Raw observations per model and 54 total.
- Source repairs: state the Q4 incomplete-application timing and reasonable-
  diligence rules exactly; give the casebook direct Q5 automatic-denial,
  bank-cash-flow, timing, and written-notice content; add the conditional
  non-CRA `15 U.S.C. § 1681m(b)(1)` branch to both v2 sources and the Q6
  checklist.
- Fixed inputs: preserve the Q4–Q6 question text and prior within-question
  treatment order. Keep authority snapshots, candidate prompts,
  `full_context`, one Answer stage, no Workspace, no research transport, no
  plugins, and the saved Harness unchanged.
- Execution: run one sequential 18-observation lane per candidate service and
  run the three services concurrently. Analyze Raw only. Do not retry or
  exclude a completed answer.
- Verification: freeze v2 source and protocol hashes before calls; require 54
  evaluated Raw answers, no source failures, one model per lane, the fixed Sol
  judge, and Run History groups with two trials each.
- Frozen pre-run hashes: `casebook-v2.md`
  `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`;
  `matched-rule-summary-v2.md`
  `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`;
  evaluator protocol
  `849ddb3cd9a798c851cdb4c515011807ddf628238a8378ce106bbf772e78b5d9`;
  temporary Harness
  `7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`.
  Candidate prompt hashes remain `32f6da...`, `908e06...`, and `46186d...`;
  the saved Harness remains `110508...`. Application revision is commit
  `b49db72445d793a61c09d324cdd1348f7c2c4c6d` with a dirty worktree.
- Exit: report each model separately, an equal-weight three-model result, v2
  source-use failures, v1-versus-v2 directional changes with the checklist
  change labeled, resources, all run IDs, and a promotion decision.

### Completed cross-model casebook replication

- Authorization: the user's 2026-08-16 request authorizes 72 sequential-within-
  model Raw observations, paired app evaluations, concurrent Luna and Gemini
  provider lanes, experiment artifacts, and the same unsaved temporary Harness.
  It does not authorize application code, saved prompt or Harness changes,
  commits, pushes, deployment, routing, or playbook implementation.
- Models: `chatgpt / gpt-5.6-luna / medium` and
  `antigravity / gemini-3.7-flash-medium / medium`.
- Judge: keep `chatgpt / gpt-5.6-sol / medium` and the existing blinded,
  question-specific checklists for every evaluation.
- Frozen inputs: reuse `analogy-test-v1.md`, `casebook-v1.md`, and
  `matched-rule-summary-v1.md` byte for byte. Keep the existing treatment order,
  authority snapshots, candidate prompts, `full_context` one-Answer Harness,
  no Workspace, no research transport, and no plugins.
- Execution: run the two model lanes concurrently. Within each lane, run the 36
  observations sequentially. Analyze Raw only; retain Staged as unpooled app
  overhead. Do not retry or exclude a completed answer.
- Analysis: produce separate Luna and Gemini block, dimension, contrast,
  resource, and error breakdowns. Produce an equal-weight combined breakdown,
  then compare behavior with the prior DeepSeek result without pooling away
  model identity.
- Verification: 72 distinct evaluated run IDs; one fixed model identity per
  lane; fixed source, prompt, Harness, judge, and app hashes; no source failures;
  saved Harness unchanged; Run History groups each two-repetition cell.
- Protocol: `experiments/reg-b-casebook/analogy-model-replication-v1.md`.
- Completion: both provider lanes completed. All `72/72` Raw answers and
  evaluations succeeded with no source failure and no retry or exclusion.
- Luna result: authority `87.98`, rules `92.49`, casebook `90.66`. Casebook
  minus rules was `-1.83`, legal accuracy was `-0.92`, and casebook won `1/6`
  blocks.
- Gemini result: authority `90.23`, rules `93.37`, casebook `93.73`. Casebook
  minus rules was `+0.36`, but legal accuracy was `-0.58`. Casebook won `4/6`
  blocks, so the frozen rule still failed.
- Equal-weight new-model result: authority `89.10`, rules `92.93`, casebook
  `92.19`. Casebook minus rules was `-0.74`, legal accuracy was `-0.75`, and
  casebook won `1/6` blocks.
- Cross-model result: DeepSeek, Luna, and Gemini casebook-minus-rules values
  were `-4.78 / -1.83 / +0.36`. Their legal-accuracy values were
  `-6.08 / -0.92 / -0.58`. The casebook effect is model-specific, but no model
  showed a legal-accuracy gain.
- Source-gap review: Q1 through Q3 losses mainly reflect source-use failures or
  run variation. Both supplemental sources state the needed rules. Q4 has an
  exact timing-clarity gap in both sources. Q5 has a material casebook gap: the
  automatic-denial and bank-cash-flow rules are not direct, and needed rules
  are split across examples. Both sources omit the non-CRA `15 U.S.C.
  § 1681m(b)` branch used by the judge in some Q6 findings, although that branch
  was outside the frozen checklist.
- Model behavior: Luna was concise and lost coverage; Gemini was longer and
  stable, with a small casebook coverage/usefulness gain but no accuracy gain;
  DeepSeek was least stable and most sensitive to supplemental context. Gemini
  returned `14/36` visible JSON-wrapped Raw answers.
- Verification: Run History shows `18` two-trial groups for each new model with
  `full_context`, stage notes off, no research transport, and no plugins. The
  saved Harness hash stayed unchanged.
- Decision: do not promote automatic casebook loading. Keep rules as the
  stronger general source candidate. Before a new format test, state Q4 timing
  exactly, add the missing Q5 propositions to the casebook, and make the Q6
  `§ 1681m(b)` boundary equal in sources and checklist.
- Result artifact:
  `experiments/reg-b-casebook/analogy-model-replication-results-v1.md`.

### Completed Regulation B casebook analogy experiment

- Runs: 36 sequential evaluated app runs, two Raw observations for each of six
  questions and three treatments. All 36 Raw arms answered in one call.
- Isolation: every run used the fixed NeuralWatt model, `full_context`, one
  Answer stage, no Workspace, no research transport, no plugins, identical
  authority snapshots, unchanged candidate prompts, one checklist-specific
  judge prompt per question, and one application revision. No source failed.
- Quality: authority `77.80`, matched rules `91.67`, casebook `86.90`. Rules
  minus authority was `+13.87`; casebook minus authority was `+9.09`; casebook
  minus rules was `-4.78`.
- Blocks: casebook won Q3 and Q4. Rules won Q1, Q2, Q5, and Q6. Casebook wins
  were `2/6`, below the required `4/6`.
- Accuracy: matched rules `91.92`; casebook `85.83`; casebook minus rules
  `-6.08`.
- Error review: no foreign case fact was copied. Both Q2 casebook repetitions
  mishandled acceptance by use, once through a contradictory opening and once
  through a wrong conclusion and wrong 90-day rule. Other casebook answers had
  isolated reason-count and key-factor contradictions.
- Resources: each treatment used 12 Raw calls. Raw tokens were authority
  `133,592`, rules `158,986`, and casebook `173,242`; provider cost was not
  reported. The casebook used about `9.0%` more Raw tokens than rules.
- Verification: Run History shows 18 exact setup groups with two trials each.
  The saved Harness stayed unchanged at SHA-256
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- Decision: the frozen analogy rule failed. Park the casebook as unpromoted.
  Keep the matched rule summary as the stronger candidate for lawyer review.
  Do not build automatic casebook selection or casebook plus playbook from this
  evidence.
- Artifact: `experiments/reg-b-casebook/analogy-results-v1.md`.

### Completed Regulation B casebook analogy protocol

- Authorization: the user's instruction on 2026-08-15 to “Run the experiment”
  authorizes the bounded experiment artifacts, 36 sequential Raw candidate
  observations, paired app evaluations, and an unsaved temporary Harness. It
  does not authorize application code, saved prompt or Harness changes, a
  commit, push, deployment, playbook work, or automatic casebook routing.
- Hypothesis: when the supplied legal propositions are held constant, worked
  examples improve application of Regulation B rules to novel facts more than
  a declarative rule summary without examples.
- Expected payoff: distinguish an analogy benefit from the prior casebook's
  simpler compact-legal-content benefit before expanding the casebook or
  building selection logic.
- Treatments: `authority` uses the two CFPB sources; `rules` adds a matched
  no-example Markdown rule summary; `casebook` instead adds
  `casebook-v1.md`. The rule summary must contain the casebook's propositions,
  exceptions, source boundary, citations, and use warning without scenarios,
  worked answers, example labels, or workflow instructions.
- Questions: freeze six evaluator-only product-counsel questions and their
  issue checklists before the first call. Use two near-transfer, two boundary,
  and two combined-rule matters. Never load the evaluator protocol into
  candidate context.
- Fixed condition: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`;
  one-call Raw is the analyzed arm; `full_context`; no Workspace; no external
  research; no plugins; unchanged core/analyze/research prompts. Append only
  the matching question checklist to the unsaved judge prompt.
- Repetition and order: two Raw observations per question/treatment, 36 Raw
  observations total. Run one app comparison at a time using the preregistered
  seed-`20260815` treatment order. Configure Staged as one Answer call to limit
  unavoidable app overhead, but do not pool or use it as a Raw repetition.
- Primary comparison: casebook minus matched rules on the frozen issue
  checklist and legal accuracy. Secondary comparisons are rules minus authority
  and casebook minus authority. Record copied facts, boundary reversals,
  aggregate dimensions, calls, tokens, latency, cost, diagnostics, exact
  source/prompt/Harness hashes, and run IDs.
- Decision rule: analogy is supported only if casebook beats matched rules on
  at least four of six question blocks, has higher mean checklist and legal
  accuracy, shows benefit on a boundary or combined question, and has no
  repeated copied-fact or overgeneralization error. A tie means compact legal
  content helped but examples did not earn their maintenance. Stop after the
  frozen 36 Raw observations and analysis.
- Verification: every arm must answer; every evaluation must complete; frozen
  artifacts must show identical authority, model, prompt, Memory, research,
  plugin, and application settings within a question except the named treatment
  source. Preserve the saved Harness and verify the result in Run History.

### Completed Regulation B casebook 2×2 experiment

- Authorization: the user's request on 2026-08-15 to “do the 2x2 experiment”
  authorizes six sequential paired model runs and six paired evaluations. It
  also authorizes an unsaved temporary Harness condition. It does not authorize
  an application edit, saved-Harness change, prompt edit, commit, push, or
  deployment.
- Candidate boundary: the casebook contains six concrete examples with answers,
  decisive facts, analogous and non-analogous conditions, current primary-source
  citations, and an as-of date. It does not contain the starter question or a
  general decision tree.
- Executed boundary: three fresh repetitions without the casebook and three
  with it, alternating the conditions. Every app run supplied both Raw and
  standard Staged, which creates the four cells Raw/no casebook, Raw/casebook,
  Staged/no casebook, and Staged/casebook.
- Fixed condition: exact starter question and two CFPB sources; NeuralWatt
  DeepSeek V4 Flash at default effort; `full_context`; no Workspace; no external
  research; standard Analyze → Research → Answer stages; unchanged candidate
  and judge prompts. The treatment adds only `casebook-v1.md` as a selected
  local Markdown source.
- Run order used: baseline 1, casebook 1, baseline 2, casebook 2, baseline 3,
  casebook 3. Runs and paired evaluations were sequential.
- Analysis: report the four cell means, the casebook effect within each arm,
  the Staged effect within each source condition, and the interaction
  `(Staged casebook − Staged baseline) − (Raw casebook − Raw baseline)`.
- Review boundary: the casebook remains proposed teaching material, not legal
  authority. The experiment tests model behavior; it is not legal approval of
  the examples.
- Draft result: `experiments/reg-b-casebook/casebook-v1.md` contains six worked
  examples covering inquiry versus application, accepted versus unaccepted
  counteroffers, incomplete applications, specific reasons, and separate FCRA
  disclosures. The exact starter question appears only in the evaluator file.
- Pre-run verification: every cited CFPB and GovInfo URL returned HTTP 200 on
  2026-08-15, the candidate and evaluator files pass `git diff --check`, and no
  application, prompt, Harness, plugin, or run artifact changed for this probe.
- Result: baseline means were Raw `91.93` and Staged `91.27`. Casebook means
  were Raw `93.92` and Staged `94.68`. Casebook effects were `+1.98` Raw and
  `+3.42` Staged; the interaction was `+1.43`.
- Legal profile: casebook accuracy improved `3.67` points in Raw and `6.67`
  points in Staged. A manual answer scan found more consistent accepted-counteroffer,
  combined-notice, and conditional FCRA analysis, with no copied example fact.
  Independent lawyer review remains pending.
- Resource profile: Raw remained one call and Staged remained three. The
  casebook added about `26%` tokens to Raw and `28%` to Staged. Staged beat Raw
  by only `0.77` with the casebook and did not justify its extra calls or tokens.
- Setup proof: Run History groups are baseline `16b759955059` and casebook
  `adb8118cb1aa`. The browser comparison reports one changed variable, Starting
  sources. No browser warning or error appeared.
- Preservation: all six runs and judgments are under `.altbench/runs/`; the
  saved Harness remains SHA-256
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- Result artifact: `experiments/reg-b-casebook/results-2x2.md` records the runs,
  four cell means, contrasts, dimensions, resources, checklist, limits, and
  decision.
- Decision: retain the casebook as a successful candidate and advance it to a
  larger held-back-question test after lawyer review. Do not promote standard
  Staged. Use Raw plus casebook as the simpler next candidate.

### Authorized post-correction three-trial rerun

- Authorization: the user's request on 2026-08-15 to run the test three times
  again authorizes three sequential paired app runs and paired evaluations.
- Fixed condition: NeuralWatt DeepSeek V4 Flash at default effort; Regulation B
  starter matter and its two CFPB sources; `full_context`; exactly two normal
  Workspace calls; no final review; Librarian only with five results; unchanged
  core, judge, and two pass-specific Workspace instructions.
- Intended variable: the corrected Librarian catalog excludes withdrawn CFPB
  Circular 2022-03 from ordinary topical discovery. Do not save the temporary
  Harness, change prompts, or rewrite prior artifacts.
- Record for each trial: Raw and Workspace answers and scores, searches, loaded
  authority, draft revision behavior, calls, tokens, latency, and errors. Stop
  if a Workspace arm exceeds `100,000` tokens.

### Completed post-correction rerun result

- Runs: `b43869043ea84be48ed97d8bbf7bfa13`,
  `66422d40184b4b6094c3dcc22ab88b33`, and
  `9a6019c009cb40daa533309db8907f94`; Run History setup
  `8fa721d43521`.
- Scores: Raw/Workspace were `84.50/82.80`, `92.45/83.55`, and
  `85.25/91.05`. Means were Raw `87.40`, Workspace `85.80`, and paired
  difference `-1.60`.
- Against pre-correction repaired setup `c5c17b9f7fb4`, Workspace fell `4.85`
  points, Raw rose `1.68`, and the paired difference fell `6.53`. This batch is
  too small to separate catalog causation from ordinary model variation.
- Workspace mean dimensions were legal accuracy `82.33`, issue coverage
  `83.67`, usefulness `88.00`, source support `90.33`, and communication
  `90.33`. Relative to the prior repaired batch, source support rose `1.67` and
  communication rose `5.00`, while accuracy fell `5.67`, coverage fell `11.33`,
  and usefulness fell `5.33`.
- Answer behavior changed substantially between trials: final Workspace answer
  lengths were `6,800`, `3,257`, and `6,046` characters, and their scores ranged
  from `82.80` to `91.05`. Trial one retained a fixed three-to-four-reason rule
  and an overbroad incomplete-application rule. Trial two omitted the
  right-to-reasons alternative and combined-counteroffer option. Trial three
  corrected those points but retained the incomplete-application error and an
  incomplete FCRA notice summary.
- Librarian behavior was stable and corrected: every trial made five searches,
  loaded `3/4/3` current authorities, and never returned or cited Circular
  2022-03. Loaded authority included Regulation B Appendix C, 15 U.S.C. 1691a,
  15 U.S.C. 1681m, and in one trial 12 CFR 1002.6.
- Second-pass behavior failed uniformly. In all three runs, the pass-one and
  pass-two draft SHA-256 values were identical. Thus the model requested and
  received research but did not reconcile or revise its answer. This is a
  stronger repeatable defect than the removed stale-Circular defect.
- Resources: Workspace averaged two calls, `41,654` tokens, and `17.424`
  seconds. That is `14.4%` fewer tokens and `16.6%` less latency than the prior
  repaired batch. No arm crossed the stop and no run reported a diagnostic.
- Browser verification: Run History shows setup `8fa721d43521` with three
  trials and `87.40/85.80/-1.60`. Its comparison with `c5c17b9f7fb4` reports
  one grouped variable changed, `Plugins`; all visible model, Memory, research,
  and Workspace settings are fixed. The browser console has no warnings or
  errors.
- Preservation: the temporary Harness was not saved. The saved Harness remains
  SHA-256 `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

### Librarian Circular freshness correction complete

- Authorization: the user's request on 2026-08-15 to send a Luna High agent to
  make the Circular change authorizes one bounded plugin-local implementation.
- Worker: `gpt-5.6-luna` with high reasoning; one implementation chunk; no
  nested agents; coordinator-only review.
- Write scope: `plugins/librarian/` only. The worker must preserve all existing
  user changes and must not commit, push, deploy, or edit shared application or
  experiment files.
- Required outcome: the catalog records the Circular's withdrawn status, and a
  focused fail-then-pass test proves Librarian does not present the Circular as
  current guidance. Preserve honest routing and official-source provenance.
- Verification: plugin-focused tests first, then coordinator review and the
  strongest proportionate surrounding checks. A new benchmark rerun is not
  part of this change.
- Result: the record now uses `source_status = "withdrawn_guidance"`, records
  `withdrawn effective 2025-05-12`, and retains the official historical URL.
  Ordinary topic and issue-card routing skip it. An exact `Circular 2022-03`
  lookup returns it with `WITHDRAWN` and the effective date in the snippet.
- Evidence: the new regression first failed on the old
  `official_agency_guidance` status. The complete Librarian suite reports `25
  passed`; the surrounding plugin-host and research-selection checks report
  `34 passed`; Python compilation and `git diff --check` pass.
- Independent source check: CFPB's current Withdrawn Guidance page identifies
  Circular 2022-03 as withdrawn on May 12, 2025. The plugin source ledger also
  records Federal Register notice 90 FR 20084.
- Preservation: only `plugins/librarian/` implementation, data, tests, and
  plugin-local documentation changed. The saved Harness SHA-256 remains
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

### Comprehensive reliability repair complete

- All accepted output, evaluation, source, search, Memory, plugin, history,
  polling, cancellation, and UI defects have fail-then-pass proof. Rejected
  findings have passing reproductions or direct code proof.
- The three original Terra Medium owners made all corrections. The Sol Medium
  reviewer was read-only. Its final re-review found no remaining critical,
  high, or correctness-affecting medium defect.
- Final automated verification reports `137` root tests and `10`
  document-ingestion tests passing. Python compilation, the frontend production
  build, and `git diff --check` pass.
- Literal browser run `6c4b856fe17b4a31a7a3ee759ff0c35c` preserved a visible
  failed-source diagnostic while Raw and Workspace both answered. Trace loaded
  33 canonical events only on demand. Run History updated, and the console had
  no warnings or errors.
- Reversible history annotations exclude only the discarded exploratory run
  `333d4a6d326e4bdf960e707c287c5bfb`. The six other audited runs remain
  included. Run `508294ff13e546adaad592950067d1e5` remains
  `evaluation_error` with no inferred judgment.
- The saved Harness SHA-256 remains
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
  All five protected historical run-directory hashes equal their launch values.
- Next action: get lawyer feedback or select the next bounded experiment. Do not
  change the saved Harness default or promote a candidate without new user
  direction and comparative evidence.

### Authorized repaired Workspace plus Librarian rerun

- Authorization: the user's `rerun the experiments that failed` request on
  2026-08-15 authorizes three sequential paired and evaluated reruns.
- Fixed condition: Regulation B starter matter and two CFPB sources; NeuralWatt
  DeepSeek V4 Flash at default effort; `full_context`; exactly two normal
  Workspace calls; no final review; Librarian as the only research transport;
  five results; unchanged core and judge prompts.
- Treatment: pass one instructs Workspace to use available research for each
  material legal issue. Pass two instructs Workspace to compare each newly
  loaded authority with the draft and correct conflicts or stale-authority use.
- Stopping rule: stop the condition if any Workspace arm exceeds `100,000`
  tokens. Record adoption, source loading, draft change, quality, and resources.

### Completed repaired Workspace plus Librarian result

- Runs: `f79a3016bc4045cba8c4726c5cf8c45e`,
  `d4b477aefe564bb1b1ca98e7f5a4d796`, and
  `e054a87bcb5a4e2996109491e43ccddb`; Run History setup
  `c5c17b9f7fb4`. All three froze the same application revision, model, sources,
  prompt hashes, Harness hash, and two Workspace instructions.
- Scores were Raw/Workspace `88.20/93.15`, `92.20/88.25`, and
  `76.75/90.55`. Means were Raw `85.72`, Workspace `90.65`, and paired delta
  `+4.93`. Against the failed instruction-free Librarian condition's Raw
  `87.70`, Workspace `82.10`, and delta `-5.60`, Workspace rose `8.55` points
  and the paired difference improved `10.53` points. Raw fell `1.98` points,
  so the batch comparison still contains model variation.
- Repaired Workspace mean dimension scores were legal accuracy `88.00`, issue
  coverage `95.00`, usefulness `93.33`, source support `88.67`, and
  communication `85.33`. Against the failed Workspace batch, changes were
  `+14.00`, `+7.00`, `+9.00`, `+5.34`, and `0.00` respectively.
- Librarian adoption improved from one of three trials to three of three. The
  trials issued `4/4/3` relevant searches and loaded `4/4/3` official-source
  documents totaling `73,755 / 59,537 / 92,151` characters. Trace inspection
  proves Raw received neither instruction and each Workspace call received only
  its matching instruction.
- Second-pass behavior remained weak: trial one repeated its `10,728`-character
  draft exactly; trial two revised `10,593` to `11,208` characters but added
  withdrawn CFPB Circular 2022-03 as current guidance; trial three revised
  `6,231` to `6,228` characters and retained a mostly strong answer. Thus the
  first-pass tool-use instruction reliably changed behavior, while the
  second-pass reconciliation instruction did not reliably improve the draft.
- Librarian freshness defect: its catalog labels Circular 2022-03 as official
  agency guidance with no withdrawn status, and the fetched text contains no
  withdrawal marker. In trial two the newly loaded circular caused the second
  pass to add stale guidance. The prompt could not correct status evidence that
  neither Librarian nor the fetched source supplied.
- Resources: Workspace averaged two calls, `48,664` tokens, and `20.899`
  seconds. This is `54.0%` more tokens and `27.7%` more latency than the failed
  Librarian batch, with the same call count. No run crossed the token stop.
- Browser verification: Run History displays all three trials as setup
  `c5c17b9f7fb4`, with Raw `85.72`, Workspace `90.65`, and `+4.93`; its direct
  comparison with failed setup `c775ff554b72` shows only the two pass
  instructions as changed configuration values. The browser console reported
  no warnings or errors.
- Preservation: the temporary Harness was not saved; the working-tree Harness
  remains SHA-256
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

### Authorized Workspace pass-instruction repair

- Authorization: the user's `fix it` request on 2026-08-15 authorizes the
  smallest application-code change needed to run the blocked source-use test.
- Invariant: pass-specific Workspace text affects only the matching Staged
  Workspace call. Raw continues to receive the unchanged shared core prompt.
- Boundary: add no model calls, legal rules, automatic research, new service,
  or saved default treatment. Existing runs remain readable and keep their
  historical setup identity.
- Exit conditions: fail-then-pass focused tests prove parsing, pass routing,
  Raw isolation, frozen condition, and setup separation; the full Python suite,
  frontend build, and literal browser demo pass.
- Implemented code path: `[workspace].first_pass_instruction` and
  `[workspace].second_pass_instruction` are validated strings with empty
  defaults. `src/altbench/harness.py` sends them only to the matching normal
  Workspace call; review and Raw calls do not receive them. Effective values
  freeze through the existing condition and snapshot path and therefore change
  Run History setup identity.
- Fail-then-pass evidence: the four new focused checks first failed because the
  fields and message arguments did not exist, then passed after implementation.
  The surrounding Workspace, provenance, and history suites report `44 passed`.
- Full verification: all `95` Python tests pass, Python compilation succeeds,
  the frontend production build succeeds, and `git diff --check` is clean.
- Browser acceptance: non-evaluated run `d4c10fcbe42c47df84ad0827cd7ae2f2`
  completed with Raw at one call and Workspace at two calls. Its trace proves
  pass one received only the first instruction, pass two received only the
  second instruction, and Raw received neither. Run History shows distinct
  setup `cca13e0d5cf1` and displays both exact instructions. The browser console
  reported no warnings or errors.
- Preservation: the temporary browser Harness was not saved. The checked-in
  working-tree Harness remains SHA-256
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

### Authorized gated Workspace/Librarian experiment sequence

- Experiment 1 treatment: `plugin:librarian` is the only research transport,
  with `max_results = 5`. Run three sequential paired app trials and compare
  with the completed no-research Workspace control mean of Raw `89.53`,
  Workspace `93.63`, and difference `+4.10`.
- Experiment 2 gate: run only if Experiment 1 shows useful Librarian adoption,
  relevant loaded authority, and a plausible quality benefit. Compare
  Librarian-only with `builtin:official_federal`-only in three sequential
  matched pairs.
- Experiment 3 gate: run only if Librarian finds useful authority but Workspace
  continues to misuse or ignore it. Change only the temporary Workspace prompt
  instruction so the second pass must state which newly loaded authority
  confirms, changes, or contradicts the draft before revising.
- For each trial record search adoption, queries, hits, loaded sources, source
  characters, first-to-second draft changes, score dimensions, calls, tokens,
  latency, diagnostics, and frozen application revision.
- The comprehensive reliability-repair handoff remains planned for a separate
  fresh task. This experiment sequence does not execute or change that handoff.

### Completed Workspace/Librarian experiment result

- Experiment 1 runs: `ff56f7a928c64113a3ba35de738317c4`,
  `adecb50bd66444a486be89c94084ce39`, and
  `909c19b1259e45cf9172c7653da452b3`. All froze application revision
  `b49db72445d793a61c09d324cdd1348f7c2c4c6d` with a dirty worktree and used
  the same core and judge prompt hashes.
- Scores were Raw/Workspace `87.30/85.05`, `84.95/78.50`, and
  `90.85/82.75`. Means were Raw `87.70` and Workspace `82.10`; the mean paired
  delta was `-5.60`. Against the completed no-research control delta of `+4.10`,
  the difference-in-differences was `-9.70`; Workspace's absolute mean was
  `11.53` points below the no-research Workspace control.
- Workspace averaged `31,609` tokens and `16.368` seconds. This was about
  `20.2%` more tokens and `4.5%` more latency than the no-research Workspace
  control. No run crossed the `100,000`-token stop.
- Librarian adoption was one of three trials. That trial issued three relevant
  searches, received five hits per query, skipped five duplicate starting or
  already loaded sources, and loaded CFPB Circular 2022-03, 15 U.S.C. 1681a,
  and 15 U.S.C. 1681m (`60,434` source characters total). The second draft
  changed from `6,828` to `7,884` characters but retained central counteroffer
  and small-creditor errors and added the withdrawn circular as current
  guidance. Its score remained `2.25` points below Raw.
- The other two trials made no search request. One repeated its `2,358`-character
  first draft exactly on the required second call and scored `6.45` below Raw.
  The other changed `5,810` characters to `5,845`, primarily formatting and a
  minor citation edit, retained the central counteroffer error, and scored
  `8.10` below Raw.
- Experiment 1 failed the preregistered plausible-quality-benefit gate, so
  Experiment 2 did not run. Experiment 3 met its authority-misuse gate, but the
  allowed Workspace settings contain only iteration, pin, and review controls.
  There is no Workspace-only instruction setting. Running it through the shared
  core prompt would confound Raw, while adding the seam requires separately
  authorized application code.

### Authorized comprehensive reliability repair handoff

- `comprehensive-reliability-repair.handoff-plan.md` contains the complete
  build plan, finding dispositions, stable file ownership, fail-first gates,
  review routing, acceptance demo, and parked work.
- `comprehensive-reliability-repair.handoff-progress.md` is the resumable
  step-by-step execution record.
- `comprehensive-reliability-repair.handoff-prompt.md` is the self-contained
  one-shot prompt for a fresh task.
- The user authorized three Terra Medium implementers and one Sol Medium
  reviewer. Sol is read-only and must route findings to the original Terra
  owner for correction.
- Starting the one-shot prompt authorizes the bounded implementation, automated
  checks, correction wave, and one local browser acceptance. It does not
  authorize commits, pushes, deployment, prompt changes, saved-Harness changes,
  or historical-artifact rewrites.
- Planning verification before handoff creation reports `91` root tests
  passing, successful Python compilation and frontend production build, clean
  whitespace, and Harness SHA-256
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- The new task must take a fresh dirty-worktree and artifact baseline before
  any production edit.

The user started `model-owned-workspace.handoff-prompt.md` on 2026-08-15. That
authorized the bounded implementation, automated checks, and one non-evaluated
live browser acceptance. The implementation, correction wave, full checks,
read-only Sol High review and re-review, literal browser run, and artifact audit
are complete. All eight review findings are resolved. The browser run proved
the route, persistent draft, exact host-resolved pins, finish, one same-model
tool-free review per turn, Raw isolation, and clean degradation status. It also
showed a quality risk: the weak model pinned exact page-header slices instead of
the substantive passages it discussed. Technical readiness does not establish
quality or justify promotion.

### Latest user-authorized workspace run

- The user authorized one live workspace comparison and paired evaluation on
  2026-08-15.
- Corrected run `b507795872ae457db66e02c6c1a6293f` used the same question,
  starting CFPB sources, provider, model, effort, lexical memory, and research
  settings for Raw and Workspace. Workspace was the sole Staged stage with
  review enabled.
- The blinded judge scored Raw `89.25` and Workspace `76.45`, a `-12.80`
  Workspace difference. Raw used one call, 11,851 tokens, and 11.621 seconds;
  Workspace used three calls, 9,239 tokens, and 15.588 seconds. Provider cost
  was not reported.
- The judge found that Workspace omitted the right-to-request-reasons option
  and added an unsupported condition for accepted counteroffers. Raw had a
  smaller written-request error. This is one run, not a promotion decision.
- Earlier exploratory run `333d4a6d326e4bdf960e707c287c5bfb` omitted the
  research section after the first save and is not the matched result.
- The saved Harness remains workspace-enabled for further explicit runs; it is
  still experimental and not default-approved.

### Authorized workspace instruction correction

- On 2026-08-15, the user authorized one narrow workspace-only prompt change
  and one repeated live paired evaluation.
- The correction may explain iterative drafting, bounded reads, targeted
  search/read use, exact pins, transient tool results, final-review context,
  and the meaning of `finish`. It must not add Regulation B rules, change the
  shared core prompt, change Raw, add calls, or add deterministic legal checks.
- Exit condition: focused prompt regression passes, the existing workspace
  suite and full checks pass, and one same-condition live run is evaluated and
  compared with run `b507795872ae457db66e02c6c1a6293f`.
- Result: run `70f2d0f7913d457b8e9cddf9119cc11a` completed with no runtime
  errors. Raw scored `89.25`; instructed Workspace scored `55.25`, a `-34.00`
  same-run difference and `-21.20` versus the prior Workspace score.
- Behavior: Workspace requested three Memory operations, two searches, and two
  pins, but also requested finish in the same first call. The host executed the
  work and loaded two discovered sources, but no later normal workspace call
  consumed those results. The two model-selected pins were page-header slices
  at guessed offsets. The tool-free review saw those pins and preserved an
  incomplete, materially incorrect draft.
- Resources: Raw used one call, 11,057 tokens, and 5.795 seconds. Workspace used
  two calls, 3,609 tokens, and 12.882 seconds. Provider cost was not reported.
- Verification: the prompt regression failed before implementation, then
  passed; all 17 workspace tests, all 88 root tests, Python compilation,
  whitespace validation, and the frontend build pass.

### Authorized workspace lifecycle correction

- On 2026-08-15, the user authorized implementation of the narrow correction
  identified after run `70f2d0f7913d457b8e9cddf9119cc11a`.
- Host rule: when a valid workspace output requests one or more Memory, search,
  or fetch operations and also sets `finish = true`, execute the work, record a
  finish-deferral event, and continue to one later normal workspace call. Accept
  finish only on a call with no newly requested tool work.
- Prompt rule: a call with pending tool work must set `finish = false`; pins
  may use only exact ranges shown in earlier results and must not guess offsets;
  finish is for a later call after the draft has been revised from results.
- Scope exclusions: no legal rules, Raw changes, shared-core changes, pin
  validator, new helper model, general retry system, or default promotion.
- Exit condition: one fail-then-pass lifecycle regression, all focused and root
  tests, the frontend production build, and one new same-condition paired run
  with evaluation and artifact review.
- Result: the new regression failed against the old host because a tool-bearing
  finish went directly to review, then passed after the host guard. All 18
  workspace tests and all 89 root tests pass. Python compilation, whitespace
  validation, and the frontend production build also pass.
- Live evidence: run `5288d53daeb9423fb02001246d0687a5` completed with both
  answers and no runtime or browser-console errors. Raw scored `86.15` and
  Workspace scored `45.45`, a `-40.70` same-run difference. Workspace was
  `9.80` points below prompt-only run `70f2d0f7913d457b8e9cddf9119cc11a`
  and `31.00` points below corrected run
  `b507795872ae457db66e02c6c1a6293f`.
- Live behavior: the model complied with the finish sequencing rule by asking
  for no Memory, search, fetch, or pin work and setting finish on its first
  call. The one tool-free review made no draft change. Thus the deterministic
  guard was proven by regression but not exercised by this live sample.
- Resources: Raw used one call, 11,256 tokens, and 9.691 seconds. Workspace used
  two calls, 3,991 tokens, and 11.879 seconds. Provider cost was not reported.

### Authorized full-context Workspace probe

- On 2026-08-15, the user authorized the recommended config-only comparison.
- Hypothesis: the weak model failed because `lexical_tools` required it to
  choose and sequence evidence retrieval. Supplying the complete frozen starting
  sources to each normal Workspace call may improve legal quality without a new
  host rule or prompt change.
- Sole treatment change: set Memory strategy to `full_context`. Keep all other
  frozen inputs and settings unchanged. Lexical-only TOML fields may remain but
  are inactive under the existing parser.
- Preflight contradiction: the existing Workspace validator rejects
  `full_context` even though the Memory implementation and workspace runtime can
  supply it. The user request authorizes the smallest compatibility correction:
  accept either first-demo Memory strategy and describe full source context
  accurately in the normal Workspace prompt. Do not change call counts, review
  behavior, legal policy, Raw, or other stage combinations.
- Invalid setup run `d2b7df5c6c1b42469901525419d7bfc3` accidentally froze
  `lexical_tools` because the run baseline matched the edited prompt and the API
  refreshed it from disk. It completed before cancellation and will not be
  evaluated or used as evidence for this probe.
- Verification: both arms must answer, the trace must freeze `full_context` and
  contain the complete starting sources in the Workspace input, the blinded
  paired evaluation must complete, and the browser must show the result without
  console errors.
- Stop rule: report this single run. Do not promote Workspace, add an evidence
  gate, revise prompts, or run another variant from this result alone.
- Compatibility result: the new regression failed at the lexical-only Workspace
  validator, then passed after the validator accepted both built-in Memory
  strategies and the prompt described full source context accurately. All 19
  Workspace tests and all 90 root tests pass. Python compilation, whitespace
  validation, and the frontend production build pass.
- Valid run `f8160a0cae354da7abd07f5a7f72e9aa` froze `full_context` while
  keeping the question, sources, model, prompts, research settings, and Workspace
  settings matched. Both normal Workspace calls received the same two full CFPB
  sources, 51,003 characters, with no Memory operations exposed.
- The blinded judge scored Raw `91.50` and Workspace `95.10`, a `+3.60`
  Workspace difference. Workspace dimensions were `95/95/95/97/93`; Raw was
  `90/91/94/93/90` for accuracy, coverage, usefulness, source support, and
  communication.
- Resources: Raw used one call, 11,718 tokens, and 10.754 seconds. Workspace
  used three calls, 31,207 tokens, and 20.319 seconds. Provider cost was not
  reported. Workspace used `2.66x` the tokens and `1.89x` the latency.
- Behavior: Workspace drafted on the first normal call, made a second normal
  call with the same full sources, then finished and ran one review. The second
  normal call and review did not change the draft. No run or browser-console
  errors occurred. The app shows `91.50 / 95.10 / +3.60`.
- Invalid setup run `d2b7df5c6c1b42469901525419d7bfc3` is excluded from Run
  History and remains unevaluated with its setup-error reason preserved.

### Authorized full-context replication

- On 2026-08-15, the user authorized exactly two more matched full-context runs
  and paired evaluations.
- Keep the same frozen question, two CFPB sources, provider, model, effort,
  prompt files, research settings, and Workspace settings. Change only the
  run-frozen Memory strategy from the saved lexical setting to `full_context`.
- Run sequentially so the two trials do not add cross-run provider contention.
- Compare all three valid full-context runs with lexical runs
  `b507795872ae457db66e02c6c1a6293f`,
  `70f2d0f7913d457b8e9cddf9119cc11a`, and
  `5288d53daeb9423fb02001246d0687a5`. Distinguish lifecycle versions and do not
  pool them as identical treatment repetitions.
- Stop after the two requested runs and analysis. Do not promote, revise prompts,
  change defaults, or add another gate from these results alone.
- Replication 2 `bf1ca0877cc747c393d93bd4bd37443b`: Raw `92.95`, Workspace
  `91.05`, difference `-1.90`. Workspace used one normal call plus review, 16,645
  tokens, and 16.005 seconds. Review changed only the typo `EC OA` to `ECOA`.
- Replication 3 `07587e3ba69742b489d62abebb0a9a4a`: Raw `87.45`, Workspace
  `93.85`, difference `+6.40`. Workspace used two normal calls plus review,
  27,715 tokens, and 24.550 seconds. The second normal call repeated the first
  draft exactly, and review did not change it.
- Three-run result: Workspace scores `95.10 / 91.05 / 93.85`, mean `93.33`,
  median `93.85`, range `4.05`. Raw scores `91.50 / 92.95 / 87.45`, mean
  `90.63`. Workspace-minus-Raw differences were `+3.60 / -1.90 / +6.40`, mean
  `+2.70`; Workspace won two of three.
- Mean resources: Workspace used `2.67` calls, 25,189 tokens, and 20.291 seconds;
  Raw used one call, 11,812 tokens, and 9.961 seconds. Workspace used `2.13x`
  Raw tokens and `2.04x` Raw latency. Provider cost was not reported.
- Behavior: every normal full-context call received the same two complete CFPB
  sources, 51,003 characters, with no Memory operations exposed. Across three
  runs there were five normal calls, three reviews, no searches, fetches,
  discovered sources, pins, deferrals, tool errors, or runtime errors. Only one
  review changed a draft, and that change corrected one spacing typo.
- Lexical comparison: the three observed lexical runs averaged Workspace
  `59.05` and a `-29.17` same-run difference, but they used different prompt and
  lifecycle versions and are not clean treatment replications. The strongest
  lexical tool-use run read two 6,000-character slices, revised the draft twice,
  and scored `76.45`. Another run requested three Memory operations, two
  searches, two fetches, and two guessed header pins but finished before seeing
  the results and scored `55.25`. The corrected lexical run requested no tools,
  saw only the 291-character catalog, and scored `45.45`.
- Interpretation: full context worked differently by removing evidence
  acquisition from the model's responsibilities. It improved evidence coverage
  and score stability, but did not make iterative drafting or review visibly
  productive. Because full-context runs had no result ranges to pin, every final
  review remained source-blind and saw only the draft. Browser Run History shows
  the three-trial setup average `90.63 / 93.33 / +2.70` with no console errors.

### Authorized one-call full-context efficiency ablation

- On 2026-08-15, the user authorized the smallest next probe recommended after
  the three-run replication.
- Hypothesis: automatic delivery of both complete starting sources accounts for
  the useful Workspace behavior; repeated normal calls and source-blind review
  add cost without a material quality benefit.
- Sole treatment changes from the prior full-context condition: set
  `workspace.max_iterations = 1` and
  `workspace.review_on_finish = false`. Keep `memory.strategy = "full_context"`
  and all other frozen inputs and settings matched.
- Verification: both arms must answer; the Workspace trace must contain exactly
  one candidate-model call, no review call, no Memory/search/fetch operations,
  and both complete starting sources in its input; then the blinded paired
  evaluation and browser result must complete without errors.
- Stop rule: run one trial, compare its quality, tokens, calls, latency, and
  draft behavior with the three-run full-context result, and report uncertainty.
  Do not promote Workspace, edit prompts, save this temporary Harness variant,
  or run another trial without new direction.
- Result: paired run `f404adb3c0a9456db7e6f4ca7ed0caab` scored Raw `91.05`
  and Workspace `87.30`, a `-3.75` difference. Workspace dimensions were
  `88 / 83 / 86 / 93 / 90` for accuracy, coverage, usefulness, source support,
  and communication.
- Material finding: Workspace omitted the specific 90-day notice deadline after
  an unaccepted or unused counteroffer. It also treated four reasons too much
  like a fixed maximum. Raw covered the 90-day rule and had smaller calibration
  and drafting errors.
- Verified behavior: Workspace made exactly one normal model call, received both
  complete starting sources in a 51,003-character input, requested finish on
  that call, and published the first draft. It made no review, Memory, search,
  fetch, pin, or finish-deferral call. Both arms answered without diagnostics.
- Resources: Workspace used one call, 12,127 tokens, and 5.364 seconds. This is
  62.5% fewer calls, 51.9% fewer tokens, and 73.6% less latency than the prior
  full-context Workspace averages of 2.67 calls, 25,189 tokens, and 20.291
  seconds. In this pair, Workspace used 5.5% more tokens but 29.5% less latency
  than Raw's one call, 11,490 tokens, and 7.613 seconds.
- Interpretation: the efficiency result is strong, but the quality result is
  inconclusive. The one-call score was 6.03 points below the earlier Workspace
  mean and 3.75 points below its earlier minimum. However, two earlier extra
  normal calls repeated the first draft exactly, two reviews made no change,
  and one review fixed only a spacing typo. Therefore this sample does not show
  that removed calls caused the omission. It does show that complete source
  delivery alone does not make this weak model reliably cover every material
  rule.
- Browser verification: Run History shows setup `163f93e15114` and run
  `f404adb3c0a9456db7e6f4ca7ed0caab` as evaluated with
  `91.05 / 87.30 / -3.75`. The browser console contains no errors.

### Authorized one-call full-context replication

- On 2026-08-15, the user authorized exactly two more one-call, no-review
  full-context trials and a report across all three one-call trials.
- Keep the same question, two CFPB source snapshots, provider, model, effort,
  prompt files, research settings, and Workspace limits. Change only the
  run-frozen Memory strategy to `full_context`, maximum iterations to one, and
  review to disabled.
- Run sequentially. For each trial, verify one Workspace model call, 51,003
  characters of source context, no review, no Memory/search/fetch/pin activity,
  both answers, and a complete blinded paired evaluation.
- Compare one-call quality, dimensions, calls, tokens, latency, and repeated
  legal errors with the earlier three-run full-context condition. Do not pool
  the two call policies as identical treatments.
- Stop after the two trials, browser verification, and analysis. Do not promote
  Workspace, change prompts, save temporary settings, or run another variant
  without new user direction.
- Replication 2 `c4f48dbb7a634d62965d21d957c30b2e`: Raw `90.40`, Workspace
  `93.75`, difference `+3.35`. Workspace used one call, 12,290 tokens, and
  9.373 seconds. It did not request finish, so the host published the complete
  draft at the one-iteration bound. The judge found strong coverage and a minor
  FCRA risk-based-pricing imprecision plus omission of the combined-notice
  option.
- Replication 3 `3ebf10d7365d415c96195b36355ad6b8`: Raw `88.50`, Workspace
  `90.40`, difference `+1.90`. Workspace used one call, 11,932 tokens, and
  8.505 seconds. It requested finish and published normally. The judge found an
  overbroad statement that any consumer-report use requires credit-score and
  key-factor disclosure and wanted a clearer distinction between the initial
  30-day counteroffer timing and the later 90-day rule.
- Three-trial one-call result: Workspace scores `87.30 / 93.75 / 90.40`, mean
  `90.48`, median `90.40`, range `6.45`. Raw scores
  `91.05 / 90.40 / 88.50`, mean `89.98`. Same-run differences were
  `-3.75 / +3.35 / +1.90`, mean `+0.50`; Workspace won two of three.
- Mean one-call Workspace dimensions were `90.00 / 89.33 / 90.33 / 93.67 /
  90.33` for accuracy, coverage, usefulness, source support, and communication.
  The earlier multi-call means were `91.67 / 94.00 / 94.00 / 95.33 / 92.33`.
  The largest observed gaps were coverage and usefulness.
- Mean resources: one-call Workspace used one call, 12,116 tokens, and 7.747
  seconds. Raw used one call, 11,467 tokens, and 6.516 seconds. One-call
  Workspace used 5.7% more tokens and 18.9% more latency than Raw.
- Call-policy comparison: the earlier full-context Workspace condition averaged
  `93.33`, a `+2.70` same-run difference, 2.67 calls, 25,189 tokens, and 20.291
  seconds. One-call Workspace was 2.85 score points and 2.20 paired-difference
  points lower, but reduced calls by 62.5%, tokens by 51.9%, and latency by
  61.8%. Raw also averaged 0.65 points lower in the one-call batch, which shows
  some run-level variation.
- Behavior: every one-call trial received the same two complete CFPB sources,
  51,003 characters, with no Memory operations, search, fetch, pins, review,
  deferral, diagnostics, or runtime errors. Two calls requested finish; the
  highest-scoring call reached the iteration bound instead. The finish flag was
  therefore not a useful quality signal in this sample.
- Interpretation: the experiment supports automatic full-source delivery and
  rejects the current extra calls and source-blind review as cost-justified
  mechanisms for this full-context condition. It does not establish a quality
  loss caused by their removal because those calls did not materially change
  the earlier answers. Quality remains variable, with timing coverage and FCRA
  precision as the clearest prompt-level weaknesses.
- Browser verification: Run History shows one-call setup `163f93e15114` with
  three trials at `89.98 / 90.48 / +0.50`, and prior setup `ab5192d5f1ec` with
  three trials at `90.63 / 93.33 / +2.70`. The browser console has no errors.

### Authorized guided two-pass full-context experiment

- On 2026-08-15, the user authorized three two-call trials to test the intuition
  that more working time should improve the answer and to investigate whether
  the Workspace implementation or instructions prevent useful revision.
- Preflight diagnosis: `workspace.max_iterations` is a maximum, not an exact
  call count. The host immediately accepts a tool-free `finish = true`, and the
  prompt does not know the configured iteration limit. A config-only value of
  two therefore cannot guarantee two passes or tell the model how to use them.
- Bounded correction: add `workspace.min_iterations` with default one and require
  `1 <= min_iterations <= max_iterations`. Before the minimum, defer a tool-free
  finish and record it. Include the current pass and required pass count in the
  Workspace prompt. Tell the model to draft on pass one and use later required
  passes to re-read the complete evidence, check every part of the user request,
  correct errors and omissions, and revise rather than repeat. Add no legal rule,
  helper model, review call, or general workflow layer.
- Verification: one regression must prove that an early finish produces a later
  required call and that the later prompt contains the first draft and two-pass
  guidance. Run focused Workspace tests, the full Python suite, the frontend
  build, and the literal browser result.
- Implementation result: `WorkspaceSettings` now accepts `min_iterations` with
  default one and validates it against `max_iterations`. The host records
  `workspace_finish_deferred_min_iterations` and continues when finish arrives
  too early. Normal prompts receive the current and minimum pass numbers and
  explain distinct drafting and revision work. Existing default behavior is
  unchanged when the field is absent.
- Automated verification: the new regression proves that a first-pass finish is
  deferred, the second prompt contains the first draft and guided evidence
  check, exactly two normal calls occur, and no review runs. All 23 focused
  Workspace/provenance tests and all 91 root tests pass. Python compilation,
  whitespace validation, and the frontend production build pass.
- Live condition: exactly three sequential paired trials with the same question,
  two CFPB sources, provider, model, effort, core and judge prompts, and research
  settings as the one-call group. Freeze `full_context`, `min_iterations = 2`,
  `max_iterations = 2`, and `review_on_finish = false` in each run only.
- Analysis: report first-to-second draft changes, repeated versus substantive
  revision, finish deferrals, legal-quality profiles, paired scores, calls,
  tokens, latency, and comparison with the three one-call trials.
- Stop after three evaluated trials and analysis. Do not promote Workspace,
  change legal policy, save the temporary condition, or run another variant
  without new user direction.
- Trial 1 `47b123d8c4a04ddc8e1ada7cd2afc4e7`: Raw `90.05`, Workspace
  `95.40`, difference `+5.35`. Workspace used two calls, 27,171 tokens, and
  15.987 seconds. Both calls received the same two complete starting sources.
  The second pass made a substantive rewrite. A separate blinded draft
  comparison scored it `1.75` points above the first draft, while noting that
  two legal precision problems remained.
- Trial 2 `67d50390816d4b90b62cca960862088f`: Raw `90.95`, Workspace
  `91.05`, difference `+0.10`. The first pass requested two searches. One
  result was a 3.4 MB Federal Register text file, so the second full-context
  prompt expanded from 51,003 to 3,458,745 source characters. Workspace used
  721,957 tokens and 91.963 seconds. The second pass repeated its 6,580-character
  draft and the two search requests exactly; duplicate handling stopped new
  loads, and the host published the unchanged draft at the iteration bound.
- Trial 3 `87b96a9769ee47538e50d53df9198022`: Raw `91.35`, Workspace
  `94.25`, difference `+2.90`. Workspace used two calls, 29,225 tokens, and
  20.865 seconds. The second pass made mainly typography changes. A separate
  blinded draft comparison scored both drafts `91.70`.
- Three-trial result: Workspace scores `95.40 / 91.05 / 94.25`, mean `93.57`;
  Raw scores `90.05 / 90.95 / 91.35`, mean `90.78`. Same-run differences are
  `+5.35 / +0.10 / +2.90`, mean `+2.78`; Workspace won all three.
- Resources: Workspace averaged two calls, 259,451 tokens, and 42.938 seconds.
  The research outlier distorts those means. Medians were 29,225 tokens and
  20.865 seconds; the two clean trials averaged 28,198 tokens and 18.426
  seconds.
- One-call comparison: guided two-pass Workspace scored `3.08` points higher
  than the one-call mean and improved the paired difference by `2.28` points.
  Its median token use was `2.41x` and median latency was `2.69x` the one-call
  condition. This batch result does not prove that the extra pass caused all of
  the gain because Raw also varied between batches.
- Prior-loop comparison: the guided two-pass Workspace mean of `93.57` was only
  `0.23` above the prior variable-loop-plus-review mean of `93.33`. The new
  instructions caused visible draft changes in two of three runs, but only one
  change improved the direct draft score.
- Interpretation: the user's implementation concern was valid. The old setting
  did not guarantee two calls and did not assign the calls distinct jobs. The
  correction fixes both defects and improves the batch result, but more model
  time alone is not reliable. The run also exposes a separate composition
  hazard: `full_context` automatically places every discovered source in the
  next prompt without a size bound. Do not add more calls until that context
  path is isolated or bounded.
- Browser verification: Run History shows setup `3c172b2d60b6` with three
  trials at `90.78 / 93.57 / +2.78`. The browser console has no errors.

### Authorized research-disabled guided two-pass replication

- On 2026-08-15, the user authorized three repetitions of the recommended
  isolation test. Each run froze `full_context`, `min_iterations = 2`,
  `max_iterations = 2`, `review_on_finish = false`, and
  `research.transports = []`. The question, model, prompts, and two source
  hashes remained matched.
- Trial 1 `a9eab71e264c4fd189424eda2f828206`: Raw `88.20`, Workspace
  `92.30`, difference `+4.10`. Workspace used two calls, 26,580 tokens, and
  21.574 seconds. The second pass rewrote the answer and corrected the material
  claim that a counteroffer must remain open for 90 days. A separate blinded
  draft comparison scored the first draft `80.80` and second draft `89.10`, an
  `+8.30` improvement. The final draft still used the misleading phrase
  “90-day acceptance window” in one practical step.
- Trial 2 `be8a891839c647279fa4d2bfd39d2d41`: Raw `88.65`, Workspace
  `93.75`, difference `+5.10`. Workspace used two calls, 25,339 tokens, and
  11.061 seconds. The only second-pass change corrected the malformed heading
  `Dual-cep sources` to `Dual-source data`.
- Trial 3 `2837e9171e8a466a9683b5cf0f51b1bc`: Raw `91.75`, Workspace
  `94.85`, difference `+3.10`. Workspace used two calls, 26,960 tokens, and
  14.365 seconds. The second draft was byte-for-byte identical to the first.
- Three-trial quality: Raw averaged `89.53`; Workspace averaged `93.63`; the
  mean paired difference was `+4.10`. Workspace won all three. Mean Workspace
  dimensions were `93.67 / 94.00 / 93.33 / 94.67 / 91.67` for accuracy,
  coverage, usefulness, support, and communication.
- Resources: Workspace averaged two calls, 26,293 tokens, and 15.667 seconds.
  Raw averaged one call, 11,718 tokens, and 9.083 seconds. Workspace used
  `2.24x` Raw tokens and `1.72x` Raw latency. No provider cost was reported.
- Research-enabled comparison: the research-disabled Workspace mean of `93.63`
  is effectively the same as the prior guided mean of `93.57`. Disabling
  research removed the 721,957-token outlier and reduced mean Workspace tokens
  by 89.9%, but it did not increase useful revision frequency: both groups had
  one substantive revision among three second passes.
- Interpretation: the unbounded discovered-source path caused the resource and
  context failure, but it does not explain why most second passes do little.
  The two-pass instruction can cause a valuable correction, as Trial 1 proves,
  but the weak model does not reliably use the extra pass. Two of three final
  scores mostly reflect the quality of the first draft rather than revision.
- Run History detail: Trial 1 used identical parsed settings but harmless blank
  lines in its temporary TOML changed the literal Harness hash. History therefore
  shows it as singleton setup `e02a186ccee5`; Trials 2 and 3 appear under setup
  `1d6ca6faa188` at `90.20 / 94.30 / +4.10`. Source hashes and parsed treatment
  settings are identical across all three. The browser console has no errors.
- Stop rule satisfied: do not run another condition, save the temporary Harness,
  or promote Workspace without new user direction and lawyer review.

- `model-owned-workspace.handoff-plan.md`;
- `model-owned-workspace.handoff-progress.md`;
- `model-owned-workspace.handoff-prompt.md`.

This checkpoint did not authorize commits, pushes, deployment, or the six-run
judged quality study. Those actions have not occurred.

### Workspace implementation launch baseline

- Fresh pre-edit status preserved these user-owned paths: `contextmap.md`,
  `current.md`, `decisions.md`, the three Librarian handoff files,
  `plugins/librarian/`, and the three new workspace handoff files.
- `uv run pytest -q` reports `63 passed in 3.36s`.
- `npm --prefix web run build` succeeds with Vite `8.2.1` and 17 transformed
  modules.
- `config/harness.toml` has no diff and SHA-256
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- The serial `terra_workspace_core` fail-first contract block used
  `gpt-5.6-terra` at Medium effort and is complete.
- Serial Block 0 evidence: the expected collection failure named the missing
  public `history_text`; after implementation, the new workspace plus existing
  Memory checks report `7 passed in 0.09s`, compilation succeeds, and whitespace
  validation is clean. The planned public workspace API was accepted without a
  signature change.

## Execution Checkpoint

- Candidate identity: `builtin:workspace`, valid only as the sole Staged flow
  stage and currently enabled in the saved experimental Harness.
- Model-owned behavior: Memory/search/fetch requests, exact pin/unpin choices,
  the full persistent draft, and finish.
- Host-owned mechanics: immutable source/history storage, exact offset
  resolution, pin bounds, existing tool execution, same-model routing,
  cancellation/timeout handling, append-only tracing, and publication of the
  latest non-empty draft.
- Final review: at most one tool-free call to the same selected model after the
  first valid finish request. It edits the same draft.
- Degraded behavior: timeout, cancellation, parse, tool, or review failure keeps
  the latest draft. The existing same-model best-effort Answer path is used only
  when no draft exists and is traced as a fallback.
- Required routes: all implementation and correction workers are
  `gpt-5.6-terra` at Medium effort. The combined reviewer is
  `gpt-5.6-sol` at High effort, read-only, and sends defects to the original
  Terra owners. OpenCode Zen, Luna, and silent substitutions are prohibited.
- Planned ownership: a serial Terra core contract block, then parallel Terra
  runtime and observability blocks, followed by combined checks, read-only Sol
  review, owner-specific corrections, and material re-review.
- Technical acceptance: focused and full tests, Python compile, frontend build,
  unchanged default-Harness hash, combined review, and one non-evaluated literal
  browser run with an exact pin, persistent draft, finish, and same-model review.
- Quality gate after separate authorization: three alternating matched
  control/workspace pairs. Technical readiness alone cannot promote or
  default-enable the candidate.

### Completed Librarian context

- Authorization: the user's 2026-08-14 approval of Librarian, Regulation B plus
  FCRA scope, and request for a one-shot multi-agent execution prompt. The user
  started that prompt in this task, which explicitly authorizes implementation
  of this bounded checkpoint.
- Approved plan: `librarian.handoff-plan.md`.
- Resume state: `librarian.handoff-progress.md`.
- Paste-ready execution prompt: `librarian.handoff-prompt.md`.
- Component boundary: Librarian is an existing-slot `research_transport` that
  searches a local authority/issue catalog and returns official URLs. The host
  fetches selected sources. `full_context`, `lexical_tools`, and optional
  semantic retrieval operate only after those documents enter the run's source
  store.
- Required behavior: local search is deterministic and fast; unsupported
  questions return an honest empty result; search/plugin/fetch failure never
  suppresses a best-effort Answer.
- Planned scope: 17 official-source authority records and nine unreviewed
  routing cards covering the Regulation B/FCRA consumer-credit-decision overlap.
- Planned routing: Sol Medium coordinator; two parallel Terra High implementers
  with disjoint catalog/runtime ownership; a Terra High source verifier and a
  separate Sol High combined reviewer. Only Terra or Sol at medium/high effort
  may act as implementation agents; Luna and other worker models are excluded.
- Default state: Librarian remains disabled in the checked-in Harness after
  implementation. Readiness is not promotion.
- Exact payoff moment: one consumer-lending question that implicates Regulation
  B and the FCRA produces a Staged trace with local `plugin:librarian` search,
  an official source fetch when the site is available, and a non-empty final
  answer even if later search or fetch work fails.
- Exit checks: the plugin-local contract passes; all 17 official-source records
  and nine unreviewed routing cards pass structural and live source checks; the
  real host returns bounded zero-external-call hits; latency is measured; root
  tests and the web build pass; a literal browser run records Librarian use and
  non-empty Raw and Staged answers; and `config/harness.toml` keeps its original
  bytes and has no Librarian reference.
- Execution baseline captured before plugin edits: branch
  `codex/record-reliability-checkpoints`; pre-existing user-owned changes are
  `current.md`, `decisions.md`, `librarian.handoff-plan.md`, and
  `librarian.handoff-prompt.md`; `git diff -- config/harness.toml` is empty;
  its SHA-256 is
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`;
  `uv run pytest -q` reports 63 passing tests; and
  `npm --prefix web run build` succeeds.
- Fail-first contract evidence: the repository-root form of the plugin command
  collected root tests because Pytest kept the root working directory; that
  known command-shape issue was corrected by running from `plugins/librarian`.
  The corrected plugin-local run failed during collection only with
  `ModuleNotFoundError: No module named 'librarian'`, which proves the contract
  precedes the missing runtime and data implementation.
- Parallel implementation evidence: Terra High workers stayed within disjoint
  ownership. `terra-legal` delivered 17 authority records, nine issue cards,
  and source notes; all 17 fixed official URLs returned HTTP 200, with GovInfo
  records labeled as the 2024 published edition rather than current.
  `terra-runtime` delivered the standard-library catalog validator, deterministic
  ranker, and one-line JSON protocol. The coordinator corrected one test-only
  temporary-directory setup defect. Structural validation passes and the full
  plugin-local suite reports 22 passing tests.
- Integration readiness evidence: the plugin-local environment is locked and
  synced; 22 focused tests pass; the real `PluginCatalog` → `CommandPlugin` →
  `PluginSearchTransport` path returns five bounded official hits with
  `external_calls = 0`; and valid and invalid entrypoint requests each emit one
  JSON line with no standard-error output. Twenty in-process searches measured
  0.711 ms median and 0.943 ms p95. Ten fresh-process searches measured 39.356
  ms median and 42.000 ms p95. The manifest is now ready and compatible with
  protocol 1 and host contract 1. The Harness SHA-256 remains unchanged and it
  contains no Librarian reference.
- Independent verification evidence: Terra High loaded all 17 fixed URLs
  through the real `DirectSourceLoader` with no retry or mismatch and extracted
  278,641 total characters. Sol High found two material ranking gaps, which the
  coordinator reproduced: a plain request to pull a credit report omitted
  `fcra-1681b` from five results and ranked `fcra-1681m` first; plain lower-offer
  rejection and neural-network explanation paraphrases returned honest but
  incorrect empty results. These findings require bounded catalog and scoring
  corrections before acceptance.
- Correction evidence: fail-first paraphrase regressions reported 2 failures and
  22 passes. The legal worker added only three neutral issue phrases. The runtime
  worker made term-only issue activation require one non-generic routing term.
  The full focused suite now reports 24 passing tests, and direct probes return
  the required authorities. The Sol High focused re-review accepted the high
  finding correction with no remaining material finding.
- Full automated verification: 24 Librarian tests and 63 root tests pass;
  compilation of `src` and Librarian succeeds; the Vite production build and
  `git diff --check` pass. The corrected final probe returns five official hits
  with zero external calls. Final latency is 0.767 ms in-process median, 1.177
  ms in-process p95, 42.573 ms fresh-process median, and 44.374 ms fresh-process
  p95. The changed-path audit contains only the four starting user-owned files,
  `librarian.handoff-progress.md`, and `plugins/librarian/`.
- Literal browser acceptance: `uv run altbench` found the same workspace's
  already-running loopback server on port 8765, so the verified existing process
  was used. Run `a12e6a97b23d40c7a3780180325a716e` froze
  `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, full-context Memory,
  the unsaved Librarian-first fallback transport, and no starting sources. The
  initial turn produced non-empty Raw and Staged answers but no search. The one
  allowed follow-up caused one `plugin:librarian` search with five bounded hits
  and `external_calls = 0`, then loaded official 15 U.S.C. § 1681m from GovInfo.
  The trace records the requested URL, final 2024-edition URL, SHA-256, and the
  loaded source in later Research and Answer context. Raw has no search event;
  all four answer artifacts are non-empty; there is no stage error; the browser
  console is clean; and the Harness file keeps its original SHA-256. This is
  technical acceptance only and is not evidence of legal-quality improvement.
- First evaluated Librarian run: run `16e004e31daa44d3abc839e46bfa5c1f`
  used the same weak model, full-context Memory, no starting sources, and an
  unsaved Librarian-first fallback setting. Research issued three Librarian
  queries, each returned five bounded official hits with `external_calls = 0`,
  and the host loaded CFPB Regulation B sections 1002.9 and 1002.2 plus official
  GovInfo 15 U.S.C. 1681m text. There were no run, plugin, search, source, or
  stage errors. The blinded judge scored Raw `68.85` and Staged `91.0`, a
  `+22.15` Staged difference. Staged used four calls, 17.357 seconds, and 43,631
  tokens versus Raw's one call, 5.811 seconds, and 1,506 tokens; provider cost
  was not reported. This is promising whole-harness evidence, not a Librarian-
  only causal estimate, because Raw and Staged differ in more than Librarian.
  The checked-in Harness remains unchanged at its original SHA-256.
- Matched Librarian-off control: run `e0393924d9624ed38bc0ce90812fdf9d`
  held the question, no-source input, provider, model, effort, prompts, Memory,
  stages, note handoff, selection policy, and all research limits constant. Its
  sole treatment change was removal of `plugin:librarian` and its settings from
  the research configuration. The blinded judge scored Raw `62.25` and Staged
  `58.05`, a `-4.20` Staged difference. Against the Librarian run, Staged quality
  was `32.95` points lower and the run-level Staged-minus-Raw difference was
  `26.35` points lower. The control's Staged dimension scores were
  `56/56/64/43/80`, versus Librarian's `92/86/93/94/92`.
- Matched retrieval and efficiency evidence: Librarian returned five hits for
  each of three queries, loaded exact CFPB sections 1002.9 and 1002.2 plus
  GovInfo 15 U.S.C. 1681m, made zero external search calls, and spent 0.277
  seconds in search. The built-in control made six external search calls, had
  one empty query, spent 5.307 seconds in search, and loaded a tangential CFPB
  dispute circular plus a consumer prequalification explainer. Librarian Staged
  used four calls and 17.357 seconds versus five calls and 30.994 seconds for
  control, but used 43,631 tokens versus 26,382. Provider cost was not reported.
  The control omitted the 90-day counteroffer rule, complete FCRA score fields,
  and several Regulation B notice elements. The exact-source route plausibly
  explains the large source-support and coverage gains.
- Matched-pair limit and consequence: both runs were clean, but the raw scores
  differed by `6.60` points and the candidate generated different search-query
  wording. This shows material sampling variance. One pair supports continued
  Librarian testing but not promotion or a causal effect size. Librarian remains
  disabled by default.
- Raw-score comparability audit: the recent Raw scores are valid for their own
  no-source runs but are not comparable with the repaired historical Raw
  baseline. The repaired 15-run batch used the older Regulation B-only starter
  matter and gave Raw both complete CFPB sources in a roughly 52,150-character
  final input; its Raw mean was `89.89`, with a range of `80.55` to `94.50`.
  The Librarian pair used a harder Regulation B plus FCRA matter with no
  starting sources; Raw received only 776 characters and 403 input tokens in
  the Librarian run. The provider, model, effort, core-prompt hash, judge-prompt
  hash, and Raw answer schema were unchanged. Both recent judge inputs contain
  the exact saved answers, the blind mappings are correct, and the weighted
  Raw totals recompute exactly to `68.85` and `62.25`. Treat the low scores as
  an expected effect of the changed benchmark plus sampling variance, not as a
  demonstrated execution or score-ledger defect. Do not use historical Raw as
  a sentinel for this no-source condition.
- Operator-supplied external review of the same frozen Staged answer graded it
  `B+ / 87`, compared with the blinded judge's `91.0`. The review confirmed the
  strong Regulation B analysis and identified four corrections: say `within 90
  days`; qualify FCRA treatment of a smaller-loan counteroffer based on whether
  it becomes adverse action; make score disclosures conditional on use of a
  numerical score; and avoid stating an exact `at the time` FCRA clock. It also
  separates ECOA principal reasons from FCRA score factors. The corrections are
  supported by current CFPB § 1002.9 and official U.S. Code text. The review is
  stored as the run's operator note. The reviewer is not identified, so this is
  external review evidence, not verified lawyer review. The frozen answer and
  evaluation artifacts remain unchanged.
- Architecture diagnosis from the external review: the Analyze stage asserted
  an exact FCRA `at the time` rule before any authority was loaded. The second
  Research call preserved that assertion, an unqualified score-disclosure rule,
  and categorical smaller-offer treatment even though loaded § 1681m did not
  support all three. Because `carry_stage_notes = true`, the final Answer prompt
  placed those model-written notes before the source text. This is a concrete
  unverified-note amplification path. Separately, Librarian returned § 1681a as
  the fourth hit for the FCRA query, but `first_fetchable` loaded only the first
  successful hit, § 1681m; the catalog contains no § 1681g record for the
  incorporated score fields. The final Answer message contained 90,051
  characters and 19,543 input tokens because `full_context` intentionally
  ignores the configured bounded-assembler fields. That is a cost and attention
  risk, but this run does not prove it caused the errors. Finally, the blinded
  judge identified the same material errors yet awarded legal accuracy `92`;
  `prompts/judge.md` has dimension definitions but no severity anchors. Before
  adding a new service or legal compiler, test the existing no-note condition,
  linked-authority selection, and judge calibration as separate bounded
  ablations.
- Planning verification: `uv run pytest -q` reports 63 passing tests;
  `npm --prefix web run build` succeeds; `git diff --check` is clean; and the
  checked-in Harness SHA-256 remains
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- The prior repaired 15-run matched plugin experiment remains complete. Its
  evidence below is historical context for Librarian, not the active goal.
- Original Harness configuration SHA-256: `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- Original working-tree changes: preserved after Block 0 preflight; see the progress file summary.
- Completed: the reviewed HTML scoping, lexical diversity, browser-search parser/transport, and default-model defects have fail-then-pass regressions and direct live probes.
- Accepted live proof: run `7ad5b44b613f48598ef0e9ad025d99cd` used `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`; Raw and Staged both returned answers, Evaluate became enabled, and the trace contains no stage, plugin, memory, source, or search error.
- OpenCode Zen is superseded as the default by the user's 2026-08-14 direction. Do not use it.
- Completed replacement matrix: 15 evaluated runs, three each for built-in control, browser search, semantic retrieval, cross-encoder reranking, and refinement. All included runs contain both answers, clean plugin results, exact blinded judge inputs, cleaned Regulation B starting sources, and complete judgments.
- Included mean Raw/Staged scores: control `87.95/80.47`; browser `88.40/74.62`; semantic `92.65/72.90`; reranker `90.62/64.13`; refinement `89.83/77.00`. Overall Raw/Staged is `89.89/73.82`; Staged won 2 of 15 trials.
- Excluded attempts: `994f44a3...`, `fd0bf70e...`, `b7f5aff8...`, `1e87404d...`, and `bb49219e...` had HTTP 429 candidate-call failures during unsafe five-way parallel execution. `c7875e49...` had a rejected malformed `memory_operations` value. None is part of the 15-run score set.
- Interpretive limits: 14 of 15 included runs reached the configured three-call Analyze or Research iteration bound but still produced a final answer. Browser search was enabled in all three browser trials but the candidate called it in only one. These are treatment behaviors and diagnostics, not arm failures, but they limit claims about plugin value.
- Post-run causal audit: Raw's final Answer input was a constant `52,150` characters containing both complete sources. Staged final Answer inputs averaged `35,780` characters and were mainly model-written stage notes, accumulated source-slice observations, and bounded active context. The correct 90-day rule appeared in all 15 Staged Answer inputs but only 7 final answers; a right-to-request-reasons reference appeared in all 15 inputs but only 6 answers. The 60-day request window appeared in only 5 Staged Answer inputs, compared with every Raw input. Federal-agency content appeared in 11 Staged inputs and 6 answers; creditor-name/address content appeared in 9 inputs and 5 answers. This proves both selective-context coverage loss and interstage/final-answer loss.
- Final-answer completeness audit: Raw answers averaged `917` words; Staged answers averaged `617`, including one clean 87-word reranker output. Staged score and answer length were strongly associated in this small batch (`r=0.846`, or `0.634` after removing the 87-word outlier); this is descriptive, not causal proof. The repeated judge deductions match the concrete rules that were absent or dropped.
- Contract mismatch found: all 16 Staged Answer calls across the 15 trials exposed both `answer` and `memory_operations`, although the accepted answer-output decision says the final Answer schema exposes only `answer`. Fourteen runs returned no Answer-stage memory work; one run requested memory and then produced a longer final answer. The mismatch is real, but this batch does not show that it caused the broad score loss.

## Work Queue

### Now

- Preserve the Wave 1C failed-setup result at
  `experiments/fcra-wave-1c-combined-vall-v1/`.
- Do not make Wave 1C model calls or start routing from either failed Wave 1B
  package.

### Next

1. If authorized, run a fresh Wave 1B question-first forward test with ready
   public facts for all three issue families.
2. Require both validators and independent source-grounded review to pass.
3. Only then create a new Wave 1C setup version and freeze its answer schedule.

### Later

#### Workspace Additions

- Add issue-specific drafts only if one shared draft becomes too large.
- Add pin ranking or automatic eviction only if the model repeatedly exceeds
  the pin limit.
- Add claim graphs or legal-rule schemas only if exact pins and plain drafts
  cannot support a real matter.
- Add automatic completeness checks only if same-model final review repeatedly
  misses findings that the model pinned.
- Test multi-model review only as a visible, separately measured ablation.
- Add workspace editing controls only if lawyers need to inspect or change state
  during a run.
- Integrate the refinement plugin only after the base workspace proves useful.
- Test an RLM-lite Memory candidate only when a frozen multi-document matter no
  longer fits direct context or makes full-context delivery materially wasteful:
  keep the corpus read-only outside the prompt, expose bounded list, search,
  read, batch-analysis, and combine operations, use the run's selected model for
  every call, preserve exact source ranges, and compare quality, source recall,
  calls, tokens, latency, and maintenance against `full_context` and
  `lexical_tools` before considering arbitrary code or recursion.

- Add clickable named configuration presets that fill a valid Harness setup so
  the operator can build common harness conditions without typing TOML.
- Add an all-pairs setup matrix, saved comparisons, or named experiment labels
  only if the current two-group comparison and notes become insufficient.
- Add Run History charts, statistical claims, arbitrary grouping, saved
  filters, a database, a background indexer, automatic winner selection, or
  permanent deletion only after observed ledger use justifies them.
- Test disabling note generation only after the existing carried-versus-
  withheld context ablation no longer answers the question.
- Test temperature, seed, maximum-output-token, and other sampling controls only
  as a separate provider-variance experiment.
- Keep critique/refinement, browser search, semantic retrieval, cross-encoder
  reranking, and Word ingestion disabled pending replay and lawyer review.
  Text-based PDF ingestion is now enabled by explicit user direction.
- Add organization-specific output templates only after lawyer feedback finds a
  repeated presentation need.
- Add broader per-run cost and duration budgets only if the existing bounds
  prove insufficient.
- Add OCR or image parsing only when a selected source cannot be extracted as
  ordinary PDF or Word text.
- Add broad general-web search only if URL selection plus `official_federal`
  repeatedly misses material authority.

### Blocked

- The default Harness state is unresolved. The current working tree enables
  `builtin:workspace` with `lexical_tools`, while `README.md` and the accepted
  Workspace decision require the candidate to remain disabled by default.
  User direction is required before changing `config/harness.toml`.
- No environment, dependency, test, or compilation blocker is known.

## Completed Baseline Checklist

- [x] Select the first workflow shape: a simulated product-person question becomes a lawyer-facing issue and resolution analysis.
- [x] Select the specific product scenario, Regulation B question, and two initial CFPB sources.
- [x] Allow bounded discovery of additional authority when the supplied sources expose a material legal gap.
- [x] Select the provider strategy: reuse PlayMaker's existing provider adapters behind one shared AltBench workflow.
- [x] Select the search boundary: official-source discovery and retrieval must be shared across providers rather than supplied by a provider-native search tool.
- [x] Require provider, model, and supported effort selection in the first demo, with every PlayMaker provider available for testing.
- [x] Replace the broken OpenCode Zen preset with `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, while retaining model and effort selection for every run.
- [x] Confirm the first harness ablation: run a raw single call and the staged AltBench harness concurrently from the same starting snapshot.
- [x] Select the evaluators: ChatGPT `gpt-5.6-sol` at medium effort with live web research, plus the user's separate human legal evaluation.
- [x] Blind the automated judge to arm identity using randomized neutral candidate labels.
- [x] Reject automatic single-error failure in favor of a multidimensional evaluation profile.
- [x] Make legal accuracy the highest-weighted rubric dimension without making it a pass/fail gate.
- [x] Make material issue coverage the second-highest-weighted rubric dimension, distinct from legal accuracy.
- [x] Make practical usefulness and actionability the third-highest-weighted rubric dimension.
- [x] Make source support and traceability the fourth-highest-weighted rubric dimension.
- [x] Require a lossless append-only trace of every observable benchmark event and artifact needed for debugging, with secrets redacted.
- [x] Make communication quality the fifth and final legal-work quality dimension.
- [x] Make candidate behavior and judge criteria configurable through versioned prompt templates rather than hardcoded legal checks.
- [x] Use Markdown as the editable prompt-template format.
- [x] Include a built-in Markdown prompt editor in AltBench's first demo.
- [x] Set initial quality weights to 30% accuracy, 25% coverage, 20% actionability, 15% source support, and 10% communication.
- [x] Target in-house product counsel advising a U.S. consumer-lending product team.
- [x] Keep the first output chat-native and model-shaped; defer fixed work-product templates to later prompt configuration.
- [x] Render the first condition's candidate response directly, without a post-processing model call or format rewrite.
- [x] Allow user-directed follow-up messages in the same chat, including requests to reformat the prior answer.
- [x] Score the initial response and each evaluated follow-up separately, showing quality and resource deltas for each new response.
- [x] Run the Sol judge only when the user clicks Evaluate; never judge chat turns automatically.
- [x] Let the user select each run's starting evidence sources rather than hardcoding an official-source-only packet.
- [x] Support pasted URLs plus local `.txt` and `.md` files in the first source picker.
- [x] Select user-supplied URLs plus ordinary page fetching as the primary research path, with `official_federal` as the only default discovery transport and no broad-search fallback.
- [x] Let the staged arm automatically add any successfully loaded discovered source to its own active context, with visible provenance and no approval pause.
- [x] Show the raw and staged conversations in parallel as two labeled chat panels with isolated histories.
- [x] Broadcast every follow-up message verbatim to both Raw and Staged, preserving separate arm histories.
- [x] Preserve each arm's original capabilities on follow-ups: Raw remains one model-only call; Staged may research and make multiple calls again.
- [x] Make one Evaluate action freeze and score both Raw and Staged responses from the same turn together.
- [x] Define arm failure only as producing no final answer; tool and research failures remain logged diagnostics when an answer is still returned.
- [x] Permit partial evaluation when only one arm returns a final answer: score that answer and record the other arm as no-answer without fabricating a quality score.
- [x] Prefill the Regulation B question and two CFPB URLs as an editable, removable starter with a Clear action for testing another question.
- [x] Limit Clear to the question and selected sources; preserve provider, model, effort, and prompt settings.
- [x] Select a terminal-started local web app opened in the browser; defer desktop packaging and deployment.
- [x] Select React, TypeScript, and Vite for the browser interface while excluding DeepBench's Tauri/native-app layer.
- [x] Use one `altbench` command to start the Python backend and Vite frontend and open the browser.
- [x] Make rearrangeable modular composition a primary architecture constraint, using narrow stage contracts and explicit ordering without a plugin framework.
- [x] Configure stage order in a simple file, edited through a Harness tab in the same lightweight editor used for Markdown prompts; do not build visual stage-order controls.
- [x] Use TOML for harness composition and settings, with an understandable prefilled example and plain-language validation; keep prompts in Markdown.
- [x] Answer five final planning questions sequentially, then produce the first implementation checkpoint plan for approval.
- [x] Use the same frozen core legal-assistant instructions for Raw and Staged final answers; isolate the harness difference to Staged's extra configured stages, research, and resulting context.
- [x] Use Analyze → Research → Answer as the initial Staged flow, with Memory/Context as a separate replaceable supporting module used by every stage.
- [x] Use external full-fidelity sources/history plus a compact index and narrow list/search/read operations as the first Memory strategy; omit automatic summaries, embeddings, and Python execution.
- [x] Make Memory/Context a TOML-selected experimental strategy behind a narrow swappable contract, with strategy behavior and resource use frozen and logged per run.
- [x] Ship `full_context` and `lexical_tools` as the two selectable first-demo Memory strategies. That baseline is now frozen; named semantic/vector, reranking, and graph candidates may proceed as disabled rapid experiments before a demonstrated miss.
- [x] Allow the staged arm multiple candidate-model and research/tool turns before its direct final response.
- [x] Let the staged arm decide for itself when research is sufficient; add a normal cap only after observed excessive duration, cost, or repetition.
- [x] Turn that task into a literal user-to-work-product demo script with a small multidimensional rubric.
- [x] Decide the minimum context sources the demo needs and whether direct bounded retrieval is sufficient.
- [x] Select the smallest runtime and interface that can run the script.
- [x] Write the dependency-safe implementation plan and a paste-ready prompt for a fresh implementation context.

## Active Assumptions

| Assumption | Basis | Confidence | Invalidating evidence |
|---|---|---:|---|
| A small scaffold can make even a weak model materially useful for product-legal work without a compiled rule representation. | User's clarified AltBench hypothesis. | medium | Weak models repeatedly miss material law or cannot produce usable resolution paths despite focused context and bounded research. |
| Sequential clarification will reduce context noise and user burden compared with collecting every fact up front. | User direction. | medium | The benchmark requires parallel fact comparison, or repeated questioning is slower or more confusing for the lawyer. |
| The first proof may need only bounded direct retrieval, not GraphRAG or a graph database. | DeepBench itself begins evidence retrieval with bounded scanning, and AltBench's intended corpus is not yet large. | medium | The benchmark cannot reliably recover connected authorities or the relevant source passages with direct search. |
| A small model-directed research/tool loop is sufficient for the staged arm. | The user requires research and multiple calls but continues to prioritize minimal resources. | medium | The staged arm cannot recover needed authority before the coarse emergency timeout, or its iterative calls add cost without useful quality gains. |
| The fairest first research path is user-selected starting evidence plus one shared, provider-neutral direct search/fetch transport when Staged identifies a material authority gap. | Model comparison is part of the thesis, so provider-native search would change more than the model. | medium | A provider-neutral discovery mechanism costs more than it contributes, or cannot recover the benchmark's known adjacent authority. |
| The staged model should choose its next research action and when it has enough evidence, with operator cancellation and only a coarse emergency timeout. | The user selected model-directed stopping and deferred a tuned normal cap until recorded runs justify one. | medium | A fixed call sequence proves equally effective, cheaper, and easier to inspect, or unconstrained runs repeatedly become excessive. |
| PlayMaker's provider boundary can be reused without its compiler, slot orchestration, model catalog, or consensus workflow. | Its adapters implement the small `ModelProvider.structured(messages, schema)` protocol. | high | Importing the package pulls in material runtime coupling or prevents independent provider selection. |
| Provider/model/effort selection can remain a thin operator control rather than become automatic routing. | The user requires these settings in the first demo; PlayMaker already exposes provider catalogs and effort choices. | high | The provider APIs require materially different workflows rather than small capability-aware adapter behavior. |
| Harness design, more than model choice alone, may determine whether a weak model can perform useful legal work. | User hypothesis; Prime Agent, RLM, Continual Harness, and PRO-LONG report substantial harness-dependent performance differences in other domains. | medium | Controlled AltBench runs show little or negative improvement from the staged harness after accounting for cost and variance. |
| A lossless append-only run record plus selectable `full_context` and bounded lexical context is a better first memory experiment than summaries, embeddings, or a graph. | PRO-LONG's programmatic-memory results and AltBench's need for cheap, inspectable comparisons. | medium | The first legal benchmark needs semantic retrieval over enough material that direct source handles and text search fail. |
| Automatic harness self-modification is unsafe and unnecessary for the first proof. | Prime Agent and Continual Harness target long autonomous runs and document capability floors, schema fragility, feedback blindness, and reward-hacking behavior. | high | Repeated human-reviewed benchmark failures identify a narrow, auditable refinement action that cannot be tested manually. |
| Concurrent ablation arms can reduce elapsed test time without weakening the comparison if their histories are isolated and their starting snapshot is identical. | User direction and standard controlled-experiment logic. | high | Provider-side contention or shared mutable state measurably changes one arm's result. |
| A web-enabled strong-model judge can provide a useful repeatable screen, but cannot replace the user's legal judgment. | User selected both automated and human evaluation. | high | Judge scores are unstable, arm-label sensitive, or materially disagree with the user's legal review. |
| Blinding and randomized candidate order reduce preference bias without requiring a judging framework. | User approval; the comparison has only two arms. | high | Repeated reverse-order trials show no meaningful order or label effects, making the mechanism unnecessary. |
| A score vector with explicit error findings will be more informative than a single pass/fail gate for early harness experiments. | User direction; AltBench is trying to learn which harness mechanisms help. | high | The rubric obscures a dangerous error or becomes too complicated for consistent human and automated scoring. |

## Verified Evidence

- Retrieval-reliability planning preflight confirms that `div#content__main` contains the CFPB regulation body after a large main-page sidebar; the current visible-text parser flattens both. The current semantic plugin takes about 30 seconds for 64–84 chunks but about 15 seconds for 32 chunks; its present global cap can starve later sources, so the plan requires round-robin source coverage. Playwright page navigation to Brave receives a CAPTCHA, while Playwright's bounded request context returned server-rendered search HTML; the plan uses request-context retrieval plus local no-JavaScript parsing. Focused root tests report 10 passing, browser-search 5 passing, semantic-retrieval 3 passing, and the Vite build succeeds. Two initially attempted plugin test commands used the wrong working directory and collected root tests without root dependencies; the corrected plugin-local commands pass.

- Audit of the 15 individual plugin trials found that the score batch is not clean promotion or rejection evidence. Built-in `lexical_tools` performs exact contiguous-phrase search, while the model issued multi-term natural-language queries that returned no text; most direct reads began at offset `0` and returned CFPB navigation instead of authority located thousands of characters later. The plugin candidate generator also chose the earliest matching common term and supplied one `0:900` page-header chunk per source. Browser search returned zero usable hits in all seven plugin search operations across its three runs. Semantic retrieval timed out 11 times but returned useful regulation chunks on nine successful calls, explaining its unstable latency and one much stronger Staged result. The reranker received only two header candidates in 18 of 21 calls and therefore could not test reranking over useful evidence. Fourteen of 15 runs hit a stage bound or another traced failure; these trace events were omitted from the History-level diagnostics summary. All exact Raw and Staged answers were present in judge inputs, blinded order varied 9/6, and the official CFPB text supports the judge's main repeated findings. Existing same-model, same-URL `full_context` first-fetchable runs averaged `86.68` Staged, versus `60.75` for this broken lexical control. Do not use the 15-run batch to write off the plugins or staged architecture.

- Research-selection comparison on 2026-08-14: new sequential `first_fetchable` runs `2397b293674c4ef68aeb56bda6ac89b4`, `e89763d4822e43e688d9cdcd14df83a4`, and `5f91b64efbe44011a6920022f1dc9a2d` held the model, prompt hashes, two starting URLs, full-context Memory, official-federal transport, and carried stage notes equal to recent `model_selected` runs `31ba4cc568d2453396ac7f70446a6b4b`, `0f2cab120cf74dcd916a840fd4dcf7f8`, and `b49428f246884a3cb881b8ab2d158e47`. `first_fetchable` averaged Raw/Staged `87.42/86.68` (delta `-0.73`); `model_selected` averaged `91.10/88.32` (delta `-2.78`). The 3.68-point Raw batch shift prevents a clean absolute-score conclusion. Two model-selected resource records contain zeros, and first-fetchable run `2397b293...` reports a 515,076-token Staged outlier, so resource evidence is incomplete.

- The readable Run History comparison passed fail-then-pass and full verification: two expected group-identity `KeyError` failures preceded 9 passing history tests; the full repository reports 57 passing Python tests, successful Python compilation, a successful Vite production build, and clean whitespace validation. Browser acceptance showed newest-first readable summaries, `46b7655fbdeb` versus `519cfb4e5552` as exactly `Carry stage notes: Off → On`, a four-variable warning for a materially different pair, historical **Unknown** values, a disabled third selector, working clear/deselect controls, a visible 3px keyboard focus outline, narrow-table overflow of 1292px inside 561px with `overflow-x: auto`, and no console warnings or errors. All 78 files across the five run directories behind the known pair retained identical SHA-256 hashes.

- Planning preflight for the readable Run History comparison reports 10 passing focused Python tests, a successful Vite production build, and clean whitespace validation. Existing history projects 61 observations into 41 setup groups. Setup `46b7655fbdeb` and setup `519cfb4e5552` share the question, model, local sources, full-context Memory, disabled research, prompts, stages, and plugins; their readable difference is `stage_notes.carry` false versus true, while their derived Harness hashes also differ.

- The Run History fail-first test failed because `altbench.history` did not exist, then 9 projection regressions passed. The combined history, demo-flow, and provenance set reports 12 passing tests. The browser data contracts and full Run History page each pass the Vite production build. The API lifecycle test proves two observations for one run, grouped averages, reversible exclusion, retained notes, revision capture, and parsed UTF-8 CSV.

- Full Run History verification reports 57 passing Python tests, successful Python compilation, a successful Vite production build, and clean whitespace validation. After a backend/frontend restart, existing artifacts reconstructed the known setup at Raw `91.42`, Staged `92.87`, difference `+1.45`; all seven sorts worked in both directions; expanded details contained configuration, UTC timestamps, profiles, rationales, resources, findings, comparison, diagnostics, and annotations; exclusion changed included-only values and default CSV; restore returned the original values and retained the note; CSV parsed as UTF-8; all five recorded run-artifact hashes remained unchanged; public history and CSV omitted full prompt, source, answer, raw-output, and judge-input content; and the browser console was clean.

- The answer-output-integrity checkpoint passed fail-then-pass protocol proof, 35 focused tests, 48 full Python tests, Python compilation, the Vite production build, and `git diff --check`. Sequential browser runs `ddebedcac7504bd3be6c6b6ee78a44e1` (carried) and `f2612d8ddfb9487598e8c49aa1a1c030` (withheld) used the required local sources, full-context Memory, disabled research, and `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`; both arms answered, final schemas omitted notes, intermediate schemas retained notes, exact call output and finish reasons were present, the frozen labels differed, and the browser console was clean.

- The answer-output-integrity planning preflight passes with 31 focused tests, 44 total tests, and a successful Vite production build. Historical trace reproduction reports Staged final `answer`/hidden-`notes` character pairs of `5544/770`, `562/3334`, and `620/2254`; both arms' frozen Answer schemas require `["answer", "notes"]`, and neither arm's `model_call` event preserves `raw_output`.
- Matched run scores were Raw/Staged `87.75/92.25` (`0a1f11b725c24621b601771e4550c00d`), `41.75/31.3` (`b931ded9181b410a95a9b88268bb6f95`), and `91.9/46.1` (`1cd1399ced6c4d348c65712d74e3f5f9`). In the two low Staged runs, the hidden final notes contain much of the material the judge reported absent from the visible response. Those scores are contaminated by final-output routing and cannot establish model or notes quality.
- `answer-output-integrity.handoff-plan.md`, `answer-output-integrity.handoff-progress.md`, and `answer-output-integrity.handoff-prompt.md` separate the mechanics fix from the experiment: final Answer becomes answer-only; intermediate notes remain; `carry_stage_notes` freezes and displays whether later calls receive them; exact model output, finish reason, and reported usage become traceable; and a later three-pair carried-versus-withheld comparison is preregistered.
- Strict browser run `263094fef1cf49f7935a8ab09be5d5d3` used only `samples/regulation-b-1002-2.txt` and `samples/regulation-b-1002-9.txt`, `full_context`, `research.transports = []`, and `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`. Both answer artifacts are non-empty; the frozen source kinds and empty transport checks returned `true`; every staged `memory_prepared.available_operations` check returned `true` for empty tuples; the model-schema memory-field check returned `false`; memory operation/error/rejection count was `0`; and Staged diagnostics were `[]`.
- The capability correction passed its fail-then-pass proof: the new unavailable-capability regression first failed because `_stage_schema()` rejected `memory_operations_enabled`, then all 14 stage-protocol tests passed after implementation. The assembled full-context regression and lexical fixtures pass in the 29-test focused set. Full verification reports 44 passing Python tests, successful `compileall`, a successful Vite production build, and clean `git diff --check`; browser acceptance also passes.
- Implementation preflight on 2026-08-13 passed with 27 focused tests and 42 total tests, plus a successful Vite production build. The preserved run `f3ecd0bc5f754552b4b720639b0689cd` still contains exactly five `memory_operation_error` events. Inspection confirmed the handoff's verified context: empty operations for Raw/`full_context`, list/search/read for lexical Memory, plugin preservation of the base capability tuple, and unconditional exposure localized to `src/altbench/stages.py`.
- The approved handoff in `full-context-capability-fix.handoff-plan.md`, `full-context-capability-fix.handoff-progress.md`, and `full-context-capability-fix.handoff-prompt.md` scopes the correction to `src/altbench/stages.py`, `tests/test_stage_protocol.py`, and `tests/test_research_selection.py`. It reuses `MemoryView.available_operations`, requires fail-then-pass protocol and assembled regressions, and ends with a strict local-file-only full-context browser run whose model schemas omit `memory_operations` and whose Staged diagnostics are empty. Preflight commands currently pass with 27 focused tests, 42 total tests, and a successful frontend production build.
- Full-context runs `5f20491f44164ac091178f3ee5d84ce7` and `f3ecd0bc5f754552b4b720639b0689cd` each prepared both complete starting sources with `available_operations = []`, yet every Staged model schema still required `memory_operations` and every request included the canonical list/search/read example. Both runs recorded five `ValueError: full_context does not expose memory operations` diagnostics; they still produced answers, but required four and six Staged calls respectively. This is a verified shared capability-contract bug, so neither run is a clean full-context quality measurement. Their frozen sources were the two CFPB URLs, not the local sample files.
- Three matched strict file-only lexical runs used only `samples/regulation-b-1002-2.txt` and `samples/regulation-b-1002-9.txt`, with `search_transports = []`, `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, and the same benchmark question. Judged aggregate scores were Raw/Staged `90.95/59.75` (`81922a8945384eb395ff2c5af8480307`), `90.0/86.85` (`35a87ea2efeb469abd841b0c997c69b8`), and `93.35/69.2` (`ff26e238ea584a94be8a9bea56d93cf5`), averaging `91.43/71.93`. Raw won all three and remained stable; Staged ranged from `59.75` to `86.85`, showing that cleaned local text alone does not make the current model-operated lexical workflow reliable.
- Literal browser run `c8c271eff8e54a65bf91bc9227a4c44e` used `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, `lexical_tools`, and the frozen `first_fetchable` control after the final restart. Raw answered in one call; Staged answered in five calls over 40.2 seconds: one Analyze, three Research, and one Answer. All four search attempts occurred in Research, no fetch was rejected, the three-call Research bound was traced, both answers rendered, and the browser console had no warnings or errors.
- The first restarted proof `3a2f432698b94e0a89b5aa3776dffa8b` confirmed that Analyze no longer searched and no policy fetch was rejected, but exposed changing memory reads that reached 11 Analyze calls before operator cancellation. That preserved failure justified `max_iterations_per_stage = 3`; it was not treated as completion evidence.
- Final repository verification after both corrections reports 42 passing Python tests, successful Python compilation and frontend production build, and clean whitespace validation. Focused regressions prove capability-specific schemas, Research-only external discovery, no false progress from unfetched catalogs, and bounded changing memory work.
- Combined literal browser run `fd84f1b1262e4ecb977b49126e8db6af` used `chatgpt / gpt-5.4-mini / low` with browser search, semantic retrieval, cross-encoder reranking, refinement draft/critique, and document ingestion all resolved in one immutable run. Raw and Staged both answered; the trace contains five frozen manifests, nine successful retrieval/reranking operations, five Staged model stages, and complete answer artifacts.
- Final built-in-control browser run `7873aaaf046044e29e2c6ff17f4da2fa` ran after the last host/UI corrections with `chatgpt / gpt-5.4-mini / low`; Raw and Staged both answered and the append-only trace contains 31 events. Repository verification reports 14 passing Python tests, a successful production frontend build, passing whitespace checks, and isolated plugin results of 5 browser-search, 3 semantic, 5 reranker, 9 document-ingestion, and 5 refinement tests.
- Frozen replay matrix `20260813T201539Z-c0ddfcd5` replayed five preserved FCRA queries through the built-in official-federal control without candidate or judge calls; three queries produced directly fetchable authority, two were honest empty results, 13 external calls took about 8.0 seconds, and reported cash cost was $0.
- Running-app fixture run `fc07ddd8b97d45969e7bddf5a5a492dc` proved config-only prompt-plugin activation after host startup. Focused host regressions cover malformed siblings, readiness and compatibility rejection, crash/timeout/output bounds, blocked request delivery, same-run plugin-file immutability, consecutive disk config refresh, and reranker subset/provenance enforcement.
- All five candidate plugins are prepared and marked ready in their isolated directories: `browser-search`, `semantic-retrieval`, `cross-encoder-reranker`, `refinement`, and `document-ingestion`. Their focused suites pass independently; PDF/DOCX extraction and exact source provenance are verified without adding their dependencies to AltBench.
- The checked-in `config/harness.toml` is restored to the no-external-plugin baseline: built-in Analyze → Research → Answer, lexical Memory, official-federal discovery, and URL/text loaders. Candidates activate only through explicit TOML references on the next run.

- Browser run `beb51fcbe27840c38908bb21639c4db2` used the restored default `official_federal` configuration with the two supplied CFPB URLs. Raw and Staged both answered; Staged made six candidate calls, discovered and loaded CFPB Circular 2022-03 through `official_federal`, and preserved that source and its provenance in the trace.
- Browser run `28d3c402d2144286a3b7ed846beebea9` used the same supplied URLs with `search_transports = []`. Raw and Staged both answered, Staged completed in three calls, the frozen trace recorded an empty transport list, and no `search_attempt` or `research_unavailable` event occurred.
- The completed URL-first checkpoint passes `uv run pytest -q` (three tests), `npm --prefix web run build`, Python compilation, live `official_federal` search plus direct CFPB retrieval, browser console inspection, and `git diff --check`.
- The corrected frozen-query replay `20260813T174010Z-3687b586` preserved the first five unique queries from run `cd1c50bd70194f788ab69027b8542a76`; `official_federal` returned plausible Regulation B hits and directly fetched non-empty Federal Register text for four of five queries. The earlier replay exposed and preserved a CFPB navigation-link false positive before the parser was corrected.
- Fixture tests verify CFPB result-container parsing, Federal Register normalization to directly fetchable public text, replay query preservation, the sole official transport, valid empty configuration, and rejection of retired DDGS configuration without live network calls.
- The simulated all-fail regression makes each unique failure visible to Staged, skips an exact duplicate without another external call, stops after six distinct queries with one bound observation, reaches Answer, leaves Raw untouched, and excludes search observations from the judge input.
- Literal browser run `68f476b6bb00473dac4a1d247b259eef` used `chatgpt / gpt-5.6-terra / low`, two frozen CFPB sources, and `official_federal`. The FCRA follow-up produced six search attempts, three loaded discoveries, one `search_bound_reached` event, isolated answers, and a completed manual paired evaluation; Raw made no search calls.
- Live direct loading of CFPB § 1002.9 still returns 29,551 extracted characters with SHA-256 prefix `ca9bad859ebe`.

- Baseline publication checks on 2026-08-13 passed immediately before the authorized initial commit: `uv run pytest -q` reported 2 passing tests, `npm --prefix web run build` completed successfully, and repository whitespace checks passed.
- AltBench was an empty Git repository with no commits or project files before these state files were added — `git status --short --branch` on 2026-08-12.
- DeepBench's master plan spans W00 through W10 and currently blocks W08 on a failed W07 legal/source review — `../../../Programs/DeepBench/BUILD_PLAN.md`.
- DeepBench currently contains 87 Python source files, 59 Python test files, 29 desktop source files, and 53 plan files; its Python source is 12,189 lines and its Python tests are 9,903 lines — scoped `rg --files` and `wc -l` on 2026-08-12.
- DeepBench's current W07 failure arose after source, native, performance, package, and model-schema checks passed: selected rules and evidence candidates omitted required hierarchy context — `../../../Programs/DeepBench/plans/W07-source-support-closure.handoff-progress.md`.
- DeepBench's general chat context selector is only 21 lines, but its authority-question context policy is 919 lines and its question workflow is 1,188 lines — `../../../Programs/DeepBench/src/deepbench/agent/context/assembly.py`, `../../../Programs/DeepBench/src/deepbench/agent/context/question.py`, and `../../../Programs/DeepBench/src/deepbench/agent/question/workflow.py`.
- The user selected the first AltBench workflow: accept a simulated product-person question, identify its legal issues, and give a lawyer a description of those issues and how to resolve them — user direction on 2026-08-12.
- The benchmark question is an automated consumer-loan prequalification flow using credit-report and bank-transaction data, asking what notices, specific reasons, and timing Regulation B requires after a decline or smaller-loan offer — user direction on 2026-08-12.
- The two supplied CFPB pages are marked as the current regulation and include official interpretations alongside the rule text — [§ 1002.9](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/) and [§ 1002.2](https://www.consumerfinance.gov/rules-policy/regulations/1002/2/), verified 2026-08-12.
- The supplied authority directly covers the benchmark's central distinctions: when prequalification becomes an application, when a smaller amount is adverse action versus an accepted counteroffer, 30-day and 90-day timing, notice contents, and the requirement that reasons accurately reflect factors actually considered — the two supplied CFPB pages.
- § 1002.9's official interpretation separately flags FCRA disclosures when credit-report data influences the decision, so useful issue spotting should identify FCRA as adjacent authority without pretending the supplied Regulation B sources resolve it — [§ 1002.9](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/).
- DeepBench's URL acquisition slice is 285 production lines across its HTTP acquirer and records and uses only the Python standard library; its browser search transport and focused research adapter total about 403 production lines plus Playwright and browser packaging — `../../../Programs/DeepBench/src/deepbench/research/acquisition/` and `../../../Programs/DeepBench/src/deepbench/research/search/`.
- The user chose bounded discovery of adjacent authority such as FCRA as part of the first proof — user direction on 2026-08-12.
- The user clarified that cost is part of the resource budget and that AltBench must test multiple providers, including OpenAI but not depend on it, with the central experiment asking what minimum scaffold makes the weakest model useful — user direction on 2026-08-12.
- PlayMaker exposes a provider-neutral `ModelProvider.structured(messages, schema)` protocol and adapters for Anthropic, Google, OpenAI-compatible services, ChatGPT/Codex, OpenCode, and Antigravity — `../../../Programs/PlayMaker/playmaker/providers/` inspected 2026-08-12.
- PlayMaker's provider and model-selection area is about 3,000 production lines, while the actual reusable seam is the 134-line provider contract plus the selected adapter; its full official-source package is another 3,483 lines — scoped `wc -l` on 2026-08-12.
- PlayMaker's official-source public API includes direct official URL retrieval and citation-addressed eCFR retrieval. Its router is coupled to typed compiler grounding gaps, so AltBench should not import that routing policy for the first proof — `../../../Programs/PlayMaker/playmaker/sources/` inspected 2026-08-12.
- PlayMaker's external `.env` contains credentials for the available model providers and selected official-source services. Only variable names were inspected; values were not displayed or copied — `.env.example` and a names-only inspection on 2026-08-12.
- PlayMaker's current provider list includes Anthropic, Antigravity, ChatGPT/Codex, DeepSeek direct, Google, NeuralWatt, OpenAI-compatible, OpenCode Go, and OpenCode Zen entry points — `uv run playmaker models`, verified 2026-08-12.
- OpenCode Go and OpenCode Zen both currently advertise `deepseek-v4-flash`; Zen additionally advertises `deepseek-v4-flash-free` — live read-only model-catalog queries on 2026-08-12.
- PlayMaker currently passes reasoning effort through ChatGPT/Codex, Antigravity, OpenCode Go, OpenCode Zen, and the legacy OpenCode CLI. Its Anthropic, Google, NeuralWatt, DeepSeek-direct, and generic OpenAI-compatible adapters do not currently expose an effort parameter — provider implementations and `model_selection.py`, inspected 2026-08-12.
- The user selected OpenCode Zen's `deepseek-v4-flash-free` as the first weak-model baseline and reaffirmed that the model must remain operator-selectable — user direction on 2026-08-12.
- The user selected `minimal` as the default reasoning effort for the weak baseline and identified harness quality as the central experimental hypothesis — user direction on 2026-08-12.
- Prime Agent externalizes context into a persistent REPL, records append-only session history, supports programmatic sub-calls, and can refine prompts, agents, skills, and memory from trajectories. Its reported evaluations concern long-horizon coding, games, and reasoning rather than legal work — [Prime Agent](https://www.primeintellect.ai/blog/prime-agent), reviewed 2026-08-12.
- Prime Agent's current open-source implementation treats context as programmatically accessible state in a persistent IPython kernel while keeping provider execution, transcript writes, and authoritative lifecycle operations in the host. Its parent context stays focused and child work receives selected context; its full system also includes daemons, kernels, subagents, compaction, schedules, and self-refining prompt/memory/skill/subagent state that AltBench does not need for the first legal demo — [Prime Agent repository](https://github.com/PrimeIntellect-ai/prime-agent), [RLM programming model](https://github.com/PrimeIntellect-ai/prime-agent/blob/main/packages/coding-agent/docs/rlm.md), and [architecture](https://github.com/PrimeIntellect-ai/prime-agent/blob/main/packages/coding-agent/docs/architecture.md), inspected 2026-08-12.
- Prime Intellect's RLM design keeps large input data outside the prompt and lets the model inspect, search, transform, or delegate selected slices; PRO-LONG similarly distinguishes accessible external memory from accessed active context and attributes much of its gain to a complete structured log plus regex/code search rather than richer authored-memory machinery — [Prime Intellect RLM](https://www.primeintellect.ai/blog/rlm) and [PRO-LONG](https://arxiv.org/abs/2607.20064), reviewed 2026-08-12.
- The RLM paper reports that treating a long prompt as an external object and programmatically selecting or recursively processing slices can outperform direct long-context and compaction baselines, but also warns about exploding sub-call cost, underexplored guardrails, and model-specific prompt behavior — [Recursive Language Models](https://arxiv.org/abs/2512.24601), reviewed 2026-08-12.
- PRO-LONG's minimal programmatic-memory design appends every observation, action, and outcome to a complete log and retrieves with ordinary programmatic tools. Its ablations attribute most gain to log access, regex search, and Python rather than agent-authored notes — [PRO-LONG](https://arxiv.org/abs/2607.20064), reviewed 2026-08-12.
- Continual Harness reports that online harness refinement gains depend on model capability: its strongest tested model improved, Flash was high-variance, and Flash-Lite fell below the capability floor. It also documents schema mismatch, feedback blindness, long repeated loops, and regressions from newly authored sub-agents — [Continual Harness](https://arxiv.org/abs/2605.09998), reviewed 2026-08-12.
- The user approved the raw-versus-staged harness ablation and approved running the arms concurrently or in parallel — user direction on 2026-08-12.
- The user selected ChatGPT `gpt-5.6-sol` at medium reasoning effort with web access as the automated evaluator and will perform a separate personal evaluation — user direction on 2026-08-12.
- The installed Codex model catalog lists `gpt-5.6-sol` and supports `medium` reasoning effort. The Codex CLI supports live web search through the global `--search` flag — current local `codex debug models`, `codex --help`, and the current Codex manual, verified 2026-08-12.
- PlayMaker's existing `ChatGPTCodexProvider` is intentionally unsuitable for the web-enabled judge without modification because its structured-call configuration sets `web_search` to `disabled` and instructs the model not to use tools — `../../../Programs/PlayMaker/playmaker/providers/chatgpt_codex.py`, inspected 2026-08-12.
- The user approved blinding the Sol judge to raw-versus-staged arm identity — user direction on 2026-08-12.
- The user rejected automatic failure for a material legal or deadline error and directed that outputs be rated across multiple features — user direction on 2026-08-12.
- The user selected legal accuracy as the highest-weighted rubric dimension while retaining multidimensional scoring — user direction on 2026-08-12.
- The user selected material issue coverage as the second-highest-weighted rubric dimension — user direction on 2026-08-12.
- The user selected practical usefulness and actionability as the third-highest-weighted rubric dimension — user direction on 2026-08-12.
- The user selected source support and traceability as a separate fourth rubric dimension and directed AltBench to log everything needed to debug and understand harness behavior — user direction on 2026-08-12.
- The user selected communication quality as the fifth and final quality dimension and directed that the legal behavior and evaluation criteria be carried by configurable LLM prompts — user direction on 2026-08-12.
- The user selected Markdown edited in an editor as the prompt-configuration format; whether that editor is embedded in AltBench remains open — user direction on 2026-08-12.
- The user selected a built-in AltBench editor for the Markdown prompt templates — user direction on 2026-08-12.
- The user approved initial quality weights of 30% legal accuracy, 25% material issue coverage, 20% practical usefulness/actionability, 15% source support/traceability, and 10% communication quality — user direction on 2026-08-12.
- The user selected in-house product counsel advising a U.S. consumer-lending product team as the first benchmark's target lawyer persona — user direction on 2026-08-12.
- The user rejected a fixed first-demo brief format in favor of a chat-native response shaped by the selected model and configurable prompt; organization-specific templates are deferred — user direction on 2026-08-12.
- The user selected direct candidate output for the initial condition and wants second-model-call or format-rewrite behavior tested later as an explicit experiment — user direction on 2026-08-12.
- The user requires the chat interface to support manual follow-up requests such as “can you format this?” — user direction on 2026-08-12.
- The user requires the staged harness to research and make multiple calls as needed before producing its answer — user direction on 2026-08-12.
- The user selected model-directed stopping for the first staged run and deferred tuning a normal call or resource cap until actual runs take too long — user direction on 2026-08-12.
- The user requires follow-up responses to show how each quality dimension improved or declined, such as +5 or -5, relative to the prior answer — user direction on 2026-08-12.
- The user selected an explicit Evaluate action rather than automatic Sol judging after each response — user direction on 2026-08-12.
- The user requires control over which sources are selected for a run — user direction on 2026-08-12.
- The user selected simple URLs and local text files as the first-demo source inputs — user direction on 2026-08-12.
- DeepBench's DuckDuckGo transport launches an isolated Chromium browser, constrains network requests, and parses result-page HTML; its focused adapter then performs separate bounded acquisition and verification — `../../../Programs/DeepBench/src/deepbench/research/search/playwright_duckduckgo.py` and `adapter.py`, inspected 2026-08-12.
- The maintained `duckduckgo_search` package has been renamed `ddgs`. The current base package exposes direct `DDGS().text(...)` search, allows an explicit `duckduckgo` backend, and separately exposes URL extraction; it is a third-party metasearch library rather than an official DuckDuckGo API — [PyPI: duckduckgo-search](https://pypi.org/project/duckduckgo-search/), [PyPI: ddgs](https://pypi.org/project/ddgs/), and [deedy5/ddgs](https://github.com/deedy5/ddgs), verified 2026-08-12.

## DeepBench Review Summary

- Keep: conversation as the primary surface; persistent matter facts and turns; useful recommendations rather than issue lists; source-backed output; explicit uncertainty; one end-to-end runnable proof; human control over consequential actions.
- Test rather than inherit: a lightweight model/tool loop; one-question-at-a-time clarification; direct retrieval over a small curated source set; small replaceable modules created only when used.
- Exclude from the first AltBench proof: deterministic legal compilation/evaluation, canonical legal graphs, typed conclusion algebra, exhaustive support closure, immutable identity reconstruction, automatic provider routing, complex approval ledgers, broad provider conformance suites, multi-agent review gates, native desktop packaging, and a ten-wave roadmap. A run-time provider choice is required to conduct the experiment.
- Central contrast: DeepBench tries to make correctness an engineered invariant before display; AltBench will test whether bounded context, source transparency, explicit uncertainty, and lawyer review are enough to make the work useful.

## Recent Changes

- Enabled the existing bounded document-ingestion plugin for text-based PDF
  starting sources. The browser now reads PDF bytes as base64, identifies the
  item as a `local_document`, and shows a clear `Text PDF` label. OCR, image-
  only files, encrypted files, and layout reconstruction remain out of scope.

- Reviewed the four named experiment tasks and their stored artifacts. Added
  `experiments/examples-1-4-methodology-review-v1.md` with evidence-linked
  findings about source gaps, judge conflicts, model identity, retry lineage,
  intermediate-to-final transfer, matter heterogeneity, and causal limits.
- Added the repository-scoped `.agents/skills/run-altbench-experiment/` skill.
  Its initializer creates the standard origin, protocol, source-coverage,
  freeze, run-log, analysis, manual-review, result, and index files. Skill
  validation, Python compilation, temporary scaffold generation, JSON parsing,
  and generated-token checks passed.
- Updated `AGENTS.md`, `experiments/experiment_methodolgies.md`, and
  `contextmap.md` so future experiments use the standard while old experiment
  history remains unchanged.

- Added `experiments/reg-b-casebook/experiment_thoughts.md` as the canonical,
  outcome-independent explanation of the authority-versus-rules-versus-
  casebooks-versus-playbooks experiment line. It records definitions, test
  theory, claim boundaries, future experiments, and a replay blueprint without
  copying scores, model identities, run IDs, or result conclusions.

- Completed three matched full-context Workspace trials. Workspace averaged
  `93.33` versus Raw `90.63`, but used `2.13x` the tokens and `2.04x` the
  latency. Repeated normal calls and reviews made almost no draft changes.
- Refreshed the control plane after the completed trials. Replaced the completed
  baseline backlog and duplicate parked/blocker sections with one Now, Next,
  Later, and Blocked queue. Recorded the unresolved working-tree Harness
  conflict without changing application configuration. Refresh verification
  reports 90 passing Python tests, a successful frontend production build, and
  clean whitespace validation.

- Implemented and accepted the readable Run History comparison checkpoint: setup groups now carry safe question/model identity, appear newest-first with compact selected-value summaries, and support a read-only two-setup changed-field comparison with historical unknowns, explained Harness-hash suppression, and a multi-variable warning. Full automated verification and existing-artifact browser acceptance pass.

- Created the approved answer-output-integrity and stage-note-ablation handoff. It preserves Analyze/Research notes, removes only the hidden final Answer notes channel, adds a default-preserving run-frozen note-handoff switch, makes the condition visible, restores exact Raw/Staged output and finish metadata in the trace, and preregisters the later quality comparison. Application implementation remains reserved for the separate Sol Medium task.
- Made `PromptStage` derive memory-operation exposure from `MemoryView.available_operations`: unavailable calls omit the schema field and canonical request example and ignore forbidden provider output, while lexical/plugin-capable calls retain constrained parsing and visible malformed-work diagnostics. Focused, full-suite, and strict local-file-only browser acceptance now pass.
- Corrected the live search-policy collision: `StageContext` now gives each call only the schema fields its stage and frozen selection policy permit; Analyze and Answer cannot request external search, `first_fetchable` cannot select result IDs, and `model_selected` retains bounded current-turn selection only in Research.
- Corrected loop accounting and bounds: a result catalog counts as progress only when the active policy can use it, changing memory work cannot keep a stage alive beyond three calls, and the cap is validated, frozen in the starting snapshot, traced, documented, and regression-tested.
- Implemented the experiment-reliability checkpoint through its parallel handoff: exact typed memory/fetch protocol with visible hostile-output rejection, explicit `first_fetchable` and `model_selected` conditions, stable current-turn result IDs, common bounded fetching, URL/final-URL/content dedupe, progress-aware loop termination, latest per-stage notes, host observations, pending-answer preservation, and frozen run identity in API/UI.
- Sol High review found and the original owners corrected timeout loss of pending answers, repeated-memory false progress, model-selected fetch-cap bypass, hidden token-based result suppression, and malformed outer-field diagnostics. Coordinator integration retained `first_fetchable` as the starter control, added the explicit two-iteration no-progress bound, updated documentation and demo assertions, and observed 39 passing Python tests.
- Repository verification passed Python compilation, the frontend production build, and whitespace validation. Literal browser run `bd29b939a9fc49d6bf00318cc79b7ed9` displayed the frozen `model_selected` condition and completed paired evaluation (Raw 90.8, Staged 95.5). Run `bfe14b5a30eb4cdaa060271f7831c84b` then proved current-turn search IDs, model selection before fetch, loaded-source provenance, duplicate and rejected fetch visibility, two stage-local no-progress stops, one-call Raw isolation, and two preserved final answers; the checked-in Harness remained `first_fetchable`.
- Created the approved experiment-reliability plan and resumable paste-ready handoff. It freezes the exact memory-operation protocol, keeps `first_fetchable` as the control, adds `model_selected` as a disabled-by-default selection experiment, separates discovery/selection/fetch trace events, bounds no-progress repetition, replaces same-stage notes, preserves usable answers, and displays frozen run identity. Implementation is reserved for the separate handoff task.
- The user authorized the URL-first checkpoint: the default automated discovery path is now only `official_federal`, `search_transports = []` is a valid strict URL-only mode, and DDGS/Serper have been removed from active code, configuration, credentials, dependencies, and tests while the narrow transport seam remains.
- Completed three independent `gpt-5.6-sol / high` read-only web investigations of DDGS, free search alternatives, and minimal integration architecture; coordinator probes verified the repository behavior and current network failure.
- Implemented `SEARCH_RELIABILITY_PLAN.md`: validated/frozen transport order and bounds, disabled `official_federal` and `serper` candidates, explicit DDGS baseline, fetch-backed fallback, model-visible outcomes, duplicate suppression, the six-query bound, isolated tracing, and non-UI frozen-query replay.
- Recorded the user's approval of `RAPID_EXPERIMENTATION_PLAN.md` and authorization to create and push the initial verified baseline. The user will execute the approved implementation in a different task.
- Revised `RAPID_EXPERIMENTATION_PLAN.md` and `AGENTS.md` around a precise config-only activation guarantee: after one plugin-host update/restart, the running app rescans fixed local manifests and TOML at each new run; prepared ready plugins need no host rebuild, restart, frontend change, or central registry edit. The plan now completes the host before dispatching parallel plugin workers and makes each verified plugin immediately usable.
- Revised `AGENTS.md` at the user's direction to make rapid parallel experimentation, known-unknown probes, compatible component composition, frozen replay, and evidence-gated promotion stable repository rules. Superseded the prior requirement that semantic retrieval, document ingestion, and every other candidate wait for a demonstrated failure or immediate workflow need.
- Added the proposed `RAPID_EXPERIMENTATION_PLAN.md`: one stable app plus a frozen-run replay lane, typed compatible component slots, five disabled-by-default candidate components, dependency-safe execution waves, and explicit promotion rules. No application implementation or Git publication has begun.
- Recorded the user's explicit 2026-08-13 implementation authorization in this file and changed `IMPLEMENTATION_PLAN.md` from proposed to approved before application edits.
- Completed Wave 0 contract freeze: created the Python/Vite manifests, dependency locks, package skeleton, shared Python contracts, and fixed frontend API types; `uv sync --extra dev` and `npm install` completed successfully.
- The original first-demo implementation waves are complete: URL loading enforces public-address redirects and UTF-8; lexical results propagate to later stages; per-call resources are traced; and live Raw/Staged runs use independent concurrent provider clients.
- Wave 2 is integrated. Coordinator review corrected same-stage tool-result re-entry before Answer, run-frozen Judge prompts, Codex `--search` command ordering, provider-catalog coverage, and launcher/API port consistency. The two comprehensive Python tests, Python compilation, frontend production build, and whitespace validation now pass; combined Sol-high reviews are next.
- Live source verification loaded CFPB Regulation B § 1002.9 directly (29,551 extracted characters, SHA-256 prefix `ca9bad859ebe`). Two distinct explicit-DDGS queries returned no results; the repeated environment blocker is recorded below and in `decisions.md` without adding a browser fallback outside approved scope.
- Created the Progressive Context Shaping control plane: `AGENTS.md`, `current.md`, `contextmap.md`, and `decisions.md`.
- Inspected DeepBench's repository, master build plan, architecture reference, W01 plan, current W07 recovery plan/checkpoint, agent runner, and context policies without modifying DeepBench.
- Narrowed the first AltBench proof to lawyer-facing issue spotting and practical resolution from a simulated product-person question.
- Fixed the first benchmark question and its two initial official CFPB sources.
- Inspected the current CFPB pages and DeepBench's actual acquisition/search implementations. No source files or DeepBench code were copied.
- Rejected provider-hosted search as the common baseline because it would confound model comparisons.
- Inspected PlayMaker's provider and official-source public APIs without modifying PlayMaker or exposing secret values.
- Chose direct reuse of PlayMaker's provider contract/adapters and a shared provider-neutral legal-source boundary; the first weak model remains to be selected.
- Added provider, model, and capability-aware effort selection to the first-demo boundary. DeepSeek V4 Flash through OpenCode Zen is the tentative weak baseline.
- Fixed the default weak-model benchmark to `opencode-zen / deepseek-v4-flash-free` without hardcoding the demo to that model.
- Fixed `minimal` as the baseline effort while keeping effort selectable.
- Reviewed Prime Agent and its principal RLM, Continual Harness, and PRO-LONG references. Reframed the first proof around controlled harness ablation, lossless run history, and selective active context; parked recursive sub-agents and self-modifying harness state.
- Confirmed the first two-arm comparison: raw single call versus staged AltBench, launched concurrently with isolated histories from one immutable input snapshot.
- Selected a two-layer evaluation: an isolated web-enabled `gpt-5.6-sol / medium` judge after outputs are frozen, followed by the user's independent human review. The judge requires a narrow Codex invocation rather than PlayMaker's no-tools structured adapter.
- Fixed the blind-judging protocol: randomize frozen outputs as `Candidate A/B`, remove run metadata, score independently before comparison, and reveal the mapping afterward.
- Replaced the proposed knockout rule with a multidimensional score profile. Material errors remain explicit findings and reduce relevant scores but do not mechanically erase performance on other dimensions.
- Fixed legal accuracy as the largest contributor to any aggregate rating; dimension-level results remain primary.
- Fixed material issue coverage as the second-largest contributor and separated omission of a material issue from inaccuracy in an issue the answer actually discusses.
- Fixed practical usefulness and actionability as the third-largest contributor, focused on concrete product, notice, and lawyer follow-up steps.
- Fixed source support and traceability as the fourth-largest contributor.
- Promoted the candidate run history into a required lossless, append-only diagnostic trace of all observable harness events, with secret redaction and selective model context kept separate.
- Fixed communication quality as the fifth and final legal-work quality dimension.
- Assigned legal reasoning policy, response expectations, and the judge rubric to configurable, versioned prompt templates; code remains responsible for execution mechanics and logs each resolved prompt.
- Fixed Markdown as the human-editable prompt-template format and included a minimal built-in editor. Each run freezes the current prompt templates and resolved prompts before execution.
- Fixed the initial five-dimension weights at 30/25/20/15/10. Efficiency metrics remain separate from legal-work quality.
- Fixed the target user as in-house U.S. consumer-lending product counsel.
- Removed the proposed fixed Markdown brief. The first output is the model's chat response; later formatting conventions belong in prompts, not code.
- Fixed direct, unrewritten candidate output as the initial condition and parked second-pass refinement or rewriting as a later ablation.
- Added ordinary user-directed follow-up turns to the first chat surface; they remain distinct from automatic refinement and are logged completely.
- Allowed multiple pre-answer candidate-model and research/tool turns in the staged arm; its stopping and budget rule remains to be chosen.
- Selected model-directed stopping for the initial staged run, with complete resource logging and only operator cancel/coarse emergency timeout as safeguards. A normal cap is evidence-triggered.
- Added a response score timeline: the initial answer establishes the baseline, and each evaluated follow-up shows per-dimension, aggregate, and incremental resource deltas from the preceding evaluated answer.
- Made Sol evaluation user-triggered: clicking Evaluate freezes and scores the selected response; ordinary chat turns do not incur judge cost.
- Replaced the proposed official-source-only boundary with a user-selected starting source list, frozen identically for both arms; staged-arm discoveries remain separately labeled.
- Fixed first-demo source inputs to pasted URLs and local UTF-8 `.txt`/`.md` files. The first checkpoint remains unchanged; bounded PDF, Word, or OCR candidates may now be prepared proactively in an approved rapid-experimentation checkpoint.
- Selected a direct-first research transport: spike the base `ddgs` client with its explicit DuckDuckGo backend and fetch result pages directly. Keep its version/backend visible in the trace and defer Playwright to a demonstrated failure.
- Removed operator approval from staged-arm source discovery. A loaded source enters that arm's context automatically once retrieval records a final URL, outcome, and non-empty text, keeping the run automatable and replayable.
- Fixed the first comparison surface as parallel Raw and Staged chat panels, making both results visible at once while preserving arm isolation.
- Fixed follow-up routing as one simultaneous broadcast to both panels, preserving paired comparison without adding a panel selector.
- Preserved the ablation on follow-ups: Raw answers directly from its existing history and sources, while Staged may perform another research loop and load more evidence before answering.
- Made evaluation a paired action: one click freezes both responses for the current turn, runs the blinded judge, and reveals both profiles and their comparison together.
- Defined the only arm-level failure as no final answer. Search, fetch, tool, retry, and research-cancellation events remain diagnostic details if an answer is ultimately returned; a completed peer remains independently scoreable.
- Made the selected benchmark a repeatable starter rather than a hardcoded task: its question and two URLs open prefilled, can be edited or individually removed, and can be cleared to test another question and evidence set.
- Scoped Clear to matter inputs only: it empties the question and sources without changing provider, model, effort, or prompt configuration.
- Selected a loopback-only local browser app as the first delivery shape, avoiding DeepBench's native desktop packaging and any deployment work.
- Selected DeepBench's React/TypeScript/Vite web stack for AltBench's browser UI, but not its Tauri shell, packaging, or broader desktop architecture.
- Selected a one-command local development launch while preserving separately runnable frontend and backend processes for automated tests and debugging.
- Elevated modularity from a general preference to an architectural invariant: stages must be addable, removable, replaceable, and reorderable without coupling them to the fixed DeepBench-style flow. The first mechanism is explicit composition of ordinary functions, not a plugin or workflow engine.
- Chose a simple stage-order configuration file instead of UI workflow controls, while reusing the built-in prompt editor component through a separate Harness tab.
- Selected TOML for the Harness tab while keeping candidate and judge prompts in Markdown. The starter config and error messages must make TOML usable without prior syntax knowledge.
- Fixed the prompt-control boundary for the ablation: both displayed answers use the same core legal-assistant instructions, while only Staged receives extra configured stage calls and research.
- Separated flow from context policy: Analyze, Research, and Answer are ordered stages; Memory/Context is a supporting module that prepares each call and remains distinct from research and the lossless trace.
- Revisited Prime Agent's current code and documentation to refine the first Memory choice. The candidate adaptation is external full-fidelity source/trace data plus a small source index and narrow list/search/read operations—not Prime Agent's persistent Python kernel, subagent tree, daemon, or self-modifying harness.
- Accepted the Prime Agent-inspired “small desk, complete filing cabinet” Memory design: Staged chooses which source slices enter its active prompt through narrow retrieval operations, while complete material remains outside the prompt and in the trace/artifact store.
- Promoted memory/document-store design into a primary harness experiment. Strategies must operate over the same full-fidelity inputs and be replaceable without changing model providers or the Analyze → Research → Answer stages.
- Selected `full_context` and `lexical_tools` as the first two Memory strategies so the first demo can compare maximum supplied context with model-directed bounded retrieval over the same store.
- Wrote `IMPLEMENTATION_PLAN.md` with the literal demo, exact scope and exclusions, minimal contracts, two comprehensive tests, dependency-safe Terra/Sol implementation waves, combined Sol review, and direct behavioral verification.
- Wrote `FRESH_CONTEXT_PROMPT.md` as a paste-ready implementation handoff that preserves the minimalist, observe-not-gate product rule.
- Added the approved answer-preservation, graceful-degradation, policy-free infrastructure, no-hidden-intelligence, measurable-mechanism, non-mutating-evaluation, and clarification-economy guardrails to `AGENTS.md`; removed two stale planning-state statements from that stable instruction file.
- Strengthened the Progressive Context Shaping control plane in `AGENTS.md`: every fresh or resumed task must reconcile repository truth, require and record checkpoint approval before application edits, keep the four state files canonical and synchronized during work, and leave a concrete disk-resumable next action.

## Open Questions

- Whether a persistent model-owned draft plus exact model-selected source and
  conversation pins improves final legal coverage enough to justify additional
  calls, tokens, latency, trace volume, and maintenance.
- Whether the weak selected model will use the general pin/search tools well on
  rules and facts that were not designed into the Regulation B benchmark. The
  host must not answer this by adding a legal checklist or authority hierarchy.
- Whether one tool-free same-model review improves the existing draft or causes
  harmful compression. The matched study must retain the pre-review draft and
  report the review's resource and quality effect.
- Whether the nine reviewed-in-structure but lawyer-unreviewed Librarian issue
  cards recover the expected authority for ordinary paraphrases without a
  semantic index. Add precomputed semantic search only after frozen paraphrase
  probes show a miss.
- Whether Librarian improves correct-authority recall or answer quality enough
  to justify catalog maintenance. Technical readiness does not answer this;
  frozen replay and lawyer review remain the promotion gate.
- Whether carrying intermediate Analyze/Research notes into later Staged calls improves lawyer-reviewed quality enough to justify the added active-context tokens. The implementation smoke runs cannot answer this; use the preregistered three-pair comparison after acceptance.
- Whether `model_selected` improves source usefulness enough to justify its extra turn remains unresolved. The current three-versus-three automated comparison favors `first_fetchable` on Staged-minus-Raw delta but favors `model_selected` on absolute Staged mean; Raw batch movement, incomplete resource records, and one token outlier require lawyer review and diagnosis before promotion.

## Exit Conditions

- [x] Preserve the “Playbooks vs Examples” experiment theory without result
  data or model-specific conclusions.
- [x] Define rules, casebooks, playbooks, scenario maps, and related execution
  mechanisms so later experiments do not conflate them.
- [x] Record the future test order and a replay blueprint in the experiment
  directory, and link the note from the repository control plane.
- [x] Draft and verify the nine-module candidate-facing playbook without a
  worked example or copied benchmark fact pattern.
- [x] Create a reviewer-only coverage map that states that the authority,
  rules, casebook, and playbook do not cover all of Regulation B.
- [x] Obtain user approval of the playbook for experimental use.
- [ ] Obtain independent lawyer approval before production use or promotion.
- [x] Complete four fresh Luna Raw answers and four paired Sol evaluations for
  the frozen A/B/C/D smoke question with no retries.
- [x] Report B minus A and D minus C separately, including issue coverage,
  material errors, source use, calls, tokens, latency, and cost.
- [x] Complete and validate `144` fresh Raw observations and paired Sol
  evaluations for the full playbook suite.
- [x] Report each model, each question, both playbook contrasts, the other
  composition contrasts, direct issue findings, resources, and the frozen
  promotion decision.
- [x] Create and verify the shorter H2/H5/H6 passive-playbook repair.
- [x] Complete `76` fresh Raw answers and paired Sol evaluations for the
  repair replay with no retry or exclusion.
- [x] Report both repair contrasts, each model, each question, manual H6 source-
  limit compliance, DeepSeek H4 stability, resource effects, and the frozen
  no-promotion decision.
- [x] Complete the 36-cell Markdown worksheet test without retrying or scoring
  the one DeepSeek control no-answer as zero.
- [x] Report 17-pair quality, all 18 worksheet behaviors, H6 source-limit use,
  resource effects, and the frozen decision to park the mechanism.
- [x] Freeze and complete 17 counsel-only versus original-control judge calls
  without a candidate call, retry, exclusion, or no-answer replacement.
- [x] Report absolute hidden scores, matched deltas, visible-versus-hidden
  presentation effects, removed answer length, and the post-hoc limit.

- [x] The model-owned workspace hypothesis, payoff, stopping rule, host/model
  boundary, TOML, file scope, tests, ownership, and browser acceptance are
  documented.
- [x] The one-shot prompt requires Terra Medium implementation/correction agents
  and a read-only Sol High reviewer that routes defects to the original owners.
- [x] The plan keeps the candidate removable, disabled, same-model,
  prompt-governed, and free of a legal compiler, rule IR, automatic pin policy,
  or generalized workflow engine.
- [x] The user starts the one-shot prompt and authorizes bounded implementation.
- [x] The core contract, runtime/observability work, review/correction loop,
  full checks, and literal browser acceptance are complete.
- [x] The checked-in Harness retains SHA-256
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- [x] The workspace candidate remains experimental and unpromoted. Its accepted
  product default is disabled; the later working-tree configuration conflict is
  recorded under Blocked.

- [x] Librarian has exactly 17 authority records and nine unreviewed routing
  cards in the bounded Regulation B/FCRA scope.
- [x] Fail-first, focused, host, latency, full-suite, source-loader, combined
  review, and literal browser checks pass.
- [x] The checked-in Harness has its original SHA-256 and no Librarian reference.
- [x] Librarian is ready but disabled by default and not promoted.

- [x] A minimal two-setup comparison plan names the readable fields, derived-hash rule, historical unknown behavior, exact files, fail-first check, full verification, and literal browser acceptance.
- [x] A resumable Sol Medium implementation prompt and progress file are ready.
- [x] The operator starts the implementation prompt and records explicit checkpoint authorization.
- [x] Two selected setup groups show only independent changed variables, including the known carried-versus-withheld one-variable pair.
- [x] A multi-variable selection warns that the comparison is not a clean one-variable experiment.

- [x] One user, one legal task, and one observable payoff are named.
- [x] A literal end-to-end demo script and small lawyer-scored rubric are proposed.
- [x] Required-now, lightweight-now, deferred, and unnecessary scope are separated.
- [x] The first implementation checkpoint names exact files and a direct behavioral verification.
- [x] State files reflect the proposed hypothesis and next action.
- [x] The user approves the implementation plan.
- [x] The literal Regulation B browser demo, paired evaluation, follow-up deltas, Clear behavior, and append-only trace are verified.
- [x] A plugin-host-first rapid-experimentation checkpoint is proposed with literal hot-discovery, immediate config activation, independently releasable parallel plugins, and explicit exclusions.
- [x] The user approves the proposed checkpoint, initial baseline commit/push, and parallel execution.
- [x] Multiple Sol-high web reviews and coordinator probes identify the current DDGS failure mode and compare free alternatives.
- [x] A bounded search-reliability plan names exact candidates, files, replay proof, failure behavior, and promotion/stopping rules.
- [x] The user explicitly approves the search-reliability implementation checkpoint.
- [x] Frozen replay, explicit multi-transport configuration, first candidates, full checks, and the literal browser run are verified.
- [x] URL-first operation, the sole `official_federal` default, and strict `search_transports = []` operation are implemented and verified in literal browser runs.
- [x] The narrow local plugin host hot-discovers and freezes ready prompt/command plugins per run without a central registry, rebuild, or restart.
- [x] Browser search, semantic retrieval, cross-encoder reranking, refinement, and document ingestion pass isolated contract checks and a compatible combined run.
- [x] The starter configuration enables text-based PDF ingestion by explicit
  user direction; the other candidate plugins remain disabled by default.
- [x] A selected text PDF is extracted, frozen as a starting source, and made
  available to both arms in the literal browser flow.
- [x] Stage schemas expose external search only to Research and result-ID selection only to `model_selected`; the live `first_fetchable` trace contains no policy rejection.
- [x] No-progress accounting and the frozen three-call per-stage bound prevent duplicate or changing tool work from keeping a stage alive indefinitely.
- [x] The full-context capability defect has a user-approved, Sol Medium-ready handoff with exact write scope, fail-then-pass regressions, repository checks, and a strict local-file-only browser acceptance gate.
- [x] The hidden final-notes defect and intermediate-note mechanism have a user-approved Sol Medium handoff with exact output-integrity repairs, a visible run-frozen ablation, fail-first tests, sequential browser proof, and a preregistered quality experiment.
- [x] The answer-output-integrity and stage-note-handoff checkpoint is implemented and accepted in both sequential browser conditions.
- [x] The Run History checkpoint has a minimal build plan, resumable progress file, and paste-ready Sol Medium prompt covering artifact-derived grouping, sorting, UTC timestamps, reversible exclusion, commentary, CSV export, and application revision.
- [x] Run History passes full automated verification and literal browser acceptance against existing artifacts, including the known three-run group values and artifact hash preservation.
- [x] The guided two-pass Workspace correction guarantees two calls, provides
  distinct draft and revision instructions, passes all checks, and has three
  evaluated browser-visible trials with behavior analysis.
- [ ] The user selects the next Workspace checkpoint or directs restoration of
  the disabled built-in Harness baseline.
- [x] Add and verify the missing empty-by-default Workspace-only pass-one and
  pass-two instruction seam without changing Raw or historical artifacts.
- [x] Complete the frozen Luna and Gemini casebook replication with one fixed
  Sol judge, separate and equal-weight results, source-gap review, and browser
  verification.
- [x] Freeze and execute context-dose version 1, preserve the one no-answer
  failure, and complete every scoreable primary pair.
- [x] Detect and record the oracle packet's omitted scored authority before
  treating the descriptive scores as a hypothesis result.
- [x] Add and reconcile the user's separate neutral Opus review without
  changing the failed-setup decision.

## Next Resume Action

## Completed Task — W1C N4 Direct Luna Medium versus Max Baseline

- User authorization: run the same `W1CCOUNTEROFFER-N4` question with direct Luna Medium and Max, without VALL input, and compare absolute scores with the prior VALL run.
- Integrity: one frozen question, two direct non-empty schema-valid candidate calls, one blind Sol Medium paired judgment, no retries, and no VALL teaching, verifier, draft, or revision input.
- Result: direct Medium `88.50` and direct Max `66.45`; direct Max minus Medium `-22.05`. Prior VALL scores were Medium `56.75` and Max `61.75`; descriptive direct-minus-VALL changes were `+31.75` and `+4.70`.
- Manual finding: direct Medium avoided the central FCRA adverse-action and closing-hold error but omitted timing and branch detail. Direct Max repeated that central error without VALL input.
- Evidence: `experiments/w1c-counteroffer-n4-direct-luna-baseline-v1/`.

## Completed Task — W1C N4 Adaptive Counterargument Loop Probe

- User authorization: design, freeze, run, analyze, and manually review the same `W1CCOUNTEROFFER-N4` question with Luna Medium and Max in parallel.
- Authorized arms: an adaptive plan/work loop and the same loop with a mandatory counterargument register and exhaustion rule.
- Bound: each cell has at least 6 and at most 20 candidate iterations. Sol Medium reviews the four frozen final answers blindly. No application change, promotion, commit, push, or deployment is authorized.
- Measurable exit: four usable finals or preserved technical exhaustion, a valid blind Sol judgment, absolute dimension scores, treatment contrasts by effort, loop-trace review, and resource measurements.
- Integrity: all four cells completed normally at iteration 6; 24 candidate calls and one blind Sol Medium judge call completed on attempt 1 with no retry or deviation.
- Result: Medium adaptive 87.65, Medium counterargument 82.25, Max adaptive 72.20, and Max counterargument 65.95. Mandatory counterargument exhaustion lost by 5.40 points at Medium and 6.25 at Max.
- Mechanism: the treatment found the correct exact-grant objection but did not adjudicate it correctly. Max counterargument explicitly rejected it and strengthened the wrong section 615(a) and closing-hold result. The failure is legal application, not missing input or failure to find a counterargument.
- Decision: do not promote or repeat the exhaustion rule unchanged. An authority-grounded counterargument-adjudication step is the smallest next discriminating test.
- Evidence: `experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-v1/`.

## Next Resume Action

Do not start another model call for `w1c-oracle-source-graph-v1`. The fresh
Wave 1C Oracle source-graph probe failed setup for all three questions: each
graph failed the isolated source-only audit after three versions. No candidate
or judge answer calls ran. Preserve the graph artifacts and audit findings.
If a new version is authorized, first narrow the graph schema and source
fixture so shared statutory chapeaux, alternative duties, and exact locators
can be represented without unsupported timing or edge relations.

For the active JIT diagnosis, wait for authorization before another model
call. The compact graph rewrite is rejected. The smallest next prompt test is
a branch-selection-only ablation: keep the current legal-application rules and
change only the conflicting source-scan and branch-inclusion rule. It must
remove the generic counteroffer coverage caveat without losing the FC18-N2
collection and refurnishing branches or worsening the persistent account
permissible-purpose omission. Diagnose the account omission separately.
Do not append the rejected compact prompt, promote the current prompt, or
build a router from this selected sample alone.
The earlier browser-integration proposal in `SOLO_TESTING_PLAN.md` remains
parked and unchanged.

## Completed Task — FC18 Source Rule Graph and Applicability Ledger Probe

- User authorization: design, freeze, run, analyze, and document one bounded source-graph mechanism experiment. No application, repository prompt, commit, push, or deployment changes were authorized.
- Setup result: failed setup; no causal hypothesis result. The source-only graph audit returned `revise`: 20 of 74 nodes and 10 of 43 edges needed revision or rejection, including two rejected edges.
- Preserved diagnostic pattern: treatment led FC-18 by `+2.350` final aggregate points, but lost FC18-N2 parallel-duty by `-35.200`, FC18-N2 required-controls by `-32.900`, and FC18-N1 by `-23.800`. Do not interpret these as causal quality results.
- Integrity: one graph, one audit, four control maps, four treatment ledgers, and eight Luna finals completed on attempt 1. Three judge instrument passes were preserved as failed setup attempts. The corrected sequential v4 pass completed all eight judgments on attempt 1.
- Decision: do not promote or rerun this graph. A new version needs a smaller graph, atomic nodes, corrected edge direction, a passing source-only audit, and the corrected sequential judge instrument.
- Evidence: `experiments/fc18-source-rule-graph-applicability-v1/`.

## Next Resume Action

Do not start another model call for this graph experiment. If the user later authorizes a new version, repair the source graph and audit gate first. Keep v1 outputs separate and do not pool them with a repaired run.

## Completed Task — Three-Question Terra ReAct Replication

- User authorization: run `W1CDENIAL-N5`, `W1CCOUNTEROFFER-N3`, and the
  `FC18-N2` required-controls diagnostic in parallel with Terra Medium and
  High, each under adaptive and mandatory-counterargument loops.
- Integrity: all 12 cells returned usable answers. The runs used 82 candidate
  calls and three blind Sol Medium judge calls, with zero retries or technical
  failures.
- Leaders: N5 Medium adaptive `89.80`; N3 High counterargument `87.15`;
  FC18-N2 Medium counterargument `93.90`.
- Main finding: no loop treatment or effort level won consistently. The
  counterargument treatment helped High on both W1C questions, harmed Medium
  on both W1C questions, and repaired FC18-N2 only at Medium.
- Critical findings: all N5 cells repaired the historic approval-branch
  error. N3 High counterargument had no guard breach or material legal error,
  while Medium counterargument fell to `61.55` and introduced two material
  errors. On FC18-N2, three cells still permitted prohibited direct
  collection; only Medium counterargument avoided that reversal.
- Evidence:
  `experiments/w1c-denial-n5-adaptive-counterargument-loop-terra-v1/`,
  `experiments/w1c-counteroffer-n3-adaptive-counterargument-loop-terra-v1/`,
  and `experiments/fc18-n2-required-controls-react-loop-terra-v1/`.
- Limit: all three question records are `experimental_coverage_only`.
  FC18-N2 remains diagnostic evidence, not lawyer-reviewed legal truth.

## Next Resume Action

Do not promote one ReAct configuration from these three questions. If the user
authorizes another run, test an authority-grounded adjudication step that
prevents a correct branch from being reopened or lost during final transfer.

## Completed Task — Terra ReAct Material Conclusion Change Control V2

- User authorization: add the proposed material-conclusion change-control rule
  and rerun every affected N5, N3, and FC18-N2 Terra cell.
- Change: versioned common loop prompts, required reversal and final-alignment
  records, and host completion enforcement. Version 1 remains unchanged.
- Integrity: 98 candidate calls and three blind Sol Medium judgments completed
  on attempt 1 with zero retry or technical failure.
- W1C result: mean aggregate rose from `80.850` to `86.987`; N5 improved in
  all four cells. N3 improved in three cells and fell `0.80` in High adaptive.
- Diagnostic result: FC18-N2 High adaptive repaired the critical collection
  reversal and rose `31.80`; Medium adaptive and High counterargument retained
  the same critical error.
- Overall counts: guard breaches fell from 6 to 4 and material errors from 11
  to 6 across all 12 cells.
- Decision: the prompt concept is partially supported, but the exact mechanism
  is not promotion-ready. It cannot test an initially wrong stable conclusion,
  and exact-text change detection creates non-substantive reversal work.
- Evidence: `experiments/terra-react-material-change-control-v2/`.

## Next Resume Action

Wait for authorization before another model call. If continued, keep final
alignment, replace exact-text reversal detection with a material-result check,
and require authority-grounded initial adjudication before a conclusion becomes
protected state.
## Completed Task — W1C N4 Oracle V-ALL Luna Medium Adaptive Loop

- User authorization: design, freeze, run, analyze, and manually review one `W1CCOUNTEROFFER-N4` Luna Medium adaptive-loop treatment using the exact frozen Oracle V-ALL packet.
- Primary contrast: blind paired Sol Medium review against the frozen Luna Medium adaptive official-authority control from `w1c-counteroffer-n4-adaptive-counterargument-loop-v1`.
- Held constant: question, Luna Medium identity and effort, core and adaptive-loop prompts, loop schema, minimum 6 and maximum 20 iterations, evaluator authority, private reference, rubric, and quality weights.
- Exit conditions: no-call preflight passes; one usable treatment final and one blinded paired judgment are preserved; absolute aggregate and dimension scores, required items, guards, material errors, loop behavior, and resource measures are reviewed; results are compared with the prior adaptive, direct, and fixed V-ALL runs without claiming generalization from one sample.
- Result: the exact Oracle V-ALL adaptive treatment scored 72.50 against 92.80 for the frozen official-only adaptive control in one blind paired Sol Medium review. The treatment caused the material FCRA consumer-interest-branch error, breached G02, made I03 and I06 incorrect, and lost 20.30 paired points.
- Mechanism: the error entered at iteration 1. The loop asked the correct exact-match counterargument, but incorrectly marked it defeated at iteration 3 and transferred the error to the final at iteration 6. More loop turns did not overcome the V-ALL anchor.
- Decision: park this exact Oracle V-ALL-plus-adaptive configuration for N4. This one-question result does not establish transfer to other question types.
## Completed Task — W1C N4 Oracle V-ALL Luna Max Adaptive Loop

- User authorization: run the exact Oracle V-ALL packet with Luna Max in the same 6–20 iteration adaptive loop and diagnose why higher effort repeatedly mishandles the FCRA counterargument.
- Primary contrast: fresh Oracle V-ALL Max adaptive treatment versus the frozen official-only Max adaptive answer, blind-paired under Sol Medium.
- Diagnostic exit: determine whether the trace supports missing input, selection failure, application/adjudication failure, transfer failure, or instability; report absolute scores and all dimensions.
- Result: official-only Max adaptive scored 71.40; Oracle V-ALL Max adaptive scored 65.00 in one blind paired Sol Medium review. V-ALL lost 6.40 points and made the central FCRA error more definite.
- Diagnosis: broad information insufficiency is contradicted. The statute was present, Max selected it, and Max generated the exact-grant objection in iteration 1. It incorrectly defeated the objection in iteration 2 and preserved the error through iteration 6. Primary cause is legal application/adjudication failure.
- Narrow unresolved cause: the V-ALL aid supplies a changed-terms counteroffer example but no explicit FCRA negative contrast for an exact consumer-selected grant. Max appears to over-transfer the near-neighbor example. A targeted distinction may help; more generic context did not.
## Completed Task — SQLite Adaptive Packet Selection Sol High V1

- User authorization: design, freeze, run, analyze, and document the matched
  selector-model capability experiment in
  `experiments/sqlite-adaptive-packet-selection-sol-high-v1/`.
- Decision question: does exact free-form packet selection improve when only
  the selector changes from stored Luna Medium to fresh Sol High?
- Frozen contrast: reuse exact prior questions, B0/A1 packets, 160 units,
  prompt, resolved messages, schema, 8,000-character budget, qrels, 80% rule,
  and feasibility result. H1 cannot see L1 choices or evaluator-private data.
- Execution: four concurrent `chatgpt / gpt-5.6-sol / high` calls, with one
  technical-only retry per question. No retrieval, answer, judge, application,
  plugin, dependency, commit, push, or deployment work.
- Preflight: all 40 prior manifest hashes and 15 experiment checks passed;
  model construction and four focused tests passed.
- Execution: 4/4 H1 packets were valid on attempt 1. No retry, retrieval,
  answer, judge, fallback, wrapper error, invalid ID, or budget error occurred.
- Result: B0 `0.283333`, A1 `0.583333`, L1 `0.497222`, and H1 `0.491667`.
  H1 improved two questions versus L1, tied one, and harmed RB-02 by `0.400000`.
- Decision: A1 remains the observed leader. H1 missed staged-system authority
  at `0.084291` and caused material losses. Stop selector-model escalation.
  If selection is tested again, change the candidate-visible structure with an
  issue-to-unit ledger. Do not repeat free-form selection with a stronger model.
- Exit condition: satisfied. Exact metrics, 141 transitions, every loss,
  resources, provenance, and complete artifacts are preserved.
## Completed Task — W1C Luna Selector-Only Replay

- User authorization: on `2026-09-01`, run one bounded Luna Medium test that
  reuses old Wave 1C failure artifacts and adds only the final answer-selection
  step.
- Scope: the three original combined-law matters from
  `fcra-wave-1c-independent-law-verifier-v1`: `W1C-DENIAL`,
  `W1C-COUNTEROFFER`, and `W1C-ACCOUNT`. The stored treatment harmed denial
  by `-6.500`, improved counteroffer by `+9.300`, and harmed account by
  `-2.600` in exact blind paired review.
- Design boundary: reuse each exact stored control answer and exact stored
  Statement A answer; give a fresh `chatgpt / gpt-5.6-luna / medium` selector the
  frozen question, fixed facts, complete clean official authority, and two
  neutral position-balanced answers; require selection of one exact answer
  without rewriting or merging.
- Calls authorized: three Luna Medium selector calls plus technical retries
  allowed by the frozen protocol. No new draft, verifier, revision, Sol judge,
  application, prompt-default, source, plugin, commit, push, or deployment
  work.
- Primary endpoint: exact selection of the answer previously preferred in the
  frozen blind pair judgment and confirmed by the source-grounded manual
  record. This is a
  repeated mechanism probe, not new question coverage or a product-default
  decision.
- Integrity: all exact source, question, answer, prompt, schema, label, model,
  path, count, and separation checks passed. Three Luna Medium calls completed
  on attempt 1. No judge, answer, verifier, revision, research, retry,
  replacement, or excluded cell occurred.
- Result: Luna selected the frozen preferred answer on counteroffer and
  account but selected the worse Statement A answer on denial. Target accuracy
  was `2/3`; the strict `3/3` gate failed.
- Reused exact-hash quality: per-cell target `92.350`, selector `90.183`,
  always Statement A `89.317`, and always control `89.250`.
- Cause: the denial selector focused on deadline calibration and notice detail
  but missed the treatment answer's reopened fixed causation fact and added
  release hold. All three selections were Candidate B, so position preference
  is plausible but untested.
- Decision: the exact selector does not advance. Do not add agents, debate, or
  synthesis. The smallest next test is a separately authorized three-call
  exact label swap with all other inputs unchanged.
- Evidence: `experiments/w1c-luna-selector-only-replay-v1/results-v1.md`.
- Verification: frozen no-call preflight, exact-answer hash resolution,
  deterministic analysis, candidate-context leakage scan, Python compilation,
  `167` repository tests, `git diff --check`, and final Graphify refresh pass.
- Next action: none authorized.
