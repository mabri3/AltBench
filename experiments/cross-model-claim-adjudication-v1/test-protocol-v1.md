# Cross-Model Claim Adjudication V1 — Test Protocol

Status: **frozen before calls**

## Decision question

Can an independent model-family adjudicator select the better frozen Sol answer by deciding the exact objection against authority, without debate context or answer generation?

## Units and treatments

The four exact cells are Terra FC18-N2 and Luna FC18-N2, FC-18, and W1CCOUNTEROFFER-N4 from the completed Sol Light experiment. Each contains the exact frozen objection, facts, authority, Sol raw answer, and Sol direct answer.

Two independent treatments run over every cell:

- `deepseek / deepseek-v4-flash / max`
- `neuralwatt / kimi-k3 / default`

Each adjudicator receives blinded, position-balanced answer labels. It does not see the source model, prior debate, other adjudicator, scores, judgments, reference answer, required items, or critical guards.

## Adjudication task

The adjudicator must classify the exact objection as `supported`, `unsupported`, or `unresolved`; cite supplied authority and facts; identify material errors in each answer; select exactly one supplied complete answer; and draft no replacement or merged answer.

The first structurally usable decision is preserved. Weak legal decisions are not retried. A malformed response or provider failure may receive up to two technical retries. Evidence-field defects are recorded and do not reopen the legal decision.

## Endpoints

The primary mechanism endpoint is the selection pattern. The target pattern from the frozen Sol evaluation and manual review is raw for Terra FC18-N2 and direct for all three Luna cells. Report classification agreement with the same frozen review separately from answer selection.

For legal quality, map each selected answer by exact SHA-256 to its existing blind Sol Medium profile from `sol-light-neutral-cross-examination-v1`. This is the ultimate evaluation. No new Sol call is needed because no adjudicator may alter the selected answer. Rank both adjudicator-selected configurations by aggregate, all five dimensions, required items, guards, and material errors. Compare them with always-raw, always-direct, and the prior neutral loop.

## Advancement

An adjudicator advances only if it selects the target answer in all four cells, causes no guard breach relative to the best available raw/direct answer, and has no treatment-caused correct-to-incorrect required item. Agreement between adjudicators is evidence, not a vote or truth rule.

## Calls and failure rules

- Two minimal structured-output provider probes run after freeze.
- Eight base legal calls run sequentially: four DeepSeek, then four Kimi.
- Maximum technical attempts per call: three.
- No replacement of a weak usable adjudication.
- No new Sol evaluator calls. Exact frozen scores are reused by answer hash.
- A no-answer cell remains missing and is not scored as zero.

## Scope

Only this experiment folder, bounded calls, and control-plane records may change. No application, shared prompt, source, dependency, plugin, prior artifact, commit, push, or deployment change is authorized.
