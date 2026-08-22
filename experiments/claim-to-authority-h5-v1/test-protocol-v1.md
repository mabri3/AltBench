# H5 Claim-to-Authority Pilot, Version 1

Status: authorized; source coverage verified; no model call made

## Thesis

When every evaluated rule is present in candidate context, a separate
same-model claim-to-authority ledger can improve the final H5 answer by
repairing procedural omissions without adding new legal errors.

## Source-coverage prerequisite

Before any call, map every H5 required item to exact text in the two supplied
official files. The private map is `source-coverage-v1.md`. All `9/9` items must
be supported. If any item is not supported, stop without a model call.

## Design

Run H5 for Luna, Gemini, and DeepSeek. Reuse each exact frozen D0 draft and S0
answer from `oracle-direct-audit-aids-v1`.

For each lane:

1. The same model receives the exact H5 question, official authority, fixed
   facts, D0 draft, and `verifier-prompt-v1.md`.
2. The same model receives the exact ledger plus the same material, the
   existing source-grounded audit instructions, and `revision-prompt-v1.md`.
3. Compare the complete final answer with exact S0 in one blind Sol Medium
   judgment using the existing nine H5 checks.

Models and efforts are unchanged: Luna Medium, Gemini 3.7 Flash Medium, and
DeepSeek V4 Flash Default. Sol Medium is the isolated judge.

## Call boundary

- Three verifier calls.
- Three final revision calls.
- Three blind pairwise judgments.
- Retry only a genuine provider or connection failure once.
- No Opus call.

## Success screen

The pilot supports one larger replication only if all conditions hold:

1. At least `26/27` final required items are correct.
2. DeepSeek issues 5, 6, and 8 are all correct.
3. Mean aggregate gain over exact S0 is at least `+3` points.
4. No correct control item becomes incorrect or missing.

## Boundary

No application code, experiment Python file, provider adapter, shared prompt,
source, or frozen control may change. Use only Markdown, JSON, run artifacts,
and a temporary external caller that is removed after execution. Do not extend
to another matter or integrate the mechanism without a passing result and new
authorization.
