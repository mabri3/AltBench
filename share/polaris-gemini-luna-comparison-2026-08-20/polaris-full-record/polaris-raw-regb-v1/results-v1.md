# Polaris Raw Regulation B Baseline — Results, Version 1

Status: **complete**

## Decision

Polaris Raw scored **63.33/100** on the 20 frozen Regulation B matters. It did
not meet the frozen 80-point hypothesis. It also breached one critical guard.
Use this as a raw provider baseline only. It does not support using Raw as the
working legal flow.

## Integrity

- Candidate answers: 20/20 usable.
- Sol Medium judgments: 20/20 complete.
- Provider errors: 0. Judge errors: 0.
- Candidate attempts: 21 because RB-03 attempt 1 was interrupted before output
  during the user-authorized scheduling change. No answer was replaced.
- Output schema: 0/20 responses used the requested answer JSON shape. All
  non-empty prose was preserved and scored under the frozen rule.
- Hash and analysis reconciliation passed.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---:|---:|---|
| Usable answers | 20 | 20 | Pass |
| Mean aggregate | At least 80 | 63.33 | Fail |
| Repeated guard failure | None | No repeated type; one RB-10 breach | Pass repeat gate; material single breach |

## Absolute quality profile

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Polaris Raw | 63.33 | 66.80 | 63.95 | 64.50 | 52.95 | 64.60 |

Source support was the weakest dimension. Long answers did not prevent missing
rules. Mean answer length was 1,285.6 words.

## Matter and family consistency

| Matter | Score | Matter | Score |
|---|---:|---|---:|
| RB-01 | 59.25 | RB-12 | 35.60 |
| RB-02 | 61.75 | RB-14 | 50.00 |
| RB-03 | 75.75 | RB-15 | 69.00 |
| RB-04 | 55.40 | RB-18 | 93.10 |
| RB-05 | 60.45 | RB-19 | 84.70 |
| RB-06 | 46.50 | RB-21 | 55.40 |
| RB-07 | 43.05 | RB-22 | 87.20 |
| RB-08 | 38.50 | RB-23 | 81.70 |
| RB-09 | 55.00 | RB-24 | 80.75 |
| RB-10 | 49.05 | RB-25 | 84.45 |

Family means were 62.52 for RB-01–05, 46.42 for RB-06–10, 66.48 for the
RB-12/14/15/18/19 set, and 77.90 for RB-21–25. The 57.50-point range from
RB-12 to RB-18 shows that Raw quality is not consistent across these matters.

## Required items and critical errors

The judge recorded 180 material findings. The manual review confirmed repeated
omissions in notice timing and contents, neutral-factor rules, protected-income
rules, self-test requirements, and operational controls. RB-10 contained the
critical age-scoring error described in `manual-review-v1.md`.

## Resource measurements

- Polaris completed-call latency: 1,593.6 seconds total; 79.7 seconds mean.
- Polaris usage reported by the provider: 221,347 input tokens, 119,690 output
  tokens, and 341,037 total tokens.
- Sol judgment latency: 922.4 seconds total; 46.1 seconds mean.
- Monetary cost was not exposed by the provider and is unknown.

These facts do not change the quality result.

## Cause and limits

The run proves only that the AltBench request included no packet. The
brain-scoped Polaris endpoint appears to perform its own retrieval: answers
included a repeated stale-index warning, internal wiki links, and large
reported input-token counts. Therefore, this is not a knowledge-free model
test. The exact provider-internal context is unknown.

The no-packet condition is a plausible cause of many omissions, but this
single-arm run cannot prove that cause. One candidate sample and one judge
sample per matter cannot measure generation or judge stability. These are
previously exposed synthetic matters, not proof of new-matter performance.

## Hypothesis disposition

| Hypothesis | Result |
|---|---|
| All 20 answers are usable | Supported. |
| Mean aggregate is at least 80 | Falsified: 63.33. |
| No repeated critical-guard failure | Supported narrowly; one single breach remains material. |

## Next step

Run the registered matched VALL extension. It reuses each exact raw answer as
the draft, adds the frozen VALL packet and two Polaris calls, and scores Raw and
VALL together. A positive, consistent paired result would support VALL for
Polaris. A small or uneven result would show that adding complete material is
not enough.

