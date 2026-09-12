# Iterative JIT Full-Loop Model and Effort Screen V1 — Results

## Result

Do not promote this full loop. The loop found one important correction, but it
also caused one severe legal regression. Terra High did not make the loop
reliably safer or better. The absolute quality leader was Luna Medium one-pass
JIT at `88.362` mean aggregate.

The important finding is not that iteration fails. It is that a same-model,
free-form critic is not an objective verification anchor. It can cite the
right source and still apply it incorrectly. The main model then treats the
critic's error as a reason to overwrite a correct answer.

## Final blind scores

| Question | Model | One-pass | Full loop | Delta |
| --- | --- | ---: | ---: | ---: |
| W1CCOUNTEROFFER-N4 | Luna Medium | 69.05 | 69.40 | +0.35 |
| W1CCOUNTEROFFER-N4 | Terra Medium | 62.95 | 96.20 | **+33.25** |
| W1CCOUNTEROFFER-N4 | Terra High | 69.10 | 71.35 | +2.25 |
| FC18-N2 | Luna Medium | 95.95 | 92.00 | -3.95 |
| FC18-N2 | Terra Medium | 96.00 | 70.00 | **-26.00** |
| FC18-N2 | Terra High | 61.20 | 60.35 | -0.85 |
| CX-17 | Luna Medium | 91.30 | 88.55 | -2.75 |
| CX-17 | Terra Medium | 92.20 | 82.95 | -9.25 |
| CX-17 | Terra High | 91.25 | 94.35 | +3.10 |
| FC-18 | Luna Medium | 97.15 | 97.70 | +0.55 |
| FC-18 | Terra Medium | 96.75 | 98.90 | +2.15 |
| FC-18 | Terra High | 94.40 | 86.10 | -8.30 |

| Model | One-pass mean | Full-loop mean | Delta |
| --- | ---: | ---: | ---: |
| Luna Medium | **88.362** | 86.912 | -1.450 |
| Terra Medium | 86.975 | 87.013 | +0.038 |
| Terra High | 78.987 | 78.037 | -0.950 |

The loop won six pairs and lost six. Its mean question delta was `+11.950` on
W1, `-10.267` on FC18-N2, `-2.967` on CX-17, and `-1.867` on FC-18. Three
full-loop answers breached a critical guard.

## What worked

Terra Medium corrected the counteroffer question from `62.95` to `96.20` in
one reconsideration. It rejected the prior claim that granting the exact
consumer-selected amount and APR was automatically FCRA adverse action. This
is the strongest evidence that a persistent plan and map can help: the model
reopened a material branch and changed the legal result before the verifier
approved completion.

Terra High also improved CX-17 by `3.10` after two main iterations and two
verifier calls. That gain is much smaller than the observed same-answer judge
variation, so it is not reliable evidence by itself.

## What failed

The clearest failure was Terra Medium on FC18-N2. Its first loop answer kept the
correct rule: the required repurchase may occur, but direct collection remains
prohibited. The fresh verifier then stated the opposite. It read section
1681m(f)(2) as adding no direct-collection prohibition and instructed the main
model to permit collection. The main model followed that instruction. The
trajectory score fell from `93.50` to `64.90`; the final independent score was
`70.00` and contained a critical guard breach.

This was not a source-retrieval failure. The verifier cited the correct frozen
source and facts. It was an interpretation failure. Source IDs and map
validation can prove provenance. They cannot prove that the legal inference is
correct.

Terra High was not a cure. It remained wrong on FC18-N2 in both arms, and its
FC-18 loop introduced an unresolved ongoing-collection error. Its mean was
lower than both Medium configurations.

## Loop behavior

The valid treatment used 17 main reconsideration calls and 17 verifier calls
across 12 cells. Seven cells finished after one reconsideration. Five used two
reconsiderations. No valid cell requested a branch fork. Three cells reached a
clean completion only after two verifier calls or stopped at the two-verifier
limit.

The W1 V1 setup used one wrapper source ID. Candidate maps used packet labels,
so one material verifier finding was rejected only because its label did not
match the wrapper. Those nine candidate calls are preserved as invalid setup
evidence. V2 reran only the three W1 full-loop treatments with aliases over the
same exact packet text. Final judging uses V2.

Every full-loop snapshot was blind-scored. Identical final answers were also
scored in the final screen. The repeated Sol judgments differed by `0.25` to
`5.10` points for identical answer hashes. Therefore, small trajectory or
pair deltas must not be treated as stable wins.

## Revision to the loop design

Keep the persistent plan, map, and answer. Replace the free-form
critic-to-rewrite path with an evidence-first disputed-branch gate:

1. A critic must identify one atomic disputed claim, the exact source text and
   locator, the controlling facts, and the claimed contradiction.
2. A material objection must automatically open a two-position branch fork.
   One side defends the current answer. One side defends the objection.
3. A separate adjudication pass must expressly accept or reject the objection
   and explain why the cited text controls. The main answer cannot change only
   because the critic asserted a conclusion.
4. Preserve the pre-objection answer as a candidate rollback point. If the
   adjudication is unresolved, publish the stronger supported version with the
   dispute disclosed; do not silently overwrite it.
5. Trigger this path only for a material disputed branch. Do not force extra
   generic passes.

The next probe should use Terra Medium because it showed both the largest gain
and the clearest failure. That gives the best signal about whether the new gate
keeps the useful reconsideration while preventing critic-induced regressions.
Terra High does not need to be the main orchestrator in that probe.

## Resource and integrity record

The valid candidate record contains 36 one-pass calls, 17 main loop calls, and
17 verifier calls. No valid treatment fork ran. The invalid W1 V1 setup's nine
calls remain separate. Sol made 41 post-freeze judge calls: 24 final answers
and 17 snapshots. Provider records exposed latency but not complete token or
monetary-cost fields, so no token or cost total is claimed.

All 24 final cells and 17 snapshots are present. The candidate/evaluator
boundary remained intact. All valid final maps passed structural validation;
the repaired W1 maps also passed source-reference validation.
