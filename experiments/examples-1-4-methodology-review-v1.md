# Examples 1–4 Methodology Review, Version 1

Status: **complete; standards implemented for future AltBench experiments**

## Verdict

The experiments produced useful evidence, but the method often found its most
important validity problem after calls or after a later task challenged the
first explanation. The repeated weakness was not lack of care in running many
calls. It was failure to prove, before interpretation, that the source packet,
evaluator, model identity, comparison, and intermediate-to-final handoff tested
the stated cause.

The new standard therefore puts four controls before any causal claim:

1. discussion and decision record;
2. proposition-level source-to-score coverage;
3. frozen rival hypotheses and matched contrast;
4. trace-based cause analysis from input through final answer and evaluation.

## Evidence reviewed

- Codex tasks `Experiments #1`, `Experiment #2`, `Experiment #3`, and
  `Example #4`, including their user discussion and final reports.
- The matched-budget focused-rules protocol, two frozen reviews, and cross-
  judge analysis in `focused-rules-matched-budget-transfer-v1/`.
- The failed context-dose setup and corrected-oracle work in
  `context-precision-v1/` and `context-precision-oracle-repair-v2/`.
- The direct-audit, check-card, H4, H5, and H1–H3 claim-to-authority artifacts.
- The canonical method in `experiment_methodolgies.md` and relevant entries in
  `current.md`, `contextmap.md`, and `decisions.md`.

## Example 1 — broad discovery, weak early calibration

### What was useful

- The discussion connected the product goal to scenario cards, bounded
  context, playbooks, model choice, and later matched-budget tests.
- It repeatedly narrowed broad ideas into runnable probes.
- It preserved a wrong Gemini version as history and later ran the corrected
  Gemini 3.7 lane.
- It recognized that equal call budgets and independent review were needed.

### Method issues

1. **The task contained too many linked experiments.** The hypotheses moved
   from context management to casebooks, playbooks, specialists, model effort,
   raw baselines, and judge reliability. Later conclusions depended on facts
   spread across many turns and artifacts.
2. **The initial confidence was too high.** A focused-rules gain of about
   `+2.013` was described as the best repeated pattern before independent
   review. A later outside regrade reported an approximately null effect. The
   regrade itself was not initially reproducible because its scratch artifacts
   were lost.
3. **One model identity was wrong.** Gemini 3.6 entered a high-effort synthesis
   intended to cover Gemini 3.7. This required a corrected run and synthesis.
4. **Small samples were described too broadly.** Several claims came from four
   matters in one legal family. They were useful directions, not general
   harness proof.
5. **The measurement problem appeared late.** Item checks and independent
   review became co-primary only after the holistic judge conflict.

### Standard added

Use one experiment folder and one decision question per probe. Freeze exact
model identity. Persist every independent review. Require item-level legal
evidence and independent confirmation before a small aggregate gain can
support promotion.

## Example 2 — better causal design, incomplete matter preflight

### What was useful

- The design compared focused rules with an equal-budget generic memo.
- Both arms shared the same draft, authority, rule summary, model, effort,
  output budget, and final auditor.
- Sol and Opus reviewed the same frozen neutral package separately.
- The final decision did not average the judges.
- The analysis found a repeated, treatment-caused RB-11 error that mattered
  more than the mean score.

### Data

- Sol found `R-G = -0.413`; Opus found `-0.056`.
- Both reviews found the same RB-11 harm: DeepSeek and Gemini resolved an
  unstated residence fact in the focused-rules arm.
- The run needed `64` attempts for `60` usable candidate outputs because four
  provider failures were preserved.
- RB-13 had a shared rule-summary overstatement. CX-09 had a conflict between
  a fixed fact and the supplied specific-reason rule. Both were weak evidence
  for the treatment.

### Method issues

1. **Question readiness passed despite packet defects.** The preflight did not
   catch the RB-13 and CX-09 problems later found by both reviewers.
2. **Retry history became part of the design during execution.** A third
   Gemini attempt needed express user authorization. The final record is
   honest, but the allowed attempt policy should have been complete before
   calls.
3. **Blind-package hashing was incomplete.** The top-level package manifest did
   not hash `authority.txt`; integrity was recoverable only through hashes
   inside each review input.
4. **Label balance had a hidden structure.** A/B position was balanced within
   model lanes but constant by matter, allowing position bias to appear as a
   matter effect.

### Standard added

Preflight the legal sufficiency and internal consistency of each matter, not
only novelty and file presence. Hash every blind-package component at the top
level. Balance labels across both models and matters. Freeze retry and
replacement rules before calls.

## Example 3 — fatal source-design defect

### What was useful

- The failed setup was preserved and labeled as giving no context-dose result.
- Missing cells were not converted to zero.
- The repaired version used exact legal-unit checks and did not pool with the
  invalid run.
- Later discussion compared competing explanations and corrected earlier
  overstatements.

### Data

