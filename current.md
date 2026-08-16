# Current Project State

Last updated: `2026-08-16`

## Active Goal

Run the authorized one-question, four-condition Luna smoke test for the
accepted passive Regulation B playbook.

## Why This Goal Now

The user authorized the proposed Luna smoke test on 2026-08-16. Its purpose is
to detect an early playbook signal and verify the protocol before deciding
whether to run the repeated multi-question suite.

## Current Phase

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
- Exit: wait for user and lawyer review. If the drafts are accepted, prepare a
  matched playbook protocol only after separate authorization. No model
  experiment, application change, or saved configuration change occurred.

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

- Freeze the held-out question, private checklist, content hashes, condition
  order, current prompts, temporary Harness, Luna model, and Sol judge.
- Run and evaluate the four conditions without retries, then report both
  playbook contrasts and the result's one-observation limit.

### Next

1. Complete and verify the four-observation smoke test.
2. Use the result to decide whether to run the repeated multi-question suite.
   Workspace and automatic selection remain parked.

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
  reranking, and PDF/Word ingestion disabled pending replay and lawyer review.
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
- [ ] Complete four fresh Luna Raw answers and four paired Sol evaluations for
  the frozen A/B/C/D smoke question with no retries.
- [ ] Report B minus A and D minus C separately, including issue coverage,
  material errors, source use, calls, tokens, latency, and cost.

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
- [x] The starter configuration is restored to built-ins only; all five candidates remain experimental and disabled by default.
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

## Next Resume Action

If the user continues this experiment line, read
`experiments/reg-b-casebook/experiment_thoughts.md` first. Then select and
resume the authorized one-question A/B/C/D Luna smoke test from its frozen
protocol and run records. Do not expand it to the full suite, change application
code, or promote content loading without new authorization.
