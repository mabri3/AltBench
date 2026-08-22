# Audit Instructions Versus Neutral Revision Test, Version 1

Status: authorized; freeze required before candidate calls

## Question

Does the source-grounded legal audit instruction improve a second revision
beyond the benefit of an ordinary second revision call?

## Conditions

| Condition | Draft | Context | Revision instruction |
|---|---|---|---|
| C2 | Exact stored A draft | Four official sources plus matched rules | Frozen source-grounded audit |
| E | Exact same stored A draft | Exact same packet | Frozen neutral revision |

Both conditions receive the same core prompt, question, fixed facts, source
bytes, history shape, answer schema, and shared instruction to return no more
than 500 words. The condition instruction is the only intended difference.

## Models and scale

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Four matters, two stored A drafts per matter and model, and two conditions
  create 48 fresh candidate calls.
- One fresh blinded C2-versus-E judgment per cell creates 24 judge calls.

Balance C2/E execution order exactly within each model lane. Balance judge
label position exactly within each model lane. Candidate histories and model
lanes remain isolated.

## Frozen endpoints

### Primary operational endpoint

Score every non-empty returned answer exactly as delivered. A malformed,
repetitive, or otherwise poor answer remains part of the operational result.
Do not retry, replace, repair, or silently exclude it.

### Secondary content-only sensitivity endpoint

Before calls, classify an answer as mechanically degenerate when it has at
least 200 normalized tokens and any one of these conditions is true:

1. One normalized token is at least 15% of all normalized tokens.
2. The same normalized token repeats consecutively at least 20 times.
3. The same five-token sequence appears at least eight times and those
   appearances cover at least 15% of the normalized tokens. This density test
   prevents repeated legal citations from being classified as degeneration.

Preserve and report the answer. Exclude a pair from only the secondary
content-only calculation when either answer meets this rule. Do not use manual
quality judgment to add or remove a pair from this endpoint.

### Practical-effect screens

The primary paired delta is C2 minus E.

Support an audit-specific gain only if all are true:

1. Combined aggregate is at least `+1.50`.
2. Accuracy is nonnegative and coverage is at least `+2.00`.
3. Aggregate is positive for at least two of three models and three of four
   matters.
4. No repeated material error is unique to C2.
5. Added prompt, latency, token, and review cost is proportionate to the gain.

Support a neutral-revision gain by applying the same screen in the reverse
direction.

Call the treatments practically similar only if all are true:

1. Combined aggregate is within `-1.50` to `+1.50`.
2. Accuracy, coverage, and usefulness are each within `-2.00` to `+2.00`.
3. At least three of four matter-level aggregate deltas are within `-2.00` to
   `+2.00`.
4. Neither arm has a repeated unique material error.

Otherwise the result is inconclusive. A failure to show superiority is not by
itself evidence of equivalence.

Report a 90% descriptive interval over the 12 model-by-matter means, after
averaging the two repetitions. This interval is supporting evidence only. The
four matters are not a population sample.

## Judge source context

Tell the judge separately that candidates received:

- Four named official primary sources.
- One internal matched-rule summary.

The matched-rule summary is a supplied reasoning aid, not primary authority.
The judge must not call it unavailable or fabricated, but must still assess
whether primary authority supports material legal claims.

## Manual review

Review all 48 answers against the existing private issue checks and error
guards. Compare C2 and E for content gained, lost, invented, or corrected.
Separate legal errors from mechanical decode failure. Check word-limit
compliance and judge disagreements.

## Stop rule

After freeze, run the authorized calls, analyze both endpoints, complete the
manual review, update durable experiment records, and stop. Do not change the
application, promote a treatment, retry a cell, or start a broader question
test automatically.
