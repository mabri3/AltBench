# SQLite Issue-Focused Query Comparison V1 — Origin

Status: `frozen; not run`

The prior frozen comparison found that full-question BM25 led the tested
cross-encoder and semantic scorers, but its mean required-authority recall was
only `0.283333`. The learned scorers often moved BM25-positive legal chunks
down. This experiment tests one possible cause: a long factual question can
make a scorer prefer factually similar text over authority that states the
requested legal duty.

The decision question is: Does replacing the complete fact-heavy question with
one short, issue-focused retrieval query improve required-authority ranking?

The treatment hypothesis is that removing retrieval-irrelevant narrative facts
and putting the legal target first will improve authority ranking. The strongest
rival is scorer mismatch: the exact learned scorers are poorly matched to this
legal corpus, so a shorter query will not repair their ranking.

The user authorized one offline, candidate-only retrieval experiment. It does
not authorize new chunking, sources, routes, models, candidate pools, fusion,
legal answers, judge calls, plugin or app changes, dependencies, commits,
pushes, or deployment.
