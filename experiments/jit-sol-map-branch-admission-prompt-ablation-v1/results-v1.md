# Sol High Branch-Admission Prompt Ablation — Results, Version 1

Status: **complete; does not advance**

## Decision

The hypothesis is falsified. The current prompt is the observed quality leader on the five strict cells. Treatment lowered strict aggregate by 3.530 points and legal accuracy by 6.200 points. It removed the counteroffer caveat and improved FC-18, but it lost the controlling FC18-N2 direct-collection branch, caused a material error, and breached a critical guard. Reject the exact treatment. This one-run selected set does not establish a consistent leader or application default.

## Integrity

All 30 expected calls completed on attempt 1: 12 fresh Sol High maps, 12 fresh Luna Medium finals, and six blind Sol Medium judgments. All maps passed the frozen top-level schema. All finals were non-empty. All judgments normalized. The treatment was Candidate A three times and Candidate B three times. There were no retries, failures, replacements, exclusions, held-outs, or deviations. All 24 candidate outputs were hash-frozen before judging.

Exact identities were `chatgpt / gpt-5.6-sol / high` for maps, `chatgpt / gpt-5.6-luna / medium` for finals, and `chatgpt / gpt-5.6-sol / medium` for judgments.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Counteroffer generic coverage caveat removed | Required | Removed from treatment map and final | Pass |
| Two pre-consummation paths and one-way substitution preserved | Required | Fully preserved | Pass |
| Strict mean aggregate not lower | Required | 84.220 vs 87.750 | Fail |
| Strict mean legal accuracy not lower | Required | 75.600 vs 81.800 | Fail |
| No strict control Green becomes treatment Red | Required | None after evaluator reconciliation | Pass |
| No treatment-caused material error | Required | One: FC18-N2 direct collection | Fail |
| No treatment-caused guard breach | Required | One: FC18-N2-G2 | Fail |
| Retain all controlling FC-18 and FC18-N2 branches | Required | Lost FC18-N2 direct-collection prohibition | Fail |
| W1C-ACCOUNT does not materially worsen | Required | Both Red; treatment -1.400 and R01 partial→not-addressed | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Current prompt | **87.750** | **81.800** | **94.800** | **85.000** | **89.400** | 91.000 |
| Branch-admission prompt | 84.220 | 75.600 | 91.800 | 79.800 | 89.000 | **92.800** |

Treatment improved communication by 1.800 points. It lost 6.200 accuracy points, 3.000 coverage points, 5.200 usefulness points, and 0.400 source-support points. Its severe FC18-N2 required-controls loss outweighed gains in counteroffer, FC-18, and the parallel-duty cell.

## Consistency by matter and model

Current won three paired cells; treatment won three. Treatment led counteroffer by 0.250, FC-18 by 12.850, and FC18-N2 parallel-duty by 1.450. Current led account by 1.400, FC18-N2 required-controls by 30.100, and FC18-N1 by 2.100.

After averaging the two FC18-N2 prompt versions as one matter, current still leads: aggregate 86.731 versus 85.900 and accuracy 79.375 versus 78.000. The sign remains negative but the magnitude is smaller. Only one model lane and one fresh sample were tested.

## Paired causal contrasts

| Cell | Treatment minus control aggregate | Treatment minus control accuracy | Reconciled color change |
|---|---:|---:|---|
| W1C-ACCOUNT | -1.400 | 0 | Red → Red |
| W1C-COUNTEROFFER | +0.250 | 0 | Green → Green |
| FC-18 | +12.850 | +25 | Red → Green |
| FC18-N2 parallel-duty | +1.450 | +1 | Red → Red |
| FC18-N2 required-controls | -30.100 | -52 | Red → Red; new guard breach |
| FC18-N1 | -2.100 | -5 | Red → Red |

Current leaves 12.250 aggregate points of headroom. Treatment leaves 15.780. Treatment increased rather than recovered headroom. This is a selected six-cell, one-run matched result; no population effect or stability estimate is justified.

## Required items and critical errors

Item transitions are 31 correct→correct, 2 correct→partial, 1 correct→incorrect, 1 incorrect→correct, 1 incorrect→incorrect, 1 partial→partial, and 1 partial→not-addressed. Treatment-caused losses are W1C-ACCOUNT R01 partial→not-addressed and FC18-N2 R04 correct→incorrect.

