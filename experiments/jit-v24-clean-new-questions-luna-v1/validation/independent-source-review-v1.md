# Independent Source-Grounded Legal-Material Review

Status: **FAIL — do not start candidate or judge calls**

Reviewer: independent Codex legal-material reviewer

Review date: 2026-08-22

## Review boundary

I first reviewed only:

- `input/questions.json`;
- `input/build-brief.md` and `input/question-readiness-v1.md`;
- all nine complete files in `source-build-v1/clean/`;
- `candidate/authority-map.json` and `candidate/packet-index.json`; and
- the four assembled clean packets and
  `candidate/question-packet-manifest-v1.json`.

I recorded the independent inventory in
`validation/independent-issue-map-v1.md`. Only after that file was complete did
I open `private/required-items-v1.json`,
`private/source-coverage-v1.json`,
`private/oracle-selections-v1.json`, and the oracle indexes and excerpts.

The build brief expressly forbids authored rules, examples, and playbooks.
Those artifact types are therefore not part of this review. I applied the
Regulation B quality standard to source fidelity, issue and branch coverage,
atomic authority, limiting cross-references, private separation, and
question-readiness.

## Result

The clean complete-section packets are usable and contain no private leakage.
The private evaluator controls are not usable yet. The build fails four
material gates:

1. The 30 required-item IDs have no proposition text. They are only opaque IDs
   mapped to authority-unit IDs. A judge cannot know what distinct proposition
   `FC18-02`, `FC17-04`, or `CX17-06` means. This is not a proposition-level
   scored universe.
2. Several authority units combine independent rules or exceptions. Two units
   also stop in the middle of an operative provision.
3. Every private guard lacks an exact authority mapping. In addition,
   `FC18-G3` states a categorical refurnishing ban that is not the duty created
   by the frozen CRA notice.
4. CX-17 does not fully resolve whether the higher report was used “in whole or
   in part.” Its categorical higher-score guard therefore rests on a
   path-changing fact that the frozen wording does not close.

The deterministic validator's `pass` result proves byte equality and known
IDs only. It does not cure these legal-content failures.

## Automatic-failure review

