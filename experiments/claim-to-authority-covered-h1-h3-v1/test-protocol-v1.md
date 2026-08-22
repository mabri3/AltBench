# Covered H1-H3 Claim-to-Authority Replication, Version 1

Status: authorized; source coverage verified; no model call made

## Selection

Review H1-H4 against the exact candidate-supplied official files before calls.

- H1: `8/8` required items supported. Include.
- H2: `6/6` required items supported. Include.
- H3: `9/9` required items supported. Include.
- H4: detailed FCRA rules are not supplied. Exclude.

The evaluator-only mapping is in `source-coverage-v1.md`.

## Design

For each selected question and each Luna, Gemini, and DeepSeek lane, reuse the
exact frozen D0 draft and S0 answer from `oracle-direct-audit-aids-v1`.

1. The same model receives the exact question, official authority, fixed facts,
   D0 draft, common verifier instructions, and the question-specific topic
   list.
2. The same model receives the exact ledger plus the same material, existing
   source-grounded audit instructions, and final revision instructions.
3. Compare the final answer with exact S0 in one blind Sol Medium judgment using
   the existing required-item checks for that question.

Models and efforts remain Luna Medium, Gemini 3.7 Flash Medium, and DeepSeek V4
Flash Default. Sol Medium is the isolated judge.

## Call boundary

- Nine verifier calls.
- Nine final revision calls.
- Nine blind pairwise judgments.
- Retry only a genuine provider or connection failure once.
- No Opus call.

## Replication screen

The mechanism supports experimental application integration only if all hold:

1. At least `67/69` final required items are correct.
2. Mean aggregate gain over exact S0 is at least `+2` points.
3. At least `6/9` cells improve.
4. DeepSeek H3 issues 4, 5, and 6 are all correct.
5. No repeated new material incorrect rule appears.

Passing does not make the mechanism a default. It supports adding a disabled,
measurable experimental option only after separate user authorization.

## Boundary

Do not change repository code, provider adapters, shared prompts, sources, or
frozen controls. Use only Markdown, JSON, run artifacts, and temporary external
callers removed after execution.
