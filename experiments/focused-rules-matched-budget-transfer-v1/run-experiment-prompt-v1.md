# Prompt for a New Codex Context

You are working in `/Users/bharris/Documents/ChatGPT/AltBench`.

Run the matched-budget focused-rules versus generic-second-opinion transfer
experiment in:

`experiments/focused-rules-matched-budget-transfer-v1/`

## First, orient and preserve project state

Read completely, in this order:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. Relevant entries in `decisions.md`
5. `experiments/experiment_methodolgies.md`
6. `experiments/focused-rules-matched-budget-transfer-v1/README.md`
7. `experiments/focused-rules-matched-budget-transfer-v1/test-protocol-v1.md`
8. `experiments/samples/RegBFCRAQuestions.md`
9. The nearest prior focused-specialist and matched-pass protocols, runners,
   analyses, and manual reviews identified by `contextmap.md`

Inspect `git status`. Preserve all unrelated user changes. Do not commit,
push, deploy, or modify application code, saved Harness configuration,
Workspace behavior, or production prompts.

Update `current.md` before calls to record this experiment as the active,
user-authorized goal.

## Required outcome

Complete the experiment exactly as specified in `test-protocol-v1.md`.

The experiment must determine whether a focused rules decision memo (`R`)
beats an equal-budget generic independent second-opinion memo (`G`) on four
new answerable-now matters.

Do not revive the old S1 conclusion as a premise. Treat the effect as unknown.

## Before any model call

1. Prepare the four matters named in the protocol.
2. Verify answerability and novelty by repository search.
3. Add only decisive facts needed for a current answer.
4. Build and legally review the matched primary-authority packets, short rule
   summaries, private required-issue checks, and critical-error guards.
5. Confirm that candidate materials do not contain the held-out answers or
   private evaluator controls.
6. Verify exact provider, model, and effort availability.
7. Create the runner, analyzer, frozen schedules, and append-only manifests by
   adapting the nearest prior experiment. Do not build a generalized
   framework.
8. Create and hash a freeze manifest. Run a no-call preflight that validates
   every expected input, output path, balanced order, and model identity.
9. Record exact expected call counts.

If the design cannot meet the protocol, stop before paid calls and explain the
specific conflict. Do not silently weaken novelty, answerability, context
matching, or model matching.

## Run and recovery rules

Run candidate model lanes in parallel when safe. Use the frozen schedules.

The user has intermittent internet. Retry only a genuine connection or
provider-availability failure. Preserve the first attempt and retry history.
Never replace or rerun non-empty usable output, even if it is weak, malformed,
or over its word limit.

Keep the user informed at least once per minute during long calls.

## Primary review

Run the frozen Sol Medium blinded paired review for `R-final` versus `G-final`.

Analyze holistic scores, required-issue statuses, incorrect treatments,
critical-error guards, calls, tokens, latency, word limits, and failures.

Read every memo and final answer yourself before writing a behavioral or legal
conclusion.

Create a blind Opus package and a separate withheld mapping exactly as required
by the protocol. Confirm that the blind package contains no Sol results,
condition names, model names, or prior conclusions.

Write the full primary artifacts to this experiment folder. Update only these
parts of `results-v1.md`:

- Frozen experiment
- Shared artifact index
- Primary runner review

Leave the Independent Opus review, Reconciliation, and Decision sections
pending. Do not infer what Opus will decide.

## Verification and handoff

Run:

- focused script compilation and preflight;
- analyzer validation;
- `uv run pytest -q`;
- `npm --prefix web run build`;
- `git diff --check`.

Verify freeze hashes and exact completed-call counts.

Update `current.md`, `contextmap.md`, and append `decisions.md` with the primary
result and the fact that independent review remains pending.

Then stop. Report:

1. primary R−G result;
2. checklist and critical-error result;
3. integrity and resource result;
4. exact blind-package path;
5. confirmation that Opus has not been pre-exposed to Sol results through its
   package; and
6. the path to `opus-independent-review-prompt-v1.md` for the next step.

