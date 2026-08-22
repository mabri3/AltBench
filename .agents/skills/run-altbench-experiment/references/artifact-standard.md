# Standard AltBench experiment artifacts

## Contents

1. File roles
2. Status values
3. Reading order
4. Version rules

## File roles

| File | Role | Immutable after freeze? |
|---|---|---|
| `README.md` | One-page index and current verdict. | No; update status and links. |
| `origin-v1.md` | Discussion history, purpose, prior evidence, and decision at stake. | Yes after calls begin. |
| `test-protocol-v1.md` | Quality objective, target population, hypothesis, rivals, design, endpoints, decision rules, failure policy, and boundaries. | Yes after freeze. |
| `source-coverage-v1.md` | Proposition-level candidate-source and evaluator alignment. | Yes after freeze. |
| `freeze-manifest-v1.json` | Hashes, identities, schedules, expected calls, and freeze state. | Yes after freeze. |
| `run-log-v1.md` | Append-only attempt, retry, failure, and deviation ledger. | Append-only. |
| `analysis-v1.json` | Machine-readable validated results. | Replace only by rerunning the frozen analyzer; record hash. |
| `manual-review-v1.md` | Answer-level legal and evaluator review. | Freeze when final. |
| `results-v1.md` | Absolute quality ranking, dimension profile, consistency, causal contrasts, evidence, limits, and next test. | Freeze when final; later reviewers get owned sections or a new version. |

Runner scripts, schemas, prompts, source packets, question files, blind
packages, answer artifacts, and judge artifacts can be added as needed. Link
them from `README.md` and hash them in the freeze or result manifest.

## Status values

Use one plain status near the first line:

- `designing`
- `ready for no-call preflight`
- `frozen; not run`
- `running`
- `complete; advances`
- `complete; does not advance`
- `complete; observed quality leader identified`
- `complete; consistent quality leader identified`
- `failed setup; no hypothesis result`
- `blocked; preserved`

Do not use `complete` alone when the decision is important.

## Reading order

For a completed experiment:

1. `README.md`
2. `results-v1.md`
3. `origin-v1.md`
4. `test-protocol-v1.md`
5. `source-coverage-v1.md`
6. `manual-review-v1.md`
7. `analysis-v1.json`
8. `run-log-v1.md`
9. frozen prompts, packets, answers, judgments, and manifests as needed

## Version rules

- Never silently repair frozen version 1.
- Use version 2 when sources, questions, arms, prompts, judge schema, or scored
  items change after freeze.
- Preserve failed setup versions.
- Do not pool versions unless a pre-specified combined analysis proves their
  units and measurements are compatible.
- A new independent review of the same frozen answers gets its own artifacts
  and does not overwrite the primary review.
