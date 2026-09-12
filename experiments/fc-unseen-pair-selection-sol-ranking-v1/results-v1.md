# Five unseen FCRA pair selections with Sol Medium ranking — Results, Version 1

Status: **complete**

## Decision

The packet arm was the observed leader in all five matters. Luna selected it in
`5/5`, and Sol Medium independently ranked it first in `5/5`. The reviewers
agreed in `5/5` cells. This supports a bounded packet-transfer and
reviewer-agreement finding. It does not establish legal truth, a stable model
ranking, or an application default.

## Integrity

All 25 expected model calls completed on attempt 1: five Sol Light packet
builds, ten Luna answers, five Luna selections, and five Sol Medium rankings.
There were no missing cells, retries, replacements, or provider failures.
Labels were balanced: packet was Candidate A twice and Candidate B three times.
The unsupported literal `light` effort was corrected before packet calls by
using the adapter's lowest supported `low` effort.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Packet/source gate | Five complete packets; no private leakage | Pass | Pass |
| Answer completion | 10 usable answers | 10 | Pass |
| Luna selection | Packet selected in at least 4/5 | 5/5 | Pass |
| Sol ranking | Packet ranked first in at least 4/5 | 5/5 | Pass |
| Luna/Sol agreement | Exact agreement reported | 5/5 | Pass |
| Numeric scale | Common 0–100 profile across cells | FC-02–FC-05 look 0–10 | Fail for pooled numeric use |

## Sol Medium ranking by matter

| Matter | Packet position | Luna choice | Sol first | Packet raw aggregate | No-packet raw aggregate |
|---|---:|---|---|---:|---:|
| FC-01 | B | B | B | 93 | 58 |
| FC-02 | A | A | A | 9.5 | 5.8 |
| FC-03 | B | B | B | 9.5 | 4.1 |
| FC-04 | A | A | A | 9.2 | 4.5 |
| FC-05 | B | B | B | 9.5 | 6.2 |

Sol's full comparison rationales are stored in `sol-ranking-results-v1.json`.
The packet answer won every cell. FC-01 used a 0–100-looking scale. FC-02
through FC-05 used 0–10-looking values despite the frozen 0–100 schema. No
pooled mean, headroom, or cross-matter numeric score ranking is valid. The
ordinal first-place result is valid as a recorded evaluator output.

## Dimension profiles

The full per-answer profiles are in `sol-ranking-results-v1.json`. Sol scored
packet answers higher on every listed dimension in every matter. Because of the
numeric scale defect, these are raw per-cell observations only, not a common
scale across matters.

## Consistency by matter and model

The packet answer ranked first in every matter and in both label positions. The
result is one Luna answer model, one Luna selector, and one Sol judge. No
cross-model stability or independent lawyer ranking was run.

## Paired contrast

The matched contrast is packet versus no packet. Packet won five of five Luna
selections and five of five Sol rankings. Luna and Sol agreed in five of five.
The Wilson 95% interval for five ordinal packet wins is approximately 56.6%–
100%. No pooled numeric delta is reported because of the scale defect.

## Required items and critical errors

No packet-caused legal loss was identified in manual review. The packet answer
added source-supported details on each matter. The no-packet answer explicitly
reported its lack of authority context, which was a designed condition.

## Resource measurements

| Measure | Result |
|---|---:|
| Sol Light packet calls | 5 |
| Luna answer calls | 10 |
| Luna selector calls | 5 |
| Sol Medium judge calls | 5 |
| Total calls | 25 |
| Packet-builder latency sum | 143.522 s |
| Luna-answer latency sum | 137.317 s |
| Luna-selector latency sum | 36.615 s |
| Sol-judge latency sum | 67.056 s |
| Candidate answer words | 3,237 |
| Provider tokens/cost | not reported |
| Retries/replacements | 0 / 0 |

## What caused the answers

| Observation | Cells | Evidence | Cause status |
|---|---|---|---|
| No-packet answer lacked authority context | FC-01–FC-05 | Exact answer texts | Verified design condition |
| Packet answer supplied more complete legal paths | FC-01–FC-05 | Packet answers and Sol rationales | Supported |
| Sol profiles changed numeric scale | FC-02–FC-05 | Raw Sol JSON versus schema | Verified measurement defect |
| Luna and Sol agreed | All five | Selector and judge outputs | Plausible shared-packet effect; independent truth unknown |

## Hypothesis disposition

| Hypothesis | Evidence | Status |
|---|---|---|
| Packet answer is selected and ranked first | 5/5 Luna and 5/5 Sol | Supported for this screen |
| Position bias | Packet won in both positions | Not supported as a pure position effect |
| Packet overreach | No packet loss observed | Not observed, not ruled out generally |
| Shared source anchoring | 5/5 Luna/Sol agreement | Unknown |

## Where the method went wrong

The first packet-builder attempt used unsupported effort `light`; it made no
model call and was corrected to the adapter's lowest `low` effort. The main
measurement defect is Sol's inconsistent numeric scale. This prevents pooled
aggregate ranking but does not invalidate the ordinal ranked-first labels. The
no-packet prompt also made the absence of authority explicit, which may magnify
the packet contrast.

## Limits

Five FCRA matters, one fresh Luna answer pair per matter, one Luna selector, and
one Sol Medium judge. Packets came from one frozen September 2018 source. There
was no repetition, independent lawyer key, second judge, or cross-family
replication. The result does not prove that the packet answer is legally correct
in every case.

## Next step

Use a rank-only or scale-validated Sol schema and obtain an independent lawyer
or reviewed key for at least a subset. Support would be agreement with that key
and stable ordinal wins. Falsification would be a no-packet win or a material
packet error. Do not pool the raw numeric profiles or promote the setup from
this screen.
