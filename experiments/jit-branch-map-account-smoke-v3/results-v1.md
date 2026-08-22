# JIT prompt-change account rerun — Results, Version 1

Status: **complete; JIT final still fails**

## Result

The changed-prompt map improved materially. It found the FCRA permissible-
purpose issue that version 2 missed. The final still omitted that issue, so the
JIT path does not pass.

During the JIT-only run, no Sol call ran and no other answer was generated or
rescored. That two-call run itself has no same-call comparison or ranking.

After this JIT-only run was frozen, the user separately authorized one Sol
Medium absolute score of the exact final. That independent extension scored it
`89.100`: accuracy `91`, coverage `84`, usefulness `88`, source support `92`,
and communication `94`. It passed three of four guards and again failed
permissible purpose. See `sol-score-v1/results-v1.md`. This is not a same-call
comparison or ranking.

## Integrity

- Luna successes: `2/2`, both on attempt 1.
- Sol calls, comparator calls, retries, failures, and deviations: `0`.
- The prompt was the sole treatment change. The exact question, facts,
  sources, component, schema, stored draft, revision prompt, model, and effort
  were unchanged.
- The map was non-empty parsed version 2 JSON and passed reference validation.

## Map and final

The map passed six of seven private items fully and all six map guards. It used
A24, A25, A26, and A2 to map both account-review permissible-purpose paths and
the unresolved exact review purpose. It also preserved A6's 60-day right.

The one partial map failure was its `answer_checks` list. That list did not
require the final to preserve permissible purpose or a report-access purpose
control. The final then omitted permissible purpose and breached one of four
answer guards. All other main branches transferred.

## Cause and limit

Version 2 failed at selection. Version 3 selected the branch but failed during
map-to-final transfer. The prompt change is associated with better selection,
but one stochastic rerun does not establish causation or stability.

## Resources

- Map: 1 call, `54.659` seconds, 5 issues, 15 branches, 4 connections, 4 gaps,
  8 answer checks, 15,718 bytes.
- Revision: 1 call, `18.343` seconds, 389 words.
- Total measured latency: `73.002` seconds.
- Tokens and monetary cost were not reported.

## Decision

Do not call this a passing JIT result. The map improvement is useful evidence,
but the final work product still has the same material omission. No further
run, prompt repair, judge call, or application change is authorized.
