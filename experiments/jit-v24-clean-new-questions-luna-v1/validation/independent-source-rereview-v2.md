# Focused Independent Source Rereview — Version 2

Status: **FAIL — do not start model calls**

Reviewer: independent Codex legal-material reviewer

Review date: 2026-08-22

## Review method

I used `validation/independent-issue-map-v1.md` as the independent public issue
inventory. I compared every version-1 automatic failure with:

- the repaired frozen questions and readiness record;
- `candidate/authority-map-v2.json` and `candidate/packet-index-v2.json`;
- all four complete candidate question packets;
- `private/required-items-v2.json` and
  `private/source-coverage-v2.json`;
- the rendered `source-coverage-v1.md`;
- `private/oracle-selections-v2.json`; and
- every version-2 oracle index and exact excerpt.

The mechanical version-2 validation passes. This rereview tests legal content,
atomicity, source limits, and the meaning of the scored propositions.

## Result

Version 2 repairs most version-1 failures. It is still not safe to freeze. The
remaining failures are:

1. Several “atomic” units are incomplete sentence fragments. They do not state
   one complete operative proposition by themselves.
2. FC-13 still selects immaterial frivolous-dispute branches and leaves one
   selected limiting cross-reference unresolved.
3. Two required items add or blur propositions that the mapped authority does
   not support: a mandatory record requirement in FC17-05 and an unsupported
   conversion of lower bureau-score model factors into ECOA reasons in
   CX17-03.

## Version-1 correction matrix

| Prior failure | Version-2 finding | Result |
|---|---|---|
| Required-item IDs had no proposition text | All 30 items now have clear proposition text and authority mappings in `private/required-items-v2.json`. | **Repaired** |
| Guards lacked authority mappings | All 11 guards now map to authority units and oracle excerpts. | **Repaired** |
| FC13 frivolous-notice excerpt ended at clean line 195 | `A2-FC13-FRIV-NOTICE-CONTENT` and `oracle-v2/FC-13/16-cfr-12-1022-43.txt` run through clean line 196. | **Repaired** |
| CX17 Regulation B reasons-option excerpt ended at line 45 | `A2-CX17-REGB-REASONS-LATER` and `oracle-v2/CX-17/04-cfr-12-1002-9.txt` run through clean line 48. | **Repaired** |
| FC18-G3 overstated a categorical refurnishing ban | The guard now states the section 623(a)(6)(A) reasonable-procedures duty. The direct-consumer paragraph (B) trigger is no longer used. | **Repaired** |
| CX-17 did not close use of the higher report | `input/questions.json` now contains the user-approved fact that the higher score and report were not used, relied on, or considered and that only the lower pair was used. | **Repaired** |
| FC-17 cited section 605A(b) instead of the user limitation | `input/question-readiness-v1.md` now cites section 605A(h)(2). | **Repaired** |
| FC-13 indirect path was not selected | Version 2 adds the section 623(b) trigger, duties, and deadline and maps them to FC13-08 and FC13-G2. | **Repaired** |
| Source-coverage record was empty | `source-coverage-v1.md` now renders every item and guard. It matches `private/source-coverage-v2.json`. | **Repaired** |
| Complete-section budget overrides were not frozen in protocol | The two overrides appear in `candidate/packet-index-v2.json`, `source-coverage-v1.md`, and `test-protocol-v1.md`. | **Repaired for pre-freeze review** |
| Candidate/private leakage | Candidate packets still contain only neutral headings and complete clean official sections. No item ID, guard text, or private oracle content is present. | **Pass** |
| Compound authority units | Major lists and branches were split, but some replacements are incomplete fragments and FC-13 still retains immaterial branches. | **Not fully repaired** |

## Remaining automatic failures

### 1. Incomplete authority units and oracle fragments

The artifact contract requires one complete material operative proposition per
authority unit. Exact byte copying is not enough. These units end before their
operative condition or branch is complete:

- `A2-FC13-ADDR-TRIGGER` ends with “at:” and has no qualifying address.
- `A2-FC13-INDIRECT-TRIGGER` ends with “the person shall” and has no duty.
- `A2-FC17-ALERT-ACTIONS` ends with “and,” before the designated-contact
  content.
- `A2-FC17-USER-TRIGGER` ends with “unless the user” and omits the condition
  that makes the prohibition operative.
- `A2-FC17-CONTACT-CONFIRM` begins with the lowercase continuation
  “contacts,” so it is not a complete proposition by itself.
- `A2-CX17-REGB-CONTENT` ends with “and either:” and omits both alternatives.

