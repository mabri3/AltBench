# H4 Claim-to-Authority Pilot, Version 1 — Results

Status: **complete; confounded screen; no advancement decision**

## Result

The run failed all three numerical quality gates. Only `3/5` named target items
were correct, DeepSeek kept the central false 90-day rule, and mean H4 quality
fell `2.70` points.

This is not a clean test of the full mechanism. H4 asked for detailed FCRA
analysis, but the candidate received only Regulation B official sources. The
private evaluator received an additional rule summary containing the expected
FCRA rules. The FCRA losses therefore mix harness behavior with missing
candidate authority.

Do not use H4 alone to reject or promote the mechanism. Do not add it to the
application based on this run.

## Scores

| Model | No verifier (`S0`) | Claim verifier (`V`) | Change | Preferred |
|---|---:|---:|---:|---|
| Luna | `71.10` | `72.75` | `+1.65` | `V` |
| Gemini | `89.70` | `79.45` | `-10.25` | `S0` |
| DeepSeek | `50.45` | `50.95` | `+0.50` | `V` |
| **Mean** | `70.42` | `67.72` | **`-2.70`** | — |

The blind judge preferred the verifier answer in two of three cells. That
preference count hides the large Gemini loss and the unchanged DeepSeek legal
error.

## Required items by model

### Luna

| Arm | Correct | Incorrect | Missing |
|---|---:|---:|---:|
| `S0` | `7` | `0` | `5` |
| `V` | `9` | `0` | `3` |

### Gemini

| Arm | Correct | Incorrect | Missing |
|---|---:|---:|---:|
| `S0` | `8` | `1` | `3` |
| `V` | `9` | `0` | `3` |

Gemini repaired two missing items but changed one correct FCRA item to missing.
One incorrect procedure also became missing rather than correct.

### DeepSeek

| Arm | Correct | Incorrect | Missing |
|---|---:|---:|---:|
| `S0` | `7` | `3` | `2` |
| `V` | `7` | `3` | `2` |

DeepSeek changed no required-item status.

## Named targets

| Target | Final status |
|---|---|
| Luna issue 1: initial 30-day counteroffer notice | Correct |
| Gemini issue 1: initial 30-day counteroffer notice | Correct |
| Gemini issue 8: vendor status unresolved | Correct |
| Gemini issue 10: complete non-CRA procedure | Missing |
| DeepSeek issue 2: 90-day unaccepted-counteroffer rule | Incorrect |

## Frozen gates

| Gate | Required | Observed | Result |
|---|---:|---:|---|
| Named targets correct | at least `4/5` | `3/5` | Fail |
| DeepSeek issue 2 correct | Yes | No | Fail |
| Mean H4 gain | at least `+5.00` | `-2.70` | Fail |
| New material incorrect item | None | None | Pass |

## What the run establishes

DeepSeek's ledger quoted the correct 90-day rule, but the final answer stated
the opposite. The failure happened when the model transferred the verified
rule into the answer.

The candidate packet lacked the governing FCRA text. The verifier was
instructed not to treat unsupported claims as established. Luna and Gemini
therefore withheld details that the private evaluator expected. A claim
verifier needs complete authority for every claim it is expected to verify.

The DeepSeek result remains valid evidence of an execution problem because the
exact Regulation B 90-day rule was in its candidate packet and in its ledger.
The FCRA score losses are confounded and cannot support a clean mechanism
conclusion.

## Cost

| Arm | Calls per model | Mean final words | Mean candidate latency | Mean input tokens, reporting lanes | Mean output tokens, reporting lanes |
|---|---:|---:|---:|---:|---:|
| `S0` | `1` | `419.0` | `15.914 s` | `18,019.0` | `1,265.5` |
| `V` | `2` | `419.3` | `46.103 s` | `39,012.0` | `4,913.5` |

The mechanism kept final-answer length flat but used about `2.9×` the latency,
`2.2×` the reported input tokens, and `3.9×` the reported output tokens.
Luna did not report tokens. No provider reported cost.

## Integrity

- No repository code changed.
- Completed three verifier calls, three revision calls, and three blind Sol
  Medium judgments.
- All calls completed on attempt one. No retry was needed.
- All final answers were schema-valid and under 500 words.
- No Opus call occurred.
- Exact prompts, controls, model settings, hashes, outputs, metrics, and
  judgments are preserved in this experiment directory.
