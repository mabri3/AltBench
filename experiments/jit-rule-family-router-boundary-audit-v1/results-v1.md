# JIT rule-family boundary and router audit — Results, Version 1

Status: **complete — old families are too coarse; use multi-label process routing**

## Decision

The current family names are not reliable single router destinations. Six of
the eight families contain more than one process route. Eighteen of the 48
questions need two or three translators at the same time.

The router should return a set of process translator IDs. It should not return
one old family name. A translator boundary should stay fixed on four items:

1. actor;
2. initiating event;
3. required legal output; and
4. clock origin.

Facts, outcomes, content fields, and exceptions can vary inside that boundary.

## Family boundary result

| Old family | Questions | Route bundles | Dominant bundle | Decision |
|---|---:|---:|---:|---|
| CX-17 | 6 | 2 | 5/6 | Split the reasons-on-request path. |
| FC-13 | 6 | 2 | 5/6 | Split direct and indirect disputes. |
| FC-17 | 6 | 1 | 6/6 | Cohesive, but its prompt loop is not complete. |
| FC-18 | 6 | 1 | 6/6 | Cohesive; it also passed both fresh held-outs. |
| FCRA-AN-01 | 6 | 4 | 3/6 | Split credit, insurance, employment, and prescreen processes. |
| RB-02 | 6 | 4 | 3/6 | Split denial, withdrawal, incompleteness, and counteroffer processes. |
| W1C-COUNTEROFFER | 6 | 3 | 4/6 | Use several translators; closed-end and card paths differ. |
| W1C-DENIAL | 6 | 5 | 2/6 | This is a broad scenario set, not one process family. |

Only FC-17 and FC-18 are internally cohesive under this rule. FC-18 is the
only cohesive family here with a completed fresh held-out pass.

## Router shape

The smallest supported catalog has 17 provisional process translators. The
largest reusable routes are:

| Translator | Questions |
|---|---:|
| FCRA credit adverse action | 21 |
| Regulation B completed denial with immediate reasons | 10 |
| Regulation B counteroffer status | 6 |
| Regulation V closed-end risk-based pricing | 6 |
| Extended fraud alert | 6 |
| Identity-theft debt block | 6 |
| Furnisher direct dispute | 5 |

Seven proposed routes have only one example. They are boundary findings, not
trained translator candidates. Generate new source-bounded neighbors before
training those prompts.

## Why the router must be multi-label

All CX-17 questions need both a Regulation B translator and an FCRA
translator. All W1C counteroffer questions need two or three translators.
Most W1C denial questions need two, and one needs three.

For example, the W1C counteroffer seed needs:

- Regulation B counteroffer status;
- FCRA credit adverse action; and
- Regulation V closed-end risk-based pricing.

One route cannot replace the other two. The final answer must preserve all
three outputs.

## What the prior held-outs suggest

This is a post-hoc diagnostic, not a causal test.

| Held-out relation | Red | Green | Total |
|---|---:|---:|---:|
| Different from the adaptive dominant route bundle | 3 | 1 | 4 |
| Same as the adaptive dominant route bundle | 1 | 3 | 4 |

The pattern supports the boundary concern, but it does not prove it is the
only cause. FC13-N5 failed inside the dominant direct-dispute route. RB02-N5
passed after a route change. The counteroffer adaptive set used one stable
three-route bundle and still did not stabilize. Model variance, translator
quality, and final integration remain live causes.

## Simple explanation

The old labels were often counties, not cities. Some questions in one county
needed different cities. Some questions needed trips to several cities.

The new plan is:

1. The router lists every city that the question needs.
2. Each translator handles one city.
3. A final pass combines the results without dropping one city.

## Integrity and resources

- Public questions covered: `48/48`.
- Old families: `8`.
- Provisional translators: `17`.
- Multi-route questions: `18`.
- Unknown or duplicate routes: `0`.
- Candidate calls: `0`.
- Judge calls: `0`.
- Tokens, provider latency, and provider cost: `0`.
- Frozen output hash:
  `6298c921ccd527d8a122891bead9d95239f18f0a915d94462aa0cc8c9bc00ed1`.

The audit used no answer, reference answer, required item, guard, or private
evaluator material.

## Limits

This result validates a manual route catalog. It does not show that a model
can extract the routes from raw prose. It does not test new answers. The
neighbors remain experimental coverage only. Seven translator routes have
only one example.

## Next discriminating test

First, test a raw-question multi-label router against these frozen route
labels. Do not generate legal answers in that test. Measure exact route-set
match, missing routes, and extra routes.

If that passes, use W1C counteroffer for the first answer test. Compare its
old family-local prompt with three separate translators—Regulation B, FCRA,
and Regulation V—and one final preservation pass. Use fresh source-bounded
questions because its old held-outs are already open.

Do not build a generalized routing service or train the seven singleton
translators yet.
