# Source-Adjudicated Pair Failures Partner Selector — Results

Status: **complete; does not pass frozen screen**

## Result

The short Partner prompt matched `4/7` frozen targets. It does not pass the
predeclared `6/7` screen.

| Pair | Issue | Target match |
|---|---|---:|
| CAL-DENIAL | W1C denial | Yes |
| CAL-COUNTEROFFER | W1C counteroffer | No |
| CAL-RB02 | Regulation B actual reasons | Yes |
| BRANCH-TERRA-FC18N2 | Required repurchase and direct collection | Yes |
| BRANCH-LUNA-FC18 | Identity-theft debt transfer | No |
| BRANCH-LUNA-W1 | Exact requested terms | No |
| W1C-ORIGINAL-DENIAL | W1C denial, distinct pair | Yes |

The selector chose Candidate A five times and Candidate B twice. This stays
within the frozen label-concentration limit.

## Manual interpretation

Two misses expose credible weaknesses in the source-adjudicated target.
Calibration counteroffer uses an imprecise Regulation B clock, and the exact-
terms target adds a report-access timing fact absent from the question. The
FC-18 miss remains a real disagreement about later block decline or rescission.

These findings do not change the frozen score. They show why the larger model-
reviewed corpus cannot be treated as lawyer-confirmed truth.

## Resources and limits

- New Luna Medium calls: `7`; new judge calls: `0`.
- Retries, replacements, missing cells, and deviations: `0`.
- Summed selector latency: `71.974` seconds.
- This selected failure corpus covers six issue identities. It does not measure
  ordinary-question accuracy or establish lawyer readiness.

## Decision

Do not claim stable `4/7` legal accuracy. First repair or lawyer-review the two
target-defect cells. Preserve FC-18 as the remaining clean adverse result. Do
not add debate or a longer selector prompt from this run.
