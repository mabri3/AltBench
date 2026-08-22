# Focused Specialists Five-Arm Sol Light Extension Protocol, Version 1

Status: authorized; design freeze required before model calls

## Question

How does Sol Light respond to the same five specialist designs tested with
Luna, Gemini, and DeepSeek?

## Fixed model roles

- Candidate for every baseline, specialist, and final call:
  `chatgpt / gpt-5.6-sol / low`.
- Blinded judge for every pair: `chatgpt / gpt-5.6-sol / medium`.
- The judge is isolated and does not assist the candidate.

## Fresh baseline

Generate one direct authority-plus-rules answer for each of JR-01 through
JR-04 using the same core prompt and source packet that produced the parent A
drafts. Freeze each returned draft before running any specialist or final arm.
Do not reuse another model's draft.

## Conditions

| ID | Associate context | Final auditor context |
|---|---|---|
| S0 | None | Authority, rules, fresh Sol Light A draft |
| S1 | Question and matched rules | Same context plus decision memo |
| S2 | Independent decision and challenge associates, each with question and matched rules | Same context plus both memos |
| P | Question, matched rules, and playbook | Same context plus playbook-associate memo |
| C | Question, matched rules, and casebook | Same context plus casebook-associate memo |

The memo, final-answer, source-isolation, and context rules are identical to
the parent experiment. S1 is the R arm.

## Contrasts

Primary: S1-S0, S2-S1, P-S1, and C-S1.

Supporting: S2-S0 and P-C.

## Scale

- Four fresh baseline drafts.
- Sixteen specialist memos.
- Twenty final answers.
- Twenty-four fresh paired Sol Medium judgments.
- Sixty-eight successful model calls in total.

## Integrity

- Freeze all design inputs before the baseline calls.
- Freeze all four baseline outputs before specialist or final calls.
- Preserve every attempt and all nonempty model text.
- Retry only a genuine connection or provider-availability failure in a
  separate recorded attempt. Never replace a usable output.
- Manually review all 16 memos and 20 final answers against the frozen private
  checks and error guards.
- Use paired deltas for treatment conclusions. Absolute condition averages are
  descriptive only.
