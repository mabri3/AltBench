# Luna four-question JIT full clean context — Test Protocol, Version 1

Status: **frozen before calls**

## Decision and unit

Run one fresh Luna Medium JIT map and revision for each of four questions, then
one isolated absolute Sol Medium judgment per answer. Report absolute aggregate,
all five dimensions, required items, critical guards, material errors,
omissions, citation findings, and changed facts.

## Treatment

Every map, revision, and judgment receives one identical full-clean authority
bundle. It contains complete cleaned text for Regulation B §§ 1002.2, 1002.9,
1002.12, and Appendix C; FCRA §§ 1681a, 1681b, 1681g, and 1681m; and Regulation
V §§ 1022.70 through 1022.74. It contains no teaching aid or answer key.

## Held constants

- Questions, facts, stored source-free drafts, component, schemas, required
  items, critical guards, and answer limits from the completed prompt loop.
- Map prompt v8 and revision prompt v19.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Fresh context for every logical call.
- No research, prompt change, comparator generation, or adaptive rerun.

The earlier curated-context iteration 5 may be shown as historical context,
but it is not a simultaneous repeated control. Do not claim a causal effect
from the cross-run delta alone.

## Parallel schedule and calls

Run four maps in parallel, then four revisions in parallel, then four judgments
in parallel. Expected successful calls: 12.

## Evaluation

The aggregate weights are legal accuracy 30%, material issue coverage 25%,
practical usefulness/actionability 20%, source support/traceability 15%, and
communication quality 10%. Sol sees neutral Candidate A, the fixed question
and facts, the full clean bundle, and private controls only after the answer is
frozen.

## Failure rules

- Preserve and score any non-empty usable final.
- Retry only empty output or a retryable technical failure, up to three total
  attempts per logical call.
- Never replace, exclude, or rerun a weak usable answer.
- Do not convert no-answer to zero. Preserve the failure and stop that cell.
- A failed source, identity, schema, leakage, context-size, or hash preflight
  makes no model call.

## Scope

Authorized: experiment-local generated bundle, runner, records, calls, analysis,
manual review, results, and control-plane updates. Excluded: prompt changes,
application changes, additional models, extra scoring, commit, push, deployment,
or external communication.
