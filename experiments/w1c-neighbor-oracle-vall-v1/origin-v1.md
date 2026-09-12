# Wave 1C Near-Neighbor Oracle VALL Forward Test — Origin

Status: **complete; freeze pending**

## Decision at stake

Whether the accepted `oracle:VALL` operating flow is absolutely adequate on
each existing Wave 1C near-neighbor family and variant type when Luna Medium
receives question-specific exact authority plus the frozen rules, casebook,
and playbook teaching material.

## Discussion summary

On 2026-08-24, the user asked to run Oracle VALL against the Wave 1C
near-neighbor questions and to check every question type that exists. The
repository contains two such families: `W1C-DENIAL` and
`W1C-COUNTEROFFER`. Each has two training variants, one changed-result
negative control, and two held-out variants. No `W1C-ACCOUNT` neighbor set
exists.

The repository selected `oracle:VALL` as an operating packet on 2026-08-20.
That choice means narrow exact official authority plus rules, casebook, and
playbook. It was a simplification choice, not proof that VALL was better than
nearby packet arms. Later Wave 1C runs tested only the three seed matters.
Derived-neighbor prompt loops created and source-checked the ten requested
questions, but no run has tested the accepted VALL flow on all ten.

The user authorized execution in this task. The result will remain an
experimental-coverage process result because the generated questions and
private reference drafts did not receive separate lawyer or Opus review.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Oracle VALL operating decision, `decisions.md` dated 2026-08-20 | VALL is the selected future-work packet: oracle authority plus rules, casebook, and playbook. | Durable operating choice. | It does not prove VALL is statistically superior. |
| `experiments/fcra-wave-1c-combined-vall-v3/` | Luna VALL averaged 94.300 on the three seed matters and won all six VALL-versus-V pairs, but manual review found material errors. | Direct seed-matter evidence. | Different questions; only one sample per model-question arm. |
| `experiments/w1c-*-derived-neighbor-prompt-loop-v1/v2/` | Ten generated questions have frozen facts, source coverage, Sol High reference drafts, items, guards, and stored Luna source-free drafts. | Exact requested corpus and reusable drafts. | `experimental_coverage_only`; not lawyer-reviewed truth. |

## Unresolved question

Can the current Luna Medium Oracle VALL verifier-and-revision flow produce a
Green answer for every stored denial and counteroffer training, changed-result,
and held-out variant?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Build new neighbors | The user asked for the questions already present. New generation would change the population. |
| Run only one example per family | It would not test every stored split type. |
| Add a raw or JIT control | Useful for a later causal test, but the current request is first an absolute VALL adequacy check. |
| Reuse each seed's old oracle text unchanged | Some neighbors change the controlling legal branch. Question-specific source selection avoids missing-authority confounding. |
| Run Gemini too | This would turn the task into a model-transfer experiment that the user did not request. |
