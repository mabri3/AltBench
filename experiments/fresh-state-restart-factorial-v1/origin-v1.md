# Fresh-State Restart Factorial V1 — Origin

Status: **complete before calls**

## Decision at stake

Whether a full legal loop should restart a changed actor in clean context after
a permitted transaction changes ownership or role.

## Discussion summary

The prior state-transition prompt required DeepSeek and Kimi to rebuild the
post-repurchase state. Both complied but still permitted direct collection.
The user proposed a stronger mechanism: do not ask the same context to reason
through the whole history again. Start a new call in which the original
creditor appears only in its current state as owner, notified person, and
proposed collector.

The user also authorized the applicability negative control. That control has
the same full-history versus current-state structure, but its closed text
expressly permits the later activity. It detects an always-prohibit shortcut.

## Prior evidence

| Evidence | Observation | Limit |
|---|---|---|
| state-transition-reapplication-adjudication-v1 | Both providers built the right post-repurchase state but misapplied section 1681m(f)(2). | They still saw the objection, competing answers, and complete history. |
| Lawyer review supplied by the user | Repurchase is permitted under (f)(3)(A); collection is prohibited under (f)(2). | One reviewed legal issue, not broad transfer evidence. |

## Unresolved question

Does deleting the earlier narrative and treating the returned creditor as a
fresh current owner remove the direct-collection error without creating a
general bias toward prohibition?
