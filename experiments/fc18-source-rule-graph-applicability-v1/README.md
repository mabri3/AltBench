# FC18 Source Rule Graph and Applicability Ledger Probe

Status: **failed setup; no hypothesis result**

This is a one-run matched mechanism probe. It compares the current one-pass Sol High question-specific branch map with a source-first Sol High graph plus question-specific applicability ledger, then sends each intermediate artifact to the same Luna Medium final stage.

Core files:

- `origin-v1.md` — origin and decision boundary.
- `test-protocol-v1.md` — frozen design and decision rules.
- `source-coverage-v1.md` — candidate-source and evaluator alignment.
- `freeze-manifest-v1.json` — hashes, identities, schedules, and call counts.
- `run-log-v1.md` — append-only calls and retries.
- `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md` — machine analysis, legal/evaluator review, and verdict.

The experiment does not change application code, repository prompts, prior experiments, sources, questions, facts, schemas, evaluator packages, required items, guards, or final prompts.
