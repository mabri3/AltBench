# RB-02 Derived-Neighbor Prompt Loop — Version 3 Protocol

Candidate: `chatgpt / gpt-5.6-luna / medium`. Judge: `chatgpt / gpt-5.6-sol / medium`. Generator and reference builder: `chatgpt / gpt-5.6-sol / high`.

Use two training neighbors, one changed-result negative control, and two held-outs. Run the seed and adaptive neighbors until every answer has legal accuracy at least 95, no material legal error, and all guards passed for three consecutive identical-prompt iterations, or 100 iterations complete. Run held-outs once only after adaptive freeze.

Allow one general prompt-rule change per iteration. Do not use question facts, statutes, citations, source IDs, private controls, reference text, or score language. Report all five dimensions. Derived questions are `experimental_coverage_only`.
