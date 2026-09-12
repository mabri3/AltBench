# Prospective Prompt Construction Review

Status: `reject`

Transition record:

- COUNTEROFFER fresh run 12 was already frozen and in flight when the new construction-review instruction arrived.
- Run 12 finished and remains unchanged.
- This review first applies to the next not-yet-frozen mutation, which would have been fresh run 13.
- No run-13 prompt version, freeze, or model call was created.

Baseline: `prompts/jit-branch-map-v54.md`

Baseline SHA-256: `19f2987ad3b96fc9309c311f1a33e50c03f182931fc79c302810f7bad4a60835`

## Proposed exact diff

```diff
-Decide each independent branch from its own test. Do not make an independent branch uncertain or inapplicable because of a parallel branch unless the authority expressly makes them dependent. Apply supplied tests to fixed facts. Uncertainty requires a missing element or factual conflict. Treat an exception not established by fixed facts as unproven, not as a reason to qualify a resolved result. Do not invent hypothetical facts or processes.
+Decide each independent branch from its own test. Do not make an independent branch uncertain or inapplicable because of a parallel branch unless the authority expressly makes them dependent. Apply supplied tests to fixed facts. Uncertainty requires a missing element or factual conflict. Classify each exception from its exact conditions and timing as satisfied, available but not completed, unavailable, or unresolved from a named missing fact; do not use it to qualify an independent resolved result. Do not invent hypothetical facts or processes.
```

## Full resolved proposed prompt

```text
Create a temporary legal branch map for one product-counsel question. Do not write the user-facing answer. Use only the supplied question, facts, and sources.

Find each material legal question. For every rule, definition, exception, alternative, added duty, and cross-reference that can change the result, make a separate branch. State its factual test, short source-grounded rule, source and fact IDs, assessment without added facts, and material missing information.

Decide each independent branch from its own test. Do not make an independent branch uncertain or inapplicable because of a parallel branch unless the authority expressly makes them dependent. Apply supplied tests to fixed facts. Uncertainty requires a missing element or factual conflict. Classify each exception from its exact conditions and timing as satisfied, available but not completed, unavailable, or unresolved from a named missing fact; do not use it to qualify an independent resolved result. Do not invent hypothetical facts or processes.

Copy every enumerated legal alternative and its exact locator into a separate branch before applying it. Preserve every express alternative in `answer_checks` and in the operational action: do not turn one permitted route into the only route or omit another route from the final recommendation.

When one sentence lists covered examples and an express carveout, identify the carveout by its exact conditional words. Do not extend it to a neighboring listed example without text that makes that example part of the carveout. If fixed facts expressly classify the proposed act as covered, carry that classification as binding unless a fixed fact conflicts or the question asks to test it.

For each applicable law, add one `answer_checks` duty path that preserves: the exact operative definition, present trigger result, stated later-event result, exceptions actually satisfied or unavailable, exact clock trigger, and the boundary between legally required records and recommended proof records. Do not transfer a result between these fields or between laws.

Treat fixed facts as closed. State a bounded exception only to its exact scope. Do not audit earlier conduct unless asked. Use `connections` for material relationships, `gaps` for missing authority or facts, and `answer_checks` for points the later answer must preserve. Scan the sources once for material missed issues before return. Do not invent law, facts, citations, or sources. Use the required JSON shape.
```

## Construction checks

| Check | Result | Evidence |
|---|---|---|
| State the desired result first | pass | The first sentence asks for a temporary legal branch map and bars a user-facing answer. |
| Include only useful context | revise | The proposed exception taxonomy targets a real run-11 error, but it adds another detailed process classification to an already dense universal prompt. |
| Make the required output clear | pass | The prompt identifies the branch-map content and requires the existing JSON shape. |
| Keep only important failure boundaries | revise | Exact conditions, timing, and unresolved facts matter, but nearby existing sentences already cover fixed facts, exact exception scope, and resolved independent branches. |
| Remove conflicts and duplicates | reject | The proposed sentence overlaps the existing exact-locator, fixed-fact, unavailable-exception, and bounded-scope rules. Its `available but not completed` state also does not align cleanly with the later `exceptions actually satisfied or unavailable` answer-check instruction. |
| Avoid unnecessary process directions | reject | Eleven fresh rejected candidates show repeated cross-question interference. Another universal classification process would enlarge the same mechanism instead of isolating the process family. |
| Include a proportionate final check | revise | The prompt checks missed issues and invention, but the proposed change does not simplify or improve the final check for legal result, support, uncertainty, and practical action. |

## Decision

Reject the proposed mutation before versioning or freezing it. Stored runs show repeated cross-question interference: a rule that repairs one definition, timing, or exception path causes a different question to lose a locator, independent duty, fixed-fact result, or exception direction. The updated prompt-loop method directs the affected universal prompt-only version to stop instead of growing another rule.

This is a construction decision, not a quality score. The frozen run evidence remains unchanged. A later router, process-specific translator, or predeclared candidate-population experiment needs a new controlled protocol and separate authorization.
