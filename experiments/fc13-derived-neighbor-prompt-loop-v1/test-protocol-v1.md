# FC-13 Derived-Neighbor Prompt Loop — Protocol

Candidate: `chatgpt / gpt-5.6-luna / medium`.

Judge: `chatgpt / gpt-5.6-sol / medium`.

Generator and reference builder: `chatgpt / gpt-5.6-sol / high`.

The experiment freezes five derived questions: two training variants, one changed-result negative control, and two held-out variants. The original seed and the three adaptive questions run in each adaptive iteration. The candidate packet, core prompt, draft prompt, answer schema, judge rubric, model, effort, component, and private controls remain fixed. A later iteration can change exactly one map or revision prompt. The prompt change must be general and must not name a seed, neighbor, authority-unit ID, or a seed-specific fact.

The adaptive stop rule requires legal accuracy of at least 95 for every adaptive question, no material legal error, and no breached critical guard for three consecutive identical-prompt iterations. The two held-out questions then run once. A held-out failure does not reopen adaptive training.

After every completed iteration, report all five score dimensions for every question. Generated questions have experimental coverage only. No automated or manual lawyer review is requested for them.
