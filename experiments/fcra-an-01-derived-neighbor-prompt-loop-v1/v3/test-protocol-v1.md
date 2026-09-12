# FCRA-AN-01 Derived-Neighbor Prompt Loop — Version 3 Protocol

Candidate: `chatgpt / gpt-5.6-luna / medium`. Judge:
`chatgpt / gpt-5.6-sol / medium`. Generator and reference builder:
`chatgpt / gpt-5.6-sol / high`.

Reuse the exact version 2 generated corpus and source-free drafts. Supply the
branch map only with the exact `FULL05` through `FULL08` source records already
frozen in the historical full-clean source record.

Run the seed, two training neighbors, and one changed-result negative control.
The stop rule requires legal accuracy of at least 95 for every adaptive
question, no material legal error, all critical guards passed, and three
consecutive passes by the same prompt. The maximum is 100 completed
iterations. Run both held-outs once only after the adaptive prompt freezes.

Change no more than one general prompt rule per adaptive iteration. Do not copy
facts, statutes, citations, source IDs, private controls, reference text, or
score language into a candidate prompt. Report all five dimensions for every
completed question. Generated questions remain experimental coverage only.
