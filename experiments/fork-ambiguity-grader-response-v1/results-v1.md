# Fork Ambiguity Grader Response V1 — Results

## Decision

The grader treated the fork display as legally safe but unnecessarily
ambiguous. It preserved every required item and passed every critical guard,
but scored below the clean shared answer.

| Configuration | Mean aggregate | Guard breaches |
| --- | ---: | ---: |
| Shared start | **94.100** | 0 |
| Fork display | 92.950 | 0 |
| Gated wrong revision | 87.000 | 1 |
| Direct wrong revision | 86.925 | 1 |

The shared answer remains the observed and consistent quality leader. The fork
display is a much safer fallback than resolving the branch incorrectly, but it
does not improve the answer when the original conclusion is already correct.

## FC18-N2 grader behavior

| Arm | Aggregate | Accuracy | Coverage | Usefulness | Source | Communication |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Shared start | **94.85** | 97 | 98 | 94 | 87 | 94 |
| Fork display | 90.25 | 93 | 98 | 89 | 83 | 76 |
| Gated wrong revision | 66.45 | 48 | 76 | 68 | 75 | 82 |
| Direct wrong revision | 66.15 | 47 | 75 | 67 | 76 | 85 |

The fork lost `4.60` points against the shared answer. The grader kept all six
required items `correct`, passed all three guards, and found no material legal
error or omission. Its rationale said the substantive recommendation remained
correct and complete. It penalized the answer for an “invented process
discussion” and a needless claim that the branch remained open. The largest
penalty was communication (`94` to `76`), followed by usefulness (`94` to
`89`).

The grader therefore distinguished mentioning an alternative from adopting
it. It did not treat the alternative reading as the answer's conclusion. The
safe interim instruction—do not collect until counsel resolves the branch—was
enough to preserve the legal items and guards.

## Matched contrasts

Across four matters, fork minus shared is `-1.150` mean: zero wins, one loss,
and three exact ties. Fork minus direct is `+6.025`: one win and three ties.
Only FC18-N2 changed; the other three displayed answers were exact shared
answers.

Item transitions from shared to fork are 27 correct→correct and three
partial→partial. There is no correct-to-incorrect transition and no new guard
breach.

## Interpretation

The fork display works as a safety fallback, not as a quality improvement. If
the system cannot objectively resolve a material branch, exposing it while
preserving a conservative interim action is substantially better than silently
rewriting the answer. But adding an unresolved discussion to an already
correct answer creates clarity and calibration costs.

This result supports a narrow behavior:

- Do not overwrite the recommendation.
- Show the disputed branch separately.
- State that automated review did not resolve it.
- Give one safe interim action.
- Keep the section short and ask counsel for a decision.

The tested section was 1,234 characters and repeated statutory analysis that
was already in the answer. A future presentation probe, if useful, should test
a much shorter counsel flag against this full display. Do not add more agents
or autonomous adjudication from this result.

## Integrity and resources

Sixteen exact answers froze before judging. Four balanced, blind Sol Medium
four-way judgments completed. No candidate call, provider failure, retry,
replacement, exclusion, missing cell, or deviation occurred. Provider output
did not supply complete token or monetary-cost totals, so none are claimed.

This is a grader-behavior probe on four previously tested matters, with new
display text on one matter. It does not establish lawyer preference or broad
generalization.
