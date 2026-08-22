# H4 Claim-to-Authority Pilot, Version 1

Status: authorized; no model call made

## Thesis

A separate same-model claim-to-authority check can repair H4 errors that a
same-call checklist did not repair. The check must compare important claims
with exact supplied text before the model writes the final answer.

## Smallest proof

Run only H4 for Luna, Gemini, and DeepSeek. Reuse each exact frozen D0 draft and
S0 no-card answer from `oracle-direct-audit-aids-v1`.

For each model lane:

1. Give the exact H4 question, corrected official authority, fixed facts, and
   D0 draft to the model with `verifier-prompt-v1.md`.
2. Give the same material, the exact verifier output, and the existing
   source-grounded audit instructions to the same model with
   `revision-prompt-v1.md`.
3. Save the complete final answer. Preserve any usable weak output.
4. Compare the final answer with the exact S0 answer in one blind Sol Medium
   judgment using the existing H4 issue checks.

## Fixed models

- `chatgpt / gpt-5.6-luna / medium`
- `antigravity / gemini-3.7-flash-medium / medium`
- `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`
- Judge: `chatgpt / gpt-5.6-sol / medium`

## Call boundary

- Three verifier calls.
- Three final revision calls.
- Three blind pairwise judgments.
- Retry only a genuine provider or connection failure once.
- No Opus call.

## Success screen

The pilot supports a full 15-cell experiment only if all conditions hold:

1. At least `4/5` previously named H4 target items are correct.
2. DeepSeek H4 issue 2 is correct.
3. Mean H4 aggregate improves by at least `5` points over exact S0.
4. No new material incorrect item appears.

## Boundary

Do not change application code, experiment Python files, provider adapters,
prompts outside this directory, or frozen controls. Use a temporary external
orchestration script only to call existing provider interfaces, then remove
it. Save prompts, outputs, metrics, hashes, judgments, and the final result in
this directory. Do not run H1-H3 or H5 unless this pilot passes and the user
authorizes the extension.
