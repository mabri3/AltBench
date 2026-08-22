# JIT reference-contract repair account rerun — Results

Status: **complete; answer scored 87.650; one-matter screen failed**

## Result

The component repair worked. Version 6 produced a valid map, a usable final
answer, and an absolute Sol grade. The answer scored **87.650**.

| Dimension | Score |
|---|---:|
| Legal accuracy | 91 |
| Material issue coverage | 88 |
| Practical usefulness and actionability | 78 |
| Source support and traceability | 89 |
| Communication quality | 94 |

Four of six required answer items were correct and two were partial. All four
critical guards passed. Sol reported no legal error, invented fact, or changed
fact.

## Required-item findings

The answer was partial on:

1. Permissible purpose. It named A25 but told the team to confirm the purpose
   instead of stating that the fixed account-review facts fit A25.
2. Product controls. It did not clearly require immediate notice delivery,
   delivery validation, proof retention, and a preventive pre-action control.

The answer correctly handled Regulation B adverse action and timing, section
615(a) and score content, the Regulation V no-APR result, and combined notices.

## Mechanism trace

The repaired schema compiled without a warning. The map correctly found A24,
A25, and A26 and stated that the facts fit A25. Revision v2 weakened that
affirmative conclusion to "Confirm" and cited A25 and A26 together. The main
permissible-purpose weakness is therefore a verified intermediate-to-final
transfer loss, not missing authority or map selection failure.

The map did not include the complete product-control requirements. The final
recovered some actions from the draft and authority, but not delivery proof or
pre-action controls. This is an upstream selection gap with partial downstream
recovery.

## Integrity and resources

- Luna map: `1/1`, `52.937` seconds.
- Luna revision: `1/1`, `21.655` seconds.
- Sol grade: `1/1`, `53.631` seconds.
- Retries, deviations, comparators, and other questions: `0`.
- Final length: `414` words.
- Tokens and monetary cost: not reported.

The earlier frozen version 3 final scored `89.100`, but that was a separate Sol
call. The `-1.450` raw difference is not a controlled same-call comparison.

## Decision

The reference-contract repair succeeds mechanically and restores graceful
progress to an answer. The JIT answer still fails the one-matter legal-quality
screen because two required items are partial. Do not promote the JIT path from
this result.