- The `oracle` packet omitted operative text from § 1002.9(a)(1)(i)–(iv),
  § 1002.9(a)(2), and § 1002.9(c)(1)–(2), while those rules were scored in H1,
  H3, H4, and H5.
- The run completed `59/60` new candidate calls and `44/45` Sol judgments, but
  those dose comparisons were not causal evidence.
- The candidate arms shared a rule summary containing material absent from the
  varied authority packets. The evaluator checks also came from that fixed
  summary. Context size and legal coverage changed together.
- An intended Opus call used an unsupported effort setting and failed before
  generation.

### Method issues

1. **The packet name was trusted instead of audited.** `oracle` and
   `corrected` were treated as claims about completeness.
2. **The evaluator was not aligned with the treatment.** It scored legal units
   not present in the source condition being tested.
3. **Interpretation started before validity was settled.** Early explanations
   focused on context pressure, overlap, and attention. The source omission
   made those causes unidentifiable in version 1.
4. **Provider capability was not fully preflighted.** The independent-review
   effort setting was invalid.
5. **Historical comparison was initially too narrow.** The first answer about
   the diminished rule effect focused on the latest run and needed two user
   corrections before the wider experiment history was used.

### Standard added

Create a proposition-level candidate-source matrix before calls. The matrix
must include operative text, definitions, exceptions, and cross-references.
The evaluator must be valid for each arm's allowed evidence. Dry-probe exact
model, effort, and schema settings. A fatal coverage failure stops causal
interpretation.

## Example 4 — wrong first cause and untested handoff

### What was useful

- The later analysis correctly separated missing FCRA authority from genuine
  Regulation B execution errors.
- H4 was reclassified as confounded.
- H5 was run as a clean full-authority pilot, then H1–H3 were tested as a
  broader covered-question replication.
- The replication included exact source coverage before calls and correctly
  parked the mechanism after failing its gates.

### Data

- H4 evaluated detailed FCRA rules, but the candidate packet supplied mainly
  Regulation B §§ 1002.2 and 1002.9 and their comments.
- In the H4 verifier pilot, DeepSeek's ledger extracted the correct 90-day
  rule, but its final answer stated the opposite. Detection succeeded and
  transfer failed.
- The full-authority H5 pilot gained `+5.13` and reached `27/27` required items
  across three models.
- The H1–H3 replication gained only `+0.21`, reached `64/69`, and improved
  `5/9` cells. H3 declined `-1.98` on average.
- First judge requests in the H1–H3 replication used an unsupported schema
  keyword. They produced no judgments and all nine were rerun after repair.

### Method issues

1. **The first hypothesis was too broad.** Errors were called execution
   failures before checking whether the candidate had the FCRA rules.
2. **The H4 pilot could not test the whole claimed mechanism.** It asked a
   strict claim verifier to improve claims whose governing sources were absent.
3. **Intermediate correctness was mistaken for potential final correctness.**
   The final revision could ignore or reverse the ledger. The handoff was not
   an enforced invariant.
4. **One-matter success was unstable.** H5 supported replication, but not
   integration. The covered H1–H3 replication showed strong matter
   heterogeneity and no general gain.
5. **Structured judge schemas were batch-tested too late.** A one-request
   schema probe would have prevented a full rejected batch.

### Standard added

Test input sufficiency before model behavior. Treat detection, correction, and
final transfer as separate mechanisms. Require final answers to be compared
with intermediate findings when transfer is the theory. A single-matter pass
can authorize only replication. Dry-probe judge schemas before the run.

## Cross-example root causes

| Recurring issue | Evidence | Consequence |
|---|---|---|
| Source-to-score mismatch | Example 3 oracle; Example 4 H4 FCRA gap; Example 2 packet defects | Wrong cause attribution or invalid experiment. |
| Holistic-score overreach | Example 1 judge conflict; Example 2 cross-judge gain difference | Small score movement looked more certain than item evidence supported. |
| Weak preflight | Wrong Gemini version; unsupported efforts; rejected judge schemas | Extra attempts and corrected versions after calls. |
| Handoff loss | Correct DeepSeek ledger followed by opposite final answer | Intermediate work did not prove user-visible repair. |
| Matter and model heterogeneity | H5 pass versus H1–H3 fail; strong and weak model-specific effects | One average hid unstable treatment behavior. |
| Post-hoc diagnosis | Removing DeepSeek, outlier sensitivity, new checklist items | Useful explanation, but not valid primary evidence. |
| Missing durable context | Lost regrade artifacts and long thread history | Later tasks could not reproduce or understand why a test existed. |

## Implemented standard

Future AltBench experiments now use the repository skill at
`.agents/skills/run-altbench-experiment/`. Its scaffold creates:

- a discussion-origin record;
- a frozen protocol with rival hypotheses;
- source-to-score coverage;
- a freeze manifest;
- an append-only run log;
- machine analysis;
- manual legal review;
- a result page with data-based cause analysis and the next discriminating
  experiment.

Existing experiment artifacts remain unchanged. This avoids rewriting history
to match a later standard.

