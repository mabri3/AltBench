# Wave 1C clean interaction-resolution-only replication — Origin

Status: **ready to freeze**

## Decision at stake

Decide whether one narrow, source-grounded interaction instruction improves
the combined Regulation B and FCRA denial answer, or whether the earlier model
split came from a broader prompt rewrite and random model variation.

## Discussion summary

Wave 1C was AltBench's first combined-law test. Luna's original denial answer
fell far below its earlier Regulation B denial results. A later Luna retest
improved sharply, while the same apparent treatment slightly reduced Gemini's
score. The user asked Opus to audit the exact materials and traces. Opus found
that the supposed two-rule treatment had changed all nine stage instructions,
not only the two named rules. It also found candidate/evaluator authority
misalignment for 12 C.F.R. § 1002.12 and found that stage instructions had not
been frozen.

The user then authorized this clean run. This experiment restores the original
scaffold, aligns the exact authority, freezes the exact stage text, creates
fresh controls, and changes only the combined-document interaction instruction
after the two single-law records have been verified.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Original transfer | Luna scored poorly on `W1C-DENIAL`; Gemini was strong. | Direct stored answers and traces. | One generation per model. |
| Luna closure retest | The full closure configuration improved Luna by about 10.6 Sol points in the matched judgment. | Blind same-call comparison. | Treatment rewrote the full scaffold. |
| Gemini safety retest | The same full configuration reduced Gemini by about 1.35 Sol points. | Blind same-call comparison. | Fresh treatment versus stored control; setup differed. |
| Opus root-cause audit | Broader scaffold changes and authority mismatch confounded the named-rule interpretation. | Independent trace and material review, locally verified. | Diagnosis, not a clean causal test. |

Primary prior records are in
`share/wave-1c-opus-denial-rescore/opus-materials-root-cause-response-v1.md`
and `share/wave-1c-opus-denial-rescore/materials-root-cause-review-v1.md`.

## Unresolved question

When upstream work is exactly shared and all other stage text is restored, does
the interaction-resolution instruction improve the denial answer for Luna,
Gemini, both, or neither?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Repair R7 and the cross-law playbook | That would test a material repair, not the isolated prompt instruction. |
| Add the fixed-fact closure rule | That would reintroduce a second treatment factor. |
| Reuse stored controls | Authority and prompt setup differ, and one stored sample cannot estimate current variation. |
| Run more questions now | The first need is causal direction on the known denial failure. Transfer remains unproved. |
