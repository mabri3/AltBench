# Single-Call Hidden Work-Record Smoke Test — Results

Date: `2026-08-16`

## Decision

Do not advance the hidden work record to a repeated test or the AltBench app.
It solved the display problem, but it reduced legal quality.

Across nine paired comparisons, hidden minus control was:

| Measure | Control | Hidden | Delta |
|---|---:|---:|---:|
| Aggregate | 93.867 | 91.261 | -2.606 |
| Legal accuracy | 93.000 | 90.111 | -2.889 |
| Material issue coverage | 93.667 | 89.889 | -3.778 |
| Practical usefulness | 95.333 | 92.667 | -2.666 |
| Source support | 94.111 | 92.667 | -1.444 |
| Communication | 93.667 | 93.222 | -0.445 |

The communication floor passed. Every legal-quality advancement floor failed.
No model had a positive mean aggregate effect, so the two-of-three model gate
also failed.

## Frozen Design

- Questions: H2, H5, and H6.
- Models: Luna, Gemini 3.7 Flash, and DeepSeek V4 Flash.
- Repetitions: one.
- Control: one strict response with only `answer`.
- Treatment: one strict response with `worksheet` first and `answer` second.
- Display and evaluation: only `answer`.
- Context: the same two frozen CFPB pages, rules version 2, casebook version 2,
  playbook version 2, core answer prompt, question text, and evaluator
  checklist in both arms.
- Workflow: one direct provider call per candidate cell. No Workspace,
  research, routing, stage call, second candidate call, formatter, repair,
  retry, or exclusion.
- Judge: one blinded paired Sol Medium evaluation for each model-question pair.

All 18 candidate calls and all nine judge calls completed. There was no retry,
replacement, exclusion, provider error, no-answer, or judge error.

## Result by Model

| Model | Control | Hidden | Delta | Accuracy delta | Coverage delta | Usefulness delta | Support delta | Communication delta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Luna | 95.500 | 94.167 | -1.333 | -0.667 | -2.666 | -2.667 | +1.334 | -1.333 |
| Gemini | 92.500 | 92.050 | -0.450 | +1.334 | -1.000 | -2.333 | -0.667 | -0.334 |
| DeepSeek | 93.600 | 87.567 | -6.033 | -9.334 | -7.667 | -3.000 | -5.000 | +0.333 |

The treatment did not help any model on mean aggregate quality. DeepSeek was
the clearest failure. Its schema compliance was perfect, but the content of
its work records and answers was not reliable.

## Result by Question

| Question | Control | Hidden | Delta | Accuracy delta | Coverage delta | Usefulness delta | Support delta | Communication delta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| H2 | 97.533 | 96.233 | -1.300 | -2.000 | -2.667 | -0.666 | -0.666 | +2.000 |
| H5 | 93.967 | 93.333 | -0.634 | +0.667 | -0.667 | -2.667 | -0.666 | -0.333 |
| H6 | 90.100 | 84.217 | -5.883 | -7.334 | -8.000 | -4.667 | -3.000 | -3.000 |

H6 caused the largest loss. This is the question that required the model to
respect a source limit and preserve a detailed fact-and-authority plan.

## Pair Results

| Model | H2 | H5 | H6 |
|---|---:|---:|---:|
| Luna | +0.30 | +0.75 | -5.05 |
| Gemini | -1.00 | +1.50 | -1.85 |
| DeepSeek | -3.20 | -4.15 | -10.75 |

Only three of nine individual pairs were positive. Two were H5 pairs, but H5
still had a negative cross-model mean.

## Structure and Leakage

- `9/9` hidden outputs used the strict schema.
- `9/9` contained a non-empty visible answer.
- `9/9` marked every listed material issue for carry-forward.
- `9/9` kept the work record out of the visible answer.

This proves that all three models can produce and hide the structure in one
call. It does not prove that the structure improves the legal answer.

## Manual Work-Record Audit

The loss came from two separate problems.

### 1. The work record itself was incomplete or wrong

