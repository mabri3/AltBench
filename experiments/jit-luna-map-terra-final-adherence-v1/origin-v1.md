# Luna Map to Terra Final Adherence — Origin

Status: **complete before calls**

## Decision at stake

Decide whether Terra Medium is more reliable than Luna Medium at converting an
already-correct Luna JIT branch map into the final legal answer. This is a
final-stage model ablation. It does not test map generation, routing, prompt
changes, or an application default.

## Discussion summary

The user asked whether a stronger map model plus Terra Medium at the final
stage would improve the JIT system. The first proposed diagnostic compared map
models. The user narrowed the immediate request: reuse stored Luna maps and
select examples where the map was correct but the Luna final processed it
incorrectly. Run those byte-identical final-stage inputs through Terra Medium
and measure whether adherence changes.

This test has priority because prior reviews identify both map-origin and
map-to-final failures. Reusing correct maps removes map generation as the cause
of the selected failures.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `jit-branch-map-account-smoke-v3/manual-review-v1.md` | The map selected and correctly applied permissible purpose; the final omitted it. | Verified substantive transfer failure. | The map's `answer_checks` did not expressly require the branch, so this is a sensitivity cell rather than a strict correct-map cell. |
| `jit-counteroffer-map-prompt-accuracy-loop-v1/manual-review-v1.md` | Iteration 5's map preserved both independent duties; the final falsely said one notice could be used instead of the other. | Verified correct-map transfer/new-content failure. | One question and one sample. |
| `fc18-derived-neighbor-prompt-loop-v1/manual-review-v1.md` | Four adaptive cells had correct mapped results followed by final-stage expansion, override, or legal/recommendation errors. | Verified across four stored cells. | Three cells are generated experimental-coverage questions; two reuse FC18-N2 under different prompts. |

## Unresolved question

When the exact final-stage messages already contain a correct Luna map, does
changing only the final model from Luna Medium to Terra Medium preserve more of
the mapped result without adding new legal errors?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Sol High maps plus Terra finals | Changes two model stages and cannot isolate final-stage adherence. |
| New prompt mutation | The immediate question concerns model capability, not prompt wording. |
| Reopen held-outs | Unnecessary and contrary to the sealed held-out role. No held-out cell is used. |
| Run every historical map | Wasteful. Six selected cells cover the documented failure forms with 12 new calls. |
