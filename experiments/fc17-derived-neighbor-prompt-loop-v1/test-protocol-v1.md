# FC-17 Derived-Neighbor Prompt Loop — Protocol

Candidate: `chatgpt / gpt-5.6-luna / medium`. Judge: `chatgpt / gpt-5.6-sol / medium`. Generator and reference builder: `chatgpt / gpt-5.6-sol / high`.

Freeze five source-bounded derived questions. Run seed plus two train questions and one negative control adaptively. Pass requires every adaptive question at least 95 legal accuracy, no material legal error, and no breached guard for three identical-prompt iterations. Maximum 100 iterations. Run held-outs only after adaptive pass. Report five dimensions after every iteration.
