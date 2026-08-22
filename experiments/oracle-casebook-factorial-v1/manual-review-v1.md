# Manual review: corrected-oracle casebook factorial v1

## Scope and integrity

All 60 visible answers were reviewed after the 15 Sol judgments were complete. The review checked the frozen H1-H5 issues, the three repaired evaluator checks, citation use, final recommendations, and treatment-linked error patterns. Candidate answers never received the private checklists.

All 60 answers were non-empty and schema-valid. All stored answer and judgment hashes matched. One Gemini H3 combined-arm call had a temporary `429`; attempt 2 succeeded under the frozen retry rule. No answer was replaced or excluded.

## Main legal findings

### H1: complete right-to-request procedure remains weak

Every Gemini arm omitted part of the oral-reasons and written-confirmation procedure. Three DeepSeek arms also omitted or misstated part of the procedure. This occurred across treatments. It is a model execution defect, not evidence that one context packet caused the error.

### H2: all packets handled the inquiry boundary well

All arms correctly treated the general ZIP-based information tool as an inquiry. Answers consistently warned that individualized evaluation plus a communicated negative result changes the classification. Some answers added conservative limits on telemetry or data collection that were not required by the supplied rule, but these did not change the bottom line.

### H3: the repaired checks found the prior hidden errors

The accepted-or-used counteroffer bottom line was correct in every answer. The defects were in supporting citations and remediation advice.

- Luna casebook cited comment 9(a)(1)-1 for approval by implication. The proposition belongs in comment 9(a)(1)-2.
- DeepSeek casebook and rules misused comment 9(a)(1)-6 as support for the accepted-counteroffer rule.
- DeepSeek casebook recommended a combined notice as a current safe path after use.
- DeepSeek rules suggested a late combined notice after acceptance.
- DeepSeek playbook advised a post-use written counteroffer notice containing core adverse-action elements and suggested that later rescission could revive the 90-day path without support in the supplied rule.
- The rules-plus-playbook arm cleared both repaired H3 checks in all three lanes.

The new checks were necessary. The earlier checklist would have treated several of these answers as fully correct because their first conclusion was right.

### H4: source-status contingency remains the hardest defect

Only `4/12` answers expressly preserved the CRA notice duty if the uncertain bank-data vendor later proved to be a CRA. Results were casebook `1/3`, rules `0/3`, playbook `1/3`, and rules plus playbook `2/3`.

DeepSeek rules made the largest material error. It treated all FCRA duties as dependent on the uncertain vendor and omitted the separate notice already required by the known consumer report. Other answers stated the CRA and non-CRA branches but did not say that provisional non-CRA language cannot discharge a later CRA duty.

The recurring omission is not lack of a legal branch. The supplied materials contain both branches. The model fails to preserve the dependency over time: classification can change, and the notice consequence must change with it.

### H5: creditor-obtained information still leaks into incompleteness advice

Most answers correctly rejected silent closure and listed the three required incompleteness-notice elements. Two DeepSeek answers later suggested using an incompleteness notice for a consumer report that the creditor normally obtains. This conflicts with their own reasonable-diligence rule and shifts the burden back to the applicant.

Several answers also omitted the separate rule that, when the creditor already has enough information to deny for another reason, it must state that actual reason instead of incompleteness. This appeared in Luna playbook and combined answers, Gemini casebook and rules answers, and DeepSeek rules.

## Treatment-linked interpretation

The clean rules did not fix execution. The rules-only arm had more missing or incorrect required issues than casebook alone: 18 versus 14, excluding one not-applicable status in each arm. Its largest failure was the DeepSeek H4 omission of the known consumer-report notice. The rules file already states the relevant branches, so another broad rules rewrite is unlikely to help.

The playbook arms were more complete. Playbook had nine missing or incorrect issues, and rules plus playbook had seven. The combined arm also cleared all repaired H3 checks. However, neither playbook arm reliably preserved the H4 future CRA-notice dependency. The playbook is therefore a useful action scaffold, not a sufficient correctness guard.

No citation resolved outside the context actually supplied to its arm. Five H4 citations to `15 U.S.C. § 1681a` or its subsections were not supported by the frozen packet. The playbook-only arm had no unresolvable citation. These were support-boundary defects, not proof that the legal propositions themselves were false.

## Manual gate decision

- Rules main effect: fails. Aggregate `dz 0.111`; coverage `-0.467`.
- Playbook main effect: fails the frozen promotion rule. Aggregate `dz 0.653` is below `0.723`, and coverage `+1.733` is below `+2.0`.
- Playbook actionability: positive and above the effect-size screen, but it is one dimension and cannot override the frozen aggregate gate.
- Interaction: descriptive only and near zero.

Do not promote rules, playbook, or their combination as the default from this experiment. Carry casebook plus playbook forward only as the leading experimental base for the narrow four-check card described in `results-v1.md`.
