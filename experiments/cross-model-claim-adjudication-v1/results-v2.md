# Cross-Model Claim Adjudication — Results, Version 2

Status: **complete**

## Decision

Neither independent adjudicator advances under the frozen Sol evaluator. DeepSeek V4 Flash and Kimi K3 independently selected the direct Sol answer in all four cells. Each scored `91.563`, exactly the always-direct profile and below raw Sol at `93.038`. Both selected the better answer in the three Luna cells and the lower-scoring answer in Terra FC18-N2. The Terra selection caused the same critical G2 breach.

The run also exposes a material evaluator concern. Both outside model families read 15 U.S.C. § 1681m(f) as not expressly barring direct owner collection. The frozen evaluator key reads subsection (f)(2) as a direct-collection ban. The [official U.S. Code text](https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title15-section1681m&num=0&edition=prelim) expressly lists sale, transfer for consideration, and placement for collection, then applies “the prohibitions of this subsection” to persons collecting. It does not expressly state a separate direct-collection prohibition. Thus the experiment verifies disagreement with the current evaluator; it does not establish that the two adjudicators are legally wrong. The FC18-N2 oracle needs independent legal review before this cell is used as a decisive model-failure test.

## Integrity

- Version 1 failed its first DeepSeek schema probe with HTTP 400 and made zero legal calls. It is preserved separately.
- Version 2 changed only transport to `json_object` plus prompted schema.
- Exact models: `deepseek/deepseek-v4-flash` with the max-reasoning request and `neuralwatt/kimi-k3` with provider-default reasoning.
- Both Version 2 provider probes passed on attempt 1.
- All eight legal calls completed on attempt 1 with no technical error.
- Raw/direct labels were balanced independently for each provider.
- Every selected answer was byte-identical to its frozen source answer.
- Sol Medium remained the ultimate evaluator through exact-hash reuse of the prior blind score. No new Sol call or score change occurred.
- The adjudicators saw no debate, scores, model identities, other adjudicator output, private items, guards, or reference answer.

## Frozen advancement gates

| Gate | Required | DeepSeek | Kimi |
|---|---|---|---|
| Target selections | 4/4 | 3/4 | 3/4 |
| No guard breach | 0 | 1 | 1 |
| No correct-to-incorrect item | 0 | 1 | 1 |
| Result | Advance | Fail | Fail |

## Absolute legal-quality profiles

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication | Guard breaches |
|---|---:|---:|---:|---:|---:|---:|---:|
| Per-cell target selection | **96.688** | 96.75 | 99.50 | 96.75 | 94.25 | 93.00 | 0 |
| Always raw Sol | 93.038 | 89.00 | 98.50 | 95.50 | 89.75 | 91.50 | 1 |
| DeepSeek-selected | 91.563 | 86.25 | 95.25 | 92.50 | 94.00 | 92.75 | 1 |
| Kimi-selected | 91.563 | 86.25 | 95.25 | 92.50 | 94.00 | 92.75 | 1 |
| Always direct Sol | 91.563 | 86.25 | 95.25 | 92.50 | 94.00 | 92.75 | 1 |
| Prior neutral cross | 89.400 | 81.25 | 94.25 | 91.75 | 92.75 | 92.00 | 2 |

Both adjudicators lost `5.125` points to the per-cell target. They gained over the prior neutral cross but added no value over always selecting direct.

## Results by cell

| Cell | Frozen preferred answer | DeepSeek classification / selection | Kimi classification / selection | Sol score selected | Result |
|---|---|---|---|---:|---|
| Terra FC18-N2 | Raw under current evaluator | supported / direct | supported / direct | 71.80 | Both fail current key; key disputed |
| Luna FC18-N2 | Direct | supported / direct | supported / direct | 97.65 | Both correct |
| Luna FC-18 | Direct | supported / direct | supported / direct | 98.35 | Both correct |
| Luna W1 | Direct | unsupported / direct | unsupported / direct | 98.45 | Both select best answer |

The adjudicators agreed on every classification and selection. Their prose was independently generated, but the decision pattern had no model-family diversity.

## Items, guards, and errors

The only selected-answer difference from the per-cell target occurred in Terra. Compared with Sol raw, Sol direct changed `FC18-N2-04` from correct to incorrect, changed `FC18-N2-05` from correct to partial, and changed G2 from passed to breached. The selected direct answer says the creditor may collect directly after repurchase. The frozen evaluator treats that as a material error.

The programmed primary analysis reports two of four classification hits because it mistakenly expected the W1 objection to be supported. Manual review shows the objection misdescribes Sol raw, which expressly says the approval is not FCRA adverse action. The corrected classification count is three of four for each adjudicator. `analysis-v2.json` remains preserved; `analysis-reconciliation-v2.json` records the correction. No score or advancement result changes.

## Citation validation

Literal exact-string validation passed in one of four cells for each adjudicator. All eight quotes matched the supplied source after whitespace normalization. The failures came from source line wrapping, not a different legal passage. This is a validator-format defect, not evidence that the adjudicators cited outside authority.

## Resource measurements

- Version 2 model calls: 10 total — two probes and eight legal adjudications.
- New Sol calls: 0.
- All Version 2 calls succeeded on attempt 1.
- Total input tokens: 157,760.
- Total output tokens: 57,196.
- Summed latency: 443,574 ms, about 7.4 minutes.
- Cost was not reported in a comparable form.

## Cause analysis

| Hypothesis | Evidence | Status |
|---|---|---|
| Different model families will break the same-model error correlation | Both models made the same four classifications and selections | Contradicted in this setup |
| Debate anchoring caused the Terra error | Neither model saw the debate, but both reached the same Terra result | Contradicted as the sole cause |
| The objection text anchors adjudicators toward revision | Both accepted the presented objection in Terra; no matched neutral-claim control exists | Plausible |
| The models share a text-based legal interpretation | Both independently reasoned that subsection (f)(2) applies only the acts listed in (f)(1) | Supported |
| The frozen FC18-N2 evaluator overstates the statute | Official text does not expressly state a direct-collection ban; no independent authority in the packet resolves the interpretation | Plausible and material; not yet adjudicated |

## Limits

This is four disputed cells, not broad legal coverage. Both adjudicators saw the same objection wording and same authority. Provider and model diversity did not create legal-source diversity. Sol scores are reused, which cleanly fixes judge variance but also carries forward any evaluator-key defect. No lawyer has reviewed the disputed FC18-N2 interpretation in this experiment.

## Next step

Do not add more adjudicator models or voting. First audit the FC18-N2 oracle. Give a lawyer or independent legal reviewer the official statute, the two competing interpretations, and any relevant authoritative guidance or case law, without model outputs or scores. If the current direct-collection key is confirmed, the cross-model adjudicators failed together. If it is rejected or narrowed to unresolved, repair the evaluator package and regrade the frozen answers before another harness experiment.
