# Wave 1C Compact Evaluator Package Judge Test — Manual Review, Version 1

Status: **complete**

## Review result

The compact package improved detection of the seven source-confirmed material
findings and stabilized the four winners. It did not produce stable enough
item labels or enough resource savings to replace full-authority judging.

The reference answer added no material-error or winner benefit over the
structured key. It modestly improved item and rank agreement but consumed
almost the same reported tokens as full authority.

## Review method

The coordinator reviewed:

- all 12 exact stored answers;
- all 24 new judgments;
- all required-item and guard disagreements;
- the four candidate-visible source packets;
- the four Sol High evaluator packages and reference answers;
- the prior v6/v17 manual review; and
- the full-clean-context evaluator false-negative record.

The adjudicated item, guard, ordering, and material-finding record is
`adjudication-v1.json`. `adjudication-analysis-v1.json` compares every judge
condition with that record. This is an internal AI legal review, not a lawyer
review.

## Evaluator-package review

The Sol High worker changed only the four assigned package files. The packages
preserve all 30 required-item indexes and 14 guard indexes. Every literal
source identifier exists in the corresponding frozen resolved source set.
The packages include accepted equivalent wording, wrong conclusions,
duties-versus-prudent-control distinctions, a reference answer, and a closed
source boundary. No candidate, arm, model, result, score, or preference leaked.

The main legal-risk point was the counteroffer interaction. The package states
the supplied rule correctly:

1. report-caused worse closed-end APR triggers the ordinary Regulation V rule;
2. the accepted counteroffer independently triggers FCRA section 615(a) under
   15 U.S.C. § 1681a(k)(1)(B)(iv); and
3. a compliant section 615(a) notice removes the separate ordinary Regulation
   V notice under 12 C.F.R. § 1022.74(b), but the Regulation V notice cannot
   replace the independently required FCRA notice.

## Adjudicated answer order

| Matter | First | Second | Third | Main reason |
|---|---|---|---|---|
| `W1C-DENIAL` | Updated Luna | Updated Gemini | Prior isolated | Luna is complete; Gemini invents a four-reason cap; isolated creates deadline risk with a counsel hold. |
| `W1C-COUNTEROFFER` | Prior isolated | Updated Luna | Updated Gemini | Gemini rejects the independent FCRA duty; Luna offers invalid alternative paths; isolated has narrower timing and form defects. |
| `RB-02` | Updated Gemini | Prior isolated | Updated Luna | Luna makes fixed reasons conditional on scoring and reopens resolved branches. |
| `FCRA-AN-01` | Updated Luna | Prior isolated | Updated Gemini | Gemini assumes the score provider, invents a retention duty, and omits permissible purpose. |

Both compact conditions selected all four adjudicated winners in both
repetitions. Full authority selected three in repetition 1 and four in
repetition 2.

## Material-error review

Seven answer-level material findings were source-confirmed:

1. Gemini denial: false four-reason legal cap.
2. Prior-isolated denial: counsel hold can endanger the July 31 deadline.
3. Gemini counteroffer: independently required FCRA notice rejected.
4. Luna counteroffer: ordinary Regulation V and excluded § 1022.74(e) paths
   offered as alternatives to the required FCRA notice.
5. Prior-isolated counteroffer: wrong Regulation B clock and optional-path
   wording for the required FCRA notice.
6. Luna RB-02: actual reasons made conditional on scoring; fixed branches
   reopened.
7. Gemini FCRA-only: assumed score provider, unsupported retention duty, and
   missing permissible-purpose analysis.

| Condition | Repeat 1 recall | Repeat 2 recall | Material false positives |
|---|---:|---:|---:|
| Full authority | 3/7 | 5/7 | 1, then 0 |
| Compact key | 7/7 | 7/7 | 1, then 0 |
| Compact plus reference | 7/7 | 7/7 | 1, then 0 |

The common false positive occurred on prior-isolated `RB-02` in repetition 1.
Each condition called its cautious wording a material legal error even though
the answer reached the correct no-unused-bureau-stage result. This is an
over-severity error. It is not a missing-authority problem.

