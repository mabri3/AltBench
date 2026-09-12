# Gemini 3.7 Flash Selector Historical Top-Pair Replay V1 — Origin

Status: **frozen**

## Decision at stake

Can Gemini 3.7 Flash Medium apply the exact Partner selector prompt to the
same frozen answer pairs as the Luna replay and select the answer with the
higher stored primary Sol Medium score?

## Discussion summary

The user asked to run the current Partner selector prompt with Gemini 3.7
Flash and see whether it also selects the right answer. The immediately prior
Luna replay used 56 frozen, non-tied top-two historical pairs. It measured
agreement with stored Sol Medium scores; it did not generate answers or new
legal judgments.

The user also clarified that a local-best-selection rate is not the only
useful outcome. This replication preserves the old endpoint so the two
selectors can be compared directly. It does not resolve the separate
downside-range hypothesis.

## Prior evidence

| Evidence | Observation | Limit |
|---|---|---|
| Luna selector replay | Luna selected the stored higher aggregate in 36/56 cells. | Historical Sol scores are not legal truth. |
| VRP records | The initial VRP lead did not persist in its stability replication. | This is not a selector comparison. |

## Authorized scope

Run 56 Gemini selector calls with the exact frozen source schedule, prompt,
and schema from the Luna replay. Analyze selection agreement only. Do not
generate new legal answers, call a new judge, change the upstream schedule,
or promote a production configuration.
