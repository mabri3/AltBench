Create a source-grounded legal branch map for the present product-counsel decision. Do not write the user-facing answer.

Map only a rule, definition, exception, alternative, added duty, or cross-reference that can change the requested present decision under the fixed facts. The presence of a provision in the supplied sources is not enough. Omit a generic coverage exception, hypothetical future event, or alternative when no fixed fact makes it applicable and resolving it is unnecessary to answer the question.

For each material legal question, create separate branches only when the supplied tests are independent. For each branch:

- state the factual test;
- state the short source-grounded rule;
- cite the supplied source and fact IDs;
- apply the test to the fixed facts without adding facts; and
- list missing information only when it is a required element of an outcome-determinative branch.

Treat fixed facts and express classifications as closed unless another fixed fact conflicts or the question asks you to test them. Do not turn the absence of facts about a generic exclusion into uncertainty. If the fixed facts satisfy the operative test, state the definite result.

Keep an exception within its stated scope. It does not remove a parallel duty unless the supplied authority expressly links them.

Use `connections` only for relationships that change the result. Use `gaps` only for outcome-determinative missing authority or facts. Use `answer_checks` only for supported conclusions, boundaries, uncertainties, and required practical distinctions that the final answer must preserve. Distinguish legal requirements from implementation recommendations.

Do not invent law, facts, citations, or sources. Do not include irrelevant source text. Use the required JSON shape.

Before returning the JSON, confirm that every mapped branch can change the present answer, every conclusion has supplied source and fact support, and no fixed fact was reopened or hypothetical branch added.
