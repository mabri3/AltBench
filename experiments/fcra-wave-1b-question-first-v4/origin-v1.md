# Wave 1B v4: Question-first indexed legal aids — Origin

Status: **frozen before run**

## Evidence class

Observed weakness. Two source-first forward builds expanded a broad source pool
into 13 and then 48 authority units. The second produced 3,341 rule words,
4,375 casebook words, and 1,969 playbook words, yet still failed independent
legal-content review. The user clarified that the correct method begins with
the question set, then identifies affected law and builds only matching aids.

## Decision at stake

Whether the actual general skill can produce a small question-specific support
package with the reasoning quality of the Regulation B artifacts.

## Expected payoff

One question should yield one small indexed packet with only the authority and
teaching material needed to answer it. This preserves substantive reasoning
while avoiding context growth from unrelated source branches.

## Alternatives considered

| Alternative | Why not now? |
|---|---|
| Keep the 48-unit source-first package | It answers a source corpus, not the question, and failed legal review. |
| Add embeddings or a vector index | A one-question demo needs only a small explicit JSON index. |
| Keep monolithic Markdown files | The whole file must be loaded even when one item is relevant. |
