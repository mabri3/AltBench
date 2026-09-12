# Final Focused Independent Source Rereview — Version 3

Status: **PASS — legal-material gate satisfied for preflight and freeze**

Reviewer: independent Codex legal-material reviewer

Review date: 2026-08-22

## Review method

I used these prior independent records as the review baseline:

- `validation/independent-issue-map-v1.md`;
- `validation/independent-source-review-v1.md`; and
- `validation/independent-source-rereview-v2.md`.

I reviewed `candidate/authority-map-v3.json`,
`candidate/packet-index-v3.json`, `private/required-items-v3.json`,
`private/source-coverage-v3.json`, `private/oracle-selections-v3.json`, every
file and index under `oracle-v3/`, the rendered `source-coverage-v1.md`, and
the unchanged complete candidate packets.

This is a source-only package. The public brief forbids authored rules,
casebook examples, and playbooks. Those artifact types are not part of this
gate.

## Final correction findings

| Required check | Evidence | Result |
|---|---|---|
| Complete operative authority | `A3-FC13-ADDRESS-LIST` now contains the complete qualifying-address rule and all three alternatives. `A3-FC13-INDIRECT-DUTIES` includes the agency-notice trigger and all paragraph (b)(1) duties. `A3-FC17-ALERT-NOTICE` and `A3-FC17-USER-LIMIT` contain complete extended-alert provisions. `A3-CX17-REGB-CONTENT` contains the complete written-notice list and both reasons alternatives. None ends before its operative condition. | **Pass** |
| Atomic question-specific units | The repaired address and Regulation B units are complete, tightly coupled alternative lists used to resolve one question-specific classification or content decision. The FC-17 user limit is one complete trigger-condition rule. The FC-13 indirect duties are one tightly coupled statutory duty list. Distinct FC-18 transfer categories, FC-13 content elements and timing branches, and FCRA score fields remain separately addressable where their independent application matters. | **Pass** |
| FC13-07 narrowed | FC13-07 maps only the insufficient-information ground and the complete five-business-day notice timing and contents. The repeat-dispute and paragraph (b) exception branches are absent from version-3 authority, oracle selection, packet-unit list, and scored coverage. | **Pass** |
| FC13 indirect route | FC13-08 and FC13-G2 map to the complete section 623(b)(1) trigger-and-duty unit and the section 623(b)(2) deadline. The specified direct route remains visible, so the CRA route is not presented as the only option. | **Pass** |
| FC17-05 role separation | FC17-05 scores the statutory block on extension until designated-method or in-person contact and confirmation occur. It expressly labels recording evidence as a recommended control, not a statutory recordkeeping duty. | **Pass** |
| CX17-03 source boundary | CX17-03 now states that generic qualifying-score failure is insufficient, requires the creditor's actual specific principal reason under a compliant method, identifies the unresolved notice-design task, and forbids automatic copying of FCRA key factors. It does not convert bureau key factors into ECOA reasons. | **Pass** |
| Defined item and guard universe | All 30 items and 11 guards contain text and exact authority-unit mappings in `private/required-items-v3.json`. `private/source-coverage-v3.json` and `source-coverage-v1.md` match that universe. | **Pass** |
| Exact authority and oracle text | Every authority quote equals its clean-source line range. Every version-3 oracle excerpt equals its selected clean-source span and matches its recorded hash. Every item and guard has oracle coverage. | **Pass** |
| Former clipped spans | The FC-13 frivolous-notice contents run through clean line 196. The Regulation B reasons alternative is preserved through clean line 48 inside the complete version-3 content unit. | **Pass** |
| Question readiness | The user-approved CX-17 fact states that only the lower score and report were used. FC-17 correctly cites section 605A(h)(2). No path-changing fact remains. | **Pass** |
| Candidate packet completeness | The four candidate packets still reproduce only the complete selected clean official sections with neutral source headings. They remain below the provider character limit. | **Pass** |
| Packet budgets | `PK3-FC17-ALERT` and `PK3-CX17-FCRA` carry the frozen complete-section override. Other indexed packets fit the default limit. The protocol and rendered coverage state the same bounded override. | **Pass** |
| Candidate/private separation | No required-item ID, guard ID, guard text, oracle metadata, evaluator checklist, authored answer, or prior answer appears in the candidate packets. | **Pass** |
| Scope calibration | The public brief and coverage record identify the September 2018 FCRA compilation, the supplied-source boundary, and the absence of any complete-law claim. | **Pass** |

## Matter-level conclusion

### FC-18

The package covers the section 605B notice, post-notice sale, transfer,
collection-placement and collection rules, all three frozen transfer
categories, and the exact section 623(a)(6)(A) reasonable-procedures duty. The
guard no longer imports the separate direct-consumer trigger.

### FC-13

The package covers the current non-qualifying chat, the specified-address and
fallback rule, later direct-notice content, investigation, result, timing,
correction, the question-material insufficient-information notice path, and
the separate CRA-notice route. Immaterial repeat and excluded-subject branches
are not scored.

### FC-17

The package states the complete extended-alert contact-and-confirmation
condition and cleanly separates the legal condition from the recommended
record control.

### CX-17

The package keeps Regulation B reasons independent from FCRA score fields. It
identifies the lower used score and report under the clarified facts, preserves
all FCRA score, agency, and rights content, and treats the exact ECOA reason as
a notice-design problem that the supplied facts do not answer by themselves.

## Quality decision

For this source-only scope:

- source fidelity: **2/2**;
- question and branch coverage: **2/2**;
- role separation: **2/2**;
- held-out separation: **2/2**; and
- calibration: **2/2**.

Authored rule, casebook, and playbook scores are not applicable because the
frozen brief prohibits those artifacts.

## Decision

**Pass.** All material source-preprocessing gates are satisfied. The main agent
may proceed to the no-call experiment preflight and freeze. This review does
not itself verify model configuration, runner schemas, call counts, or later
answer quality. Those remain separate experiment gates.
