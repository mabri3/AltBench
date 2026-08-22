# Polaris Raw Regulation B Baseline — Execution Amendment

Status: **user authorized during execution**

After RB-01 and RB-02 completed, the user authorized pipelining and then set a
maximum of two simultaneous Polaris candidate calls. One Sol Medium judgment
may run while those candidate calls continue. Sol judgments remain single-
worker and candidate messages remain isolated.

This changes only scheduling. It does not change the frozen questions, core
prompt, no-packet boundary, provider, model, effort, evaluator authority,
checklists, guard, scoring schema, retry rule, or inclusion rule.

The original runner began RB-03 before it received the stop signal. That call
was interrupted before it returned provider text. Preserve the started record,
mark the attempt interrupted, and permit one clean RB-03 recovery under this
user-authorized mechanics change.

