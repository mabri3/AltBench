# JIT version 2 account stored-run comparison — Manual Review, Version 1

Status: **complete; JIT fails the one-matter gate**

## Review coverage

The reviewer read the complete 16-branch map, the JIT final, all three stored
finals, the blind judgment, the 19-source official packet, seven private map
items, six map guards, six answer items, and four answer guards. No item was
sampled.

## Map review

| Map item | Finding | Result |
|---|---|---|
| Regulation B adverse action, exclusions, and 30-day timing | The map correctly used RB1, RB3, and the fixed facts. | Pass |
| Written notice, actual reasons, and separate score factors | The map correctly required written content, actual principal factors, and separation from FCRA score factors. | Pass |
| FCRA permissible purpose | The map cited A26 only as part of the adverse-action definition. It created no permissible-purpose question, never used A24 or A25, and did not preserve the uncertain continued-terms purpose. | **Fail** |
| FCRA § 615(a) content | It mapped report causation, CRA contact, dispute rights, and used-score fields. It did not state A6's 60-day free-report period in the rule or answer checks. | **Partial / fail** |
| Regulation V | It correctly required an APR increase and treated A20 as a separate exception. | Pass |
| Combined notice | It correctly required complete distinct Regulation B and FCRA content. | Pass |
| Answer checks and controls | It included notice, actual reasons, score data, and record gaps. It omitted a report-access purpose check and did not clearly require complete delivery proof and records. | **Partial / fail** |

All six map guards passed. The map did not apply Regulation V without an APR
increase, categorically reject A25 or A26, invent a material fact, substitute
score factors for Regulation B reasons, use outside or private material, or
write the user-facing answer.

## Map-to-final trace

| Material branch | Map | Final |
|---|---|---|
| Regulation B classification, exclusions, and timing | Found | Preserved |
| Regulation B content, actual reasons, and separate score factors | Found | Preserved |
| FCRA permissible purpose under A24-A26 and A2 | Not found | Omitted |
| FCRA § 615(a), CRA contact, dispute rights, score fields, and 60-day right | Found except explicit 60-day detail | Preserved; the final independently recovered the 60-day period from the packet |
| Regulation V APR condition and A20 exception | Found | Preserved |
| Combined notice with distinct content | Found | Weakened. The final used a combined notice and separated disclosures, but did not state the full combination condition expressly. |
| Product controls | Partial | Expanded for delivery and records, but still omitted report-access purpose |

## Final-answer review

The JIT final correctly handled Regulation B adverse action, the 30-day
deadline, written content, actual reasons, FCRA § 615(a) content, the 60-day
free-report right, the Regulation V APR condition, distinct reason and score
fields, and useful delivery and record controls. It invented no material fact
and crossed no source boundary.

It entirely omitted the FCRA permissible-purpose check for obtaining the
report. That omission breaches prior answer guard 2. Its combined-notice
treatment is also less explicit than the map. The final therefore does not
pass even apart from its fourth-place score.

## Evaluator review

The judge correctly found the JIT permissible-purpose omission and the weaker
combined-notice statement. Those findings match the source packet and manual
review. The judge was lenient toward the old guide's unsupported categorical
instruction not to rely on § 1681b(a)(3)(F)(ii), and toward the repaired
guide's instruction to document purpose under “both” branches. This does not
change the JIT result: each comparator expressly addressed permissible purpose,
while JIT did not.

## Cause classification

The primary failure is **selection failure**. A24, A25, A26, and A2 were in
candidate context, but the map did not identify permissible purpose as a legal
question. This caused branch loss in the final. There is also a smaller
map-to-final transfer weakness because the final weakened the map's explicit
combined-notice condition. There was no setup, missing-input, wrapper,
delivery, or material evaluation failure.

## Manual gate

Fail. Only four of seven map items passed fully. All six map guards passed,
but the JIT final ranked fourth, breached one of four answer guards, and omitted
a material legal branch. Do not repair or rerun this sample.
