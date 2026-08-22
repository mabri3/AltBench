# H5 Full-Authority Claim-to-Authority Pilot — Results

Status: **complete; passes the pilot screen**

## Result

The clean-source H5 pilot passed all frozen gates. The verifier answers reached
`27/27` correct required items, improved mean quality by `+5.13` points, won all
three blind comparisons, and lost no correct control item.

This supports one larger replication. It does not justify application
integration or default use.

## Scores

| Model | No verifier (`S0`) | Claim verifier (`V`) | Change | Preferred |
|---|---:|---:|---:|---|
| Luna | `93.55` | `98.40` | `+4.85` | `V` |
| Gemini | `89.45` | `92.00` | `+2.55` | `V` |
| DeepSeek | `82.85` | `90.85` | `+8.00` | `V` |
| **Mean** | `88.62` | `93.75` | **`+5.13`** | `V: 3/3` |

## Required items

| Arm | Correct | Incorrect | Missing |
|---|---:|---:|---:|
| No verifier (`S0`) | `24` | `1` | `2` |
| Claim verifier (`V`) | **`27`** | **`0`** | **`0`** |

Every change was favorable:

- `24` correct items stayed correct.
- One incorrect item became correct.
- Two missing items became correct.
- No correct item became incorrect or missing.

## DeepSeek target

DeepSeek issues 5, 6, and 8 were all correct in the final answer. Its overall
required-item profile improved from `8/9` to `9/9` in the new blind judgment.
The main repair was the rule that a creditor with enough information to deny
for another reason must state that actual reason instead of incompleteness.

## Frozen gates

| Gate | Required | Observed | Result |
|---|---:|---:|---|
| Final required items correct | at least `26/27` | `27/27` | Pass |
| DeepSeek issues 5, 6, and 8 | All correct | All correct | Pass |
| Mean aggregate gain | at least `+3.00` | `+5.13` | Pass |
| Correct control items lost | None | None | Pass |

## Why H5 differs from H4

All `9/9` H5 evaluator items mapped to official text supplied to the candidate.
The verifier could therefore check every expected claim without suppressing
material content for lack of authority.

H4 did not meet this condition. It evaluated detailed FCRA rules that were not
in the candidate's official packet. H4 remains useful evidence of DeepSeek's
ledger-to-answer transfer failure, but it is not a clean full-mechanism test.

## Remaining defects

The required-item result was perfect, but the answers were not flawless:

- Gemini used `533` words, above the 500-word limit.
- Gemini suggested a response-period range not established by the sources.
- Gemini and DeepSeek did not clearly explain the effect of an already-expired
  initial 30-day deadline.
- DeepSeek stated the creditor-obtained-report fallback too broadly and added
  E-SIGN and retention points outside the supplied packet.

## Cost

| Arm | Calls per model | Mean final words | Mean candidate latency | Mean input tokens, reporting lanes | Mean output tokens, reporting lanes |
|---|---:|---:|---:|---:|---:|
| `S0` | `1` | `455.0` | `15.502 s` | `18,065.5` | `2,110.0` |
| `V` | `2` | `456.0` | `59.195 s` | `41,004.5` | `5,263.5` |

Final length was flat, but the treatment used about `3.8×` the latency, `2.3×`
the reported input tokens, and `2.5×` the reported output tokens. Luna did not
report tokens. No provider reported cost.

## Integrity

- Source coverage was verified `9/9` before candidate calls.
- No repository code changed.
- Completed three verifier calls, three same-model revisions, and three blind
  Sol Medium judgments.
- Every call completed on attempt one. No retry was needed.
- All outputs were usable and schema-valid. Gemini's final answer exceeded the
  word limit and was preserved.
- No Opus call occurred.
- Exact prompts, controls, hashes, outputs, metrics, and judgments are saved in
  this experiment directory.
