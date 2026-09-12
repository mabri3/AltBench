# Partner Plus Oracle — Results

Status: **complete; no evidence of always-correct selection**

## Result

Luna matched `6/7` frozen targets. On the five cells with usable keys, it
matched `4/5`. This is no better than the prior `4/5` on that primary group.

| Pair | No oracle | With oracle | Result |
|---|---:|---:|---|
| CAL-DENIAL | Target | Target | Preserved |
| CAL-COUNTEROFFER | Other | Target | Diagnostic flip |
| CAL-RB02 | Target | Target | Preserved |
| BRANCH-TERRA-FC18N2 | Target | Other | Harm |
| BRANCH-LUNA-FC18 | Other | Target | Repair |
| BRANCH-LUNA-W1 | Other | Target | Diagnostic flip |
| W1C-ORIGINAL-DENIAL | Target | Target | Preserved |

The exact FC-18 oracle repaired the prior FC-18 error. The same packet caused
Luna to reject the lawyer-confirmed FC18-N2 answer. Luna reasoned that direct
owner collection is not prohibited because it is not listed in paragraph
(f)(1). That reading omits paragraph (f)(2), which applies the subsection's
prohibitions to all persons collecting the debt after notice.

## Bad-key cases

It was useful to retain the two defective-key diagnostics. They show how the
method behaves, but they do not establish legal correctness. Agreement with a
bad key can make the raw score look better without making the legal selection
better.

## Resources and integrity

- Luna Medium selector calls: `7`; judge calls: `0`; model retries: `0`.
- Summed selector latency: `93.118` seconds.
- The runner stopped after two valid calls because one later question lacked
  an optional field. Those two outputs were preserved. The field handling was
  corrected, and only the five unstarted calls continued.

## Decision

Do not claim that Partner prompt plus oracle text always works. The oracle
changed which FC-18-family cell failed, with no net gain on the five-cell
usable-key group. The next useful test needs a lawyer-reviewed key set and
held-out pairs. It should also separate paragraph (f)(1) conduct from the
paragraph (f)(2) collecting-person rule.
