# Wave 1C v3: Luna and Gemini Oracle V versus VALL — Test Protocol

Status: **ready to freeze**

## Decision question

Across the three frozen combined Regulation B and FCRA matters, which of Luna
oracle V, Luna oracle VALL, Gemini oracle V, and Gemini oracle VALL produces
the best legal answers, and what is the within-model effect of the authored
aids?

## Objective and target population

- Quality is primary. Calls, tokens, latency, cost, and artifact effort are
  separate measurements.
- Matters: W1C-DENIAL, W1C-COUNTEROFFER, and W1C-ACCOUNT.
- Models: `chatgpt / gpt-5.6-luna / medium` and `antigravity /
  gemini-3.7-flash-medium / medium`.
- Judge: `gpt-5.6-sol / medium`.
- The observed quality leader is the configuration with the highest mean
  weighted aggregate across its three matter answers.
- No configuration is a consistent leader unless it has three usable answers,
  no critical guard breach, no repeated treatment-caused material error, and
  its result is not driven by one matter while losing the other two.

## Hypothesis and rivals

Primary hypothesis: oracle VALL improves mean legal quality and required-item
coverage over oracle V for both Luna and Gemini because the aids help the
verifier select and apply supplied cross-law branches.

| Rival | Distinguishing observation |
|---|---|
| Authority-only verifier saturates the task | V ties or beats VALL without item loss. |
| Combined aids dilute selection | VALL loses coverage or creates a material error present in neither V answer. |
| Aid value is model-specific | VALL-V has different signs for Luna and Gemini. |
| Model capability dominates aids | One model leads in both arms and VALL-V is small. |
| Remaining source defect explains loss | A scored item lacks exact authority in both arm packets. This is a failed setup, not a model result. |

## Unit, arms, and call path

The unit is one model-question cell. There are six cells. Each cell receives
one fresh source-free draft. That exact draft is shared across two arms:

| Arm | Verifier and revision input |
|---|---|
| `oracle:V` | Exact question-specific official authority; no rule summary, casebook, or playbook. |
| `oracle:VALL` | The identical official authority plus the exact routed Regulation B and FCRA rules, casebook examples, and playbook modules used in Wave 1C v2. |

Each arm makes one same-model verifier call and one same-model final revision.
The draft never sees authority. The verifier and revision receive the same arm
packet. Drafts are not shared across models.

## Held constants

| Factor | Frozen value |
|---|---|
| Questions and fixed facts | Exact Wave 1C v2 values. |
| Official authority | Exact official portion of each Wave 1C v2 combined packet. |
| VALL aids | Exact teaching-aid portion of each Wave 1C v2 combined packet. |
| Within-cell draft | One exact model-specific draft shared by V and VALL. |
| Prompts and limits | Exact Wave 1C v2 core, draft, verifier, and revision prompts; 500-word draft and revision requests. |
| Evaluation | One identity-free Sol Medium pair judgment for V versus VALL per model-question cell. |
| Weights | Accuracy 30%; coverage 25%; usefulness 20%; source support 15%; communication 10%. |

## Source and evaluator gate

`source-coverage-v1.md` must pass before candidate calls. Oracle V and VALL
must contain identical official authority. VALL must be byte-identical to the
frozen v2 packet. Candidate packets must contain no private required items,
guards, results, or answer key. Model names, efforts, schemas, schedule, label
balance, expected calls, and hashes must pass no-call preflight.

## Evaluation and analysis

Each pair judgment receives the fixed question and facts, candidate-visible
official authority, private required items and guards, and two neutral answers.
Pair order rotates. The judge scores each answer independently before choosing
a preference.

Report, in order:

1. absolute aggregate and five dimensions for all four configurations;
2. results by model and matter;
3. paired VALL-V deltas pooled and by model;
4. required-item states and V-to-VALL transitions;
5. critical guards and every material legal error;
6. verifier detection and final-answer transfer; and
7. resource measurements separately.

With only three pairs per model, uncertainty is descriptive. Report positive,
negative, and tied cells, range, sample standard deviation, and paired effect
size when defined. Do not claim general model superiority from three matters.

## Failure, retry, and replacement rules

- Preserve any nonempty candidate text even if its requested wrapper is
  malformed.
- Retry a technical connection, timeout, rate-limit, unavailable-service,
  empty-output, or unusable-wrapper failure up to three total attempts.
- Never replace a weak usable answer.
- If a draft is unavailable, neither arm for that model-question cell runs.
- If a verifier is unavailable, its arm has no revision; do not substitute the
  other arm's ledger.
- Judge failures may retry up to three total attempts and never alter candidate
  output.
- Do not score no-answer as zero or exclude a completed answer after review.

## Schedule and stopping rule

Each model lane is one bounded probe: 3 drafts, 6 verifiers, 6 revisions, and 3
pair judgments, for 18 planned successful calls. Two authorized lanes total 36
successful calls. Stop after both lanes. Do not add another model, authority
dose, aid arm, repetition, judge, research call, or browser run.

The result selects an observed quality leader among the four tested
configurations. It does not by itself change the application default or
authorize integration.