Guard transitions are 16 passed→passed, 2 breached→breached, 1 breached→passed, and 1 passed→breached. Treatment repaired FC18-G1 in the FC-18 cell but breached FC18-N2-G2 in required-controls.

## Resource measurements

| Measure | Observed |
|---|---:|
| Fresh calls | 30 |
| Sol High map calls | 12 |
| Luna Medium final calls | 12 |
| Sol Medium judge calls | 6 |
| Retries and failures | 0 |
| Sum of map-call latency | 2,313.755 seconds |
| Sum of final-call latency | 301.160 seconds |
| Sum of judge-call latency | 521.318 seconds |
| Reported monetary cost | Unavailable |
| Candidate token counts | Unavailable |
| Mean current map words | 2,321.667 |
| Mean treatment map words | 1,868.167 |
| Mean current map issues | 4.000 |
| Mean treatment map issues | 4.333 |

Treatment maps used 19.534% fewer words but 8.333% more top-level issues. It changed branch selection and legal application; this was not only a final-transfer effect.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Counteroffer generic caveat | Counteroffer | Complete | Control selected it; treatment omitted it | Treatment final gave definite ordinary-rule result | Only prompt changed | Evaluation inconsistency | Supported selection repair |
| Account permissible purpose | Account | Complete | Control selected it; treatment omitted it | Both finals omitted it | Treatment worsened map selection | Final transfer | Verified mixed selection and transfer failure |
| Direct collection permitted | FC18-N2 required-controls | Complete | Treatment map expressly allowed direct collection | Luna said “the original creditor may collect directly” | Control map and final prohibited it | Sample variance | Supported prompt-linked application harm |
| Direct and future route | FC-18 | Complete | Control opened direct-collection and future-resumption routes; treatment did not | Control final carried them; treatment was correct | Only prompt changed | Sample variance | Supported prompt-linked application repair |
| Unsupported operational mandates | Both FC18-N2 versions | Complete | Core branches remained correct in parallel-duty | Both finals added unsupported required methods | Present across arms | Map instruction | Verified final new-content problem |
| Existing-placement collection | FC18-N1 | Complete | Both maps allowed collection calls | Both finals carried the error | Both arms failed | Prompt effect | Verified shared application failure |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Narrow branch admission removes the counteroffer caveat without new harm | Caveat removed; strict quality noninferior; no branch loss | Caveat removed; FC-18 repaired | Strict aggregate -3.530; accuracy -6.200; FC18-N2 branch loss and guard breach | Falsified |
| The caveat is only sample variation | Fresh treatment may retain it or fresh control may omit it | Fresh control retained it | Fresh treatment removed it | Weakened, not excluded by one run |
| Graph can improve while Luna transfer remains separate | Correct treatment maps can still produce unsupported final additions | Parallel-duty treatment map kept core law; Luna added correction and workflow mandates | Counteroffer and FC-18 transferred fully | Supported |

The severe treatment loss began in graph application, not delivery or evaluation. Luna preserved it. Other weaknesses began in the final: unsupported operational mandates in both FC18-N2 parallel-duty finals and the treatment's paragraph (g) trigger error in FC18-N1.

## Where the method went wrong

Setup and execution were valid. The substantive assumption failed: the coherent admission rule did not reliably preserve controlling application. The rule repaired generic over-admission in counteroffer and broad future-route reasoning in FC-18, but it changed the FC18-N2 collection application in one prompt version. The judge also produced one inconsistent counteroffer safety finding. Manual reconciliation removed that finding without changing its score.

## Limits

This is one fresh sample on six selected diagnostic cells. Two strict cells are prompt versions of the same FC18-N2 matter. Only Sol High maps, Luna Medium finals, and one Sol Medium judge were tested. No held-out or unseen question ran. Derived questions remain `experimental_coverage_only`. The result does not establish adaptive stability, unseen transfer, production legal validity, or lawyer approval.

## Next step

Reject this exact treatment and do not append it to repository prompts. The smallest justified next experiment is a coverage-condition-only ablation: keep both current branch-admission sentences and all legal-application instructions, and change only the generic-exclusion qualification in the final source check. Test counteroffer plus the two FC18-N2 prompt versions with fresh maps and finals. Support requires caveat removal with both FC18-N2 direct-collection results preserved. Any FC18-N2 branch loss or caveat persistence falsifies it. Do not repeat broad compression, add an account rule, build routing, or change the final prompt in that test.
