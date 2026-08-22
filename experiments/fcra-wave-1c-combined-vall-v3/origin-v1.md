# Wave 1C v3: Luna and Gemini Oracle V versus VALL — Origin

Status: **ready to freeze**

## Decision at stake

Determine the absolute legal quality of Luna Medium and Gemini 3.7 Flash
Medium on the three combined Regulation B and FCRA questions, and measure
whether the full authored aids improve either model over the ordinary
authority-only verifier baseline.

## Discussion summary

Wave 1C v2 used the then-written DeepSeek repository default and scored 81.917.
The user clarified that Luna or Gemini should be the normal experiment model
and asked for both models. The user then requested the same baseline used in
earlier verifier-aid experiments: model plus source-grounded verifier, without
rules, casebook, or playbook. The repository default has separately been
corrected to Luna Medium.

This version preserves the v2 questions, facts, official authority, authored
aids, prompts, controls, and Sol Medium rubric. It adds two named model lanes
and an `oracle:V` control. Historical v2 outputs are not reused as candidate
answers and are not changed.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Wave 1B v5 | Both validators and independent legal review passed; every frozen scored item maps to candidate-visible authority. | Strong source gate. | Bounded to three issue families. |
| Wave 1C v2 | DeepSeek VALL produced three usable answers, but its verifier missed supplied branches. | Direct mechanism evidence. | One sample per matter; wrong model for the user's intended lane. |
| Prior Regulation B aid tests | `oracle:V` means exact question authority with verifier and revision but no teaching aid; `oracle:VALL` adds rules, casebook, and playbook. | Established matched baseline. | Different questions and one law family. |

## Unresolved question

Does oracle VALL improve legal quality over oracle V for Luna and Gemini on
combined-law questions, and which tested model-arm configuration is the
observed quality leader?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Rerun only VALL | Would not provide the requested ordinary verifier baseline. |
| Add full clean statutes as another dose | Changes authority dose as well as aids and does not isolate the requested baseline. |
| Reuse the DeepSeek drafts | Would anchor Luna and Gemini to another model and weaken the model comparison. |
| Add more questions or repetitions | Not requested; keep the first combined-law model transfer small. |
