# Wave 1B v5: Three-family question-first legal-aids build — Results, Version 1

Status: **complete**

## Decision

Pass. The fresh question-first package satisfies both validators and final
independent legal review. It is eligible for the conditional Wave 1C v2 smoke.

## Integrity and gates

| Gate | Observed | Result |
|---|---|---|
| Frozen public inputs | Both builder copies match byte for byte | Pass |
| Structural validation | Public profile, `valid=true`, no errors | Pass |
| Authored-aids validation | `valid=true`, no errors | Pass |
| Clean-source identity | 9/9 selected files match frozen text | Pass |
| Exact authority | 28/28 quotes match clean ranges | Pass |
| Independent legal review | All eight categories 2/2 | Pass |
| Leakage and scope | No evaluator leakage or full-law claim | Pass |

Final package: 9 sources, 28 authority units, 8 rules, 19 matched worked
examples, 5 playbook modules, and 7 packets from 1,776 to 3,121 words.

## Corrections preserved

The first review failed substantive legal gates. A focused rebuild added
permissible-purpose authority, corrected accepted-counteroffer FCRA treatment,
and split compound units. A focused rereview then found an altered clean source
and incomplete evaluator coverage. The final correction restored source
identity, removed the immaterial unsupported sub-line selection, and finalized
the exact coverage map. The final rereview passed.

The authored-aids validator also had a hard-coded `Q...` ID extractor that
could not recognize the frozen `W1C-*` IDs. The shared validator now accepts
any nonempty backtick-delimited stable ID, and its focused regression test
passes. This changed validation mechanics, not legal content.

## Limits

No model answer or judge call occurred. Machine validation does not prove legal
quality. Independent review is source-bounded and is not legal advice. The
package does not claim complete FCRA, Regulation V, or Regulation B coverage.
