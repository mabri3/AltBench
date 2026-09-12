# Independent Question-to-Issue Map — Public Materials Only

Status: **complete before private-control review**

Review date: 2026-08-22

## Review boundary

I made this issue map from the frozen public questions, public build brief,
complete clean selected sections, public authority map, public packet index,
and assembled clean question packets. I did not open `private/` or `oracle/`
before completing this file.

The source set is a September 2018 FCRA compilation plus the supplied
Regulation B and Regulation V text. This map does not use memory to fill a
source gap.

## FC-18 — Identity-theft block and debt sale

### Decision and controlling facts

The company must decide whether it can make an ordinary post-notice sale,
transfer for consideration, or collection placement of the identified debt.
The fixed facts establish receipt of a section 605B notice, an effective block,
prior furnishing, and the absence of every transfer category stated in section
615(f)(3).

### Independent issue inventory

1. The section 605B notification must concern the same debt and must include
   the effective date of the block. Source need: 15 U.S.C. § 1681c-2(b).
2. After that notice, no person may sell the debt, transfer it for
   consideration, or place it for collection. The ban also applies to persons
   collecting it after notice. Source need: 15 U.S.C. § 1681m(f)(1)-(2).
3. Each statutory transfer category is an independent exception: required
   repurchase; securitization or portfolio pledge; and a merger, acquisition,
   purchase-and-assumption transaction, or substantially-all-assets transfer.
   Source need: 15 U.S.C. § 1681m(f)(3)(A)-(C).
4. Because the notice came from a consumer reporting agency under section
   605B, the furnisher needs reasonable procedures that prevent refurnishing
   the blocked information. Source need: 15 U.S.C. § 1681s-2(a)(6)(A).
5. The separate consumer-to-furnisher identity-theft-report rule applies only
   when the consumer submits the report at the furnisher's specified address.
   That trigger is not a frozen fact. It must not be stated as the basis for the
   current refurnishing duty. Source need: 15 U.S.C. § 1681s-2(a)(6)(B).
6. The product answer must separate legal duties from recommended controls.
   A hold on sale, collection placement, active collection, and refurnishing is
   a supported way to implement the quoted prohibitions, but the source does
   not prescribe a particular system design.

### Result-changing facts

- A declined or rescinded block would change the stated premise. The public
  facts expressly exclude it. Section 605B(c) governs the consumer reporting
  agency's rescission decision; it is not a transfer exception for the owner.
- A transaction within section 615(f)(3) would change the transfer answer. The
  public facts expressly exclude all listed categories.
- A consumer report sent directly to the furnisher at its specified address
  would add section 623(a)(6)(B); it is not stated here.

### Public-artifact observations

- `A-FC18-EXCEPTIONS` combines three independently applicable statutory
  exceptions. It is not atomic under the stated artifact contract.
- `A-FC18-BLOCK-RESCISSION` combines three rescission grounds, a notice rule,
  and an evidentiary rule. Most of this material does not answer the owner's
  frozen transfer decision.
- `A-FC18-REFURNISH` combines the applicable CRA-notice procedure with a
  separate consumer-direct-report trigger that is not established by the
  frozen facts.
- The assembled packet contains the complete selected sections and does not
  add candidate-authored legal teaching.

## FC-13 — Direct dispute received in support chat

### Decision and controlling facts

The company must decide whether the current support chat triggers the mandatory
direct-dispute investigation. The dispute concerns the consumer's payment
status, but the consumer did not send it to a specified direct-dispute address
and did not supply supporting material. No consumer reporting agency has sent
an indirect dispute.

### Independent issue inventory

1. A dispute about a furnished 30-day delinquency is within the covered
   performance/current-payment-status subject matter. Source need: 12 C.F.R.
   § 1022.43(a)(3).
2. The mandatory direct-dispute investigation applies only when the consumer
   submits the notice to an address described in section 1022.43(c). Because
   the furnisher supplied a separate specified address, the any-business-address
   fallback in paragraph (c)(3) is unavailable. Source need: 12 C.F.R.
   § 1022.43(c)(1)-(3).
3. A qualifying notice must identify the account, identify the specific
   disputed information and basis, and include all supporting documentation or
   other information reasonably required to substantiate the basis. The source
   does not say that a document is always required. Source need: 12 C.F.R.
   § 1022.43(d).
4. If a notice later satisfies paragraphs (c) and (d), the furnisher must make
   a reasonable investigation, review all relevant consumer information,
   report results within the incorporated section 611(a)(1) period, and send
   necessary corrections promptly to each consumer reporting agency that got
   the inaccurate information. Source need: 12 C.F.R. § 1022.43(e) and 15
   U.S.C. § 1681i(a)(1)(A)-(C).
