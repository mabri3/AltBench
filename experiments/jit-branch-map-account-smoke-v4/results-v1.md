# JIT branch-map handoff repair account rerun — Results

Status: **complete; invalid map; handoff repair untested**

## Result

The new JIT-specific revision prompt was implemented and its focused contract
test passed. The live run stopped before revision because the new map was
reference-invalid.

The non-empty map placed fact IDs `F3` and `F4` in
`gaps[1].source_ids`. The validator rejected them as unknown source IDs. The
protocol does not permit retrying non-empty structurally invalid output.

## Calls

- Luna map attempts: `1`; valid map successes: `0`.
- Luna revision calls: `0`.
- Sol score calls: `0`.
- Retries and deviations: `0`.
- Map latency: `51.860` seconds.

## Interpretation

This run does not test the handoff repair. No final answer exists. The map also
omitted permissible purpose in this stochastic sample, but that cannot show
whether the downstream repair works when the map contains the branch.

The deterministic fix remains: `prompts/jit-branch-map-revision.md` now
requires complete map review, treats `answer_checks` as non-exhaustive, and
uses an `EXACT JIT BRANCH MAP` handoff label. A new live attempt requires
separate authorization and a new experiment version.
