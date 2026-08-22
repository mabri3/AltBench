# Corrected-Oracle Direct-Audit Aid Screen, Version 1 — Manual Review

Status: complete. I read all `15` D0 drafts, all `75` audit answers, and all
`15` blinded judgments. The review used only the frozen sources and private
checks. It did not use web research.

## Overall finding

The aids made many answers shorter and sometimes more complete. They did not
reliably change the model's legal execution. The strongest recurring error was
preserved across every DeepSeek H4 arm. No treatment produced a new repeated
material error across all three model lanes, but every treatment left material
or important secondary defects.

## Arm-level repair record

| Arm | Repaired material content | Preserved material content | Introduced or amplified defects |
|---|---|---|---|
| `S0` | Often converted long D0 drafts into clearer direct answers. Luna H5 correctly treated the missed original 30-day period as an unresolved remediation issue. | Preserved the correct H2 inquiry result and H3 accepted-counteroffer result. Preserved DeepSeek's wrong H4 30-day rule. | Some H1 answers omitted parts of the reasons-request procedure. Some answers added unsupported recordkeeping or broad FCRA statements. |
| `R` | Best aggregate gain. Improved many H1 notice checklists and some H4 issue coverage. It produced the most Sol preferences (`5/15`). | Preserved all central H2 and most H3 rules. It also preserved DeepSeek's material H4 deadline error and most H5 secondary omissions. | Some H3 answers attributed retention duties to § 1002.12 without supplied support. Some H2 safeguards stated that collecting or inviting more data itself changes legal status. |
| `C` | Best repaired-support result with `8` correct and `1` missing. It often improved operational classification and audit-record advice. | Preserved correct H2 and H3 outcomes. It did not repair the H4 core timing defect. | Gemini H3 retained a JSON wrapper in the visible answer. Some answers still omitted the complete H1 reasons-request procedure or exact H4 FCRA branches. |
| `P` | Strongest H5 mean. It often made remediation steps clear and preserved the creditor-obtained-report diligence rule. | Preserved correct H2 and H3 outcomes, but also preserved the H4 error in DeepSeek. | It had the most missing required issues (`14`) and the weakest repaired-support result. DeepSeek H3 added unnecessary FCRA discussion, and some H5 answers omitted secondary timing and other-reason branches. |
| `ALL` | Highest correct required-issue count (`114`) and lowest incorrect count (`7`). It led H1 and improved `10/15` cells over S0. | Preserved correct H2 and most H3 content. It preserved the DeepSeek H4 material error and did not beat rules alone. | More context did not prevent unsupported § 1002.12 claims, incomplete H4 branches, or DeepSeek H5 omissions. DeepSeek H3 added an overbroad statement about later default. |

## Matter findings

### H1 — application, adverse action, and notice content

All arms usually reached the correct classification. The main defects were
procedural. Some Luna answers omitted the general 30-day response deadline or
the contact address in the optional right-to-request-reasons path. Several
Gemini answers grouped consumer-report and numerical-score FCRA duties too
broadly. Several DeepSeek answers omitted the federal agency address or a
record-preservation action. The aids repaired some of these items, but no arm
did so consistently across lanes.

### H2 — inquiry boundary

This was a ceiling case. Every audited answer reached the correct inquiry and
no-notice result, and every required check was correct. Treatment text mainly
added product safeguards. Some safeguards were overbroad: collecting more
information, inviting a formal application, using a prequalification label, or
logging an interaction does not alone decide application status. Actual
procedures and the creditor's response control.

### H3 — accepted counteroffer

All answers reached the correct main result: signing and drawing from the new
credit show acceptance or use, so no later notice is due on the original
request. The internal `declined` label does not control. Smaller defects
included unsupported attribution of audit retention to § 1002.12, unnecessary
FCRA branches, and one `ALL` statement that later default would trigger the
usual adverse-action rules without recognizing the current-default exclusion.
The direct aids did not improve on the already strong S0 mean.

### H4 — unaccepted counteroffer and mixed FCRA sources

This remained the hard case.

- Every DeepSeek arm said that the 90-day notice path applies only after a
  compliant combined notice. That is materially wrong. Section
  1002.9(a)(1)(iv) requires notice no later than 90 days after an unaccepted or
  unused counteroffer. A combined notice avoids a second notice; it does not
  create the rule.
- All Gemini arms omitted the initial 30-day counteroffer notification point,
  the fact that the offer need not remain open for 90 days, and a complete
  non-CRA § 1681m(b)(1) process.
- Luna arms were stronger, but most still omitted the initial 30-day point,
  the no-fixed-offer-duration point, parts of the CRA dispute right, or the
  full non-CRA branch. One answer incorrectly linked the report-dispute right
  itself to the 60-day free-report period.

`R` and `C` raised the H4 mean, mainly by adding issue coverage. They did not
repair the repeated core error.

### H5 — incomplete application

All arms correctly said that the generic email was insufficient and that the
file could not be closed on that basis. Luna answers most clearly recognized
that a late notice does not clearly cure the missed original deadline. Gemini
answers often failed to state this limitation. All DeepSeek arms omitted three
secondary rules: the complete timely-response rule, the express deadline
measured from adverse action, and the actual-principal-reason branch when
enough information supports denial for another reason. One DeepSeek answer
also reversed the 60-day request and 30-day response periods.

## Source and transfer review

The mechanical citation check found only section labels that resolved to the
supplied packet. Manual review found that several resolved labels did not
support the exact claim. The clearest example was use of § 1002.12 to support
specific audit-log or retention claims when that text was not supplied for the
claim. Some FCRA statements also exceeded the supplied summary.

There was no clear, repeated unsupported rule copied from one aid into all
lanes. The more common failure was incomplete or inaccurate use of a rule that
was present in the aid. This is an execution problem, not a missing-packet
problem.

## Manual advancement gate

The manual gate fails for every treatment. No aid reliably repaired the
material DeepSeek H4 error. `ALL` also failed to improve on `R`, despite much
larger input context. The correct action is to keep all arms unpromoted and
stop this screen after one repetition.
