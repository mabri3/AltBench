# Wave 1C isolated question guide — Origin

Status: **ready for no-call preflight**

## Decision at stake

Whether the isolated question-guide implementation should replace the invalid
multi-entry implementation as the tested verifier candidate.

## Discussion summary

The prior guide experiment gave every verifier all three combined-law guide
entries and relied on a text instruction to select only the matching ID. Luna
then imported denial facts into counteroffer and account. The user required
singular question scope and cleared context between questions, and authorized
a rerun under those constraints.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Multi-entry guide | Control led by `1.270`; account lost `16.150`. | Same-call paired Sol review plus manual trace | Does not test physically isolated guide content. |
| Call-message audit | Every call had two fresh messages, but each verifier included all guide entries. | Exact stored messages | Confirms intra-call contamination, not cross-call history. |

## Unresolved question

Was the multi-entry prompt, rather than the legal guide content itself, the
cause of the account degradation and foreign-fact errors?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Repeat the multi-entry prompt | It has a verified isolation defect. |
| Add routing or application selection | The fixed experiment can assign one frozen file per cell without product work. |
| Add Gemini, VALL, or repetitions | They do not distinguish the immediate cause and are outside authorization. |
