# Gemini Partner Review FC18 Neighbor Ablation V2 — Origin

Status: **complete**

## Decision at stake

Determine whether the exact Gemini Partner review prompt can reliably remove
known downside errors from Gemini answers when the reviewer receives the clean
legal draft rather than a nested JSON wrapper.

## Discussion summary

The user requested a direct raw-versus-reviewed test after prior pair-selection
work. V1 used three existing FC-18 near-neighbor questions. Its review input
included a nested JSON wrapper around Gemini's usable draft. V1 therefore
showed a concerning N4 failure, but could not isolate the review prompt.
V2 retains those exact drafts, recursively unwraps the legal text, and reruns
only the review and blind judge calls.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| V1 | Review did not repair N4 and all three reviewed answers lost. | Direct but wrapper-affected. | Review did not see clean prose. |
| FC18-N2 path-walk tests | Generic statute-reading reminders did not repair the exception/collection path. | Repeated direct failure. | Different model and pair-selection task. |

## Unresolved question

Does clean-draft Gemini review remove the known exception and collection-path
errors, rather than merely change wording or score profile?

## Alternative considered

Freshly generating all raw drafts was not used. It would add a second changed
factor and would not isolate the wrapper correction.
