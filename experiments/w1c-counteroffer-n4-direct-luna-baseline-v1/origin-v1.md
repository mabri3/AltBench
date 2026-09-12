# Wave 1C Counteroffer N4 Direct Luna Medium versus Max Baseline — Origin

Status: **complete; run authorized**

## Decision at stake

Test whether the low `W1CCOUNTEROFFER-N4` score came from Luna itself or from
the VALL verifier/revision path. This does not change an application default or
establish lawyer-reviewed legal truth.

## Discussion summary

The prior matched VALL experiment used Luna Medium and Max with the same
verifier-plus-revision flow. N4 scored 56.75 for Medium and 61.75 for Max.
Both answers made the same central FCRA error: they treated the exact requested
approval as FCRA adverse action, required section 615(a), and held
consummation. The user requested a direct Luna Medium versus Max baseline on
this same question, without VALL input.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `experiments/w1c-neighbor-oracle-vall-luna-max-v2/results-v1.md` | VALL Max 61.75; VALL Medium 56.75; same central FCRA error | Same question and judge family | One question and one sample |
| Prior N4 candidate packet | Official authority plus VALL teaching material | Exact prior source boundary | Direct run removes teaching material |

## Unresolved question

Does Luna Medium or Luna Max make the N4 branch decision without the VALL
verifier, revision, and teaching material?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Reuse VALL scores as the direct baseline | Cannot separate model behavior from VALL-path behavior. |
| Rerun all ten neighbors | User requested the same low-scoring question only. |
| Add another verifier | Would change the requested direct baseline. |
