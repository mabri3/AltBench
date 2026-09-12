# SQLite Issue-Focused Query Comparison V1 — Manual Review

Status: `complete`

## Integrity review

The query-construction record states that all four Q1 queries were drafted and
reviewed from public questions only, then frozen before evaluator access. The
stored B0, R0, and S0 hashes passed. Q0 BM25 reproduced all four complete
rankings. The local cross-encoder reproduced every stored R0 top-ten order and
score. The treatment scorers used the exact frozen pools. B1, R1, and S1 ran
concurrently. The outputs contain 24 cells and 240 returned candidates. There
were no network, model API, legal-answer, judge, retry, replacement, or
exclusion events.

## Material-loss review

Every loss below is a frozen required-authority unit that addresses a requested
legal issue. The cross-encoder lost the FCRA score-fields unit for W1C-DENIAL
and the general risk-based-pricing rule for W1C-COUNTEROFFER. Both losses are
material. The semantic arm lost the specific-terms exception for
W1C-COUNTEROFFER, which is material to that question. BM25 lost five units,
including principal and actual-reason rules and risk-based-pricing coverage;
these are also material.

Therefore, R1 passes the numeric part of its gate but fails the required manual
no-material-loss condition. B1 and S1 fail before that condition.

## Retrieval review

The short query clearly changed learned-scorer behavior. R1 moved eight of 12
BM25-positive chunks upward, three downward, and one stayed fixed. S1 moved six
upward, five downward, and one stayed fixed. The movement is real but not
stable enough to support one shared query module.

None of the three named split units reached 80% coverage. Q1 added partial
coverage for one different split unit in each scorer family: denial under BM25,
counteroffer under the cross-encoder, and RB-02 under semantic ranking. This is
not recovery under the frozen rule.

## Decision

Keep original-query BM25 as the observed retrieval leader. Do not advance this
exact issue-query rule as a shared module. Do not advance R1 despite its mean
gain because it caused two material authority losses. Stop the exact semantic
scorer. The result shows scorer-specific query sensitivity, not a reliable
general query improvement. It does not prove that an automatic query generator
will work.
