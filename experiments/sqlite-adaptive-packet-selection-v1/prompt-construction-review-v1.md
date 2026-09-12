# SQLite Adaptive Packet Selection V1 — Prompt Construction Review

Status: **pass; permits testing only**

The exact proposed diff in `prompt-diff-v1.patch` and all four complete
resolved prompts in `resolved-prompts-v1.json` were reviewed before model
calls. The review did not use the private feasibility unit choices, qrel IDs,
labels, spans, or evaluator conclusions.

| Check | Finding |
|---|---|
| Desired result first | Pass. The first sentence requests the most complete packet and preservation of unique authority. |
| Useful context only | Pass. The complete inputs contain the question, exact B0 packet, exact A1 packet, and the frozen selectable units. |
| Required output clear | Pass. The only output is one object containing an ordered `unit_ids` list. |
| Important boundaries retained | Pass. IDs only, 8,000 characters, no prose, and no legal answer are explicit. |
| Duplicate or conflicting instructions | Pass. No conflict was found between the system prompt, final user direction, or response schema. |
| Unnecessary process directions | Pass. The prompt gives selection priorities but no rigid legal-rule template. |
| Proportionate final check | Pass. It requests one issue-to-source coverage check before output. |

Resolved prompt facts:

| Question | Characters | SHA-256 |
|---|---:|---|
| W1C-DENIAL | 94,895 | `f1b589b093e0493be0511f945aa8831a495e75cb0bf55216c23ae87ad824d067` |
| W1C-COUNTEROFFER | 89,213 | `281f2469bad4342f2a3caa9ac96d6a73e314f8d535194708337c4446c88f8260` |
| RB-02 | 73,850 | `0100626fffbf753f3a6fb66b0f2f019fd811afa1e44e7c6a01c72622e77bccf5` |
| FCRA-AN-01 | 72,147 | `fc17362bcda24ff918dd202175148f657f095e8813a6df9566a0c42f6893ec0a` |

A pass shows only that the prompt is fit for this test. It does not show that
Luna will select a sufficient packet.