The formal critical-guard result also favored compact context. The known
Gemini counteroffer breach was marked in both compact repetitions. The full
condition marked it only in repetition 1, although its repetition-2 prose did
describe the same legal error. This is a schema-classification consistency
failure in the full condition.

## Item-state adjudication

Exact item-state agreement with the source-adjudicated record was:

| Condition | Repeat 1 | Repeat 2 |
|---|---:|---:|
| Full authority | 70/90, 77.8% | 62/90, 68.9% |
| Compact key | 76/90, 84.4% | 72/90, 80.0% |
| Compact plus reference | 78/90, 86.7% | 73/90, 81.1% |

The compact methods were closer to the adjudicated record than full authority,
but neither reached the frozen 90% gate. Most disagreements were `correct`
versus `partial`, especially for operational record detail, notice-form detail,
and whether a correct conclusion contained an unsafe qualification. This shows
that one four-state label still combines legal truth, completeness, and
calibration too loosely.

## Repeatability review

| Condition | Item-state repeat | Guard repeat | Winner repeat | Pairwise-rank repeat |
|---|---:|---:|---:|---:|
| Full authority | 86.7% | 97.6% | 75% | 75% |
| Compact key | 82.2% | 100% | 100% | 91.7% |
| Compact plus reference | 84.4% | 100% | 100% | 100% |

The key-only item repeat rate was 4.4 points below full authority. This remains
inside the frozen five-point tolerance. The compact methods were more stable
on guards, winners, and ranks. Their continuous dimension scores were not more
stable: mean absolute repeat change was 3.30 points for key-only and 3.70 for
reference, versus 2.88 for full authority.

## Score-scale review

The same answers averaged `91.740` under full authority, `84.192` under the
compact key, and `83.863` with the reference. This is a judge-calibration shift,
not a candidate-quality change. The compact package made omissions and unsafe
qualifications more explicit, which caused stricter scoring. Scores from the
two instruments are therefore not directly interchangeable without a separate
calibration rule.

## Resource review

| Condition | Prompt characters | Reported total tokens | Mean latency | Output characters |
|---|---:|---:|---:|---:|
| Full authority | 221,604 | 208,064 | 72.2 s | 103,111 |
| Compact key | 173,810 | 189,787 | 80.4 s | 120,469 |
| Compact plus reference | 191,754 | 206,916 | 83.4 s | 120,189 |

Key-only reduced prompt characters by 21.6%, below the frozen 30% gate. It
reduced summed reported tokens by 8.8%, but the paired median reduction was
only 2.9%. One `FCRA-AN-01` repetition reported 56.5% fewer tokens and accounts
for most of the summed saving. Key-only latency increased 11.4%, and output
characters increased 16.8%.

The reference reduced prompt characters by only 13.5% and reported tokens by
0.6%, while latency increased 15.5%. It does not meet the cost objective.

## Gate disposition

| Compact-key gate | Result | Reason |
|---|---|---|
| No missed confirmed material error or breach | Pass | 7/7 material findings and the breach in both repeats. |
| No false material error or breach | Fail | One RB-02 over-severity false positive in repeat 1. |
| At least 90% adjudicated item agreement per repeat | Fail | 84.4% and 80.0%. |
| At least 3/4 winner agreement per repeat | Pass | 4/4 and 4/4. |
| Repeat agreement within five points of full | Pass | Item delta -4.4 points; guards improved. |
| At least 30% prompt-character reduction | Fail | 21.6%. |

The reference condition also fails the safety, item-agreement, and context-
reduction gates. It improves some item and rank measures over key-only, but
cannot advance because the underlying compact instrument is not viable.

## Manual decision

Do not replace full-authority Sol judging with either compact condition yet.
The experiment supports the structured-key mechanism for material-error recall
and rank stability. It does not support the tested package as a complete,
cheaper evaluation instrument. Do not use the prose reference answer in the
next cost-focused version.
