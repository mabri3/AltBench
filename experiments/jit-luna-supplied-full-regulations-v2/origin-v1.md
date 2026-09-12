# Luna JIT with supplied full Regulation B, Regulation V, and FCRA texts — Origin

Status: **ready for no-call preflight**

## Decision at stake

Decide whether complete, uncut Regulation B, Regulation V, and FCRA texts can
be supplied directly to promoted JIT map v24 for a wider next-stage question
set, or whether the legal texts must first be reduced to issue-matched slices.

## Discussion summary

The user promoted map v24 after it became the observed four-matter Luna leader.
The user then requested one run per established question using only complete
legal texts they supplied. Version 1 stopped before calls because the first two
files contained Regulation B and Regulation V but lacked operative FCRA
statutory text. The user supplied `fair-credit-reporting-act-0918.txt` as the
third source and authorized continuation.

## Prior evidence

| Evidence | Observation | Limit |
|---|---|---|
| v24 prompt loop | v24/v19 scored `96/96/98/98` legal accuracy with selected complete sections. | Adaptive questions and one Luna sample. |
| Prior v8/v19 full-clean run | Complete selected sections produced `94.550` mean aggregate and several selection errors. | Older map prompt; 266,237-character packet. |
| Version 1 source gate | The two regulation files alone could not support FCRA scoring. | Zero calls; no context-size result. |

## Unresolved question

Can Luna Medium with v24/v19 select and apply the needed rules when all three
supplied files, totaling over one million characters, remain uncut?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Reduce each text before generation | That is the later choice this stress test is intended to inform. |
| Run only Regulation B and Regulation V questions | It would not test the same four-question regression set. |
| Add teaching aids or oracle excerpts | They would confound full-primary-text performance. |
