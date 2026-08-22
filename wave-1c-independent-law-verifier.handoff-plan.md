# Wave 1C Independent-Law Verifier Instruction — Handoff Plan

## Goal

Update the Wave 1C strategy record and run one directional Luna experiment
that changes only the verifier instruction. Test whether one general
independent-law instruction improves coverage across three combined-law
questions while remaining safe on one Regulation B-only and one FCRA-only
question.

## Frozen treatment

Add this exact text only to the verifier prompt:

> Analyze each applicable law independently under its own trigger, definitions, exceptions, timing, and required content. Similar labels do not make the tests interchangeable, and a result under one law does not decide the result under another.

Do not add a final-preservation instruction. Do not change authority, the
revision prompt, the core prompt, questions, facts, output limits, model,
effort, or judge.

## Step 1 — Orient and record authorization

Read, in order:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. the relevant Wave 1C entries in `decisions.md`
5. `.agents/skills/run-altbench-experiment/SKILL.md` and its required
   references
6. `experiments/experiment_methodolgies.md`
7. the prior records named in the prompt

Record the user's authorization and this exact scope in `current.md` before
creating experiment artifacts.

Verification: `current.md` must name the Luna-only control-versus-Statement-A
test, all five question IDs, Sol Medium, and the no-Statement-B boundary.

## Step 2 — Correct the Wave 1C strategy record

Edit `experiments/fcra-rapid-experiment-waves-v1.md` without rewriting its
historical experiment descriptions.

- Update the status so it no longer says Wave 1C stopped at version 1.
- Add a dated current-learning note that explains:
  - exact authority plus verification is the current minimal baseline;
  - full VALL improved aggregate quality in Wave 1C v3 but introduced material
    errors and is not the current diagnostic treatment;
  - the exact authority already contained the missed counteroffer and account
    branches, so the observed baseline errors were verifier selection or
    application errors;
  - complex isolated-path and material-bridge repairs did not produce a stable
    shared improvement;
  - automatic packet selection and routing are later hypotheses and are not
    part of the current test.
- Add a `Wave 1C continuation — independent-law verifier instruction` section
  with the exact treatment, five questions, Luna-only design, Sol Medium
  scoring, decision rule, and stopping boundary.
- Mark the earlier VALL-only instruction as historical and superseded for this
  probe. Do not delete it.
- State that this one five-question probe may plan 21 successful calls because
  it reuses three exact controls and adds two single-law safety pairs. This is
  a recorded exception to the earlier 18-call rapid-probe limit.

Verification: run `git diff --check -- experiments/fcra-rapid-experiment-waves-v1.md`
and inspect the diff to confirm that historical results remain present.

## Step 3 — Scaffold and freeze the experiment

Create a new experiment only if this path does not exist:

`experiments/fcra-wave-1c-independent-law-verifier-v1/`

Use the repository experiment initializer. Complete the standard origin,
protocol, source-coverage, freeze, run-log, analysis, manual-review, and result
roles.

Questions:

- `W1C-DENIAL`
- `W1C-COUNTEROFFER`
- `W1C-ACCOUNT`
- `RB-02`
- `FCRA-AN-01`

Candidate: `chatgpt / gpt-5.6-luna / medium`.

Judge: `chatgpt / gpt-5.6-sol / medium`.

Control: the current exact-authority verifier and revision flow.

Treatment: the same flow with only the frozen independent-law instruction
added to the verifier.

Use one answer per arm and question. Use one blind paired judgment per
question. The run is directional and cannot promote a default.

## Step 4 — Prove source and control parity before calls

Use these exact question records:

- Combined questions and controls:
  `experiments/fcra-wave-1c-combined-vall-v3/freeze-manifest-v1.json`
- Single-law questions and controls:
  `experiments/fcra-wave-1c-original-single-law-transfer-v1/questions-v1.json`
  and `evaluator-controls-v1.json`

Use these candidate-and-judge authority files:

- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md`
- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-COUNTEROFFER.md`
- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-ACCOUNT.md`
- `experiments/answerable-now-verifier-aids-transfer-v1/sources-v1/oracle/RB-02.txt`
- `experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/judge/FCRA-AN-01.md`

Do not provide rules, casebook, playbook, VALL packets, private controls, or
prior answers to the candidate.

Map every scored proposition and guard to the exact authority visible to both
candidate and judge. Do not score a statutory retention duty unless its exact
authority is supplied to both. Product-record recommendations may remain
recommendations and must not be described as statutory duties.

For the three combined questions, reuse the exact stored Luna `oracle:V`
source-free drafts and final control answers from
`experiments/fcra-wave-1c-combined-vall-v3/`. Verify their hashes and resolved
control prompts before freeze. Generate only the treatment verifier and
treatment revision from the same stored draft.

For `RB-02` and `FCRA-AN-01`, generate one fresh source-free Luna draft per
question, then branch that exact draft into control and treatment verifier and
revision paths.

Freeze the complete resolved control and treatment verifier strings, the
unchanged revision string, all questions, authority files, stored controls,
label maps, schedules, and expected call count.

Planned successful calls:

- 6 treatment calls for the three combined questions;
- 10 candidate calls for the two fresh single-law pairs;
- 5 blind Sol Medium judgments;
- 21 total.

Stop before calls if a stored combined control does not match the stated
model, question, authority, core prompt, verifier prompt, revision prompt, or
source-free draft. Do not silently replace it with a fresh control or change
the planned count.

## Step 5 — Run the frozen schedule

Run only after the no-call gate passes.

- Preserve every attempt.
- Retry only a predeclared technical failure.
- Never replace a weak usable answer.
- Rescore each reused control in the same blind Sol judgment as its treatment.
- Do not add Gemini, Statement B, another instruction, another question,
  another repetition, another judge, or an Opus review.

## Step 6 — Analyze the mechanism and report the result

Report:

1. absolute aggregate and all five absolute dimensions for control and
   treatment;
2. each question's absolute dimensions and paired delta;
3. required-item repairs and losses;
4. material errors and guard results;
5. combined-law versus single-law direction, without claiming a matched
   law-count effect;
6. verifier-to-final traces for every changed item; and
7. calls, tokens, latency, answer length, and other resources separately.

Interpretation:

- If the verifier finds a previously missed branch and the final preserves it,
  Statement A repaired selection or application.
- If the verifier becomes correct but the final drops the item, classify that
  as transfer failure and name Statement B as a later candidate. Do not run it.
- If the verifier still misses the item, Statement A failed. A later
  question-type guide is the next possible candidate. Do not build it.
- Any correct-to-incorrect or correct-to-missing transition requires manual
  review even when aggregate quality rises.

Update `current.md`, `contextmap.md`, and append the completed decision to
`decisions.md`. Stop after the result. Do not promote or modify application
code.

## Guardrails

- Do not modify any completed experiment folder.
- Do not alter the exact treatment text.
- Do not add Statement B.
- Do not edit official authority text.
- Do not add authored rules, casebooks, or playbooks.
- Do not test routing or automatic material selection.
- Do not add Gemini or another judge.
- Do not run repeated samples.
- Do not change application code, prompts outside the new experiment, saved
  Harness state, or provider defaults.
- Do not commit, push, deploy, or send external messages.

## Done when

The Wave 1C strategy document reflects the verified history and current test;
the new experiment has a valid frozen record and source-coverage gate; all 21
planned successful calls are reconciled or a setup blocker is preserved; the
five paired results include all absolute dimensions and item-level review; and
the control-plane files point to the result and one next action.
