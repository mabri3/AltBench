# Graph Prompt Construction Review

Status: **pass**

This review applies before the first prompt version is created or any model
call starts. The proposed prompt is not yet frozen. The six complete resolved
candidate-message files and their exact system-message diffs are listed in
`review-input-manifest.json`.

## Scope reviewed

- Exact proposed graph-system prompt: `proposed-map-prompt.md`.
- Exact diff against each of the six current graph-system prompts:
  `diffs/*.diff`.
- Complete resolved prompt for each of the six cells:
  `resolved/*.messages.json`.
- Every non-system message is byte-for-byte unchanged as parsed JSON.
- No held-out answer or private evaluator material is part of this review.

## Result

**Pass.** The mutation is permitted for testing. This result does not select
the prompt and does not predict its legal-quality score.

| Check | Finding |
|---|---|
| Desired result first | Pass. The first sentence asks for a source-grounded branch map for the present decision and excludes the user-facing answer. |
| Useful context only | Pass. The rewrite removes accumulated question-family rules, including the unrelated external-aggregate-output instruction in the FC-18 prompts. The question, facts, sources, and schema remain unchanged. |
| Required output clear | Pass. It names the required branch content, the roles of `connections`, `gaps`, and `answer_checks`, and the required JSON shape. |
| Important boundaries only | Pass. The remaining boundaries address observed map failures: irrelevant branches, reopened fixed facts, unsupported uncertainty, exception scope, parallel duties, and unsupported legal requirements. |
| Conflicts and duplicates | Pass. The rewrite replaces, rather than appends to, the accumulated prompt. It removes the tension between mapping every definition or exception and omitting source-only branches. |
| Unnecessary process directions | Pass. The broad instruction to scan all supplied sources for additional exceptions and alternatives is removed. The prompt keeps only the branch-building work that is the tested mechanism. |
| Proportionate final check | Pass. The final check covers present-decision relevance, source and fact support, reopened fixed facts, and hypothetical branches. It does not ask for a second analysis. |
| Overfit screen | Pass. The wording contains no question facts, parties, product names, statutes, citations, source IDs, private items, guards, answer text, or score target. |

## Review effect

The proposed mutation is a compact replacement of the graph instructions. It
is not an added exception rule. The test must still preserve the unchanged
control, freeze the exact prompt and six resolved messages, and use the frozen
blind evaluations to decide whether the treatment is better.
