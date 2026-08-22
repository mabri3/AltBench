# Wave 1C isolated question guide — Test Protocol, Version 1

Status: **ready for no-call preflight**

## Decision question

Does physical question isolation repair the multi-entry guide's degradation
while preserving its useful denial and counteroffer effects?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer.
- Target matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `W1C-ACCOUNT`, `RB-02`, and `FCRA-AN-01`.
- Target models: Luna Medium only.
- Observed quality leader: highest absolute aggregate and strongest full dimension profile in the same five three-answer judgments.
- Consistent quality leader: isolated guide repairs account, keeps denial and counteroffer, creates no foreign facts or material error, and causes no material single-law loss.

## Primary hypothesis

Removing every nonmatching entry from each call will prevent foreign-fact
contamination and permit the account verifier to apply its own permissible-
purpose entry.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| The guide content itself causes degradation. | Account still loses or adds a material error despite clean isolation. | Isolated verifier-to-final trace. |
| Ordinary sample variation caused the prior result. | Changes are mixed and do not track removal of foreign entries. | Same-call three-way scores and item transitions. |

## Experimental unit and eligibility

One frozen question with one new isolated verifier and unchanged revision,
compared in one blind judgment with its exact stored authority-only control and
exact stored multi-entry final. All five questions are eligible only if every
source, stored answer, prompt, revision, and isolation check passes.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Stored control | Exact prior authority-only final. | None. |
| Stored multi-entry | Exact prior guide final. | All guide entries visible. |
| Isolated guide | Exact same draft and authority; only the matching frozen guide entry is appended to the verifier. | Physical guide isolation only. |

The primary contrast is isolated minus multi-entry. Isolated minus control is
the secondary quality comparison.

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question, facts, draft, authority, core prompt | Exact prior frozen values. |
| Verifier and revision | Original verifier plus one matching entry; revision byte-identical to prior template. |
| Candidate | `chatgpt / gpt-5.6-luna / medium`. |
| Judge | `chatgpt / gpt-5.6-sol / medium`, one blind three-answer call per question. |
| Context state | New model client and new explicit message list for every logical call. |

## Source and evaluator gate

Every item and guard must retain prior exact candidate/evaluator authority
parity. Fail before calls if any resolved candidate message contains a foreign
question ID, exact question, or frozen foreign-fact signature. Recheck the
revision input before each revision call.

## Primary endpoint and planned analysis

- Absolute aggregate and all five dimension scores for all three arms.
- Required-item states, guard results, material errors, omissions, citations, and changed facts.
- Primary paired contrast: isolated minus multi-entry within each judgment.
- Secondary paired contrast: isolated minus control within each judgment.
- Combined-law, single-law, and each-question slices.
- Paired means, sample standard deviations, sign counts, and remaining headroom.
- Do not pool the two contrasts.

## Evaluation

Use balanced neutral labels A, B, and C. Sol scores all three independently
before comparison. Manual review decides material-error disagreements and
does not average another judge into Sol scores.

## Failure, retry, and replacement rules

- Usable answer: any nonempty candidate text.
- Unusable answer: no nonempty final output.
- Provider failure: technical error or empty output.
- Retry: up to three attempts for technical failure only; never retry weak usable text.
- Malformed but usable output: preserve and judge it.
- No-answer: record failure and judge usable stored answers only when the frozen schema permits.
- Replacement: no replacement after seeing quality.
- Exclusion: no post-result cell exclusion.

## Expected resources

Resource measures are separate from legal quality.

| Item | Expected |
|---|---:|
| Candidate calls | 10 |
| Judge calls | 5 |
| Independent reviews | One complete manual artifact review |
| Input tokens | Provider reported if available |
| Output tokens | Provider reported if available |
| Latency | Recorded per call |
| Cost | Provider reported if available |
| Artifact-development effort | Five small guide files and experiment-local scripts |

## Quality selection and stopping rule

The absolute aggregate and full dimension profile identify the observed
leader. Isolation is supported only if the isolated arm removes the foreign-
fact errors, repairs account permissible purpose, and preserves denial,
counteroffer, and single-law safety. Any treatment-caused material error blocks
consistent-leader status. A failed setup produces no hypothesis result.

## Authorized scope

Allowed: this experiment directory, control-plane records, ten Luna candidate
successes, five Sol judgments, and technical retries under the frozen rule.
Excluded: Statements A and B, VALL, Gemini, runtime routing, repetitions,
application work, promotion, commit, push, and deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [ ] Candidate and judge schemas dry-probed.
- [ ] Schedules and blind labels balanced.
- [ ] Expected call counts reconcile.
- [ ] Exact inputs and paths hashed.
- [ ] `freeze-manifest-v1.json` status set to `frozen`.
