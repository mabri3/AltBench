# FCRA-AN-01 Derived-Neighbor Prompt Loop — Protocol

Candidate: `chatgpt / gpt-5.6-luna / medium`.

Judge: `chatgpt / gpt-5.6-sol / medium`.

Generator and reference builder: `chatgpt / gpt-5.6-sol / high`.

The experiment freezes five derived questions: two training variants, one changed-result negative control, and two held-out variants. The original seed and the three adaptive questions run in each adaptive iteration. The complete frozen full-clean packet, core prompt, draft prompt, answer schema, judge rubric, model, effort, component, and private controls remain fixed. A later iteration can change exactly one map or revision prompt. The prompt change must be general and must not name a seed, neighbor, statute, citation, source ID, private control, answer text, or seed-specific fact.

The adaptive stop rule requires legal accuracy of at least 95 for every adaptive question, no material legal error, and no breached critical guard for three consecutive identical-prompt iterations. The two held-out questions then run once. A held-out failure does not reopen adaptive training. The maximum is 100 completed iterations.

After every completed iteration, report all five score dimensions for every question. Generated questions have experimental coverage only. The seed lacks current Opus and lawyer package review. No new Opus or lawyer call is authorized.

The preflight must stop before candidate calls if existing frozen source identities cannot support the generated controls. A failed setup has no prompt result. No application change, promotion, router, commit, push, deployment, or external communication is authorized.
