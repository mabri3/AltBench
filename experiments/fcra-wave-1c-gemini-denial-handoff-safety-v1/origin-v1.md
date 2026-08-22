# Wave 1C Gemini denial handoff safety test — Origin

Status: **frozen**

## Decision at stake

Determine whether the two closure rules that repaired Luna's W1C-DENIAL
answer are safe to use with Gemini 3.7 Flash Medium on the same matter.

## Discussion summary

The original verified-path transfer test produced a large model gap on
W1C-DENIAL. Gemini scored `90.300`; Luna scored `82.200`. Focused trace review
found that Luna's legal paths changed fixed facts into unresolved facts and
failed to close an interaction handoff already supported by Comment 9(b)(2)-9.

One Luna retest kept the question, packets, model effort, word limit, and
established flow fixed. It added only two configuration instructions: fixed
facts cannot remain unresolved, and integration must close the supported
combined-document handoff. The new Luna answer scored `93.800` versus the exact
current answer at `83.200` in one same-call judgment.

The user then asked whether the same change should be tested for adverse impact
on Gemini and authorized the run. This matters because earlier prompt-only
repairs sometimes helped one model and harmed the other.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Original Gemini W1C-DENIAL | `90.300`; all four guards passed | Exact stored control | Different prior judge call |
| Original Gemini manual review | Strong combined-document answer; overstated FCRA timing and added state-law review | Answer-level trace | Does not test closure rules |
| Luna closure retest | `93.800` and `+10.600` against current in one blind judgment | Controlled one-cell repair | One model and one matter |
| Prior path-preservation probes | Prompt changes produced model-specific gains and losses | Direct warning | Different questions and mechanisms |

## Unresolved question

Does the closure treatment preserve or improve Gemini's denial answer without
causing a new required-item loss, guard breach, or material legal error?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Rerun Luna | The current question is cross-model safety, not Luna stability. |
| Run all Wave 1C questions | Larger than needed to detect immediate Gemini harm. |
| Add another legal stage | The needed rules were already present; the target is transfer closure. |
| Change Gemini's candidate sources | Would confound the closure treatment. |
