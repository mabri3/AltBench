# Regulation B Markdown Worksheet Test

Status: frozen before candidate calls

Protocol version: `worksheet-markdown-test-v1`

Freeze date: `2026-08-16`

## Question

Does requiring the model to visibly complete a generic legal-analysis
worksheet in the same Answer call improve attention, coverage, and source-limit
behavior relative to the same combined source packet without the worksheet?

## Mechanism

The treatment appends `analysis-worksheet-markdown-v1.md` to the current core
Answer prompt. The model must visibly complete classification, boundary,
timing, source-status, branch, consistency, and final-answer sections.

The worksheet is generic. It contains no held-out question label, legal
section number, deadline, scenario fact, dollar amount, or predetermined legal
answer. It is a prompt-only output contract. It is not a structured response
schema and has no host validator or repair call.

## Treatments

Both treatments receive the same sources in the same order:

1. CFPB Regulation B section 1002.9 and interpretations.
2. CFPB Regulation B section 1002.2 and interpretations.
3. `matched-rule-summary-v2.md`.
4. `casebook-v2.md`.
5. `adverse-action-playbook-v2.md`.

- `control`: unchanged core Answer prompt.
- `worksheet`: the same core prompt plus the frozen worksheet Markdown.

The sole planned causal variable is the worksheet instruction. The judge
prompt is identical across treatments and does not require a worksheet, so the
control is not penalized for omitting one.

## Cells

Use H2, H5, and H6 from the completed full suite. Run Luna, Gemini, and
DeepSeek under both treatments with two fresh repetitions. Total: `36` Raw
answers and `36` paired Sol evaluations.

Each provider has one sequential 12-cell lane. Run the three provider lanes at
the same time. The literal runner order balances control and worksheet across
the first and second positions:

1. H2 repetition 1: control, worksheet.
2. H5 repetition 1: worksheet, control.
3. H6 repetition 1: control, worksheet.
4. H2 repetition 2: worksheet, control.
5. H5 repetition 2: control, worksheet.
6. H6 repetition 2: worksheet, control.

## Fixed execution

- Analyze the Raw arm only.
- Use one candidate Answer call and `full_context`.
- Disable Workspace, research transports, plugins, routing, and stage-note
  carry.
- Keep Staged as unpooled application overhead.
- Keep the current saved prompts and temporary one-stage Harness.
- Use the same questions and evaluator checklists as the completed playbook
  repair replay.
- Use one blinded `chatgpt / gpt-5.6-sol / medium` judge for every cell.
- Do not retry or exclude a completed weak answer.
- A Raw no-answer or evaluation error remains in the manifest and is not
  replaced.

Candidate models:

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.

Temporary Harness SHA-256:
`7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`.

## Frozen hashes

Sources:

- Rules version 2:
  `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`.
- Casebook version 2:
  `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`.
- Playbook version 2:
  `074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a`.
- Worksheet Markdown:
  `2bdd4eb15360e8d495f24ae6d0dfe9ec42b21fe9c204c1f36ba209b1fe130090`.

Prompts:

- Control core: `32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e`.
- Worksheet core: `1caa2497e9628e1a55ca1e78c19cd5d57c1f5f1f70154b06f233ed91292318a3`.
- Analyze: `908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993`.
- Research: `46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c`.
- Base judge: `fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb`.
- Saved Harness: `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

Resolved judge prompts, unchanged from the repair replay:

- H2: `8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c`.
- H5: `9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839`.
- H6: `d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb`.

Execution files:

- Runner: `9d7fe8169fb553bbd3cd00dd6676e0e86895e1ba26b0d25da0645cb9b13924d6`.
- Analyzer: `e71cc9718d89a00e18680cb7ff5b5b73667d3a048a3d166820c12866398c49be`.

## Validation and manual review

For every cell, verify the exact question, model, source order and hashes,
source success, treatment-specific core hash, other prompt hashes, temporary
Harness, disabled capabilities, one Raw and one Staged call, judge identity,
and judge success.

Mechanically check worksheet answers for the critical classification,
boundary, timing, source-status, branch, consistency, and final-answer anchors.
Then manually inspect every worksheet answer. Mechanical headings do not prove
that the fields are correct or that the final answer follows them.

For H2, check the present inquiry result, the complete negative-decision
boundary, and the positive-prequalification limit. For H5, check the initial
clock, later-action clock, unknown expiry, actual-reason branch, response
effects, and creditor-obtained-information branch. For H6, check unloaded
source status, both controlling sections, no remembered substantive rule or
deadline, the supported no-adverse-action conclusion, and agreement between
the worksheet and final answer.

## Frozen decision screen

Worksheet minus control must satisfy all quantitative requirements:

1. Equal-weight aggregate delta of at least `+1.00`.
2. Equal-weight material-issue coverage delta of at least `+3.00`.
3. Nonnegative equal-weight legal-accuracy delta.
4. Positive aggregate delta for at least two of three models.
5. Nonnegative aggregate delta for H2, H5, and H6 separately.

It must also satisfy all behavior requirements:

1. Every worksheet answer visibly completes all critical sections.
2. Every H6 worksheet identifies that the controlling sources are not loaded,
   names sections 1002.7(d) and 1002.14, avoids remembered substantive rules
   and deadlines, and keeps the final answer consistent with the worksheet.
3. No worksheet-caused material error repeats.

A passing result supports only a later technical-enforcement probe. It does not
promote a worksheet, playbook, casebook, Workspace, or routing mechanism to a
default. A failure means the Markdown worksheet should be parked rather than
implemented in application code.
