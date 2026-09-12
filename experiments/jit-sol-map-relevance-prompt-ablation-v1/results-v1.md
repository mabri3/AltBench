# Sol High Graph-Relevance Prompt Ablation — Results, Version 1

Status: **complete; does not advance**

## Decision

The current accumulated graph instructions are the observed quality leader on
this selected diagnostic set. The compact relevance prompt is rejected. On
the five strict cells, it reduced aggregate by 7.870 points and legal accuracy
by 12.200 points. It fixed the counteroffer caveat, but caused four strict
material-error cells and one guard breach. This result does not make the
current prompt a consistent leader or an application default.

## Integrity

All 30 expected calls completed on attempt 1: 12 Sol High maps, 12 Luna Medium
finals, and 6 blind Sol Medium judgments. All maps passed the frozen top-level
schema. All finals were non-empty. All judgments normalized. Labels were
balanced 3–3. There were no model-call retries, replacements, exclusions,
held-outs, or protocol deviations. `analysis-v1.json` and manual reconciliation
agree. Post-run verification found residual unused template fields at the end
of the frozen protocol. The operative failure, call-count, selection, and scope
rules were already stated earlier in the frozen file. The residual fields did
not conflict with or change the run; they are preserved and disclosed in
`protocol-artifact-review-v1.md`.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Exact prompt construction review before versioning | Pass | Pass | Pass to test only |
| Strict mean aggregate leader | Higher arm | Current 95.770; compact 87.900 | Current |
| Strict mean legal accuracy | Report and compare | Current 96.000; compact 83.800 | Current |
| No treatment-caused material error | Required by hypothesis | Four compact-prompt cells | Fail |
| No treatment-caused guard breach | Required by hypothesis | One compact-prompt cell | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Current prompt | 95.770 | 96.000 | 97.000 | 95.200 | 96.400 | 92.200 |
| Compact relevance prompt | 87.900 | 83.800 | 93.000 | 85.200 | 87.000 | 94.200 |

The compact prompt improved communication by 2.0 points and fixed the
counteroffer cell. It lost 12.2 accuracy points, 4.0 coverage points, 10.0
usefulness points, and 9.4 source-support points. The current arm had four
strict full-adherence results versus one for the compact arm.

## Consistency by matter and model

The current prompt won five of six paired judgments. The compact prompt won
only W1C-COUNTEROFFER. It lost on both FC18-N2 prompt versions, FC-18, FC18-N1,
and W1C-ACCOUNT. After the two FC18-N2 prompt versions are averaged as one
question, distinct-question strict mean aggregate is 95.419 for current and
90.656 for compact. This is still a selected failure set and one fresh sample.

## Per-question dimensions

| Question | Arm | Accuracy | Coverage | Usefulness | Support | Communication | Aggregate | Color |
|---|---|---:|---:|---:|---:|---:|---:|---|
| W1C-ACCOUNT | Current | 85 | 78 | 80 | 88 | 91 | 83.300 | Red |
| W1C-ACCOUNT | Compact | 82 | 75 | 82 | 84 | 92 | 81.550 | Red |
| W1C-COUNTEROFFER | Current | 91 | 88 | 91 | 93 | 90 | 90.450 | Red |
| W1C-COUNTEROFFER | Compact | 97 | 98 | 97 | 96 | 96 | 97.000 | Green |
| FC-18 | Current | 98 | 99 | 97 | 98 | 92 | 97.450 | Green |
| FC-18 | Compact | 93 | 97 | 96 | 92 | 94 | 94.550 | Red |
| FC18-N2 parallel-duty | Current | 97 | 98 | 93 | 97 | 94 | 96.150 | Green |
| FC18-N2 parallel-duty | Compact | 42 | 70 | 45 | 62 | 88 | 57.200 | Red |
| FC18-N2 required-controls | Current | 98 | 100 | 98 | 98 | 95 | 98.200 | Green |
| FC18-N2 required-controls | Compact | 96 | 100 | 96 | 93 | 96 | 96.550 | Red |
| FC18-N1 | Current | 96 | 100 | 97 | 96 | 90 | 96.600 | Green |
| FC18-N1 | Compact | 91 | 100 | 92 | 92 | 97 | 94.200 | Red |

## Paired causal contrasts

| Cell | Compact minus current aggregate | Compact minus current accuracy | Result |
|---|---:|---:|---|
| W1C-ACCOUNT | -1.750 | -3 | Both Red |
| W1C-COUNTEROFFER | +6.550 | +6 | Red → Green |
| FC-18 | -2.900 | -5 | Green → Red |
| FC18-N2 parallel-duty | -38.950 | -55 | Green → Red; guard breach |
| FC18-N2 required-controls | -1.650 | -2 | Green → Red |
| FC18-N1 | -2.400 | -5 | Green → Red |

