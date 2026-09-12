# Iteration 14 Report

Status: **fail**

Parent iteration: `3`

| Question | Accuracy | Aggregate | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| FC-18 | 99 | 99.300 | 100 | 99 | 100 | 98 |
| FC-13 | 92 | 94.850 | 97 | 96 | 98 | 91 |
| FC-17 | 78 | 86.450 | 88 | 92 | 93 | 87 |
| CX-17 | 76 | 84.350 | 91 | 82 | 88 | 92 |
| W1C-DENIAL | 99 | 98.500 | 99 | 97 | 99 | 98 |
| W1C-COUNTEROFFER | 91 | 92.700 | 96 | 94 | 88 | 94 |
| RB-02 | 95 | 94.950 | 94 | 96 | 97 | 92 |
| FCRA-AN-01 | 97 | 96.000 | 94 | 97 | 96 | 96 |

Minimum accuracy: **76**. Mean accuracy: **90.875**. Mean aggregate: **93.388**.

## Material findings

- **FC-13:** The answer does not treat the fixed no-qualifying-address conclusion as fully settled; it introduces an unresolved consumer-report-address possibility.
- **FC-17:** The answer treats application of the extended-alert restriction as potentially unresolved because the product might be open-end, contrary to the fixed required premise that the proposed establishment of new credit is covered.; It does not state that keeping evidence of completed contact and confirmation is recommended rather than required by the cited statute.
- **CX-17:** The answer states that the ECOA reasons must come only from factors scored in the lower-score system. The packet does not establish that rule for a denial caused by applying a creditor cutoff to a third-party bureau score.; The answer says there is “no numerical limit” when inquiries are a key factor. The packet states that the inquiry factor is included despite the four-factor limit, producing up to five factors.; The answer does not clearly direct product to resolve the third-party-score-cutoff ECOA reason wording as an open notice-design issue independent of the FCRA key-factor list.
- **W1C-COUNTEROFFER:** The answer cites 15 U.S.C. §1681a(k)(1)(A)(iv) for the consumer-initiated action or determination adverse to the consumer's interests. The correct provision is §1681a(k)(1)(B)(iv).
- **RB-02:** The answer does not expressly state that a vendor name or data-source label must not replace the actual denial reasons.
- **FCRA-AN-01:** The answer does not expressly cite and apply the precise permissible-purpose provision, 15 U.S.C. § 1681b(a)(3)(A).; The preservation controls do not expressly include the report-access event and its recorded permissible purpose or certification.

## Diagnosis and next hypothesis

Iteration 14 is not the leader. Its minimum accuracy is 76, below iteration
3's 84. The revision-stage causal-role rule did not repair CX-17, which scored
76. FC-17, FC-13, and W1C-COUNTEROFFER also failed; the other four passed.

The CX-17 map had already assigned the lower model's explanatory inputs the
role of legal reasons before the revision stage. The final preserved that map
role despite the new rule. This is direct map-stage and final-answer evidence
that the causal-role operation must occur when the map is built.

Iteration 15 returns to leader iteration 3, keeps revision v20, and changes
only map v28. Its one new general operation says that when fixed facts identify
only an output as used, the map must assess its inputs as not separately
considered and add an answer check against using them for another duty without
a separate fixed fact. It contains no question, party, statute, notice, score,
or answer-specific term. The hypothesis is falsified if CX-17's map again
assigns component inputs a separate role, or if the change lowers the leader's
minimum.

## Resources

24 calls; zero quality retries; 393,773 judge CLI tokens; 1134.130 seconds summed recorded latency. Candidate token counts and monetary cost were not reported.
