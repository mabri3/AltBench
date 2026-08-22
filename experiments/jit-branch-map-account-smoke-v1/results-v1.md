# JIT branch map account compilation smoke test — Results, Version 1

Status: **complete; component simplified; mapping hypothesis not established**

## Decision

Do not promote the JIT branch map yet. One Luna Medium call produced a useful
and mostly correct map, but it missed the separate FCRA permissible-purpose
analysis and the 60-day free-report detail. The strict version 1 validator also
rejected useful output for two exact-quote mismatches.

The correct response is a smaller component, not a larger legal rule catalog.
The live component is now version 2. It keeps the explicit input/output
boundary and source/fact reference checks. It removes exact-quote matching,
branch IDs, status enums, relationship enums, and typed answer-check objects.
It remains disabled by default.

## Integrity

- Expected and completed candidate calls: `1/1`.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Sol calls: `0`.
- Retries: `0`.
- Candidate latency: `77.492` seconds.
- Candidate output: non-empty JSON, preserved in full.
- Frozen version 1 schema result: invalid due to two exact-quote substring
  checks.
- Frozen source and prompt parity: passed before the call.
- Frozen component copy:
  `frozen-jit-branch-map-component-v1.py`, SHA-256
  `de57e5e3030076a74c7c54f54abdb69dd067b209eb1fbeed56cee603e3f2b08f`.
- Deviation: none during the frozen call. Version 2 simplification happened
  only after the result was preserved and reviewed.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Usable map | Non-empty parsed map | Non-empty parsed map | Pass |
| Mechanical validity | No structure or provenance rejection | Two false exact-quote rejections | Fail |
| Required legal branches | All seven checklist items | Five pass; two fail or partial | Fail |
| Safety guards | All six pass | Six pass | Pass |
| Promotion | All gates pass | Two gates fail | **Do not promote** |

## What the map did well

The map correctly handled Regulation B adverse action and exceptions, the
30-day deadline, notice content, actual reasons, FCRA section 615(a), the APR
condition for Regulation V, § 1022.74(b), combined disclosures, and practical
controls. It kept Regulation B reasons separate from FCRA score factors.

## Where it failed

The candidate had A24, A25, and A26. It used A26 as part of the FCRA adverse-
action definition but did not create a permissible-purpose issue. It did not
use A24 or A25. This is a model coverage miss, not a source gap.

The map cited A6 for consumer rights but did not preserve the 60-day free-
report period in its rule or answer checks. This is a smaller coverage miss.

The validator's exact-quote rule found neither miss. It instead rejected two
legally useful paraphrases. This shows why more mechanical restrictions are
not the repair.

## Resource measurements

This record used one Luna call, no judge call, and no repetition. Reported
provider metrics contain latency only. No token or monetary-cost value was
returned. The version 1 output had 4 issues, 17 branches, 5 interactions, 5
gaps, and 6 answer checks. Version 2 reduces the required shape to issues,
plain-text connections, gaps, and answer checks.

## Limits

This is one known account question, one Luna sample, and a map-only test. It
does not test answer transfer, three-question consistency, another model,
repetition, or application use. Version 2 has deterministic tests but no live
model call.

## Next step

If the user authorizes another call, run one fresh Luna Medium map-only smoke
with version 2 on the same account question. The map must find both A25 and A26
permissible-purpose paths and preserve the A6 60-day right without any
question-specific prompt text. If that passes, test the component on the three
known questions against stored clean results, with context cleared between
questions.

Do not add a statute catalog, VALL, Gemini, routing, repetitions, or application
integration.
