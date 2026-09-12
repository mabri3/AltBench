# W1C Counteroffer N3 Terra ReAct Loop — Results

Status: **complete; observed quality leader identified**

Terra High with mandatory counterargument exhaustion is the observed leader on
this one question at **87.15 aggregate**. The treatment is not consistent across
efforts. It improved High by **8.55** points but reduced Medium by **17.75**.

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Terra High counterargument | **87.15** | **93** | **75** | **88** | **90** | **94** |
| Terra Medium adaptive | 79.30 | 82 | 66 | 84 | 82 | 91 |
| Terra High adaptive | 78.60 | 78 | 70 | 84 | 78 | 92 |
| Terra Medium counterargument | 61.55 | 58 | 61 | 55 | 62 | 86 |

## Critical findings

- High counterargument: no material legal error and no guard breach.
- Medium adaptive: G02 breach and one material error. It incorrectly denied the
  separate FCRA consumer-interest adverse-action predicate.
- High adaptive: one material retention error, but no guard breach. It used the
  wrong subsection and retention start date.
- Medium counterargument: G05 breach and two material errors. It invented a
  likely section 615(b)(1) duty from direct consumer information and applied 25
  months too broadly.

## Cycles and resources

| Cell | Cycles | Completion | Retries | Words |
|---|---:|---|---:|---:|
| Medium adaptive | 6 | normal | 0 | 219 |
| Medium counterargument | 9 | normal | 0 | 219 |
| High adaptive | 6 | normal | 0 | 252 |
| High counterargument | 6 | normal | 0 | 200 |

The run used 27 candidate calls and one blind Sol Medium judgment. There were
zero retries and zero technical errors. Candidate call latency totaled
1,116,654.925 ms; calls ran concurrently, so this is not wall time. The judge
used 113,167.414 ms. Token and monetary-cost fields were not reported.

## Cause and limit

The High contrast supports the planned counterargument mechanism: it avoided
the High adaptive retention error. The Medium contrast directly contradicts a
general benefit. Extended adversarial search introduced an unsupported branch
and did not repair the historical retention-scope error. The effect is therefore
effort-dependent on this question.

This is one previously tested `experimental_coverage_only` question. It does
not show a consistent leader across matters, establish lawyer-reviewed legal
truth, or justify an application default.
