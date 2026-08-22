# Qwen 3.6 35B Structure and Format Probe — Clean Rerun

Status: frozen before version 2 candidate calls

Protocol version: `qwen-format-probe-test-v2`

Freeze date: `2026-08-16`

## Reason for the rerun

Version 1 is preserved and excluded. It completed five Raw answers and five
paired evaluations. Cell 6 timed out. Cells 7 through 18 had NeuralWatt
name-resolution failures, and 12 later snapshots also failed to load the two
CFPB URL sources. The treatment matrix was unscorable.

The user authorized a clean restart. Version 2 is a new experiment. It does not
retry, replace, or pool a version 1 cell.

## Frozen design

The hypothesis, treatments, questions, checklists, source content, candidate
prompts, temporary Harness, judge construction, block order, analysis metrics,
advancement rules, and viability rules are identical to
`qwen-format-probe-test-v1`.

Candidate:

`neuralwatt / qwen3.6-35b / default`

Judge:

`chatgpt / gpt-5.6-sol / medium`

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

This permits exactly 18 new candidate cells and 18 paired judge actions. Do not
retry, exclude, or replace a completed weak or failed answer.

## Clean-lane preflight

Do not start paid version 2 calls while another repository experiment is using
NeuralWatt or Sol.

Immediately before paid calls:

1. Verify the live bootstrap exposes exact `qwen3.6-35b / default`.
2. Load both CFPB URLs through AltBench's `DirectSourceLoader`.
3. Require the frozen authority hashes:
   - § 1002.9: `9709f992dd9fa2c86d78faf8dfea7d7a878538f09d58b91e0811585617374fc1`.
   - § 1002.2: `7d72c118dfbe967177eff99f503dbe31577d08b674956b30a8c3eaa47e38c61d`.
4. Revalidate all version 1 local source, prompt, resolved judge-prompt, model,
   temporary Harness, order, and cell-count freezes.

Stop before paid calls if any check fails.

## Version 2 artifacts

- `run_qwen_format_probe_v2.py`
- `qwen-format-probe-manifest-v2.jsonl`
- `qwen-format-probe-v2.log`
- `analyze_qwen_format_probe_v2.py`
- `qwen-format-probe-analysis-v2.json`
- `qwen-format-probe-results-v2.md`
- `qwen-format-probe-rerun-v2.progress.md`

Version 1 artifacts remain unchanged and separate.
