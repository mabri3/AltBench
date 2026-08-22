# Wave 1B v2 — Origin

Status: **complete**

## Decision at stake

Decide whether Wave 1B should use a reusable law-to-aids skill or retain the
hard-coded FCRA emitter created in the first attempt.

## Discussion summary

On 2026-08-20, the user rejected the narrow interpretation of Wave 1B. The
intended product was a general skill that can take a bounded set of law and
produce the same artifact classes used in prior Regulation B experiments:
clean text, question-specific oracle text, rules, casebook, playbook, indexes,
relations, and review records. The user confirmed that clean and oracle text
are part of the skill. The user authorized building the replacement now and
updating the wave record. The user did not authorize Wave 1C.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `../fcra-wave-1b-corpus-skill-v1/` | The first emitter generated fixed FCRA propositions and mislabeled the full Appendix H XML as clean appendix text. | Direct artifact evidence | It remains useful only as a negative implementation record. |
| `../answerable-now-verifier-aids-transfer-v1/source-coverage-v1.md` | Prior experiments use clean text as selected complete authority and oracle text as exact question-specific passages. | Established repository method | Regulation B content does not itself supply FCRA rules. |
| `../reg-b-casebook/experiment_thoughts.md` | Prior rules, synthetic examples, and playbooks use separate artifact roles. | Established repository method | Older files do not define a reusable skill contract. |

## Unresolved question

Can a fresh context follow the general skill and produce a source-grounded,
bounded package without access to the main output or private evaluator controls?
