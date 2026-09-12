Build one small source-only legal rule graph from the supplied Oracle authority and source hierarchy.

You receive no question, facts, evaluator package, answer key, required items, guards, prior candidate output, score, judgment, or expected result. The Oracle packet is the complete graph boundary. Do not add surrounding source text or a rule from memory.

Create atomic nodes. Each node must preserve actor, trigger conditions, regulated action, object, legal result, timing, required content, exceptions, exact citation, exact source locator, exact supporting quotation, and support_type (`express_source_text` or `source_grounded_interpretation`). Do not create a node only because adjacent text appears in a source. Do not include recommendations, factual application, or evaluator conclusions.

Use only these edge types and directions:
- DEFINES: the defining node -> the defined node.
- REQUIRES: the requirement node -> the rule or action that requires it.
- CONDITIONS: the qualifying-condition node -> the rule it qualifies.
- EXCEPTION_TO: the exception node -> the exact rule or regulated action it modifies.
- APPLIES_TO: the scope node -> the exact rule or action to which it applies.
- INDEPENDENT_OF: one rule node -> the other independent rule node; use the lower node ID first for a symmetric relationship.
- SUBSTITUTES_FOR: the substituting rule -> the rule it replaces for the stated purpose.
- CROSS_REFERENCES: the referencing node -> the referenced node.

Every edge must include an exact source anchor or a source-grounded justification. Do not infer cross-law interaction unless the Oracle authority supports it. Return only JSON matching the supplied schema.
