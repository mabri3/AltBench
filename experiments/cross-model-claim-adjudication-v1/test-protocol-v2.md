# Cross-Model Claim Adjudication — Test Protocol, Version 2

Status: **frozen before Version 2 calls**

Version 2 preserves every legal input, model, answer-label schedule, endpoint,
decision rule, score mapping, retry rule, and scope from Version 1. It changes
only structured-output delivery:

- both OpenAI-compatible providers receive `response_format: json_object`;
- the exact strict schema remains in the system instructions;
- DeepSeek V4 Flash retains the previously used `reasoning_effort: max` and
  enabled thinking request;
- Kimi K3 retains provider default reasoning.

This change addresses Version 1's HTTP 400 rejection of server-side
`json_schema`. Version 1 remains a failed setup and is not pooled.

All other sections of `test-protocol-v1.md` apply unchanged.
