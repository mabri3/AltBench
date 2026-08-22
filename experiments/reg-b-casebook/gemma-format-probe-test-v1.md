# Gemma 4 31B Structure and Format Probe

Status: frozen before candidate calls

Protocol version: `gemma-format-probe-test-v1`

Freeze date: `2026-08-16`

## Purpose

Replicate the completed Qwen version 2 structure-and-format probe with exact
`neuralwatt / gemma-4-31b / default`. Test whether stable semantic fields or
shallow XML improve Gemma's use of the same Regulation B playbook.

## Frozen design

The questions, checklists, source text and hashes, candidate prompts,
temporary Harness, judge construction, block order, metrics, gates, and
no-retry rule are identical to `qwen-format-probe-test-v2.md` and its frozen
version 1 design.

Candidate: `neuralwatt / gemma-4-31b / default`.

Judge: `chatgpt / gpt-5.6-sol / medium`.

Treatments:

- A: current Markdown playbook.
- B: the same 56 ordered propositions in schema Markdown.
- C: the same 56 ordered propositions in shallow XML.

Use H2, H5, and H6 with two repetitions and this literal order:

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

This permits exactly 18 candidate cells and 18 paired judge actions. Do not
retry, exclude, replace, or score a no-answer as zero.

Raw is the analyzed answer. The application's one-call Staged answer is
unpooled overhead.

## Frozen scoring and gates

Report aggregate and all five judge dimensions: legal accuracy, material issue
coverage, practical usefulness and actionability, source support and
traceability, and communication quality. Preserve every rationale and material
finding. Also report question scores, critical-rule checks, H6 source-limit
review, repeated errors, calls, tokens, latency, cost, answer length,
diagnostics, no-answers, and visible JSON wrappers.

For B minus A and separately C minus B, require aggregate at least `+1.00`,
coverage at least `+2.00`, accuracy at least `-1.00`, nonnegative aggregate on
H2/H5/H6, no new repeated material error, and both treated H6 answers passing
all strict gates.

A strong Gemma viability signal requires one predeclared treatment with mean
aggregate, accuracy, and coverage each at least `90`; no question mean
aggregate below `85`; both H6 answers passing all strict gates; no repeated
material legal error; and no Raw no-answer.

Any pass is a screening signal only. It is not production readiness, lawyer
approval, or commercial competitiveness.

## Clean-lane preflight

Before paid calls:

1. Confirm no other repository experiment is using NeuralWatt or Sol.
2. Verify exact live `gemma-4-31b / default`.
3. Load both CFPB URLs through `DirectSourceLoader` and require the frozen
   authority hashes.
4. Revalidate every local source, prompt, resolved judge prompt, Harness,
   order, and cell count.

## Artifacts

- `run_gemma_format_probe_v1.py`
- `gemma-format-probe-manifest-v1.jsonl`
- `gemma-format-probe-v1.log`
- `analyze_gemma_format_probe_v1.py`
- `gemma-format-probe-analysis-v1.json`
- `gemma-format-probe-results-v1.md`
- `gemma-format-probe-v1.progress.md`