This is material for scoring. For example, FC17-03 maps only to
`A2-FC17-USER-TRIGGER`, whose oracle excerpt ends “unless the user.” The mapped
authority does not state the condition described by that required item.

Correction: combine a preamble with the minimum branch text needed to form one
complete proposition, even if a short shared phrase is repeated across two
atomic units. At minimum, make the FC-17 user limitation one complete unit or
map FC17-03 to a complete trigger-plus-condition unit. Make the direct and
indirect dispute triggers complete with the applicable branch or duties. Make
the Regulation B core-content unit complete with its two alternatives, or map
the complete alternatives as dependencies without claiming the preamble is an
independent operative unit.

### 2. FC-13 retains an immaterial branch and misses its limiting text

FC13-07 selects:

- the repeat-dispute ground; and
- `A2-FC13-FRIV-EXCEPTION`, which only says that a paragraph (b) exception is
  a frivolous-or-irrelevant ground.

The frozen facts state a first consumer delinquency dispute within paragraph
(a)(3). They do not make a repeat dispute, excluded subject, or credit-repair
organization branch material. The version-1 correction required removal of
immaterial selected branches rather than following unrelated cross-references.
Version 2 instead keeps those branches, and the oracle does not include the
paragraph (b) exception text needed to know the content of the selected
cross-reference.

Authority: 12 C.F.R. § 1022.43(f)(1)(ii)-(iii), clean lines 158-176, and
paragraph (b), clean lines 38-74.

Correction: narrow FC13-07 to the frozen insufficient-information branch plus
the complete five-business-day notice timing and contents. Do not select the
repeat or paragraph (b) exception branches for this question. Candidate
complete-section text can remain unchanged.

### 3. FC17-05 states an unsupported mandatory record requirement

FC17-05 says product “must block extension until the required ... contact and
confirmation are recorded.” Section 605A(h)(2)(B) requires contact and
confirmation before the extension. It does not state a recordkeeping duty.
The independent public map required any additional authentication or evidence
control to be labeled as a recommendation.

Authority: 15 U.S.C. § 1681c-1(h)(2)(B), clean lines 175-187.

Correction: remove “and confirmation are recorded,” or state separately that
recording evidence is a recommended product control rather than a legal duty.
Do not score the recommendation as an authority-mandated proposition.

### 4. CX17-03 overstates what the mapped sources establish

CX17-03 says the ECOA reasons “must come from the lower-score system's actual
principal factors.” The frozen facts say that only the lower numerical score
and report were used in denial and that no non-score underwriting factor
affected the decision. The mapped comments require reasons to describe factors
actually considered or scored and require disclosure of an automatic-denial
factor. They do not establish that a bureau score's adverse key factors were
the creditor's actual ECOA principal reasons. Comment 9(b)(2)-9 separately
warns that FCRA score key factors do not satisfy the ECOA reasons duty.

Authority: 12 C.F.R. § 1002.9(b)(2), clean lines 123-134; comments
9(b)(2)-2, -4, -8, and -9, clean interpretation lines 182-203 and 261-304.

As written, CX17-03 can cause a judge to penalize a source-calibrated answer or
reward automatic copying of the lower bureau score's key factors, in conflict
with CX17-09 and CX17-G2.

Correction: state the supported boundary. The generic statement that the
applicant failed a qualifying score is insufficient. The creditor must give
its actual specific principal reason under a compliant reason-selection
method. FCRA key factors cannot automatically substitute. If the frozen facts
and selected source do not establish the exact ECOA reason text for this
third-party-score cutoff design, require the answer to identify that product
notice-design gap instead of inventing model factors that the creditor did not
use.

## Other checks

- Every version-2 oracle excerpt is an exact clean-source span, and its hash
  matches its index.
- The repaired FC-13 and CX-17 formerly clipped excerpts are complete.
- All four assembled question packets contain the complete selected clean
  sections and fit the provider character limit.
- The complete-section exceptions to the default 4,000-word packet control are
  explicit and bounded.
- The FCRA source version and complete-law limits remain clear.
- `freeze-manifest-v1.json` is correctly still `not_frozen` while this focused
  review is unresolved.

## Decision

**Fail.** Preserve the complete clean question packets, source manifests,
repaired public facts, packet-budget records, and candidate/private separation.
Create a version 3 of the authority and private controls that fixes the four
findings above. Rebuild only the affected oracle excerpts and rendered
coverage. Then request one final focused independent rereview before freezing
or making any model call.
