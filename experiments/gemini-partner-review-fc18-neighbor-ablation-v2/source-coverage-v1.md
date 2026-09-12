# Gemini Partner Review FC18 Neighbor Ablation V2 — Source Coverage

Status: **pass for the existing experimental-coverage evaluator; not lawyer review**

## Coverage rule and packet

All three questions use the fixed public candidate packet:
`experiments/jit-v24-clean-new-questions-luna-v1/candidate/packets/FC-18.md`.
It contains the pertinent FCRA statutory text, including the identity-theft,
transfer, repurchase, and collection provisions needed for the questions.

| Matter | Scored issue | Candidate-visible unit | Complete? | Evaluator-only addition? |
|---|---|---|---|---|
| FC18-N3 | Notice, blocked reporting, and reasonable procedures | FC-18 packet | Yes | Required-item wording only. |
| FC18-N4 | Portfolio pledge does not permit post-notice direct collection | FC-18 packet | Yes | Critical guard wording only. |
| FC18-N5 | Purchase-and-assumption limit and later ordinary sale | FC-18 packet | Yes | Required-item and guard wording only. |

## Candidate packet leakage check

- No private required-item checklist was sent to Gemini.
- No private critical-error guard was sent to Gemini.
- No reference answer, historical score, or prior judge text was sent to Gemini.

## Gate

The packet supports the included experimental scoring propositions. This does
not establish that the private items or guards are lawyer-adjudicated truth.