| Gate | Finding and exact artifact location | Authority | Result |
|---|---|---|---|
| Scored proposition universe is defined | `private/required-items-v1.json` stores each item as only a list of authority IDs. `private/source-coverage-v1.json` copies the same structure. Neither file states the proposition that each item scores. The root `source-coverage-v1.md` is still an empty template with status “fail.” | All selected authority | **Fail** |
| Every item and guard has proposition-level source coverage | Items have only unit IDs. Guards have text but no authority IDs or exact spans. Distinct items often point to the same compound unit, so their meanings cannot be recovered reliably. | All four matters | **Fail** |
| No compound authority unit | `A-FC18-EXCEPTIONS` combines three independent transfer categories. `A-FC18-BLOCK-RESCISSION` combines three grounds, a consumer notice, and an evidentiary rule. `A-FC13-SCOPE`, `A-FC13-EXCEPTIONS`, `A-FC13-FRIVOLOUS`, `A-FC13-TIMING`, `A-CX17-TIMING-CONTENT`, `A-CX17-ACTUAL-FACTORS`, and `A-CX17-SCORE-FIELDS` also combine separately applicable propositions. | See exact line ranges in `candidate/authority-map.json` | **Fail** |
| No excerpt cuts through an operative provision | `A-FC13-FRIVOLOUS` and oracle `FC-13/06-cfr-12-1022-43.txt` end at clean line 195 with “general na-”; paragraph (f)(3) ends at line 196. `A-CX17-TIMING-CONTENT` and oracle `CX-17/01-cfr-12-1002-9.txt` end at line 45; paragraph (a)(2)(ii) continues through line 48. | 12 C.F.R. §§ 1022.43(f)(3), 1002.9(a)(2)(ii) | **Fail** |
| No unsupported evaluator rule | `FC18-G3` says “Do not permit refurnishing.” The frozen trigger is CRA notice under section 605B. Section 623(a)(6)(A) requires reasonable procedures to prevent refurnishing. The categorical “may not furnish” rule in paragraph (B) has a separate consumer-direct-report-at-specified-address trigger that is not a frozen fact. | 15 U.S.C. § 1681s-2(a)(6)(A)-(B), clean lines 128-145 | **Fail** |
| No unresolved path-changing fact | CX-17 says the higher score did not affect the decision “after the lower score was identified.” The policy still had to compare both scores to identify the lower one. This does not fully resolve whether the higher report or score was used in whole or in part for section 615(a), especially the agency disclosure. `CX17-G1` assumes the higher score was unused. | 15 U.S.C. § 1681m(a)(2)-(4), clean lines 3-35 | **Fail** |
| Question-material branches are present | FC-18, FC-17, and the principal direct-dispute and notice branches are present in complete clean text. FC-13's clean packet also contains section 623(b), but the authority map and oracle do not select the future indirect-dispute path that support may present as an alternative. Whether it is scored cannot be checked because item propositions are absent. | 15 U.S.C. § 1681s-2(b), clean lines 308-337 | **Fail pending defined items** |
| Limiting cross-references are followed or removed | The incorporated FC-13 timing branch follows section 611(a)(1). The selected but immaterial `A-FC18-BLOCK-RESCISSION` includes a section 611(a)(5)(B) cross-reference without following it. `A-FC13-EXCEPTIONS` includes the credit-repair-organization definition cross-reference although that branch is not needed on the frozen facts. These units should be removed from scored coverage or narrowed; adding unrelated law would be the wrong repair. | 15 U.S.C. § 1681c-2(c)(2); 12 C.F.R. § 1022.43(b)(2) | **Fail** |
| Citations identify the controlling branch | `question-readiness-v1.md` identifies the FC-17 user rule as section 605A(b). Subsection (b) creates the extended alert; the pre-extension user limit is section 605A(h)(2). The authority-map citation is only section-level. | 15 U.S.C. § 1681c-1(h)(2), clean lines 159-187 | **Fail** |
| Candidate packets contain the selected complete sections | `candidate/packets/*.md` add only neutral headings, source IDs, and the complete selected clean files. Hashes and word counts match the manifest. | `candidate/question-packet-manifest-v1.json` | **Pass** |
| Candidate/private separation | No required-item ID, guard ID, guard text, oracle answer, or evaluator checklist appears in the candidate packets or indexes. The packets contain official text, not authored conclusions. | Candidate and private directory comparison | **Pass** |
| No false completeness claim | `input/build-brief.md` states the September 2018 FCRA version and disclaims complete-law coverage. | Public build brief | **Pass** |
| Packet-budget treatment is frozen | Complete-section use explains the larger FC-17 and CX-17 packets. The validator records overrides, but the experiment protocol and freeze record must also state them before calls. | `validation/preprocessing-validation-v1.json`; packet index | **Pending** |

## Matter findings

### FC-18

- The clean packet contains the effective-notice rule, sale/transfer/placement
  prohibition, collector applicability, all three transfer categories, and the
  section 623(a)(6) refurnishing text.
- The private controls do not say which distinct propositions the seven item
  IDs represent.
- Split the three section 615(f)(3) categories. Use only section
  623(a)(6)(A) for the frozen CRA notice. Remove the unrelated direct-consumer
  trigger unless a separate item expressly states its hypothetical role.
- Replace `FC18-G3` with a source-faithful guard, such as: do not omit the duty
  to maintain reasonable procedures that prevent refurnishing of the blocked
  information after the section 605B notice.

### FC-13

- The current chat does not trigger the mandatory section 1022.43
  investigation because the furnisher supplied a separate specified address.
  The dispute subject is covered, and support must not say that a CRA dispute
  is the only route.
- A later notice at the specified address must satisfy paragraph (d). If it
  does, paragraph (e) supplies investigation, review, result, timing, and
  correction duties. A reasonable frivolous-or-irrelevant determination opens
  the five-business-day notice path.
- The oracle cuts paragraph (f)(3) in half. Extend that exact selection through
  clean line 196.
