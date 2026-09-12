# JIT v24/v19 eight-question Luna accuracy loop — Run Log

Status: **running**

Append every freeze, preflight, call wave, failure, retry, diagnosis, prompt
change, and stop decision. Do not delete weak iterations.

| Date | Iteration | Event | Result | Calls | Deviation |
|---|---:|---|---|---:|---|
| 2026-08-22 | 1 | freeze and no-call preflight | exact v24/v19 baseline; 11 checks passed; 48 hashes frozen | 0 | none |
| 2026-08-22 | 1 | candidate and judge waves | complete; minimum accuracy 72; mean accuracy 91.000; stop rule failed | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 2 | prompt hypothesis | map v25 adds one general output-to-input role-separation rule; parent is iteration 1 | 0 | none |
| 2026-08-22 | 2 | candidate and judge waves | complete; minimum accuracy 69; mean accuracy 87.375; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 3 | prompt hypothesis | return to leader map v24; revision v20 adds one general exact-role verification sentence | 0 | none |
| 2026-08-22 | 3 | candidate and judge waves | complete; minimum accuracy 84; mean accuracy 93.625; new observed leader; stop rule failed | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 4 | prompt hypothesis | keep leader map v24; revision v21 adds one general cumulative-duty rule | 0 | none |
| 2026-08-22 | 4 | candidate and judge waves | complete; minimum accuracy 68; target counteroffer repaired but FC-17 regressed; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 5 | prompt hypothesis | return to leader iteration 3; map v26 adds one general grammatical-scope rule; keep revision v20 | 0 | none |
| 2026-08-22 | 5 | candidate and judge waves | complete; minimum accuracy 82; FC-17 scope error reduced but FC-13 and CX-17 regressed; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 6 | prompt hypothesis | return to leader iteration 3; revision v22 adds one general fixed-fact finalization rule; keep map v24 | 0 | none |
| 2026-08-22 | 6 | candidate and judge waves | complete; minimum accuracy 52; FC-13 repaired but counteroffer cross-law trigger failed; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 7 | prompt hypothesis | return to leader iteration 3; revision v23 adds one general independent-trigger rule; keep map v24 | 0 | none |
| 2026-08-22 | 7 | candidate and judge waves | complete; minimum accuracy 43; counteroffer map-source conflicts survived revision; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 8 | prompt hypothesis | return to leader iteration 3; revision v24 adds one general map-conflict reconstruction rule; keep map v24 | 0 | none |
| 2026-08-22 | 8 | candidate and judge waves | complete; minimum accuracy 84 and lower mean than leader; counteroffer repaired; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 9 | prompt hypothesis | return to leader iteration 3; revision v25 adds one general defined-element classification rule; keep map v24 | 0 | none |
| 2026-08-22 | 9 | candidate and judge waves | complete; minimum accuracy 72; RB-02 repaired but four questions failed; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 10 | prompt hypothesis | return to leader iteration 3; map v27 adds one general unproved-exception rule; keep revision v20 | 0 | none |
| 2026-08-22 | 10 | candidate and judge waves | complete; minimum accuracy 78; FC-13 repaired but four side-branch errors remained; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 11 | prompt hypothesis | return to leader iteration 3; revision v26 adds one general non-triggered-branch omission rule; keep map v24 | 0 | none |
| 2026-08-22 | 11 | candidate and judge waves | complete; minimum accuracy 82; omission rule did not generalize; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 12 | prompt hypothesis | return to leader iteration 3; revision v27 removes one redundant broad branch-preservation paragraph; keep map v24 | 0 | none |
| 2026-08-22 | 12 | candidate and judge waves | complete; minimum accuracy 76; deletion lost required paths; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 13 | prompt hypothesis | return to leader iteration 3; revision v28 replaces one broad role sentence with an operational trigger-element-fact check | 0 | none |
| 2026-08-22 | 13 | candidate and judge waves | complete; minimum accuracy 78; FC-17 improved but CX-17 causal-input substitution remained; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 14 | prompt hypothesis | return to leader iteration 3; revision v29 adds one general output-input causal-role rule; keep map v24 | 0 | none |
| 2026-08-22 | 14 | candidate and judge waves | complete; minimum accuracy 76; revision-stage causal rule did not repair map-stage role error; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 15 | prompt hypothesis | return to leader iteration 3; map v28 adds one general used-output input-role operation and answer check; keep revision v20 | 0 | none |
| 2026-08-22 | 15 | candidate and judge waves | complete; minimum accuracy 60; causal map rule failed and counteroffer regressed; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 16 | prompt hypothesis | return to leader iteration 3; revision v30 adds one general sentence-level contradiction check; keep map v24 | 0 | none |
| 2026-08-22 | 16 | candidate and judge waves | complete; minimum accuracy 76; contradiction check did not improve leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 17 | prompt hypothesis | return to leader iteration 3; revision v31 moves the exact-role rule to final verification position; keep map v24 | 0 | none |
| 2026-08-22 | 17 | candidate and judge waves | complete; minimum accuracy 68; rule relocation reduced performance; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 18 | prompt hypothesis | return to leader iteration 3; revision v32 reduces the general final-answer limit from 650 to 600 words; keep map v24 | 0 | none |
| 2026-08-22 | 18 | candidate and judge waves | complete; minimum accuracy 78; shorter limit did not improve leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 19 | prompt hypothesis | return to leader iteration 3; map v29 adds one general 16-branch material-priority cap; keep revision v20 | 0 | none |
| 2026-08-22 | 19 | candidate and judge waves | complete; minimum accuracy 72; branch cap lost material paths; not the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 20 | prompt hypothesis | return to leader iteration 3; map v30 requires exact operative words and modifiers in each short rule; keep revision v20 | 0 | none |
| 2026-08-22 | 20 | candidate and judge waves | complete; minimum accuracy 61; exact-wording map missed an independent FCRA definition and did not improve the leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 21 | prompt hypothesis | return to leader iteration 3; revision v33 requires separate testing of every independent alternative in an enumerated definition; keep map v24 | 0 | none |
| 2026-08-22 | 21 | candidate and judge waves | complete; minimum accuracy 76; independent-alternatives rule repaired the main counteroffer result but CX-17 and FC-17 remained material failures | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 22 | prompt hypothesis | return to leader iteration 3; revision v34 forbids using one disclosure's information as the basis for a different duty without factual and legal support; keep map v24 | 0 | none |
| 2026-08-22 | 22 | candidate and judge waves | complete; minimum accuracy 76; FC-17 improved, but CX-17 repeated reason substitution and counteroffer used the wrong legal basis | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 23 | prompt hypothesis | return to leader iteration 3; revision v35 requires the exact supplied definition alternative and locator for each defined-term conclusion; keep map v24 | 0 | none |
| 2026-08-22 | 23 | candidate and judge waves | complete; minimum accuracy 82; FC-17 repaired, but CX-17 repeated data-role transfer and both Wave 1C answers fell below 95 | 24 | one non-blocking unknown fact-ID warning; all outputs usable on attempt 1 |
| 2026-08-22 | 24 | prompt hypothesis | return to leader iteration 3; map v31 classifies each material item's fixed data role before branch application; keep revision v20 | 0 | none |
| 2026-08-22 | 24 | candidate and judge waves | complete; minimum accuracy 74; role labels did not repair CX-17 and caused FC-17 to regress | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 25 | replication hypothesis | exact leader iteration 3 replication with map v24 and revision v20; test whether run variance is the present limit | 0 | no prompt change by design |
| 2026-08-22 | 25 | no-call preflight | failed `prompt_change`; exact replication is not permitted by the frozen training protocol | 0 | iteration was not run |
| 2026-08-22 | 26 | prompt hypothesis | return to leader iteration 3; revision v36 requires precise unresolved content and forbids substitution from data with a different legal role; keep map v24 | 0 | iteration 25 remains preserved as an aborted no-call freeze |
| 2026-08-22 | 26 | candidate and judge waves | complete; minimum accuracy 72; FC-17 reached 100, but CX-17 repeated substitution and counteroffer and RB-02 remained below 95 | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 27 | prompt hypothesis | return to leader iteration 3; revision v37 requires a product hold when mandatory content is unresolved and forbids different-role substitutes | 0 | none |
| 2026-08-22 | 27 | candidate and judge waves | complete; minimum accuracy 58; six tasks passed, but the counteroffer's settled independent FCRA ground was made unresolved | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 28 | prompt hypothesis | return to leader iteration 3; map v32 requires a definite result and exact answer check for each satisfied enumerated-definition alternative | 0 | none |
| 2026-08-22 | 28 | candidate and judge waves | complete; minimum accuracy 84 and mean accuracy 93.375; counteroffer repaired and CX-17 reached 92, but three other tasks regressed | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 29 | prompt hypothesis | return to leader iteration 3; revision v38 labels controls and records beyond express legal minimums as recommendations | 0 | none |
| 2026-08-22 | 29 | candidate and judge waves | complete; minimum accuracy 72; six tasks passed, but CX-17 and counteroffer relied on related material without the operative legal element | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 30 | prompt hypothesis | return to leader iteration 3; revision v39 requires each dispositive citation itself to contain an operative element satisfied by a fixed fact | 0 | none |
| 2026-08-22 | 30 | candidate and judge waves | complete; minimum accuracy 62; citation-entailment rule caused broad regressions and did not repair counteroffer | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 31 | replication hypothesis | replicate iteration 8 treatment: map v24 plus revision v24 map-conflict reconstruction; it previously tied the leader minimum and repaired counteroffer | 0 | reuses an already versioned one-change descendant |
| 2026-08-22 | 31 | candidate and judge waves | complete; minimum accuracy 86, mean accuracy 94.25, mean aggregate 95.744; new observed leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 32 | prompt hypothesis | branch from leader iteration 31; revision v40 adds one fixed-fact versus distinct-missing-element rule to revision v24 | 0 | none |
| 2026-08-22 | 32 | candidate and judge waves | complete; minimum accuracy 64; RB-02 repaired, but FC-13 and FC-17 severely regressed | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 33 | replication hypothesis | second controlled replication of leader treatment map v24 plus revision v24; comparison parent iteration 3 preserves the one-change preflight | 0 | treatment matches leader iteration 31 |
| 2026-08-22 | 33 | candidate and judge waves | complete; minimum accuracy 78; second leader-treatment replication was weaker, confirming high variance | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 34 | prompt hypothesis | branch from leader iteration 31; revision v41 adds recommendation labeling to revision v24 conflict reconstruction | 0 | none |
| 2026-08-22 | 34 | candidate and judge waves | complete; minimum accuracy 72; recommendation labeling caused four tasks to regress | 24 | one non-blocking RB-02 source-reference warning; all outputs usable on attempt 1 |
| 2026-08-22 | 35 | replication hypothesis | third controlled replication of leader treatment map v24 plus revision v24; comparison parent iteration 3 preserves preflight | 0 | treatment matches leader iteration 31 |
| 2026-08-22 | 35 | candidate and judge waves | complete; minimum accuracy 82; four tasks passed but treatment replication did not improve leader | 24 | one non-blocking FCRA-AN-01 fact-ID warning; all outputs usable on attempt 1 |
| 2026-08-22 | 36 | prompt hypothesis | branch from leader iteration 31; revision v42 adds nonoperative-branch omission to revision v24 conflict reconstruction | 0 | none |
| 2026-08-22 | 36 | candidate and judge waves | complete; minimum accuracy 55; omission rule removed the counteroffer's operative independent FCRA branch | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 37 | combination hypothesis | branch from leader iteration 31; change only map v24 to map v32 while keeping revision v24, combining independent-definition checks with conflict reconstruction | 0 | one prompt changed |
| 2026-08-22 | 37 | candidate and judge waves | complete; minimum accuracy 78; combination repaired FC-13 and counteroffer but did not improve leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 38 | replication hypothesis | fourth controlled replication of leader treatment map v24 plus revision v24; comparison parent iteration 3 preserves preflight | 0 | treatment matches leader iteration 31 |
| 2026-08-22 | 38 | candidate and judge waves | complete; minimum accuracy 76; replication repaired FC-13 and RB-02 but did not improve leader | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 39 | prompt hypothesis | branch from leader iteration 31; revision v43 requires each supported answer check to appear explicitly with its exact direction | 0 | none |
| 2026-08-22 | 39 | candidate and judge waves | complete; minimum accuracy 68; answer-check rule helped counteroffer and RB-02 but regressed FC-13 and FC-17 | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 40 | replication hypothesis | fifth controlled replication of leader treatment map v24 plus revision v24; comparison parent iteration 3 preserves preflight | 0 | treatment matches leader iteration 31 |
| 2026-08-22 | 40 | candidate and judge waves | complete; minimum accuracy 78; fixed facts were reopened in FC-17 and the CX-17 design gap remained incomplete | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 41 | prompt hypothesis | branch from leader iteration 31; revision v44 forbids unsupported hypothetical fact patterns and contrary caveats after fixed facts establish an element | 0 | none |
| 2026-08-22 | 41 | candidate and judge waves | complete; minimum accuracy 82; FC-13 repaired, but FC-17, CX-17, counteroffer, RB-02, and FCRA-AN-01 remained below 95 | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 42 | combination hypothesis | keep revision v44; change map v24 to map v32 to combine independent-definition checks with the fixed-fact and conflict rules | 0 | one prompt changed from iteration 41 |
| 2026-08-22 | 42 | candidate and judge waves | complete; minimum accuracy 72; RB-02 repaired, but FC-17 worsened and CX-17 and counteroffer remained below 95 | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 43 | prompt hypothesis | branch from leader iteration 31; revision v45 requires unqualified established assessments and the exact missing element for unresolved assessments | 0 | none |
| 2026-08-22 | 43 | candidate and judge waves | complete; minimum accuracy 58; status preservation amplified incorrect FC-17 and counteroffer map assessments | 24 | none; all outputs usable on attempt 1; one answer exceeded the nominal word limit |
| 2026-08-22 | 44 | combination hypothesis | change leader map v24 to map v26's grammatical-scope rule while keeping leader revision v24 conflict reconstruction | 0 | one prompt changed from leader iteration 31 |
| 2026-08-22 | 44 | candidate and judge waves | complete; minimum accuracy 78; FC-13 and RB-02 passed, but FC-17, CX-17, counteroffer, and two other tasks remained below 95 | 24 | none; all outputs usable on attempt 1; two answers exceeded the nominal word limit |
| 2026-08-22 | 45 | combination hypothesis | change leader map v24 to map v27's unproved-exception rule while keeping leader revision v24 conflict reconstruction | 0 | one prompt changed from leader iteration 31 |
| 2026-08-22 | 45 | candidate and judge waves | complete; minimum accuracy 82 and mean 94.5; FC-17 and counteroffer repaired together, but CX-17 remained the main failure | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 46 | prompt hypothesis | branch from iteration 45; map v33 adds one general aggregate-output versus component-input role rule to map v27 | 0 | none |
| 2026-08-22 | 46 | candidate and judge waves | complete; minimum accuracy 86; CX-17 improved slightly but five other tasks regressed below 95 | 24 | none; all outputs usable on attempt 1; three answers exceeded the nominal word limit |
| 2026-08-22 | 47 | replication hypothesis | controlled repeat of iteration 45 treatment map v27 plus revision v24; comparison parent iteration 31 preserves preflight | 0 | treatment matches iteration 45 |
| 2026-08-22 | 47 | candidate and judge waves | complete; minimum accuracy 86 and mean 93.875; only three tasks passed and CX-17 repeated the reason-selection defect | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 48 | prompt hypothesis | branch from iteration 45; map v34 marks an undefined aggregate-output-to-reasons translation unresolved and forbids filling it with components | 0 | none |
| 2026-08-22 | 48 | candidate and judge waves | complete; seven tasks passed, mean accuracy 95.125, minimum 79; CX-17 alone failed because the map still treated the external score model as the creditor's system | 24 | none; all outputs usable on attempt 1 |
| 2026-08-22 | 49 | prompt hypothesis | refine map v34 to v35: distinguish an external aggregate generator from the actor's own system and preserve all other established facts while isolating an undefined reason-mapping gap | 0 | none |
| 2026-08-22 | 49 | candidate and judge waves | complete; minimum accuracy 76; CX-17 improved to 86, but its answer still copied external factors and the counteroffer reopened an excluded exception program | 24 | one nonblocking FC-13 source-ID warning; all outputs usable on attempt 1 |
| 2026-08-22 | 50 | prompt hypothesis | refine map v35 to v36: require an answer check for a validated actor-specific reason-selection method and prohibit automatic copying of external components | 0 | none |
| 2026-08-22 | 50 | candidate and judge waves | complete; minimum accuracy 86; CX-17 passed at 96 for the first time, while FC-17, counteroffer, and RB-02 regressed | 24 | none; all outputs usable on attempt 1; two answers exceeded the nominal word limit |
| 2026-08-22 | 51 | replication hypothesis | controlled repeat of map v36 plus revision v24 to test stability of the CX-17 repair and recovery of collateral tasks | 0 | treatment matches iteration 50; comparison parent iteration 49 preserves preflight |
| 2026-08-22 | 51 | candidate and judge waves | complete; minimum accuracy 63; CX-17 nearly passed at 94, but the short counteroffer map omitted independent branches and collapsed | 24 | none; all outputs usable on attempt 1; one answer exceeded the nominal word limit |
| 2026-08-22 | 52 | prompt hypothesis | branch from iteration 50; map v37 adds one general separate-regime and independent-duty completeness rule to map v36 | 0 | none |
