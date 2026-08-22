# Wave 1B v3 — Origin

Status: **complete**

## Decision at stake

Decide whether `build-legal-aids` contains enough method, examples, and
guardrails to generate authored aids at the functional quality level of the
prior Regulation B artifacts.

## Discussion summary

On 2026-08-20, the user observed that the revised Wave 1B skill named artifact
types but did not show a casebook or playbook or explain how to produce one at
the prior quality level. Review confirmed the concern. The skill described
fields, while the prior Regulation B artifacts supplied detailed partner
answers, controlling-fact contrasts, source-limit gates, and ordered legal
analysis. The user authorized strengthening the skill and required outputs as
strong as those artifacts.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `../reg-b-casebook/casebook-v2.md` | Six detailed worked examples use direct partner answers, reasoning, and analogous/not-analogous facts. | Direct quality exemplar | Regulation B law cannot be copied into another law package. |
| `../reg-b-casebook/adverse-action-playbook-v2.md` | Six ordered modules include a strong source-limit gate and output assembly method. | Direct quality exemplar | Structure must transfer without importing its substantive law. |
| `../fcra-wave-1b-legal-aids-v2/forward-test-v2/` | Fresh output passed structural validation despite shallow authored aids. | Direct failure reproducer | It tested one narrow issue family. |
| v2 independent review | Nine content or contract gaps were found after structural pass. | Strong evidence of validation weakness | Corrections improved one artifact, not the reusable generation method. |

## Unresolved question

Can a fresh context produce complete reasoning surfaces and matched contrasts
from the revised skill without seeing the v2 output or private controls?
