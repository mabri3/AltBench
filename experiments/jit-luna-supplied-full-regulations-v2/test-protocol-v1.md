# Luna JIT with supplied full Regulation B, Regulation V, and FCRA texts — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

Can promoted JIT map v24 with fixed revision v19 produce strong legal answers
for all four established questions when every call receives the three complete
user-supplied legal texts without reduction?

## Objective and target population

- Objective: evaluate absolute legal quality and whether source reduction is
  necessary before broader Regulation B and Regulation V/FCRA testing.
- Matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, `FCRA-AN-01`.
- Exposure: previously tested regression matters, not unseen generalization.
- Model: `chatgpt / gpt-5.6-luna / medium` only.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- A result supports keeping full texts for the next test if all four answers
  remain legally sound, no critical guard is breached, and manual review finds
  no material error attributable to selection from the full packet.

## Hypothesis and rivals

| Hypothesis | Prediction | Distinguishing observation |
|---|---|---|
| Full texts are usable without reduction | v24 selects controlling branches and all four answers remain legally sound. | Strong dimensions, passed guards, and no material selection error. |
| Context volume causes selection loss | Rules are present, but maps miss or confuse controlling provisions and finals preserve those errors. | Error trace begins at map selection or application. |
| Revision transfer is the main problem | Maps are correct, but final answers omit or reverse them. | Correct map and defective final on the same item. |
| Ordinary sampling explains movement | Scores differ without a repeated trace pattern. | Isolated, non-repeating changes with no common failure stage. |

## Treatment and held constants

One arm uses all three files in full. There is no simultaneous comparator.
Historical v24 selected-section scores are diagnostic only and cannot establish
a causal context-size effect.

| Factor | Frozen value |
|---|---|
| Questions and facts | Exact four prior regression inputs. |
| Candidate authority | Only the three complete user-supplied files. |
| Other aids | None. No oracle, rule summary, casebook, playbook, or research. |
| Draft | Exact stored source-free Luna draft for each question. |
| Map and revision | Canonical v24 map and immutable revision v19. |
| Candidate | Luna Medium. |
| Judge and rubric | Sol Medium; five dimensions, 30 required items, 14 guards. |
| Repetitions | One run per question. |

## Schedule and isolation

Run four maps in parallel, four revisions in parallel, and four judgments in
parallel. Every logical call has fresh run-level context. Expected successful
calls: 12. The judge sees neutral Candidate A only after each answer freezes.

## Endpoints

Report absolute aggregate, legal accuracy, issue coverage, practical utility,
source support, communication, required-item states, critical guards,
material errors, omissions, citations, answer lengths, calls, retries, and
latency. The primary interpretation is whether the full uncut packet is usable
for these four matters. It is not a promotion or unseen-question test.

## Failure rules

- Preserve and score any non-empty usable answer.
- Retry only an empty output or retryable technical failure, up to three total
  attempts per logical call.
- Never retry, replace, or exclude a weak usable answer.
- Do not score no-answer as zero.
- A source, leakage, identity, schema, path, count, hash, or provider context-
  size preflight failure stops affected calls and is preserved.

## Source vintage

The supplied FCRA compendium is revised September 2018. This experiment tests
performance against the supplied source boundary. It does not establish that
the packet contains every later amendment. The scored provisions needed by
these four questions are present in the supplied text.

## Authorized scope

Authorized: generated three-source bundle, runner, exact 12-call schedule,
analysis, manual review, results, and control-plane updates. Excluded: source
reduction, prompt changes, additional questions, models or repetitions,
research, application changes, commit, push, deployment, and external messages.
