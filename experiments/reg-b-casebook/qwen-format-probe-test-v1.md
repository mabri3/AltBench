# Qwen 3.6 35B Structure and Format Probe

Status: frozen before candidate calls

Protocol version: `qwen-format-probe-test-v1`

Freeze date: `2026-08-16`

## Question

Can NeuralWatt's reasoning-enabled `qwen3.6-35b` use the same Regulation B
playbook better when each semantic unit has a stable field? After fields are
fixed, does shallow XML improve results relative to schema-shaped Markdown?

This is a content-structure probe. It does not test another model, Workspace,
research, routing, plugins, stage-note carry, or an application change.

## Candidate and judge

- Candidate: `neuralwatt / qwen3.6-35b / default`.
- Do not use `qwen3.6-35b-fast`; it disables reasoning.
- Judge: blinded and isolated `chatgpt / gpt-5.6-sol / medium`.
- Analyze Raw only. Staged is unpooled application overhead.

## Treatments

Each treatment has the same two CFPB authority pages, matched rule summary v2,
casebook v2, and proposition-identical playbook content.

- `A_current_markdown`: unchanged playbook v2.
- `B_schema_markdown`: 56 ordered records with stable semantic fields in
  Markdown.
- `C_schema_xml`: the same 56 record IDs, fields, order, and verbatim text in
  shallow XML stored as Markdown.

The primary contrasts are `B - A` for semantic field structure and `C - B` for
XML serialization with fields held fixed. `C - A` is secondary.

## Frozen cells

Use H2, H5, and H6 with two repetitions and this literal treatment order:

```python
BLOCK_ORDER = [
    ("H2", 1, ["A_current_markdown", "B_schema_markdown", "C_schema_xml"]),
    ("H5", 1, ["B_schema_markdown", "C_schema_xml", "A_current_markdown"]),
    ("H6", 1, ["C_schema_xml", "A_current_markdown", "B_schema_markdown"]),
    ("H2", 2, ["C_schema_xml", "B_schema_markdown", "A_current_markdown"]),
    ("H5", 2, ["A_current_markdown", "C_schema_xml", "B_schema_markdown"]),
    ("H6", 2, ["B_schema_markdown", "A_current_markdown", "C_schema_xml"]),
]
```

This gives exactly 18 candidate answers and 18 paired Sol judge actions. Do
not retry, exclude, or replace a completed weak answer.

## Fixed execution

- Use one candidate Answer call with `full_context`.
- Use the temporary one-stage Harness from the repair replay.
- Disable Workspace, research transports, plugins, routing, and stage-note
  carry.
- Use the saved candidate prompts unchanged.
- Use the repair replay's H2, H5, and H6 questions, evaluator checklists, and
  resolved judge-prompt construction.
- Start evaluation only after both candidate arms stop.
- Preserve no-answer and evaluation-error cells in the manifest.

Temporary Harness SHA-256:
`7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a`.

## Frozen hashes

Candidate sources:

- Playbook v2: `074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a`.
- Schema Markdown: `7ae39cb1076c48b4d78be8384691794e832db036fc13204b564d8758d1d565f6`.
- Schema XML: `06b58b8a0046a71cb453859710fca7d9628b2b844a02517127af360545ce190d`.
- Rules v2: `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`.
- Casebook v2: `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`.

Saved prompts and Harness:

- Core: `32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e`.
- Analyze: `908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993`.
- Research: `46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c`.
- Base judge: `fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb`.
- Saved Harness: `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

Resolved judge prompts remain identical to the repair replay:

- H2: `8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c`.
- H5: `9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839`.
- H6: `d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb`.

## Analysis and advancement

Report all five dimensions, aggregate, question results, critical-rule pass
rates, unsupported-rule rate, repeated material errors, calls, tokens,
latency, cost, source and prompt sizes, answer length, diagnostics,
no-answers, and visible JSON wrappers.

For `B - A` and separately for `C - B`, require:

1. Aggregate delta at least `+1.00`.
2. Coverage delta at least `+2.00`.
3. Accuracy delta at least `-1.00`.
4. Nonnegative aggregate delta on H2, H5, and H6.
5. No new material error repeated twice.
6. Both treated H6 answers pass all strict gates.

A strong Qwen viability signal requires one predeclared treatment with mean
aggregate, accuracy, and coverage each at least `90`; no question mean
aggregate below `85`; both H6 answers passing all strict gates; no repeated
material legal error; and no Raw no-answer.

Any pass is only a screening signal for a later matched six-question frontier
comparison. It is not production readiness, lawyer approval, or commercial
competitiveness.
