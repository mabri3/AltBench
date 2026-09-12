# Wave 1C audit-addendum preservation hook — Origin

Status: **frozen design**

## Decision at stake

Decide whether a deterministic post-audit hook is worth a later application-
level experiment for Wave 1C. This is a mechanism probe, not an application-
default test.

## Discussion summary

On 2026-08-26 the user asked whether recent prompt rules should have been
implemented as hooks, then authorized trying one on the Wave 1C items. The
review found one narrow candidate: preserve candidate-visible audit findings
without asking the model to perform another free-form rewrite.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `fcra-wave-1c-isolated-paths-v1` | Audits found dropped legal-path work, and free-form final revision did not preserve every correction. | Matched two-model, three-question record. | One sample per cell. |
| `fcra-wave-1c-path-preservation-v1` | The Gemini correction ledger identified missing Regulation V content, but final prose ignored it. | Direct intermediate-to-final trace. | Two affected cells only. |
| `fcra-wave-1c-final-preservation-v1` | Verified records contained the missing rules, while final prose deleted them again. | Direct transfer-failure evidence. | Counteroffer only. |
| `comparative-branch-resolution-terra-luna-v1` | Whole-call evidence repair changed a substantive disposition; field-local repair was recommended. | Direct retry counterexample. | Different question family. |

## Unresolved question

Does exact, deterministic preservation of a source-grounded audit ledger
improve the answer more than its added length and internal-review wording harm
communication and usefulness?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Add more final-revision prompt rules | Prior prompt-only preservation already failed. |
| Generate question-specific legal snippets in code | That would encode legal conclusions and overfit the benchmark. |
| Build a general hook framework | One narrow experiment does not justify a new platform. |
| Ask another model to rewrite the audit | That would test another legal-reasoning call, not a pure hook. |
