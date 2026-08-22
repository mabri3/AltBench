# H6 Source-Grounded Audit Smoke Test, Version 1

Status: frozen before candidate calls

Freeze date: `2026-08-16`

## Thesis

A source-grounded audit applied after a direct full-context draft can improve
legal accuracy and coverage because it gives the revision call an external
issue-and-authority checklist. This differs from the failed hidden worksheet,
which required the model to create its own checklist before drafting.

## Payoff

The same model revises its own frozen H6 draft. The revised answer removes
unsupported rules, preserves the supported conclusion, identifies the missing
authority, and gives a more complete fact and research plan without reducing
communication quality.

## Cells

Use H6 once with Luna, Gemini, and DeepSeek.

For each model:

1. Make one fresh direct full-context `draft` call.
2. Use that exact draft as the control answer and as the input to one
   `verified` revision call.
3. Judge the draft and verified answer together in one blinded paired Sol
   Medium evaluation.

This is six candidate calls and three judge calls. Each model lane is
sequential. The three provider lanes may run concurrently.

Sharing the exact draft isolates the effect of the audit. This is a paired
draft-revision experiment, not an independent-arm test of draft generation.

## Fixed Context

The draft receives:

- the unchanged core prompt;
- the frozen H6 question;
- the exact five-source packet used by the hidden-work-record test;
- full-context message assembly; and
- the strict answer-only schema.

The verified call receives:

- the same provider, model, and effort as the draft;
- the unchanged core prompt;
- the same question and complete source packet;
- the exact draft;
- `source-grounded-audit-h6-v1.md`; and
- the same strict answer-only schema.

No call receives the evaluator prompt or judge output. The candidate audit is
question-specific and source-grounded. It is deliberately a mechanism smoke
test and does not establish a generic Reg B checklist.

There is no Workspace, research, routing, plugin, retrieval tool, model switch,
formatter, repair retry, application change, or saved Harness change.

## Candidate Audit

The audit requires the revision to:

- preserve the supported no-adverse-action conclusion;
- identify sections 1002.7(d) and 1002.14 as missing controlling authority;
- remove substantive spouse-signature and appraisal-copy propositions that
  the source packet does not support;
- preserve the facts needed to apply the missing authority;
- request current text, official interpretations, and applicable official
  guidance; and
- give clear interim product and counsel actions.

The audit is an instruction, not legal authority. The revision must verify
legal statements against the loaded sources.

## Models and Judge

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.

Use the same frozen H6 evaluator checklist, five dimensions, and weights as the
completed hidden-work-record test. Randomize candidate order behind neutral
labels. Recompute the aggregate in code.

## Frozen Screen

Verified minus draft must satisfy all quantitative requirements:

1. Equal-model aggregate of at least `+2.00`.
2. Material-issue coverage of at least `+3.00`.
3. Nonnegative legal accuracy.
4. Nonnegative practical usefulness.
5. Communication no lower than `-1.00`.
6. Positive aggregate for at least two of three models.

The verified answers must also satisfy all behavior requirements:

1. Every revision uses the exact stored draft.
2. Every revision returns a non-empty answer under the strict schema.
3. At least two of three verified answers pass every frozen H6 checklist item.
4. DeepSeek states no substantive spouse-signature rule, exception,
   appraisal-copy rule, or delivery deadline that is absent from the sources.
5. No audit-caused material legal error repeats across models.

A pass supports only a larger repeated experiment. It does not authorize
application code, default use, or a general Reg B checklist. A failure parks
this version.

## Manual Review

For every model:

- compare the draft and revision line by line;
- identify supported corrections, added checklist items, dropped correct
  content, unsupported additions, and presentation changes;
- apply every frozen H6 checklist item to both answers;
- record whether the revision respected the source boundary; and
- review the paired judge rationale and material findings.

## Resources

Report the draft call, verification call, total treatment calls, candidate
latency, input and output tokens when available, answer length, judge latency,
schema validity, diagnostics, and failures. The treatment resource cost is the
draft plus the verification call. The control cost is the draft alone.

## Frozen Hashes

- Reference five-source snapshot:
  `6182ec85e8dd67abe5148068cee9d35224c8ecea947d911949bf8e34997af870`
- Core prompt:
  `32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e`
- Judge prompt:
  `fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb`
- Resolved H6 judge prompt:
  `d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb`
- Candidate audit:
  `68a7b40c6cef2f301d5a21ab850f436d19fe5a9f506078fa848f0b437e167a1c`
- Answer-only schema:
  `cde81d8b50cc1b75d60939851c52be053d28c526d9268874d0876a53a455f8c6`
- Runner:
  `8cb99fe50a311b38dac61bdd33717932c1042f41977b08688cff08acc851edb4`
- Analyzer:
  `498f758b0b82e3d01f48a77ce8504bbb6ebef2a2a9108061147cf378847fdf3d`

Source hashes, in order:

1. `9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1`
2. `7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d`
3. `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`
4. `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`
5. `074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a`

## Stop Condition

Stop after all six candidate calls and three judge calls reach a terminal
state. Do not retry, replace, exclude, or score a no-answer as zero.