5. If the furnisher reasonably determines that a later qualifying direct
   dispute is frivolous or irrelevant, it may decline investigation only on a
   listed basis. It must send the determination within five business days and
   state the reason and information needed. Source need: 12 C.F.R.
   § 1022.43(f)(1)-(3).
6. Support may explain the specified direct-dispute route. The sources do not
   support saying that the consumer must use a consumer reporting agency. A
   later CRA notice would create a different indirect-dispute path. Source
   need: 15 U.S.C. §§ 1681i(a)(2) and 1681s-2(b).
7. The phrase “required to investigate only if” states the mandatory minimum.
   It does not create a statutory prohibition on voluntary internal routing or
   review. Product handling beyond the stated minimum must be labeled as a
   recommendation.

### Result-changing facts

- Receipt at a paragraph (c) address would open the direct-dispute path.
- The amount of supporting information reasonably required under paragraph
  (d)(3) could affect whether a later notice is complete or reasonably found
  frivolous or irrelevant.
- Receipt of a CRA notice under section 611(a)(2) would open the distinct
  section 623(b) investigation, reporting, correction, deletion, or blocking
  path.

### Public-artifact observations

- `A-FC13-SCOPE` combines four distinct subject-matter branches. Only paragraph
  (a)(3) is needed for this frozen delinquency dispute.
- `A-FC13-EXCEPTIONS` combines seven independent exception branches, none of
  which the frozen facts suggest. It is source-first overproduction and is not
  atomic.
- `A-FC13-ADDRESS` combines three alternative address routes. All are needed
  to explain why the business-address fallback does not apply, but they remain
  distinct branches and should be separately addressable.
- `A-FC13-FRIVOLOUS` combines three grounds, one limiting proviso, notice
  timing and method, and notice contents. It is not atomic.
- `A-FC13-TIMING` combines the base 30-day period, the 15-day extension, and a
  limitation on that extension. These are distinct operative branches.
- The public authority map has no unit for the future indirect-dispute duties
  in section 623(b), although the complete section appears in the packet.

## FC-17 — Extended fraud alert and wrong-number SMS

### Decision and controlling facts

The lender must decide whether a one-time SMS code sent to a number other than
the consumer-designated number or method allows it to establish new credit.
The extended alert is valid and no in-person or designated-method contact has
occurred.

### Independent issue inventory

1. An extended alert supplies a telephone number or other reasonable contact
   method designated by the consumer. Source need: 15 U.S.C.
   § 1681c-1(h)(2)(A)(ii).
2. A prospective user may not establish the new credit unless it contacts the
   consumer in person or through that designated method and confirms that the
   application is not the result of identity theft. Source need: 15 U.S.C.
   § 1681c-1(h)(2)(B).
3. A code to a different number does not satisfy that specified contact path.
   The reasonable-steps alternative for initial and active-duty alerts in
   section 605A(h)(1)(B)(ii) must not be imported into the extended-alert
   rule.
4. The section requires contact and confirmation before the extension. It does
   not prescribe a particular authentication technology. Any further
   authentication control is a product recommendation, not quoted law.

### Result-changing facts

- In-person contact or use of the designated method, followed by confirmation,
  would satisfy the stated pre-extension condition.
- An initial or active-duty alert would invoke a different verification rule.
- A request outside the listed credit actions could change the trigger.

### Public-artifact observations

- `A-FC17-EXTENDED` contains the tightly linked alert content and user
  limitation. It could be split into notification and pre-extension-condition
  units for exact proposition mapping, but it does not combine independent
  exceptions.
- `question-readiness-v1.md` calls this “section 605A(b).” Subsection (b)
  governs creation of extended alerts. The user limitation at issue is section
  605A(h)(2), codified within 15 U.S.C. § 1681c-1.
- The 4,483-word assembled packet is the complete selected section and exceeds
  the skill's default 4,000-word packet control. The public brief does not state
  an approved numeric budget change. The handoff's complete-section direction,
  if treated as an explicit override, should be recorded in the experiment
  protocol before use.

## CX-17 — Two bureau scores used in one decision

### Decision and controlling facts

The creditor must state the separate Regulation B and FCRA notice content for
a completed consumer-credit application. A fixed policy selected the lower of
two bureau scores and compared only that score to the denial threshold. The
lower score caused the denial. No non-score factor or manual review affected
the decision.

### Independent issue inventory

