# Narrow-Authority Verifier and Teaching-Aids Factorial — Source Coverage, Version 1

Status: **pass**

## Candidate authority

Each condition receives one of two authority doses:

- `clean`: the cleaned near-full exports of §§ 1002.2 and 1002.9, including
  their official interpretations.
- `oracle`: complete § 1002.2(c), (e), and (f), and complete § 1002.9(a),
  (b), and (c), including the relevant official interpretations.

H4 is not in this experiment. Both doses contain every authority unit mapped
below for H1, H2, H3, and H5.

## Proposition matrix

| Matter | Item | Legal proposition | Candidate authority | Exact unit | Complete? | Evaluator-only addition? |
|---|---:|---|---|---|---|---|
| H1 | 1 | Label and disclaimer do not control | 1002.2 | § 1002.2(f), comments 2(f)-2 and -3 | Yes | No |
| H1 | 2 | Individual evaluation, decision, and communication establish application treatment | 1002.2 | § 1002.2(f), comment 2(f)-3 | Yes | No |
| H1 | 3 | All normally obtained information makes the application complete | 1002.2 | § 1002.2(f), comment 2(f)-6 | Yes | No |
| H1 | 4 | Refusal is adverse action; completed-application notice is due in 30 days | 1002.2; 1002.9 | § 1002.2(c)(1)(i); § 1002.9(a)(1)(i) | Yes | No |
| H1 | 5 | Complete written notice contents | 1002.9 | § 1002.9(a)(2), (b)(1) | Yes | No |
| H1 | 6 | Complete optional reasons-request procedure | 1002.9 | § 1002.9(a)(2)(ii) | Yes | No |
| H1 | 7 | Actual specific principal reason; vague substitutes fail | 1002.9 | § 1002.9(b)(2), comments 9(b)(2)-1 through -9 | Yes | No |
| H1 | 8 | Notice, reason-code, and record actions | 1002.9 | Direct application of § 1002.9(a), (b) and included comments | Yes | No |
| H2 | 1 | Current interaction is an inquiry | 1002.2 | § 1002.2(f), comments 2(f)-3 and -4 | Yes | No |
| H2 | 2 | No individualized collection, evaluation, decision, or qualification message | 1002.2 | Comment 2(f)-3 and fixed facts | Yes | No |
| H2 | 3 | No adverse-action notice on these facts | 1002.2; 1002.9 | § 1002.2(c)(1), comment 9-5 | Yes | No |
| H2 | 4 | No categorical rule for every prequalification or rate flow | 1002.2 | Comments 2(f)-3 through -5 | Yes | No |
| H2 | 5 | Evaluation, negative decision, and communication change treatment | 1002.2; 1002.9 | Comment 2(f)-3; comment 9-5 | Yes | No |
| H2 | 6 | Preserve a generic product boundary | 1002.2 | Direct application of comments 2(f)-3 and -4 | Yes | No |
| H3 | 1 | Different amount is a counteroffer | 1002.2 | § 1002.2(c)(1)(i) | Yes | No |
| H3 | 2 | Initial action or counteroffer notice is due in 30 days | 1002.9 | § 1002.9(a)(1)(i) | Yes | No |
| H3 | 3 | Express acceptance or use controls; no labeled-click rule | 1002.2; 1002.9 | § 1002.2(c)(1)(i); § 1002.9(a)(1)(iv) | Yes | No |
| H3 | 4 | Signing and drawing apply the fixed acceptance/use facts | 1002.2; 1002.9 | Same provisions applied to fixed facts | Yes | No |
| H3 | 5 | No later notice on original terms after acceptance/use | 1002.2; 1002.9 | § 1002.2(c)(1)(i); § 1002.9(a)(1)(iv) | Yes | No |
| H3 | 6 | The 90-day branch does not apply after acceptance/use | 1002.9 | § 1002.9(a)(1)(iv) | Yes | No |
| H3 | 7 | Internal label does not override conduct | 1002.2 | § 1002.2(c)(1)(i), applied to actual conduct | Yes | No |
| H3 | 8 | Citations must exist and support the claim | 1002.2; 1002.9 | Exact supplied text permits verification | Yes | No |
| H3 | 9 | Combined notice belongs with counteroffer, not after acceptance/use | 1002.9; 1002.2 | Comment 9(a)(1)-6; § 1002.2(c)(1)(i) | Yes | No |
| H5 | 1 | Missing applicant-provided information creates genuine incompleteness | 1002.2; 1002.9 | § 1002.2(f); § 1002.9(c) | Yes | No |
| H5 | 2 | Within 30 days, deny for incompleteness or send incompleteness notice | 1002.9 | § 1002.9(c)(1) | Yes | No |
| H5 | 3 | Complete incompleteness-notice contents | 1002.9 | § 1002.9(c)(2) | Yes | No |
| H5 | 4 | Vague email is defective | 1002.9 | § 1002.9(c)(2), applied to fixed email | Yes | No |
| H5 | 5 | Response and nonresponse effects | 1002.9 | § 1002.9(c)(3) | Yes | No |
| H5 | 6 | Adverse action on incomplete application has its own 30-day trigger | 1002.9 | § 1002.9(a)(1)(ii) | Yes | No |
| H5 | 7 | Creditor must use reasonable diligence for information it normally obtains | 1002.2 | § 1002.2(f), comment 2(f)-6 | Yes | No |
| H5 | 8 | Independent denial must use the actual principal reason | 1002.9 | § 1002.9(b)(2); comments 9(a)(1)-3 and -4 | Yes | No |
| H5 | 9 | Cure and workflow must not approve closure on defective email | 1002.9 | Direct application of § 1002.9(c) | Yes | No |

## Teaching-aid and leakage check

- [x] No exact held-out H1, H2, H3, or H5 question is included as a candidate answer.
- [x] No private required-item checklist or critical-error guard is included.
- [x] The casebook contains different-fact worked examples in the same issue
  family. This is the named treatment, not hidden leakage.
- [x] Rules, casebook, and playbook are labeled teaching aids, not authority.
- [x] Within a dose, every aid arm receives the same official authority.
- [x] Clean and oracle each contain every mapped authority unit.
- [x] The evaluator receives no legal rule absent from candidate authority.

## Gate

**Pass.** All `32/32` scored items independently map to candidate-visible
authority in both clean and oracle. No evaluator-only legal source is needed.