- Every H5 work record omitted the held-out rule that a denial based on another
  available reason must state the actual principal reason instead of calling
  the file incomplete. The hidden answers then omitted or weakened this point.
- Every H6 work record omitted part of the frozen fact checklist. Common gaps
  included transaction type, application status, appraisal or valuation type,
  collateral ownership, and relevant consummation or account-opening dates.
- The Gemini H6 work record also omitted the request for applicable official
  guidance beyond the regulation and commentary.
- The DeepSeek H2 work record stated an overbroad product boundary. Its answer
  then suggested that evaluating income or credit data alone makes the
  interaction an application.
- The DeepSeek H6 work record violated the source-limit rule. It supplied a
  substantive spouse-signature rule and a likely-violation conclusion even
  though section 1002.7(d) was not loaded.

### 2. The answer did not always use the work record safely

- Luna H6 had collateral-ownership and application-completeness facts in the
  work record, but the final answer did not preserve them clearly. It also did
  not state the supported no-adverse-action conclusion directly.
- Gemini H5 added a rule not required by its work record: it said the
  application becomes complete only when the creditor-obtained report is
  received. The judge found this overbroad because reasonable diligence can
  establish completeness without actual receipt.
- DeepSeek H5 omitted its own withdrawal branch and added an ambiguous
  suggestion that failed creditor retrieval might permit an incompleteness
  path.
- DeepSeek H6 carried the unsupported spouse-signature rule from its work
  record into the answer.

The main problem was therefore not hidden display. It was work-record quality,
followed by imperfect transfer from the record to the answer.

## Resource Effect

Candidate-call means:

| Model | Control latency | Hidden latency | Delta | Control answer words | Hidden answer words | Delta |
|---|---:|---:|---:|---:|---:|---:|
| Luna | 17.87 s | 26.59 s | +8.73 s | 284 | 246 | -39 |
| Gemini | 19.60 s | 21.06 s | +1.46 s | 642 | 541 | -101 |
| DeepSeek | 8.22 s | 9.83 s | +1.61 s | 639 | 560 | -79 |
| Equal-model mean | 15.23 s | 19.16 s | +3.93 s | 522 | 449 | -73 |

The hidden condition took about 26% longer and produced answers about 14%
shorter. Gemini reported about 549 more total tokens per hidden call, and
DeepSeek reported about 1,586 more. Luna did not report token use. No provider
reported a usable dollar cost. Judge calls averaged 47.34 seconds and were the
same evaluation method for both candidates in each pair.

## Interpretation

The one-call structure did what it was meant to do for presentation. It kept
the internal record out of the answer, and communication stayed close to the
control. But the structure compressed the legal analysis too early. Models
often failed to put a required issue into the record. A hidden field cannot
protect an issue that never entered that field. Models also sometimes added or
distorted legal content while converting the record into prose.

The answer-only control was better because it could reason directly from the
full source packet without first reducing the matter to a small intermediate
record.

## Next Move

Park this generic hidden-work-record mechanism. Do not add it to AltBench and
do not repeat the same test.

If work records are revisited later, the next distinct hypothesis should test
whether a record built from a source-grounded, question-specific issue list can
improve coverage without adding unsupported rules. That would be a different
experiment. It should first use one difficult question, especially H6, and it
should remain outside the application until it beats the direct answer.

## Artifacts

- Frozen protocol: `hidden-work-record-test-v1.md`
- Work-record instructions: `hidden-work-record-instructions-v1.md`
- Schemas: `hidden-work-record-schema-v1.json` and
  `answer-only-schema-v1.json`
- Runner and analyzer: `run_hidden_work_record_v1.py` and
  `analyze_hidden_work_record_v1.py`
- Machine analysis: `hidden-work-record-analysis-v1.json`
- Complete candidate and judge artifacts: `hidden-work-record-v1/`
- Provider manifests and logs: `hidden-work-record-manifest-*-v1.jsonl` and
  `hidden-work-record-*-v1.log`
