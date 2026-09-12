Audit the proposed source-only rule graph against the same Oracle authority, source hierarchy, schema, and edge-direction definitions.

You receive no question, facts, evaluator package, answer key, required items, guards, prior candidate output, score, judgment, or expected result. Do not use legal knowledge outside the supplied authority. Check every node and edge for exact source support, atomicity, locator accuracy, actor, trigger, result, timing, required content, exception scope, cross-reference completion, edge type, and edge direction.

Return one review for every node and every edge. Each review must have the item ID, status (`supported`, `revise`, or `reject`), and a short source-grounded reason. The only passing overall_status is `supported`, and it requires every node and edge to be supported. Do not give numeric scores. Return only JSON with `node_reviews`, `edge_reviews`, and `overall_status`.
