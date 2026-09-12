# Run Log V1

- No-call preflight passed: 12 matched pairs, 24 final cells, frozen hashes,
  candidate/evaluator separation, and map inputs.
- Ran 12 one-pass cells. All produced non-empty answers and valid maps.
- Ran 12 V1 full-loop cells. Detected a W1 wrapper/source-label mismatch before
  judging. Preserved V1 without interpretation.
- Froze `w1-source-id-repair-v2.md`. Reused exact one-pass outputs and reran
  only three W1 full-loop treatments with source aliases over unchanged text.
- Froze all valid candidate outputs before judging.
- Ran 24 blind final judgments and 17 blind snapshot judgments with Sol Medium.
- No completed candidate or judge cell was retried for quality. No cell was
  replaced, excluded, or assigned a zero.
- No application, plugin, Harness, shared prompt, dependency, source, prior
  experiment, commit, push, or deployment changed.
