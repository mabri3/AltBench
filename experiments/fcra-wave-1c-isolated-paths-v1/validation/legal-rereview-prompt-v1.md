# Focused independent legal rereview

Do not edit files or run candidate models. Read the prior independent review at
`experiments/fcra-wave-1c-isolated-paths-v1/validation/legal-review-v1.md`.
Then verify every required correction against the current files:

- `path-config-v1.json`
- `packet-manifest-v1.json`
- `packets/W1C-ACCOUNT/fcra.md`
- `source-coverage-v1.md`
- `evaluator-controls-v1.json`
- `experiments/fcra-wave-1c-combined-vall-v3/freeze-manifest-v1.json`

Confirm that the new evaluator controls preserve every prior required item and
critical guard verbatim. Confirm that the new experiment, without changing the
historical v3 freeze, removes the stale § 1022.75(a) source-family entry and
uses the final Wave 1B v5 source disposition. Confirm hashes, word counts, exact
authority quotation, and the account FCRA limiting cross-reference.

Return `PASS` only if all original blockers are corrected and no correction
creates a new source, leakage, or legal-coverage problem. Otherwise return
`FAIL` with exact corrections. State whether candidate calls may start.
