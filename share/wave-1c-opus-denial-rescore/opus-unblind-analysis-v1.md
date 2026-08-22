# Wave 1C W1C-DENIAL Opus unblind analysis

Status: complete independent blind review; diagnostic only

## Scope and integrity

Opus evaluated only the four matched `W1C-DENIAL` answers in the blind packet.
It scored Candidates A through D before unblinding, evaluated all seven required
items and all four critical guards, wrote an independent answer, stated its
limits, and ended with the required score-freeze line.

The received attachment SHA-256 is
`54c1f2a8fcbc2e66a5cfc840571845e3b77caa8ad3f2d47f7be002e0c6111d68`.
The repository copy adds one conventional final newline and otherwise matches
the attachment. Its SHA-256 is
`1b5a0882a474b0a3e1dfd10c4326d9308805d80797b12b6dc6d0f49ded83ece3`.

## Unblinded absolute scores

| Model and condition | Accuracy | Coverage | Usefulness | Source | Communication | Aggregate |
|---|---:|---:|---:|---:|---:|---:|
| Gemini stored current | 95 | 96 | 94 | 93 | 93 | **94.550** |
| Gemini closure treatment | 93 | 94 | 92 | 88 | 92 | **92.200** |
| Luna closure treatment | 93 | 90 | 92 | 86 | 84 | **90.100** |
| Luna stored current | 78 | 76 | 78 | 76 | 82 | **77.600** |

Do not average these Opus scores with Sol scores. They are separate measurement
instruments.

## Paired changes

| Model | Accuracy | Coverage | Usefulness | Source | Communication | Aggregate |
|---|---:|---:|---:|---:|---:|---:|
| Luna: closure minus current | **+15** | **+14** | **+14** | **+10** | **+2** | **+12.500** |
| Gemini: closure minus current | -2 | -2 | -2 | -5 | -1 | **-2.350** |

All four answers passed all four critical guards.

For Luna, required item 6 moved from incorrect to correct and item 7 moved
from partial to correct under Opus's classification. Opus also classified the
closure answer's item 1 as partial because it did not expressly state the
Regulation B adverse-action classification. Thus the closure treatment repaired
the central combined-document failure but was not a lossless rewrite.

For Gemini, both answers kept all seven required items correct. The closure
answer lost points because it added an unsupported FCRA timing statement and
used less exact support. It did not repair a missing required item.

## Cross-judge result

Opus independently confirms the same directional result as the matched Sol
reviews:

- Luna improved materially: Opus `+12.500`; Sol `+10.600`.
- Gemini declined slightly: Opus `-2.350`; Sol `-1.350`.
- Both judges found no critical-guard breach in any matched answer.
- Both support keeping the closure bundle model-specific and experimental.

The judges disagree on some fine-grained classifications. Most notably, Sol
classified Luna required item 7 as a treatment loss because the retest did not
state report-contribution proof directly enough. Opus classified the current
answer as partial and the treatment as correct because it focused on the
retention rule and control inventory. Opus also applied a stricter express-
classification standard to Luna item 1. Preserve these disagreements; do not
merge the item labels.

## Cause assessment

Verified: Luna's current answer falsely left the combined-document question
unresolved even though Comment 9(b)(2)-9 was supplied. It also said the supplied
authority gave no retention period even though the candidate materials taught
the 25-month rule. The closure answer fixed the first error and removed the
false retention statement.

Supported cause: Luna's poor current denial result was mainly a fixed-fact and
cross-law integration-closure failure, not missing legal material. Two judges
now find a large positive paired direction after the closure instructions.

Verified: Gemini's stored answer already closed the same interaction. The
closure treatment added no required-item coverage and introduced an unsupported
timing statement.

Plausible but not proven: the exact size of either model effect includes normal
one-sample model variation. This four-answer review re-scores stored outputs; it
does not add a second candidate repetition.

## Decision

Keep the fixed-fact and interaction-closure bundle Luna-specific and
experimental. Do not make it the shared Gemini default. The independent Opus
review strengthens that direction, but one question and one generated answer
per model do not establish a general model policy.
