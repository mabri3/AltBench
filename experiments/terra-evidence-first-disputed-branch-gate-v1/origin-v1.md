# Terra Evidence-First Disputed-Branch Gate V1 — Origin

Status: **complete and frozen before calls**

## Decision at stake

Whether AltBench should continue testing a persistent JIT loop with an
evidence-first disputed-branch gate, or park the gate because it cannot prevent
same-model critic errors.

## Discussion summary

The user asked for a holistic loop in which the model plans and questions its
results objectively. The preceding 24-cell model/effort screen found one major
Terra Medium correction and one major critic-induced regression. Its result
recommended exact-quote admission, a two-sided fork, explicit adjudication,
and rollback. The user then authorized that experiment. See
`experiments/iterative-jit-full-loop-model-effort-v1/results-v1.md`.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Prior full-loop screen | Terra Medium corrected W1 by 33.25 but a wrong critic lowered FC18-N2 by 26.00. | Direct matched traces and blind scores. | The old critic path did not require competing positions or adjudication. |
| Source-label repair | W1 wrapper mismatch was found before judging and repaired over unchanged text. | Valid repaired map and trace. | Shows provenance validation is necessary but not sufficient. |
| Terra High lane | High effort did not improve mean quality or prevent material errors. | Four matched questions. | Does not isolate objection handling. |

## Unresolved question

Can a bounded evidence-first gate reject a legally wrong objection without
blocking a useful objection, when both arms share the same objection packet?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Fresh end-to-end loop rerun | It would confound first-pass variation with the gate. |
| More models | The immediate failure and strongest correction both occurred with Terra Medium. |
| Deterministic legal compiler | Outside AltBench's product boundary and unnecessary for this probe. |
| Forced generic iterations | Prior evidence shows forced passes can add harm without testing this gate. |
