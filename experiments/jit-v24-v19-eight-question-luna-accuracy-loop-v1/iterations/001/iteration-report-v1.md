# Iteration 1 Report

Status: **fail**

Parent iteration: `None`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 99 | 98.750 | 100 | 97 | 99 | 98 |
| FC-13 | 98 | 98.150 | 100 | 97 | 99 | 95 |
| FC-17 | 78 | 86.200 | 88 | 90 | 94 | 87 |
| CX-17 | 72 | 81.500 | 87 | 80 | 89 | 88 |
| W1C-DENIAL | 97 | 96.850 | 97 | 96 | 98 | 96 |
| W1C-COUNTEROFFER | 95 | 97.150 | 99 | 98 | 98 | 96 |
| RB-02 | 91 | 95.350 | 99 | 98 | 96 | 93 |
| FCRA-AN-01 | 98 | 98.100 | 97 | 99 | 99 | 98 |

Minimum accuracy: **72**. Mean accuracy: **91.000**. Mean aggregate: **94.006**.

## Material findings

- **FC-17:** The candidate treats the open-end-credit wording as an unresolved exception requiring further classification, which improperly qualifies the required conclusion that the valid extended alert covers the proposed establishment of new credit on the fixed facts.; The evidence-recording instruction is presented as part of the required control without clarifying that the supplied statute does not impose that recordkeeping duty.; It does not clearly state that recording evidence is recommended rather than required by § 1681c-1(h)(2).
- **CX-17:** The candidate instructs the creditor to use factors underlying the bureau score as the ECOA principal reasons. The supplied authority does not establish that result and expressly says FCRA score key factors do not satisfy ECOA automatically.; The candidate treats missing exact score factors as the main ECOA data gap instead of explaining that the creditor needs a compliant method to determine its actual principal ECOA reason or reasons for this third-party-score cutoff.; It does not clearly state that product or notice design must resolve the exact ECOA-reason wording through a compliant reason-selection method.; It does not expressly state that the inquiry exception can result in up to five disclosed FCRA factors.
- **W1C-DENIAL:** The answer does not expressly state the FCRA section 615(a) timing rule or clearly say that this notice was due when the creditor took adverse action. It only directs the creditor to send it immediately.
- **RB-02:** The candidate says the judgmental-system branch does not apply because no person reviewed the record. Section 1002.2(t) defines a judgmental system as any applicant-evaluation system other than a qualifying empirically derived and statistically sound scoring system; automation alone does not prevent that classification.
- **FCRA-AN-01:** The preservation control should state more explicitly that the team must preserve evidence of the report-access event, its FCRA purpose, and the related purpose certification.

## Diagnosis and next hypothesis

Verified: complete authority was present. CX-17's map inferred that explanatory
inputs to the operative lower output were themselves the creditor's legal
reasons. The final preserved that error. This is map application followed by
transfer, not missing input. FC-17 separately reopened fixed transaction facts,
and RB-02 misstated a system classification.

Hypothesis for iteration 2: a general map rule barring output-to-input role
conversion will preserve separate legal duties and repair CX-17. It is weakened
if CX-17 still converts explanatory attributes into the separate legal reasons,
or if a previously passing matter loses a required item.

Prompt change: `prompts/jit-branch-map-v25.md`, parent map v24. Added one
general sentence: when only an intermediate or component output is operative,
do not infer that its inputs or explanatory attributes were separately
considered, caused the result, or satisfy a different legal duty. The wording
contains no question ID, facts, party, product, statute, citation, source ID,
answer text, private control, or score target.

## Resources

24 calls; zero quality retries; 428,889 judge CLI tokens; 1194.411 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
