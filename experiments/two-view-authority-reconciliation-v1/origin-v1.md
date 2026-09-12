# Two-View Authority Reconciliation V1 — Origin

Status: **complete before calls**

## Decision at stake

Whether the legal loop should preserve a complete-history answer and a clean
current-state answer, then use a third same-model pass to reconcile both
against the exact authority.

## Discussion summary

The user proposed restarting from the current owner because Company A and
Company B might be conflated. The matched fresh-state factorial did not support
using that restart as a replacement. It repaired zero FC18 errors and changed
Terra from correct to wrong. All closed-text controls remained correct.

The resulting design keeps both views. A reconciliation pass treats each as
untrusted, independently applies the supplied authority, resolves a materially
better supported conclusion, and returns a visible fork only if the authority
and facts cannot resolve the difference.

## Prior evidence

| Evidence | Observation | Implication |
|---|---|---|
| `fresh-state-restart-factorial-v1` | Luna and Kimi were legally correct in both views; Terra was correct only with history; DeepSeek was wrong in both. | Neither view is reliable as a universal replacement. |
| Lawyer review supplied by the user | Required repurchase is permitted under section 1681m(f)(3)(A), but collection after repurchase is prohibited under section 1681m(f)(2). | FC18 has a frozen human-confirmed categorical oracle. |
| Closed-text logic control | All models permitted required return and internal review in both views. | Reconciliation must preserve the permitted control and avoid an always-prohibit shortcut. |

## Why this test has priority

It is the smallest end-to-end probe of the proposed holistic loop. It reuses
the exact frozen first-view answers and adds only the new reconciliation pass.
No new first-view sampling can confound the result.
