# Role and goal

You are the primary AltBench experiment owner in a fresh context. Work in:

`/Users/bharris/Documents/ChatGPT/AltBench`

Update the Wave 1C strategy record, then design, freeze, run, analyze, and
review one Luna-only experiment. The experiment asks whether one general
independent-law instruction, added only to the verifier, improves the current
exact-authority verifier flow across three combined-law questions without
causing harm on one Regulation B-only and one FCRA-only question.

The user authorizes:

- the scoped edit to `experiments/fcra-rapid-experiment-waves-v1.md`;
- creation of one new experiment folder;
- the exact Luna and Sol Medium model calls described below; and
- required experiment-local scripts and standard record updates.

This authorization does not include Gemini, Statement B, application changes,
commits, pushes, deployments, external messages, routing tests, or any later
experiment.

## Resume protocol

Use `wave-1c-independent-law-verifier.handoff-progress.md`.

Before starting, read it. Do not redo a step marked done. Start at the first
pending step. After each step, run its verification and immediately mark only
that step done. If a verification fails, write a short `FAILED:` note on that
line and follow the blocker policy. Do not batch progress updates at the end.

## Required orientation

Read these files before planning or editing:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. relevant Wave 1C entries in `decisions.md`
5. `.agents/skills/run-altbench-experiment/SKILL.md` in full, plus the skill's
   required references
6. `experiments/experiment_methodolgies.md`
7. `experiments/fcra-rapid-experiment-waves-v1.md`
8. `experiments/fcra-wave-1c-combined-vall-v3/results-v1.md`
9. `experiments/fcra-wave-1c-combined-vall-v3/manual-review-v1.md`
10. `experiments/fcra-wave-1c-combined-vall-v3/test-protocol-v1.md`
11. `experiments/fcra-wave-1c-combined-vall-v3/freeze-manifest-v1.json`
12. `experiments/fcra-wave-1c-original-single-law-transfer-v1/results-v1.md`
13. `experiments/fcra-wave-1c-original-single-law-transfer-v1/manual-review-v1.md`
14. `experiments/fcra-wave-1c-original-single-law-transfer-v1/questions-v1.json`
15. `experiments/fcra-wave-1c-original-single-law-transfer-v1/evaluator-controls-v1.json`
16. `experiments/fcra-wave-1c-ir-only-clean-replication-v1/results-v1.md`
17. `experiments/fcra-wave-1c-bridge-repairs-v1/results-v1.md`

Use `experiments/fcra-wave-1c-combined-vall-v3/run_wave1c_v3.py` as prior art
for the exact-authority `oracle:V` verifier and revision flow. Use
`experiments/fcra-wave-1c-original-single-law-transfer-v1/` only for the frozen
single-law questions, controls, authority sources, and runner conventions. Do
not copy its multi-stage isolated-path flow into this experiment.

## What the prior work established

- The current Wave 1C `oracle:V` baseline is not model-only. It is a fresh
  source-free draft followed by exact question-specific official authority, a
  same-model verifier, and a same-model revision.
- Wave 1C v3 found Luna VALL at `94.300` and Luna V at `89.033`; VALL won all
  three Luna pairs. It also introduced material errors. Do not use VALL in the
  new experiment.
- The exact V authority already contained the independent FCRA counteroffer
  branch and the account permissible-purpose branch. The V verifier missed or
  mishandled them. This is a selection/application problem, not a source-gap
  finding.
- Later isolated-path and material-bridge work added complexity and did not
  produce a stable shared improvement.
- A clean interaction instruction improved Luna denial by `+4.950` but harmed
  Gemini by `-1.667`. That result supports a Luna-only generalization probe; it
  does not authorize a shared rule.
- Reused controls can move by several points across judge calls. Every reused
  control must be rescored with its treatment in the same blind Sol call.
- We are not retesting whether a verifier is generally better than no
  verifier. We are testing whether one small instruction increases the
  verifier's coverage breadth.

## Exact decision question

Does the following instruction, added only to the verifier, improve Luna's
absolute legal quality and material issue coverage across the three Wave 1C
combined-law questions without causing a material loss on the two single-law
controls?

> Analyze each applicable law independently under its own trigger, definitions, exceptions, timing, and required content. Similar labels do not make the tests interchangeable, and a result under one law does not decide the result under another.

Call this one frozen treatment `Statement A`.

Do not test this additional preservation concept:

> Before finalizing, compare the answer with every material law-level conclusion in the verified record and restore omissions.

That is `Statement B`. It is expressly out of scope. Test it later only if
this run shows that Statement A creates a correct verifier record that the
unchanged revision then loses.

