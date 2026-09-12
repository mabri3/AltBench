# Luna reviewer selection between clean and oracle answers on five new Regulation B matters — Origin

Status: **frozen**

## Decision at stake

Whether a Luna Medium reviewer can select the stronger of two existing Luna
answers on new Regulation B matters when it receives the same question and
question-specific oracle law for both candidates.

## Discussion summary

The prior rule-interaction selector test matched 7/7 frozen targets, but all
seven pairs were repeated and two keys were defective or disputed. The user
asked for another experiment using questions that already exist, with the
reviewer prompt limited to the Partner legal-reasoning instruction plus the
stronger statutory interaction diagnostic.

This test reuses five distinct Regulation B matters from the completed
answerable-now transfer corpus. Each matter already has a Luna `clean:V`
revision and a Luna `oracle:V` revision, complete oracle source text, and a
corrected prior blind judgment. The new call is only the final reviewer step.
The design is faster than generating new answers and tests transfer across
five questions rather than repeating FC18-N2.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Seven-pair rule-interaction selector | 7/7 frozen-target matches; 5/5 usable-key matches | bounded transfer signal | all pairs repeated; two defective/disputed keys; no held-outs |
| Answerable-now verifier transfer | five new Regulation B matters with complete clean and oracle materials | existing question, packet, answer, and judgment artifacts | it did not test a Luna pair selector |
| FC18-N2 rule-interaction retry | one repeated cell repaired | prompt mechanism is plausible | one matter only |

## Unresolved question

Whether the reviewer follows legal content and the supplied law, or instead
follows candidate position, answer length, or the mere presence of oracle
context.

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Generate two new Luna answers per matter | Existing clean and oracle revisions already provide the paired answers. |
| Build a new Sol Light packet | The existing oracle packets and corrected source review are complete. |
| Add a judge call | This probe measures the reviewer itself; prior corrected judgments provide the frozen pair reference. |