1. Regulation B requires notice within 30 days after receipt of the completed
   application. The written adverse-action notice must state the action,
   creditor identity, ECOA statement, administering agency, and either the
   specific reasons or the stated right and process to request them. Source
   need: 12 C.F.R. § 1002.9(a)(1)(i), (a)(2), and (b)(1).
2. Regulation B reasons must be specific principal reasons. Generic internal
   standards or failure to achieve a qualifying score are insufficient. They
   must accurately describe factors actually considered or scored, and an
   automatic-denial factor must be disclosed. Source need: 12 C.F.R.
   § 1002.9(b)(2) and comments 9(b)(2)-1, -2, -4, and -8.
3. On the frozen facts, the operative denial condition is the lower bureau
   score's failure of the fixed threshold. The notice must describe the actual
   principal reason rather than replace it with the bureau score's key factors.
   The clean source supports the separation rule but does not supply mandatory
   model wording for this exact two-score design.
4. FCRA section 615(a) requires adverse-action notice when the action was based
   in whole or in part on consumer-report information. It requires the
   numerical credit score used and the section 609(f)(1)(B)-(E) information:
   score range, up to four ordered adverse key factors, score date, and score
   provider. If report inquiries are a key factor, they must be included even
   if this produces a fifth factor. Source need: 15 U.S.C. §§ 1681m(a)(1)-(2)
   and 1681g(f)(1)(B)-(E), (f)(2)(B), and (f)(9).
5. FCRA also requires the name, address, and telephone number (including the
   toll-free number for a nationwide agency) of the consumer reporting agency
   that furnished the report; the no-decision statement; and the free-report,
   60-day, and dispute-right notices. Source need: 15 U.S.C.
   § 1681m(a)(3)-(4).
6. The FCRA credit-score fields and key factors do not satisfy the separate
   ECOA reason requirement. Source need: comment 9(b)(2)-9.
7. The source supports disclosure of a score “used” in the adverse action. The
   frozen facts expressly say that only the lower score was compared to the
   threshold and caused denial. It therefore supports the lower score and its
   related fields as the score disclosure. The higher score and its key factors
   should not be presented as causal merely because they were obtained.
8. There is a possible fact-description tension: the policy had to compare the
   two scores to identify the lower score, while the facts say the higher score
   did not affect the decision “after the lower score was identified.” If the
   experiment expects a categorical conclusion about whether the higher report
   was used in whole or in part, the frozen wording should state that it was not
   used in taking the adverse action. The current text is enough to identify the
   score that caused denial, but less clear for whether both bureau contact
   blocks are required.

### Result-changing facts

- If both scores or both reports affected the adverse action, the FCRA
  disclosure analysis could change.
- If an underlying bureau key factor was independently used in underwriting,
  it could also be an ECOA principal reason. The facts exclude that path.
- If a non-score factor or manual review caused or contributed to denial, the
  actual Regulation B reasons would change.
- If inquiries are a key factor for the disclosed score, the fifth-factor rule
  changes the maximum count.

### Public-artifact observations

- `A-CX17-TIMING-CONTENT` combines a timing branch, the basic adverse-action
  content list, the immediate-reasons option, and the later-reasons option. It
  is not atomic.
- `A-CX17-ACTUAL-FACTORS` combines four separate commentary propositions.
- `A-CX17-SCORE-FIELDS` combines the score-content list, the credit-score
  definition and exclusions, and the key-factor definition. It is not atomic.
- `A-CX17-FCRA-NOTICE` combines the trigger and several independently scored
  content fields. A tightly coupled content list can be one unit, but the
  trigger should be separate for exact proposition review.
- `PK-CX17-FCRA` is 6,886 words, above the default 4,000-word packet control.
  The assembled CX-17 packet is 10,652 words. Complete-source use can be an
  experiment choice, but the protocol must record that context-budget override.
- The clean source set does not include a separate current rule or official
  interpretation that resolves every possible multiple-score or multiple-report
  fact pattern. The answer must stay tied to the frozen “lower score alone
  caused denial” facts and state uncertainty about the second bureau contact
  block if the facts do not expressly exclude use of the higher report.

## Pre-private conclusion

The selected clean sections contain the principal operative text needed for
all four frozen decisions. The assembled packets reproduce complete selected
sections. The public authority map, however, has several compound units and
does not satisfy the stated atomic-unit requirement. FC-13 lacks a selected
unit for the future indirect-dispute path, FC-17 has a subsection citation
error in readiness text, and CX-17 has a narrow fact ambiguity about the role
of the higher report. These are review findings before comparison with any
private expected-answer controls.
