# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison V2 — Origin

Status: **complete; freeze pending**

## Decision at stake

Decide whether the exact Oracle VALL flow produces better legal answers on the
stored Wave 1C near neighbors when only Luna reasoning effort changes from
Medium to Max.

## Discussion summary

On 2026-08-24, the user authorized the first one-arm Oracle VALL forward test.
It produced zero Green, two Yellow, and eight Red answers. The user then asked
to rerun the experiment with Luna Max instead of Luna Medium. The new test
preserves the completed Medium finals as a matched control and creates fresh
Max verifier and revision outputs. It changes only candidate reasoning effort.

The first Max comparison attempt is preserved at
`experiments/w1c-neighbor-oracle-vall-luna-max-v1/`. One verifier completed,
four hit the 600-second provider timeout, and the runner failed to recognize
the exact phrase `timed out` as retryable. The remaining calls were cancelled.
V2 starts all candidate work again. It changes only technical execution:
retry matching, concurrency two, and a 1,200-second timeout.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `experiments/w1c-neighbor-oracle-vall-v1/results-v1.md` | Medium mean aggregate was 82.440 and accuracy was 80.300; both changed-result controls and all holdouts were Red. | Complete one-arm result | It cannot estimate an effort effect. |
| `experiments/w1c-neighbor-oracle-vall-v1/manual-review-v1.md` | Errors arose in draft-to-verifier selection and verifier-to-final transfer. | Complete trace review | One Medium sample per question. |
| Local Codex model catalog | `gpt-5.6-luna` supports `max`. | Direct environment evidence | Availability does not predict legal quality. |

## Unresolved question

Does Max improve the same Oracle VALL process enough to become the observed
and consistent quality leader on this stored question set?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Rerun Max without a matched judge | Separate judge samples would add avoidable measurement variance. |
| Change the verifier prompt | That would mix effort and prompt effects. |
| Generate account neighbors | No account set exists, and new questions are outside this request. |
