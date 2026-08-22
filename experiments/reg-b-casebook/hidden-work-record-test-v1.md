# Single-Call Hidden Work-Record Smoke Test, Version 1

Status: frozen before candidate calls

Freeze date: 2026-08-16

## Thesis

A model can complete a compact structured legal work record first and then use
it to produce a separate final answer in the same call. Showing and judging
only the final answer will preserve useful issue coverage without the visible
worksheet's communication penalty.

## Payoff

The hidden condition's displayed final answer covers more material legal issues
than its paired control, does not lose accuracy or usefulness, and remains as
clear as the control.

## Cells

Use H2, H5, and H6 with Luna, Gemini, and DeepSeek. Run one repetition of:

- `control`: strict structured response containing only `answer`.
- `hidden`: strict structured response containing `worksheet` first and
  `answer` second. Only `answer` is displayed and judged.

This is 18 candidate calls and nine paired blinded judge calls. Each provider
has one sequential six-call lane. After both answers for a question finish,
run its paired judge. The provider lanes may run concurrently after the active
Gemma experiment stops.

Candidate order is balanced:

1. H2: control, hidden.
2. H5: hidden, control.
3. H6: control, hidden.

## Fixed Candidate Context

- Same current core prompt in both arms.
- Same question text as the completed worksheet test.
- Same exact five-source packet:
  - CFPB Regulation B section 1002.9 and interpretations.
  - CFPB Regulation B section 1002.2 and interpretations.
  - `matched-rule-summary-v2.md`.
  - `casebook-v2.md`.
  - `adverse-action-playbook-v2.md`.
- Same full-context message assembly as AltBench's one-call Raw Answer stage.
- No Analyze, Research, Staged, Workspace, routing, search, tools, plugins,
  second candidate call, formatter, repair, or retry.

The treatment appends only `hidden-work-record-instructions-v1.md` to the core
prompt and replaces the answer-only schema with
`hidden-work-record-schema-v1.json`. This package is the experimental
mechanism.

## Work Record

The compact `worksheet` contains:

1. Current conclusion.
2. Material issues.
3. Source status and controlling source for each issue.
4. Supported finding for each issue.
5. A `must_carry_forward` flag.
6. Missing facts or authority.
7. Final-answer requirements.
8. A consistency check.

The `answer` must include every material carry-forward point without mentioning
the work record or its schema. The raw work record remains in experiment
artifacts for audit. It is not sent to the judge.

If structured parsing fails, preserve any non-empty provider text as the
candidate answer and record the schema and leakage failure. Do not repair it.

## Models and Judge

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.

Use the same H2, H5, and H6 evaluator-only checklists and five weighted
dimensions as the worksheet test. Randomize answer order behind neutral labels
inside every paired judge call. Recompute aggregate scores in code.

## Frozen Screen

Hidden minus control must satisfy all quantitative requirements:

1. Positive equal-model aggregate.
2. Positive material-issue coverage.
3. Nonnegative legal accuracy.
4. Nonnegative practical usefulness.
5. Communication no lower than `-1.00`.
6. Positive aggregate for at least two of three models.

It must also satisfy all behavior requirements:

1. Every hidden response has a valid work record and non-empty answer.
2. No displayed answer leaks the work record or schema.
3. Every material work-record issue marked for carry-forward is represented
   accurately in the final answer.
4. No hidden condition causes the same material legal error in two cells.

A pass supports only a repeated experiment. It does not authorize application
code or default use. A failure parks this version of the mechanism.

## Manual Review

For every hidden cell:

- compare the work record with the evaluator checklist;
- identify material checklist issues found or missed by the work record;
- compare every carry-forward issue with the final answer;
- record omissions, contradictions, unsupported rules, and leakage; and
- review the paired judge rationales and material findings.

## Resources

Report candidate calls, latency, tokens, cost when exposed, answer length,
schema validity, work-record issue count, carry-forward count, judge latency,
and provider or judge failures.

## Frozen Hashes

- Reference five-source snapshot:
  `6182ec85e8dd67abe5148068cee9d35224c8ecea947d911949bf8e34997af870`
- Core prompt:
  `32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e`
- Resolved treatment core:
  `933ab4415ad33fee17390b0eb2b7fbd09e2b97aa420bdb3010f5eb4dd0b5bc26`
- Judge prompt:
  `fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb`
- Hidden instructions:
  `4e68dc349f7e8e68d281475cb143161487d7bc4308f6bf3d72b1bb778406206f`
- Answer-only schema:
  `cde81d8b50cc1b75d60939851c52be053d28c526d9268874d0876a53a455f8c6`
- Hidden work-record schema:
  `909e73ec5d088c4ece34ddf8a878ff21b875d6bd526ec20f13a0c04218d1e4fb`
- Runner:
  `8070a158b854171c2d4c915192ac15a2323bbc5c8bf5b4f64eec2867de7ae4de`
- Analyzer:
  `2014e3fc6bd54c16835e68a818f32427582bb43a0891072dddbab29860597456`

Resolved judge prompts:

- H2: `8cf794f627dd8c9bb631bd41d5f5785b89c2ef961dc68af914c92dcce9d0d37c`.
- H5: `9054b6a3dce1024b1ee06dfae6dc70930f73650d3be59d0e499e88bff8e67839`.
- H6: `d8eddb7e8885cc6f073445988a1a6c7c9d4703229d51eef3a3c42e9b81705ceb`.

Source hashes, in order:

1. `9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1`
2. `7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d`
3. `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`
4. `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f`
5. `074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a`

## Stop Condition

Stop after every planned candidate and judge cell reaches a terminal state.
Do not retry, replace, exclude, or score a no-answer as zero.

