# JIT revision prompt legal-accuracy loop

Status: **complete**

## Decision

Stop after 13 completed prompt iterations. Revision prompt v16 reached the
predeclared legal-accuracy target with `96`. It is the observed leader on this
one frozen matter. This is not evidence of stable performance across matters
or repeated samples.

## Scope

The loop reused the exact version 6 map, draft, question, facts, authority,
candidate model, judge model, and scoring instrument. It made no map,
comparator, application, component, default, commit, push, or deployment
change. Only versioned JIT revision prompts changed.

## Key files

- `results-v1.md`: scores, decision, limits, and cause analysis.
- `manual-review-v1.md`: answer-level review of the winning iteration.
- `analysis-v1.json`: machine-readable score series and stop result.
- `iterations/015/`: frozen winning prompt input, answer, and Sol score.
- `run_iteration_v1.py`: prompt-loop freeze, preflight, revision, and score
  runner.
