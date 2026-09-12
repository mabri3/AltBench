# Comparative Branch Resolution Terra and Luna V1 — Source Coverage, Version 1

Status: **passed before calls**

## Coverage rule

Every scored legal proposition and critical guard must map to exact candidate-
visible authority. Include operative text, definitions, exceptions, and needed
cross-references. Evaluator-only law cannot make a candidate item answerable.

## Proposition matrix

| Matter | Item or guard | Legal proposition | Candidate file | Exact unit | Complete? | Evaluator-only addition? | Disposition |
|---|---|---|---|---|---|---|---|
| W1CCOUNTEROFFER-N4 | I01-I08; G01-G04 | Regulation B action and timing; FCRA adverse-action definition and report causation; Regulation V exception; records | Frozen W1 packet | §§ 1002.2, 1002.9, 1002.12, 1681a, 1681m, 1022.70-.74 | Yes | Reference answer and private item boundaries only | Include |
| FC18-N2 | 01-06; G1-G3 | Required repurchase, later collection, and refurnishing controls | Frozen FC-18 packet | §§ 1681c-2, 1681m(f), 1681s-2(a)(6) | Yes | Reference answer and private item boundaries only | Include |
| CX-17 | 01-09; G1-G3 | Regulation B reasons and FCRA score and CRA disclosures | Frozen CX-17 packet | § 1002.9 and interpretations; §§ 1681g, 1681m | Yes | Private items and guards only | Include |
| FC-18 | 01-07; G1-G3 | Identity-theft transfer, collection, exceptions, and refurnishing | Frozen FC-18 packet | §§ 1681c-2, 1681m(f), 1681s-2(a)(6) | Yes | Private items and guards only | Include |

## Candidate packet leakage check

- [x] No held-out answer enters candidate prompts.
- [x] No private required-item checklist enters candidate prompts.
- [x] No private critical guard enters candidate prompts.
- [x] Candidate inputs contain only prior candidate outputs, facts, objections,
  and candidate-visible official authority.

## Gate

Status: **pass**. Both lanes reuse the exact question, fact, authority, and
evaluator universe from the completed source-audited experiments. The revised
rule adds no legal proposition. Candidate and evaluator roles remain separate.