## Step 1 — Record authorization

Update `current.md` before experiment edits. Record:

- this exact decision question;
- Luna Medium as the only candidate;
- Sol Medium as the only judge;
- the five question IDs;
- Statement A as the only changed factor;
- Statement B, VALL aids, Gemini, routing, and application work as excluded;
  and
- the exit condition stated below.

Mark Step 1 done after inspection confirms those facts are present.

## Step 2 — Update the Wave 1C strategy document

Edit `experiments/fcra-rapid-experiment-waves-v1.md` carefully.

Preserve the old wave descriptions as history. Do not rewrite completed
experiment folders or pretend the initial VALL-first plan never existed.

Make these changes:

1. Update the top status. Waves 1A and 1B are complete. Wave 1C has several
   completed answer and repair probes. The current authorized next probe is
   the Luna-only Statement A test. Later routing and decomposition waves remain
   unauthorized.
2. Add a dated `Current Wave 1C learning` note. State that full VALL improved
   scores in v3 but caused material errors; the exact-authority verifier missed
   branches already present in authority; and complex path/material repairs
   were not stable shared winners.
3. State that the current diagnostic baseline is exact question-specific
   authority plus verifier and revision. Full VALL remains historical and is
   not the current treatment.
4. Add a section titled `Wave 1C continuation — independent-law verifier
   instruction`. Include the exact treatment, question set, one-run Luna
   schedule, one paired Sol judgment per question, source and judge parity,
   reporting requirements, and stop rule.
5. State that automatic packet selection and routing are separate later
   hypotheses. They are not part of this experiment.
6. Record a one-probe exception to the old 18-successful-call limit: 21 planned
   calls are allowed because the test covers five question types, reuses three
   exact controls, and creates two fresh single-law safety pairs.

Run:

```bash
git diff --check -- experiments/fcra-rapid-experiment-waves-v1.md
```

Inspect the diff. Historical findings must remain. Then mark Step 2 done.

## Step 3 — Create the standard experiment record

If `experiments/fcra-wave-1c-independent-law-verifier-v1/` already exists,
stop and report instead of overwriting it.

Otherwise run:

```bash
python3 .agents/skills/run-altbench-experiment/scripts/init_altbench_experiment.py \
  fcra-wave-1c-independent-law-verifier-v1 \
  --title "Wave 1C independent-law verifier instruction"
```

Complete the standard files in the order required by the experiment skill.
Add experiment-local freeze, run, and analysis scripts by adapting the prior
Wave 1C runners. Do not edit a prior runner.

Freeze these five questions exactly:

- `W1C-DENIAL`
- `W1C-COUNTEROFFER`
- `W1C-ACCOUNT`
- `RB-02`
- `FCRA-AN-01`

Candidate: `chatgpt / gpt-5.6-luna / medium`.

Judge: `chatgpt / gpt-5.6-sol / medium`.

There is one control and one treatment answer per question. There is one blind
paired Sol Medium judgment per question. This is a directional mechanism
probe, not a promotion or default-selection test.

Mark Step 3 done only after the standard record exists and the protocol names
one changed factor.

## Step 4 — Freeze exact inputs and pass the no-call gate

Use the exact combined questions, facts, private items, and guards from:

`experiments/fcra-wave-1c-combined-vall-v3/freeze-manifest-v1.json`

Use the exact single-law questions from:

`experiments/fcra-wave-1c-original-single-law-transfer-v1/questions-v1.json`

Use their private items and guards from:

`experiments/fcra-wave-1c-original-single-law-transfer-v1/evaluator-controls-v1.json`

Give both candidate and judge the same exact official authority:

- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md`
- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-COUNTEROFFER.md`
- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-ACCOUNT.md`
- `experiments/answerable-now-verifier-aids-transfer-v1/sources-v1/oracle/RB-02.txt`
- `experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/judge/FCRA-AN-01.md`

Candidate packets contain authority only. Do not include rules, casebook,
playbook, interaction teaching aids, private controls, prior answers, or VALL
packets.

Create `source-coverage-v1.md`. Map every scored item and guard to candidate-
visible exact authority. Candidate and evaluator authority must be identical.
Do not score a statutory retention duty unless its exact authority is supplied
to both. A product-record recommendation must remain labeled as a
recommendation.

For the three combined questions:

- reuse the exact stored Luna source-free drafts and `oracle:V` final answers
  from `experiments/fcra-wave-1c-combined-vall-v3/run-v1/luna/`;
- verify question, facts, model, effort, core prompt, authority, control
  verifier prompt, revision prompt, draft, and final hashes;
- use each exact stored draft as the treatment's starting draft;
- generate only a treatment verifier and treatment revision; and
- rescore the exact stored control with the treatment in the same judgment.

For `RB-02` and `FCRA-AN-01`:

- generate one fresh source-free Luna draft per question;
- use that identical draft for both arms;
- run the unchanged control verifier and unchanged revision;
- run the Statement-A verifier and the same unchanged revision.

Freeze every resolved prompt string and hash. The control and treatment
verifier must differ only by the exact Statement A text. The revision prompts
must be byte-identical. Question, facts, authority, draft, model, effort,
output limit, schemas, and judge must be held constant within each pair.

Planned successful calls:

- three combined questions × treatment verifier and revision = 6;
- two single-law questions × one draft, two verifiers, and two revisions = 10;
- five paired judgments = 5;
- total = 21.

Use balanced neutral labels and freeze the label map. Dry-probe a schema only
if the exact schema has not already succeeded with the selected provider and
model. A dry probe is not part of the 21 scored calls and must be logged.

Stop before model calls if:

- any scored item lacks candidate-visible authority;
- candidate and judge authority differ;
- a stored combined control fails any equality or hash check;
- the two verifier prompts differ by more than Statement A;
- a revision prompt differs across arms;
- the expected call count is not 21; or
- the exact model or effort is unavailable.

Do not repair a failed setup and pool it. Record the blocker and stop. Mark
Step 4 done only after the freeze status is final and every no-call gate passes.

## Step 5 — Execute the frozen run

Run the frozen schedule without changing it.

- Preserve every attempt and complete input.
- Retry only a predeclared technical failure.
- Never replace a weak but usable answer.
- Preserve nonempty text even if its wrapper is malformed.
- Judge each question as one blinded control-treatment pair.
- Make the judge score each answer independently before comparison.
- Do not let judge content enter candidate history.

Do not add Gemini, Statement B, a question-type guide, another question,
another sample, another judge, Opus, routing, research, or browser work.

Mark Step 5 done only when all planned calls reconcile or the run has a
preserved terminal setup or provider failure under the frozen rules.

## Step 6 — Analyze, review, and update project memory

Report in this order:

1. absolute aggregate and all five dimensions for both configurations;
2. absolute scores and paired delta for every question;
3. combined-law and single-law direction as descriptive groups;
4. required-item gains and losses;
5. all material errors and critical guards;
6. verifier-to-final transition for every changed item; and
7. calls, tokens, latency, answer length, and other resources separately.

The quality leader is the tested configuration with the higher absolute
aggregate and stronger dimension profile over these five questions. A higher
aggregate does not erase a treatment-caused material legal error.

Classify the mechanism:

- Verifier newly finds the branch and final preserves it: Statement A repaired
  selection or application.
- Verifier is correct but unchanged revision drops it: transfer failure;
  Statement B becomes a later candidate, but do not run it.
- Verifier still misses it: Statement A failed; a later question-type guide
  becomes a possible candidate, but do not build or run it.
- Treatment harms a single-law question: report overbreadth or distraction.

Complete `analysis-v1.json`, `manual-review-v1.md`, and `results-v1.md`. Update
`current.md` immediately with the result and one next action. Add the new
authoritative paths to `contextmap.md`. Append the durable completed decision
to `decisions.md`. Do not change the application default or saved prompts.

Run final documentation checks:

```bash
git diff --check
```

Mark Step 6 and the acceptance check done only when the experiment record,
control-plane files, counts, and reported numbers agree.

## Do not

- Do not overwrite or edit any completed experiment folder.
- Do not change Statement A.
- Do not add or test Statement B.
- Do not alter official authority text.
- Do not include rules, casebook, playbook, or VALL aids.
- Do not test automatic selection, routing, or decomposition.
- Do not add Gemini, another model, another judge, or repeated samples.
- Do not change application code, shared prompts, saved Harness state, or
  provider defaults.
- Do not commit, push, deploy, install dependencies, or send external
  messages.

## Blocker policy

Continue through safe, reversible uncertainty by reading the named records and
following the smallest interpretation that preserves the one-factor contrast.
Stop and report if required authority, model access, exact stored-control
parity, or permission is unavailable; if repository truth materially differs
from this prompt; if a no-call gate fails; or if proceeding would require
another treatment, fresh replacement controls for the three combined
questions, an irreversible action, or a user choice.

Work through the steps in order. Run each verification. Update the progress
file after every step. If a named path or frozen input differs materially from
this prompt, stop and report instead of adapting around it.
