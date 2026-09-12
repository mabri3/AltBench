# Five unseen FCRA pair selections with Sol Medium ranking — Origin

Status: **frozen**

## Decision at stake

Whether this packet-plus-review setup merits a larger held-out transfer test.

## Discussion summary

The user asked to apply the prior Luna clean-versus-oracle selection setup to
other questions that had not been run, and to obtain an independent Sol Medium
ranking after selection. The frozen corpus contains five unused FCRA matters:
FC-01 through FC-05. The prior five-matter Regulation B reviewer screen passed
5/5 but every frozen preference favored the oracle answer, so oracle anchoring
was unresolved (`experiments/rb-clean-oracle-pair-luna-selector-v1/`).

This test uses fresh paired answers, a narrow source packet, a blinded Luna
selector, and a separate blinded Sol Medium ranking. Sol Light is used only to
select source excerpts from the frozen FCRA text. This is a bounded experiment,
not a legal-validity or production-default decision.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Prior RB reviewer screen | 5/5 oracle selections | Reviewer transfer only | All targets oracle; anchoring unknown |
| Unused FCRA corpus | FC-01–FC-05 available | New question exposure | Packets must be built and checked |

## Unresolved question

Whether Luna's selection tracks packet-supported answer quality on new FCRA
questions, and whether Sol Medium independently ranks the same answer first.

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Reusing old RB answers | Does not test new question exposure | Use FC-01–FC-05 |
| Treating Sol as legal truth | Would overstate evidence | Report Sol as an evaluator observation |