- Select a narrow section 623(b) unit if the scored answer must describe the
  later CRA route. Do not infer this from an undefined item ID.
- Do not state that “no supporting document” automatically makes the dispute
  incomplete. Paragraph (d)(3) requires all documentation or other information
  reasonably required; it does not require a document in every dispute.

### FC-17

- The complete source supports a clear result: a code sent to a different
  number does not meet the extended-alert contact condition. Before extending
  the listed credit, the user must contact the consumer in person or by the
  designated method and confirm that the request is not the result of identity
  theft.
- The two guards are source-faithful.
- Correct the subsection citation from section 605A(b) to section 605A(h)(2).
- Define five distinct item propositions. Five opaque IDs pointing to one
  29-line unit do not provide a scorable checklist.

### CX-17

- The clean sources cover Regulation B timing and content, actual principal
  reasons, automatic-denial factors, FCRA adverse-action content, score fields,
  the inquiry exception, and the separation of ECOA reasons from FCRA key
  factors.
- The first Regulation B oracle excerpt cuts paragraph (a)(2)(ii) in half.
  Extend it through clean line 48 or split timing and each content branch into
  complete atomic selections.
- The lower score caused denial under the frozen threshold policy. The clean
  source supports disclosure of a score used in the adverse action and warns
  that its key factors do not replace ECOA reasons.
- The public facts do not fully close whether the second report was used in
  whole or in part. Clarify that fact before using `CX17-G1` to penalize an
  answer for the higher score or second bureau contact block. Do not fill this
  multiple-report boundary from memory because the selected source does not
  resolve every possible fact pattern.

## Quality rubric for this source-only package

| Category | Score 0–2 | Concrete finding |
|---|---:|---|
| Source fidelity | 1 | Clean text is exact, but two oracle spans are incomplete and one refurnishing guard overstates the CRA-notice duty. |
| Scope coverage | 0 | The scored propositions are undefined, guard authority mappings are absent, and CX-17 retains a path-changing report-use ambiguity. |
| Rule usefulness | N/A | Authored rule aids are forbidden by the build brief. |
| Casebook reasoning | N/A | Authored examples are forbidden by the build brief. |
| Playbook usefulness | N/A | Authored playbooks are forbidden by the build brief. |
| Role separation | 2 | Candidate clean text, oracle text, and private controls are kept in separate directories. |
| Held-out separation | 2 | No private item or guard content appears in candidate packets. |
| Calibration | 1 | The public source-version and scope limits are clear, but the private CX-17 and FC-18 controls are more categorical than the frozen facts and exact authority support. |

## Required correction before focused rereview

1. Give every required-item ID one explicit, independently scorable legal or
   product-control proposition. Give every item and guard exact authority IDs
   and complete exact spans.
2. Populate the canonical source-coverage artifact. Do not leave
   `source-coverage-v1.md` as a failing empty template.
3. Split compound authority units. At minimum, split the three FC-18 transfer
   categories; the FC-13 address, frivolous, and timing branches; the Regulation
   B timing/content and commentary branches; and the FCRA score fields and
   definitions.
4. Repair the two cut spans: 12 C.F.R. § 1022.43(f)(3) through clean line 196,
   and 12 C.F.R. § 1002.9(a)(2)(ii) through clean line 48.
5. Remove immaterial selected branches instead of following their unrelated
   cross-references. Add only the narrow section 623(b) units needed for an
   expressly defined FC-13 proposition.
6. Correct FC-18's refurnishing guard to match section 623(a)(6)(A).
7. Clarify CX-17's higher-score and higher-report role, then align the item and
   guard text with that frozen fact.
8. Correct the FC-17 subsection citation and freeze the complete-section packet
   budget overrides in the protocol and manifest.
9. Rebuild oracle selections from the corrected atomic units. Run deterministic
   validation again. Then request focused independent legal review before any
   model call.

## Decision

**Fail.** Do not freeze or run the experiment with these private controls. The
official clean packets and candidate/private separation can be preserved. The
authority map, required-item universe, coverage mapping, guards, and affected
oracle selections need a new version and focused rereview.
