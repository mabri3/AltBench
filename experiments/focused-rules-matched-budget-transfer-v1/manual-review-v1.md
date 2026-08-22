# Primary Manual Review, Version 1

Status: complete for the primary run; independent Opus review is pending.

## Scope

The primary runner read all 24 memo outputs and all 24 final outputs. The
runner also reviewed the 12 Sol judgments, the frozen facts and rules, the
call manifests, and the word-limit results.

## Result

The focused-rules condition does not advance on the primary evidence. Sol's
overall R-minus-G score is `-0.413`. R has one fewer correct required issue,
two more incorrect required issues, and no change in critical-error count.
The independent Opus review is still required before the protocol decision
can be final.

## Repeated treatment-caused error

RB-11 caused the clearest concern. The fixed facts do not state the
applicant's residence. The universal required field is still not permitted,
but an applicant-specific community-property residence branch can apply.
The DeepSeek and Gemini R answers incorrectly treated that possible branch as
absent. Their G answers kept the unresolved residence branch. Luna R kept the
branch. This is a repeated treatment-caused legal error in two of three model
lanes, so the manual-review advancement gate fails.

## Matter-level findings

- RB-11 drove the negative result: `-6.183` aggregate R-minus-G. The focused
  note made two models too certain about a fact that was not provided.
- RB-13 was positive overall: `+2.183`. However, the frozen rule summary says
  too broadly that a general income question without named examples does not
  require the notice. The official interpretation can require the notice when
  a general question is likely to elicit protected support income. This flaw
  was shared by both arms and limits what this matter proves.
- CX-09 was positive overall: `+1.800`. The packet also exposed a legal-design
  dispute. The fixed facts call the score threshold the sole reason, while the
  Regulation B commentary says failure to reach a qualifying score is not a
  sufficient specific reason. Sol judgments differed on whether the creditor
  must identify underlying score factors. This makes the matter less clean
  than the protocol intended.
- CX-10 was slightly positive overall: `+0.550`. R materially helped the
  DeepSeek lane, but G was slightly better in the Luna and Gemini lanes.

## Integrity and resource findings

- All expected usable calls completed: 12 drafts, 24 memos, 24 finals, and 12
  Sol judgments.
- There were 64 candidate attempts: 60 answered attempts and four preserved
  provider failures. One temporary missing-candidate judge event was preserved
  and did not call Sol. The completed Gemini pair was then judged once.
- The user expressly authorized a third Gemini attempt after the frozen retry
  limit was exhausted. This departure is visible in the manifest.
- Two outputs exceeded their caps: DeepSeek RB-13 R memo was 285 words against
  250, and Gemini CX-10 G final was 518 words against 500.
- One DeepSeek CX-10 R memo missed the requested schema. Its non-empty text was
  preserved and used, as required by the protocol.
- G and R each used 24 incremental candidate calls after the shared drafts.
  For the eight paths with reported token use, G used 718,800 tokens and R
  used 741,081. Luna did not report tokens. The recorded path-latency sums,
  with each shared draft attributed to both arms, were 1,556.0 seconds for G
  and 1,659.4 seconds for R.

## Primary conclusion

The focused instruction improved communication by `+0.833`, but it reduced
accuracy, coverage, usefulness, and source support in the aggregate. The
largest loss was a repeated legal overstatement on RB-11. The primary evidence
does not justify keeping this instruction as a durable experimental option.
Do not make the final protocol decision until the independent Opus review is
frozen and unblinded.
