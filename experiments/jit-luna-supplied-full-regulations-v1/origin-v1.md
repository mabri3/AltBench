# Luna JIT with supplied full Regulation B and Regulation V texts — Origin

Status: **failed setup; no hypothesis result**

## Decision at stake

Decide whether the complete supplied Regulation B and Regulation V texts can
serve as the only source packet for the four established JIT questions, or
whether the regulations must be reduced before testing a wider set of
Regulation B and Regulation V matters.

## Discussion summary

The user promoted JIT branch-map prompt v24 after it became the observed
four-matter Luna leader with legal-accuracy scores of `96/96/98/98`. The user
then authorized one Luna Medium JIT run per established question using only
`samples/RegVFCRA.txt` and `samples/RegbECOA.txt`, with full Sol dimension
scores. The intended test variable is full-regulation context size.

The no-call source gate found that the two files contain Regulation B and
Regulation V text, but not the operative FCRA statute needed by the combined-
law and FCRA-only evaluation items. This changes legal coverage as well as
context size and prevents the intended inference.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Full-clean prompt loop | v24/v19 was the first iteration with all four accuracy scores over 95. | Direct four-matter evidence. | Adaptive questions, one Luna sample. |
| Prior 13-file full-clean run | All required Regulation B, FCRA, and Regulation V sections were present; errors were selection and transfer errors. | Complete source coverage and manual review. | Used selected complete sections, not full regulations. |
| Supplied text inspection | Regulation B §§ 1002.2, 1002.9, 1002.12 and Appendix C, and Regulation V §§ 1022.70–.74 are present. FCRA sections are referenced but their operative text is absent. | Exact file search and source review. | No candidate call was made. |

## Unresolved question

Whether v24/v19 can maintain legal quality when the complete relevant
regulations and the complete required FCRA statute are placed in active
context without reduction.

## Alternatives considered

| Alternative | Why not used in version 1? |
|---|---|
| Run anyway and let Luna use model knowledge for missing FCRA law | This would confound source sufficiency with context-size performance. |
| Keep the private full FCRA answer key unchanged | This would let evaluator-only law determine candidate scores. |
| Remove FCRA items from scoring | This changes the four established questions and prevents comparison with prior runs. |
| Add the complete FCRA statute as a third supplied source | This is the clean repair, but it requires the user's source-boundary direction. |
