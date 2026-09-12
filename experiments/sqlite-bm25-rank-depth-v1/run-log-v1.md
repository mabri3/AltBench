# SQLite BM25 rank-depth diagnostic — Run Log, Version 1

Status: **complete**

## Attempt 1

- Authorization received on 2026-08-24.
- The standard experiment scaffold was created.
- Focused tests ran before implementation: 6 failed because the runner,
  parity checker, and analyzer did not exist.
- After implementation, 5 tests passed. One output-validation test correctly
  found the scaffold placeholder rather than completed analysis. The test was
  narrowed to validate only an analysis whose status is `complete`.
- No model or network call ran.

## Freeze and execution

- Six focused tests passed after the test correction.
- Eleven frozen input and script hashes matched.
- Four complete rankings froze once: 136, 172, 57, and 79 candidates.
- Exact stored-C0 top-ten parity passed on all four questions.
- The first analyzer command stopped before analysis because the scaffold
  placeholder occupied `analysis-v1.json`. It made no output change.
- The placeholder was preserved as `analysis-placeholder-v1.json`.
- The unchanged frozen analyzer then ran once and completed 47 qrel
  evaluations. This is an execution-path correction, not a retrieval retry.
- Six focused tests passed against the frozen outputs.
- Zero model calls, network calls, retries, replacements, and exclusions.

## Deviations

One path-only correction. The scaffold placeholder was renamed so the frozen
analyzer could create its planned output. No frozen input, script, ranking,
qrel, metric, or decision rule changed.
