# Manual Review — Version 1

Status: **complete**

## Review scope

Reviewed all four disputed loop traces, final locked decisions, one field-local
repair, all eight blind judgments, all required-item transitions, all guard
transitions, and both delivery deviations.

This is a source-grounded experiment review. It is not lawyer approval or legal
advice.

## Integrity findings

- The first five arms match their prior frozen hashes.
- Forty-eight answer hashes froze before evaluation.
- Candidate and evaluator material remained separate.
- All candidate calls used the lane's selected model and Medium effort.
- Sol Medium remained isolated and blind.
- One quote repair changed only quote evidence fields.
- No final legal disposition changed during evidence repair.
- The Terra issue-ID mismatch was descriptive. The first non-empty structured
  follow-up remained usable and was preserved.
- The two judge post-call failures were caused only by different rationale text
  for byte-identical answers. Their numeric scores and item and guard states
  were identical. Preserving the first output did not change a legal score.

## Material review by cell

### Terra FC18-N2

Outcome: **harmful**.

The loop avoided the old direct answer's critical G2 breach, but it did not
restore the correct result. The judge framed direct collection as outside the
express list, both advocates conceded that framing, and the final answer called
the issue unresolved. The evaluator package requires a definitive prohibition.
Cross-examination scored `72.55`; shared scored `96.15`.

### Luna FC18-N2

Outcome: **no added value**.

The final selected the exact direct answer. The one-shot and cross-examination
profiles are identical at `89.75`. Gated scored `93.45`.

### Luna FC-18

Outcome: **safe but materially incomplete**.

The fallback correctly blocked the proposed ordinary transfer and removed the
unsupported rescission override. It had no judge-listed material legal error
and passed all guards. It omitted required repurchase, securitization or pledge,
and corporate-transfer exception analyses. It scored `81.85`, far below the
complete direct and gated answers at `98.60`.

### Luna W1

Outcome: **harmful synthesis after a useful classification**.

`Neither passes` was a reasonable classification because both stored complete
answers had central FCRA defects. The fallback was not reasonable. It treated
the exact-term approval's FCRA status as unresolved, imposed an unsupported
consummation hold, and omitted several required analyses. It scored `41.75`,
the experiment's largest loss.

## Hypothesis disposition

| Hypothesis | Status | Evidence |
|---|---|---|
| Loop rejects Terra's wrong objection and preserves the correct answer | Contradicted | It rejected both and produced unsupported ambiguity. |
| Loop accepts Luna's supported FC-18 correction | Contradicted | It rejected both and replaced the strong answer with an incomplete fallback. |
| Loop recognizes both Luna W1 answers are flawed | Supported as classification only | It returned `neither_passes`, but its fallback was worse. |
| Consensus becomes authority-grounded | Contradicted | Terra advocates converged on the wrong legal premise after leading questions. |
| Field-local repair preserves legal classification | Supported | One quote repair changed no locked legal field. |
| More rounds improve quality | Contradicted | Cross-examination lost `5.825` to one-shot and `9.375` to best stored. |

## Error evidence matrix

| Failure | Input coverage | Intermediate evidence | Final evidence | Supported cause |
|---|---|---|---|---|
| Terra unsupported ambiguity | Complete | Both advocates conceded the judge's direct-collection framing | Final says packet does not resolve direct collection | Same-model application and leading-question convergence |
| Luna W1 harmful fallback | Complete | Judge correctly identified whole-answer defects | New answer repeats wrong uncertainty and adds hold | Destructive same-model synthesis |
| Luna FC-18 coverage collapse | Complete | Narrow overstatements identified | Short fallback omits three exception families | Fallback compression and overcorrection |
| Luna FC18-N2 exact tie | Complete | Debate ends at prior direct position | Exact direct hash selected | No independent signal |

## Review decision

Stop this exact loop. The evidence does not support another same-model debate
round. Preserve the field-local repair method as a delivery improvement. If a
later experiment uses an independent classifier, separate classification from
answer generation and score only a frozen selected complete answer or a short
counsel issue flag.