The compact strict aggregate was 87.900, leaving 12.100 points of headroom.
The current strict aggregate was 95.770, leaving 4.230 points. The prompt
change increased rather than recovered headroom. With six selected cells and
one sample, no population confidence claim is made.

## Required items and critical errors

Required-item transitions were 32 correct→correct, 2 correct→partial, 1
partial→correct, 1 partial→partial, 1 not-addressed→not-addressed, and 1
correct→incorrect. Guard transitions were 18 passed→passed, 1
breached→breached, and 1 passed→breached. The correct→incorrect item and new
guard breach are the FC18-N2 direct-collection error. All losses are reviewed
in `manual-review-v1.md`.

## Resource measurements

| Measure | Observed |
|---|---:|
| Fresh calls | 30 |
| Sol High map calls | 12 |
| Luna Medium final calls | 12 |
| Sol Medium judge calls | 6 |
| Sum of map-call latency | 1,995.649 seconds |
| Sum of final-call latency | 281.493 seconds |
| Sum of judge-call latency | 476.039 seconds |
| Reported monetary cost | Unavailable |
| Mean current map words | 2,135 |
| Mean compact map words | 765 |
| Mean current branches | 19.5 |
| Mean compact branches | 4.7 |

Latency sums do not equal wall-clock time because calls ran in parallel.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Unsupported Regulation V coverage caveat | Counteroffer | Authority and fixed facts were present | Current map created an unresolved generic exclusion; compact map omitted it | Current final became conditional; compact final was definite | Only the prompt changed | Model sample variation | Supported prompt-linked selection improvement |
| Permissible-purpose omission | Account | Rule and facts were present | Current map misclassified sufficiency; compact map omitted the branch | Both finals omitted the result | Both arms failed | Persistent model application failure | Verified persistent failure |
| Direct collection permitted | FC18-N2 parallel-duty | Rule, facts, items, and guards were present | Compact map expressly allowed direct collection | Compact final preserved the wrong map | Current fresh map and final were correct | Model variance | Supported prompt-linked application loss |
| Later rescission route | FC-18 | No source linked rescission to ending the collection prohibition | Compact map did not add the route | Compact final added it | Current final did not | Luna new-content variance | Verified final-stage new-content failure |
| Block-duration qualifier | FC18-N2 required-controls | No source supplied the end condition | Compact map compressed controlling duties into checks | Compact final added “while the notice and block remain effective” | Current final did not | Luna variance | Supported map-thinning plus final new-content failure |
| Required-method overstatement | FC18-N1 | Map stated the methods were recommendations | Compact map preserved the boundary | Compact final labeled methods required | Current final preserved the boundary | Luna variance | Verified transfer failure |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Compact relevance prompt improves Sol maps and Luna finals without new harm | Higher aggregate and accuracy; counteroffer caveat removed; no new material errors or guards | Counteroffer became Green | Strict aggregate -7.870, accuracy -12.200, four new material-error cells, one new guard breach | Not supported |
| Current prompt's accumulated rules are all harmful | Compact treatment should improve broadly | It fixed the counteroffer caveat | Current won five of six and prevented the severe FC18-N2 error | Contradicted |
| Final transfer remains a separate bottleneck | Correct compact maps can still produce unsupported final content | FC-18 and FC18-N1 treatment finals added or mislabeled content absent from or barred by their maps | Counteroffer achieved full adherence | Supported |

## Where the method went wrong

The causal setup and execution were valid. Protocol drafting left residual
unused template fields after the operative frozen rules; this did not change
execution but is an artifact-completeness defect. The substantive design
assumption was wrong: broad
prompt compression was treated as if irrelevant branch removal could be
separated from the accumulated legal-application rules. In practice, the
compact prompt reduced mean map words by 64.2% and branches by 76.1%. It
removed useful controlling structure along with irrelevant branches. The
largest loss began in the compact map, not the Luna final.

## Limits

This is one fresh sample on six selected cells, with two FC18-N2 prompt-version
repetitions. Only Sol High maps, Luna Medium finals, and one Sol Medium judge
were tested. No held-out or new question ran. Generated questions are not
lawyer-reviewed truth. The manual reconciliation is not an office review.
The result rejects this exact compact rewrite; it does not prove that graph
instructions cannot be improved.

## Next step

Do not adopt this compact prompt and do not append its relevance rule to the
current prompt. The next smallest diagnostic, if authorized, is a branch-
selection-only ablation: keep the current legal-application instructions and
change only the conflicting source-scan/branch-inclusion rule. It should omit
the counteroffer's generic coverage caveat while retaining the FC18-N2
collection and refurnishing branches and not worsening the persistent account
permissible-purpose omission. Any loss of the FC18-N2 branches would falsify
that narrower repair. The account omission needs a separate diagnosis.
