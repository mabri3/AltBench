# RB-02 Derived-Neighbor Prompt Loop — Version 2 Protocol

Candidate: `chatgpt / gpt-5.6-luna / medium`. Judge: `chatgpt / gpt-5.6-sol / medium`. Generator and reference builder: `chatgpt / gpt-5.6-sol / high`.

Freeze two training neighbors, one changed-result negative control, and two held-outs. Run the seed and three adaptive questions on the baseline prompt. Require every adaptive answer to have legal accuracy at least 95, no material legal error, and all guards passed for three consecutive identical-prompt iterations. Maximum: 100 iterations. Run held-outs once only after adaptive freeze.

Change only one general prompt rule per adaptive iteration. Do not use question facts, statutes, citations, source IDs, private controls, reference text, or score language. Report all five dimensions. No application work or promotion is in scope.
