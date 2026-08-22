# Wave 1C isolated question guide clean rerun — Test Protocol, Version 1

Status: **frozen and executed without deviation**

## Decision question

Does a physically isolated question-specific verifier guide outperform a clean
authority-only verifier when all five question paths are regenerated?

## Objective and target population

- Objective: select the configuration that produces the best legal answer.
- Matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `W1C-ACCOUNT`, `RB-02`, and `FCRA-AN-01`.
- Model: Luna Medium only; judge: Sol Medium only.
- Observed leader: higher absolute aggregate and stronger dimension profile.
- Consistent leader: repairs denial and account, retains counteroffer, creates no material error or foreign fact, and has no material single-law loss.

## Hypothesis and rivals

Primary hypothesis: the prior degradation came from foreign guide entries and
the mislabeled FCRA packet. With clean per-question context, isolated guide
answers will improve the named combined-law branches without safety loss.

| Rival | Prediction | Distinguishing observation |
|---|---|---|
| Guide content itself is harmful | Account or another question still gains a material error. | Same-draft control versus isolated verifier trace. |
| Extra verifier wording, not content, drives variation | Effects are mixed and unrelated to the named branches. | Item transitions and question-level paired deltas. |

## Experimental unit and arms

One fresh shared draft and two isolated answer paths per question.

| Arm | Process | Difference |
|---|---|---|
| Control | Fresh draft → original verifier → unchanged revision | No guide. |
| Isolated guide | Same fresh draft → original verifier plus only the matching guide → unchanged revision | One matching guide only. |

No prior draft, verifier, revision, final, or judgment is reused.

## Held constants

| Factor | Frozen value |
|---|---|
| Question and facts | Exact prior values, one question per resolved message. |
| Authority | Same clean local packet in both arms and judge. |
| Core, draft, verifier, revision prompts | Exact prior prompt files; only guide text differs at verifier. |
| Candidate | `chatgpt / gpt-5.6-luna / medium`. |
| Judge | `chatgpt / gpt-5.6-sol / medium`. |
| Context state | New client and explicit messages for every logical call. No chat history. |
| Calls | Five candidate calls and one judge call per question. |

## Source, isolation, and evaluator gate

Before calls, verify exact source coverage and candidate/judge parity. The
FCRA packet may differ from its source only in the exact first-line ID repair.
Scan every resolved draft, verifier, sentinel revision, and judge matter packet
for foreign IDs, exact questions, and fixed-fact signatures. Stop on failure.

## Endpoints and analysis

- Absolute aggregate and five dimensions for both arms.
- Required-item, guard, material-error, omission, citation, and changed-fact review.
- Primary paired contrast: isolated minus control in the same Sol judgment.
- Combined-law, single-law, and each-question slices.
- Mean, sample standard deviation, sign counts, remaining headroom, calls, latency, tokens, cost, and words.
- Trace each changed item through input, verifier, final, and judgment.

## Evaluation

Use balanced neutral A/B labels. Sol scores each answer independently before
comparison. Manual review covers every answer, verifier, and judgment.

## Failure rules

- Preserve any nonempty output, including malformed structured output.
- Retry only a technical failure or empty output, up to three attempts.
- Never retry, replace, or exclude a weak usable answer after seeing quality.
- Record no-answer as failure; do not convert it to a legal-quality zero.
- A setup-gate failure produces no hypothesis result.

## Expected resources

| Item | Expected |
|---|---:|
| Luna candidate calls | 25 |
| Sol judge calls | 5 |
| Total successful calls | 30 |
| Independent manual reviews | One complete review |
| Tokens and cost | Report if providers expose them |
| Latency and answer words | Record exactly |

## Selection and stopping rule

The aggregate and full profile identify the observed leader. The isolated arm
advances only if it also meets the consistent-leader rule. Any foreign context,
material treatment-caused error, or failed source parity stops or blocks the
result. No raw-point threshold replaces item review.

## Authorized scope

Allowed: this experiment directory, clean local packet generation, 25 Luna
successes, 5 Sol judgments, technical retries, manual analysis, and control-
plane updates. Excluded: Statements A and B, VALL, Gemini, runtime routing,
repetitions, application changes, promotion, commit, push, and deployment.

## Freeze checklist

- [x] Origin complete.
- [x] Matters and exposure reviewed.
- [x] Coverage plan complete.
- [x] Candidate/evaluator roles separated.
- [x] Models and efforts specified.
- [x] Corrected packets generated and hashed.
- [x] Schemas validated.
- [x] Label and arm order balanced.
- [x] Thirty-call schedule reconciled.
- [x] Every resolved context passes isolation.
- [x] Manifest frozen.
