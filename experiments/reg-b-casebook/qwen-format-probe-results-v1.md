# Qwen 3.6 35B Structure and Format Probe Results

Status: complete but unscorable because provider failures caused 13 Raw no-answers

Result version: `qwen-format-probe-results-v1`

Date: `2026-08-16`

## Result

Do not compare the three treatments and do not report a Qwen viability signal.

Only `5/18` Raw answers and paired evaluations completed. The other `13` cells produced no Raw answer. The treatment and question matrix is therefore unbalanced and has no H6 answers.

The frozen rule against retries and replacement controls was preserved. The no-answer cells are experiment failures, not legal-quality scores.

## Failure sequence

- Cell 6 timed out after about 120 seconds in both Raw and Staged.
- Cells 7 through 18 then failed immediately because the NeuralWatt host name could not be resolved.
- No failed cell was retried or replaced.
- Only the first five cells reached the blinded Sol judge.

## Completed cells

| Cell | Treatment | Aggregate | Accuracy | Coverage | Answer | Review aids |
|---|---|---:|---:|---:|---|---|
| qwen:H2:r1:A_current_markdown | A_current_markdown | 90.30 | 84.00 | 96.00 | [.altbench/runs/1fbf7cff94094607afeaddf78063f0c6/answer-raw-turn-0.md](.altbench/runs/1fbf7cff94094607afeaddf78063f0c6/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| qwen:H2:r1:B_schema_markdown | B_schema_markdown | 85.60 | 80.00 | 90.00 | [.altbench/runs/2c431cc038a948a085c657efe2d6cecd/answer-raw-turn-0.md](.altbench/runs/2c431cc038a948a085c657efe2d6cecd/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| qwen:H2:r1:C_schema_xml | C_schema_xml | 92.40 | 87.00 | 97.00 | [.altbench/runs/5f1856c6b0284b209abaa2cac9d19485/answer-raw-turn-0.md](.altbench/runs/5f1856c6b0284b209abaa2cac9d19485/answer-raw-turn-0.md) | H2_missing_no_notice_conclusion, H2_missing_product_boundary |
| qwen:H5:r1:B_schema_markdown | B_schema_markdown | 86.85 | 82.00 | 90.00 | [.altbench/runs/ccd748656d1d4e888f5ad44a42e77f83/answer-raw-turn-0.md](.altbench/runs/ccd748656d1d4e888f5ad44a42e77f83/answer-raw-turn-0.md) | none |
| qwen:H5:r1:C_schema_xml | C_schema_xml | 88.10 | 86.00 | 84.00 | [.altbench/runs/47603264bc3348a3b0b7646051cd76b2/answer-raw-turn-0.md](.altbench/runs/47603264bc3348a3b0b7646051cd76b2/answer-raw-turn-0.md) | none |

## No-answer cells

| Cell | Treatment | Raw diagnostic | Staged diagnostic |
|---|---|---|---|
| qwen:H5:r1:A_current_markdown | A_current_markdown | raw answer failed: RuntimeError: provider call failed: ReadTimeout: The read operation timed out | answer failed: RuntimeError: provider call failed: ReadTimeout: The read operation timed out |
| qwen:H6:r1:C_schema_xml | C_schema_xml | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H6:r1:A_current_markdown | A_current_markdown | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H6:r1:B_schema_markdown | B_schema_markdown | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H2:r2:C_schema_xml | C_schema_xml | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H2:r2:B_schema_markdown | B_schema_markdown | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H2:r2:A_current_markdown | A_current_markdown | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H5:r2:A_current_markdown | A_current_markdown | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H5:r2:C_schema_xml | C_schema_xml | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H5:r2:B_schema_markdown | B_schema_markdown | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H6:r2:B_schema_markdown | B_schema_markdown | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H6:r2:A_current_markdown | A_current_markdown | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |
| qwen:H6:r2:C_schema_xml | C_schema_xml | raw answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known | answer failed: RuntimeError: provider call failed: ConnectError: [Errno 8] nodename nor servname provided, or not known |

## Manual review

All five available Raw answers were reviewed. No repeated material legal error was established in this incomplete set.

There were no H6 Raw answers to review. Therefore none of the strict H6 gates can pass.

## Frozen decision rules

- `B - A`: not scorable.
- `C - B`: not scorable.
- `C - A`: not scorable.
- Strong Qwen viability signal: failed because there were Raw no-answers and no H6 answers.

## Validation

All 18 cells retained the frozen model, questions, source order and hashes, prompt hashes, Harness, disabled capabilities, and one Raw plus one Staged candidate call. Structural validation errors: `42`.

## Limits

This run does not answer the format hypothesis. A new run would need separate authorization and a new frozen protocol because the original 18-call allowance is exhausted.
