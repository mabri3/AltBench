# Wave 1C isolated legal paths versus combined VALL — Manual Review, Version 1

Status: **complete — fail for promotion**

## Review coverage

The review covered all 12 final candidate answers and all 6 Sol Medium
judgments. It also compared the path analysis, same-law verification,
integration, audit, and revision artifacts for every treatment gain or loss.
The review checked the cited packet text for each material error. No final
answer or judgment was sampled.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Source evidence | Treatment-caused? | Severity |
|---|---|---|---|---|---|---|
| Luna denial | Combined VALL | Correct deadline, Regulation B reasons, FCRA trigger, score block, separation, and controls | Did not expressly require the nationwide CRA toll-free number | 15 U.S.C. § 1681m(a)(3)(A) | No | Limited omission |
| Luna denial | Isolated paths | Added the toll-free-number detail and preserved all seven required items | Reopened the fixed creditor-owned deposit-data fact, invoked unsupplied § 1681m(b)(1), and suggested a misleading additional § 1681m(a) notice | The fixed facts identify the creditor's own deposit-account data; the packet did not supply § 1681m(b)(1) | Yes | Material error |
| Luna counteroffer | Both | Correctly separated Regulation B from the independent FCRA branch and gave a valid Regulation V notice path | Neither answer stated every standard Regulation V notice element in prose | 12 C.F.R. § 1022.73(a)(1)(i)-(ix) | No clear arm effect | Limited omission |
| Luna account | Combined VALL | Correct classification, deadline, FCRA trigger, and no-APR Regulation V result | Incorrectly made actual Regulation B reasons mandatory, omitted the reason-request option, and treated electronic Regulation B delivery as supplied law | 12 C.F.R. § 1002.9(a)(2), (b) | No; treatment repaired it | Material control error |
| Luna account | Isolated paths | Corrected the Regulation B content alternatives and kept the FCRA and Regulation V branches | Permissible purpose remained only a record instruction, not an express legal conclusion that access requires and fits § 1681b(a)(3)(A) | 15 U.S.C. § 1681b(a)(3)(A) | Remaining gap | Limited omission |
| Gemini denial | Both | Correct core notice duties, July 31 deadline, distinct reasons and factors, and combined form | Each answer had a different incomplete record-control list | Supplied playbook and question request | Mixed | Limited omission |
| Gemini counteroffer | Combined VALL | Correctly found FCRA adverse action and a workable § 1022.74(b) route | Omitted the specific-terms exception, full standard notice content, and comparator/path controls; overstated pre-consummation delivery as an FCRA deadline | 12 C.F.R. §§ 1022.73(a), 1022.74(a)(1), (b); 15 U.S.C. § 1681m(a) | Treatment repaired part | Material coverage error |
| Gemini counteroffer | Isolated paths | Repaired the active Regulation V fallback and the comparator/path controls | Integration dropped the verified specific-terms result and full notice content; final answer invented that the counteroffer was timely communicated within 30 days | Fixed facts give no completion or communication date | Yes | Material error and omission |
| Gemini account | Combined VALL | Correct result on all three laws with useful immediate controls | Permissible purpose and complete CRA disclaimer were only partial | 15 U.S.C. §§ 1681b(a)(3)(A), 1681m(a)(3)(B) | No | Limited omission |
| Gemini account | Isolated paths | Preserved the main legal results | Lost the control's direct immediate-dispatch instruction and still did not expressly apply the permissible-purpose branch | Same authority | Yes | Practical loss |

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 25 | Most core classifications and notice triggers survived |
| partial → correct | 4 | Luna denial toll-free number; Luna account FCRA content; two Gemini counteroffer items |
| partial → partial | 7 | Permissible purpose and full standard Regulation V content remained weak |
| not addressed → not addressed | 1 | Gemini counteroffer specific-terms exception |
| correct → partial | 1 | Gemini account immediate operational controls |
| correct → incorrect or missing | 0 | None in the private item status list |

The item list does not capture all harm. Luna denial and Gemini counteroffer
each added a material unsupported proposition while still gaining or
preserving required-item credit.

## Cause trace

### Luna denial

The first unsupported branch appears in the Regulation B path analysis. The
path questioned whether creditor-owned deposit data came from a CRA and added
§ 1681m(b)(1). Same-path verification accepted it. Integration preserved it.
The audit expanded it. The final revision kept it.

The Regulation B packet was not authority-closed. Its configuration included a
section named `Separate FCRA duties` and a mixed-law worked example. Thus, the
Regulation B verifier could treat an FCRA proposition as packet-supported. The
anti-invention instruction did not stop the model from changing a fixed fact.

### Gemini counteroffer

The Regulation V analysis and verification correctly said that
§ 1022.74(a)(1) did not apply. They also supplied the full
§ 1022.73(a)(1)(i)-(ix) content. Integration dropped both points. The audit did
not recover them. The final revision then added an unsupported statement that
the counteroffer had been communicated within 30 days.

This was a join failure. The path found the law, but the integration call did
not preserve it.

### Account permissible purpose

Both models' FCRA path blocks cited the correct account-review authority. The
final answers weakened the result into a direction to verify or preserve the
purpose. They did not directly say that report access requires a permissible
purpose and that the fixed facts fit § 1681b(a)(3)(A).

## Evaluator review

No score or preference inversion was found. The dimension scores generally
track the answer text and supplied authority. The private guards all passed,
but they did not detect the two new unsupported propositions. This shows a
guard-coverage limit: passing the named guards is not the same as passing a
general fixed-fact and source-boundary check.

## Manual gate

**Fail.** The treatment created a material legal error in Luna denial and a
material invented-fact error in Gemini counteroffer. It also lost verified
Regulation V work during integration. These events directly fail the frozen
promotion rule.
