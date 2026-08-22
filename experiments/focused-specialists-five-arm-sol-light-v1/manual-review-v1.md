# Focused Specialists Five-Arm Sol Light Manual Review, Version 1

Status: complete

## Scope

The review covered all `16` specialist memos, all `20` final answers, the
private issue checks and error guards for all four matters, and all `24`
paired Sol Medium judgments.

## Result

The playbook associate (`P`) produced the clearest positive direction in this
Sol Light run. It beat the focused rules associate (`S1`) in all four matters.
This is promising, but four matters are not enough to establish transfer.

- `S1-S0`: `+0.275`, with `2` wins and `2` losses. The focused rules memo was
  close to audit only.
- `S2-S1`: `+0.863`, with `2` wins, `1` tie, and `1` loss. The independent
  challenge added a small positive direction, but required one more call.
- `P-S1`: `+2.225`, with `4` wins and no losses. The gains included accuracy
  `+3.500`, coverage `+1.750`, usefulness `+0.750`, support `+3.250`, and
  communication `+1.000`.
- `C-S1`: `-0.450`, with `2` wins and `2` losses. The casebook associate was
  close to the rules associate and did not reproduce the large prior loss.
- `P-C`: `+2.150`, with `4` wins and no losses.

The descriptive condition averages were `S0 95.050`, `S1 95.209`,
`S2 96.175`, `P 97.000`, and `C 94.569`. They are not causal comparisons
because a condition received scores in different paired judging contexts. The
paired deltas above control the treatment findings.

The descriptive 90% interval for `P-S1` was `-0.370` to `4.820`. It crosses
zero because there are only four independent matter effects. The four-way
positive direction is still useful evidence for the next test.

## What Sol Light did

### Audit only and focused rules associate

Sol Light produced strong and similar answers in both arms. The final auditor
often reached the same core result with or without the decision memo. The
rules memo helped most in JR-03 by removing unrelated FCRA, later-contract,
and state-law branches. It lost detail in JR-02 and JR-04. This explains the
near-zero combined result.

### Independent challenge associate

The challenge memos often repeated the decision memo. They did not discover a
new error class. They produced small gains in JR-01 and JR-04, a tie in JR-02,
and a small loss in JR-03. The extra call is not yet justified by this result.

### Playbook associate

The playbook memos gave the final auditor a short decision path and practical
controls. They did not cause the branch expansion seen in earlier model lanes.
The largest gain was JR-04, where `P-S1` was `+5.300`. The playbook answer
stayed focused on the present permissible-purpose decision and the product
controls needed to block the pull.

The effect differs from the earlier Luna, Gemini, and DeepSeek run, where
`P-S1` was `-0.825` combined. The present result supports a model-specific
hypothesis: Sol Light may use a playbook as a concise decision structure more
reliably than those models did.

### Casebook associate

The casebook memos selected relevant examples and distinguished facts from
authority. No copied casebook fact was found. Sol Light usually converted the
memo into the same narrow answer it gave in the other arms. The severe branch
expansion seen with Gemini and DeepSeek did not recur.

This is an improvement in safety, not evidence of added value. `C-S1` remained
slightly negative overall, and the direction split evenly by matter.

## Repeated legal and drafting issues

1. Answers in most conditions described `15 U.S.C. § 1681e(a)` as a direct
   lender duty. The subsection principally places reasonable-procedure and
   certification-management duties on the consumer reporting agency. The
   user's procurement restriction is in § 1681b(f).
2. JR-02 `S1` and `S2` referred to another “strictly necessary lien
   instrument.” That qualification was not needed because the fixed facts say
   that the control agreement is sufficient.
3. JR-03 answers did not always require preservation of the uploaded document
   and the exact application, process, or script version before decisioning.
4. Some JR-01 and JR-04 answers could distinguish more precisely between a
   future transaction role and written instructions as separate possible FCRA
   paths.

These issues occurred across several conditions. They are mainly shared model
or source-summary issues, not effects caused by one specialist.

## Integrity and deviations

- All `4` baseline drafts, `16` memos, `20` final answers, and `24` judgments
  are present.
- There were no connection, provider, schema-validation, or degenerate-output
  failures. No retry was needed.
- The JR-01 decision memo was `262` words and the JR-04 casebook memo was `251`
  words against the `250`-word limit. All final answers met their limit.
- The JR-02 playbook memo and JR-03 casebook memo placed their memo text inside
  a nested JSON string. The outer response schema remained valid. The final
  auditor used the content and did not expose the wrapper.
- A generated report initially showed parent-experiment denominators of
  `/48`, `/60`, and `/72`. The underlying analysis correctly recorded
  `16`, `20`, and `24`; the report labels were corrected manually.

## Decision

Do not change the application from four matters. Preserve `P` as the leading
Sol Light candidate. The next smallest test is a direct replication of
`P-S1` on new answerable-now questions in the same legal family. Hold the
model, judge, packet, word limits, and final auditor fixed. If the playbook
associate remains positive across the new matters, then test it against audit
only at matched total call cost.

Do not add the challenge or casebook associate to that replication. They did
not add enough value here, and adding them would make the playbook result hard
to interpret.
