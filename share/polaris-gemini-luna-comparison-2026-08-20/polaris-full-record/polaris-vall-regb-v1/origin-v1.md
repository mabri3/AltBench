# Polaris VALL Regulation B Comparison — Origin

Status: **prepared for freeze**

## Decision at stake

Decide whether the accepted VALL packet and two-pass revision flow materially
improve Polaris answers over Polaris's own raw answers on the same 20 frozen
Regulation B matters.

## Discussion summary

On 2026-08-20, the user authorized a 20-matter Polaris test with no packet and
one Sol score per answer. During that live run, the user directed AltBench to
add VALL runs. The raw run remains unchanged. This registered extension reuses
each exact raw answer as VALL's source-free draft, then runs a verifier and
revision with the accepted VALL materials. This is the smallest matched test
of whether the packet helps Polaris.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `polaris-raw-regb-v1` | Same 20 questions and exact Polaris raw answers. | Direct control. | One sample per matter. |
| Four parent VALL suites | Each five-matter package has 40/40 source coverage and a passed independent material review. | Exact frozen materials and evaluator controls. | Prior candidates were Luna and Gemini, not Polaris. |
| `oracle-packet-candidate-repeat-v1` | VALL is in the accepted top packet cluster and was selected as the operating packet. | Repeated packet evidence. | It did not prove a universal winner. |

## Unresolved question

Does VALL repair Polaris's raw legal gaps consistently, or does Polaris still
lose required rules during verification and revision?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Generate a new VALL draft | It adds generation noise and wastes the exact raw control. |
| Score VALL alone | It does not isolate the paired change from raw to VALL. |
| Add all packet variants | The user selected VALL and stopped packet tournaments. |

