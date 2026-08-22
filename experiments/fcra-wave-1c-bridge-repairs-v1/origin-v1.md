# Wave 1C bounded prompt and material bridge repairs — Origin

Status: **complete before freeze**

## Decision at stake

Choose the smallest candidate-visible repair that raises legal-answer quality
for both Luna Medium and Gemini 3.7 Flash Medium on the verified Wave 1C
cross-law handoff failure. This is a mechanism and quality-direction replay,
not an application-default test.

## Discussion summary

The clean IR-only replication showed opposite model directions. A later Opus
trace agreed that the separate Regulation B and FCRA paths were generally
correct but created a circular combined-document handoff in Luna. It also
found that the repeated prompt could push Gemini toward neighbouring
overclosure. The user returned to the product objective: highest legal quality
from the least prompt or packet material. The user asked to test a bounded
prompt repair and a material repair separately, and asked whether the valid
stored controls could be reused and rescored rather than regenerated.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `fcra-wave-1c-ir-only-clean-replication-v1` | Current IR was positive for Luna and negative for Gemini in three matched replicates. | Exact matched comparison; two judges agreed on direction. | One question; instruction was a multi-clause, three-stage bundle. |
| `share/wave-1c-opus-clean-ir-diagnostic-v1/` | Luna formed a circular handoff; Gemini did not. Later stages lacked some direct authority. | Full stage trace with exact quotes. | Not blind; Opus corrected two earlier findings. |
| Frozen stored controls and upstream records | Each prior control is already paired to one exact draft and two verified single-law records. | Hashable, immutable counterfactual inputs. | Re-scoring can vary by judge call; preserve same-call comparisons. |

## Unresolved question

Can either a bounded two-stage prompt or a small aligned interaction-material
repair preserve Luna's combined-document gain without Gemini's source-support
loss, and which uses less candidate-visible intervention?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Generate a fresh control | Adds 30 upstream/control calls without improving matching; the frozen control and exact upstream records already exist. |
| Combine prompt and material repair | Would not identify which small intervention produced the result. |
| Four arms and five replicates | More calls than needed for quality direction after a valid control/IR replication. |
| Add another question now | Needed for transfer later, but it does not answer whether the prompt is only a workaround for the known material bridge defect. |
