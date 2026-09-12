# Sol High Map to Luna Medium Final Adherence — Origin

Status: **ready for no-call preflight**

## Decision at stake

Decide whether changing only the JIT map generator from Luna Medium to Sol
High improves Luna Medium's final answers on known map-to-final failures.

## Discussion summary

The prior `jit-luna-map-terra-final-adherence-v1` test held correct Luna maps
fixed and changed the final model to Terra Medium. Terra repaired three local
errors but twice reversed an explicit mapped conclusion and was worse overall.
The user authorized the complementary test: Sol High creates the map and Luna
Medium uses it.

## Prior evidence

| Evidence | Observation | Limit |
|---|---|---|
| Luna-map/Terra-final ablation | Terra lost 8.010 aggregate points on five strict cells and twice reversed the map. | Changed the final model, not the map model. |
| Stored JIT histories | Selected Luna maps contained the target result, but stored Luna finals processed it incorrectly. | Historical final samples include execution variation. |

## Unresolved question

Does a stronger map generator materially improve Luna Medium's final answer,
or does the final-stage transfer problem remain?

## Alternatives considered

| Alternative | Why not now? |
|---|---|
| Sol High final on stored maps | Tests final capability, not the requested map change. |
| Change the map prompt | Confounds model capability with prompt design. |
| Add a transfer verifier | Adds another mechanism and call. |
