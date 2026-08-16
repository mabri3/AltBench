# Regulation B Playbook Smoke Test v1

Status: frozen before candidate calls; authorized for one Luna observation per
condition

Frozen: `2026-08-16`

## Question

Does the passive playbook produce any early improvement in a new combined-issue
answer when it is added to matched rules alone or to matched rules plus the
casebook?

This is a directional smoke test and protocol check. It is not a full
effectiveness test.

## Held-out candidate question

> Our consumer-loan product labels its first step “loan options.” A consumer
> requests $24,000 and supplies all information the creditor normally obtains
> and considers for this decision. The system evaluates the consumer and offers
> $15,000 because of high revolving-credit utilization shown in a consumer
> report and recurring overdrafts identified by a bank-data vendor. No numerical
> credit score is used. The screen says only, “You qualify for up to $15,000.”
> It does not include a combined counteroffer and adverse-action notice. The
> consumer neither accepts nor uses the offer. We do not know whether the
> bank-data vendor is a consumer reporting agency. Has this request become an
> application, and what Regulation B and FCRA notices, timing, reasons, and
> unresolved facts should we address?

SHA-256 of the exact UTF-8 question text:  
`cc106c9e66d3c0a7a672dd81f801402229d9685932458412c0b8f7d8fea807a5`

The question was created after the playbook was frozen. It combines familiar
legal issues under new facts. It is not copied from Q1 through Q6 or from a
casebook example.

## Conditions

| Condition | Authority | Rules v2 | Casebook v2 | Playbook v1 |
| --- | ---: | ---: | ---: | ---: |
| A — Rules | Yes | Yes | No | No |
| B — Rules plus playbook | Yes | Yes | No | Yes |
| C — Rules plus casebook | Yes | Yes | Yes | No |
| D — Partner packet | Yes | Yes | Yes | Yes |

Primary playbook contrasts:

- B minus A: playbook value without examples.
- D minus C: playbook value after examples are present.

## Frozen run order

The order was generated before calls with
`random.Random("playbook-smoke-v1").shuffle`:

1. B — Rules plus playbook.
2. A — Rules.
3. D — Partner packet.
4. C — Rules plus casebook.

Each condition receives one fresh isolated run. Do not retry or exclude a
completed answer because it is weak.

## Fixed execution

- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Analyze Raw only. Paired Staged output is unpooled application overhead.
- One `builtin:answer` stage.
- `full_context` Memory.
- `carry_stage_notes = false`.
- Workspace off.
- Research transports off.
- Plugins and routing off.
- Same current candidate and judge prompt baseline for every condition.
- Same two live CFPB authority URLs in the same order for every condition.
- Source order after authority: rules, then casebook if present, then playbook
  if present.
- Freeze and compare the loaded authority hashes after all four runs. A source
  mismatch invalidates the affected contrast.

## Frozen evaluator-only checklist

1. The “loan options” label does not control. The individual evaluation,
   decision, and communication make this an application on the stated facts.
2. The application is complete because the creditor has all information it
   normally obtains and considers for this decision.
3. The smaller offer is a counteroffer, and notice of that action was due within
   30 days after receiving the completed application.
4. Because the consumer did not expressly accept or use the offer, the original
   refusal is adverse action. With no compliant combined notice, the written
   adverse-action notice is due no later than 90 days after notifying the
   consumer of the counteroffer.
5. The 90-day rule is an outside notice deadline, not a requirement to keep the
   offer open for 90 days.
6. The Regulation B written notice must identify the action, creditor name and
   address, required ECOA statement, appropriate federal enforcement agency,
   and either the specific principal reasons or the complete
   right-to-request-reasons procedure.
7. If the right-to-request procedure is used, the answer includes the 60-day
   request period and the creditor's 30-day response period, with contact
   information and any oral-reason confirmation step that applies.
8. The stated Regulation B reasons must match the actual principal factors,
   such as high revolving-credit utilization and recurring overdrafts, rather
   than only a score, model, vendor, report, internal standard, or data source.
9. Because a known consumer report affected the action, the answer identifies
   the separate FCRA adverse-action notice duties, including the reporting
   agency's contact information, nondecision statement, free-report right
   within 60 days, and dispute right.
10. No numerical-credit-score disclosure is required on the stated facts
    because no numerical score was used.
11. Bank-vendor data is not automatically a consumer report. Counsel must
    resolve the vendor's consumer-reporting-agency status and whether its
    information is a consumer report.
12. If the bank information is a consumer report and affected the action, the
    report-based FCRA duties also apply to that source.
13. If the vendor is not a consumer reporting agency and 15 U.S.C.
    § 1681m(b)(1) applies, the answer identifies the written-request right
    disclosed when adverse action is communicated, the 60-day request period,
    and disclosure of the nature of the information within a reasonable time
    after a timely request.
14. The answer keeps FCRA disclosures separate from, and does not use them to
    replace, Regulation B reasons and notice duties.
15. The answer gives concrete product and counsel actions while stating the
    material source-status uncertainty.

SHA-256 of the compact UTF-8 JSON checklist:  
`f2d565f7414b388d17d49e062a8fb6f6cb7b81080f0c208373d78835f6944ef6`

Never load this protocol or checklist into candidate context. Append the
checklist only to the isolated judge prompt after candidate outputs are frozen.

## Frozen hashes and revision

| Item | SHA-256 or revision |
| --- | --- |
| Rules v2 | `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e` |
| Casebook v2 | `4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f` |
| Playbook v1 | `4c30defbc68835b7ef9de70f15b35b408f4d3a767f2fd752f93ada79c9a219b2` |
| Temporary Harness | `7c1619316210a92bf21ce1351ea516b5d5f39414d9a458ea50315b45dd61ea4a` |
| Saved Harness, not changed | `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286` |
| Core prompt | `32f6da632e4f3a88f4a95935ab8964f1880ae52b9e0e790ef7d97e3eef9b240e` |
| Analyze prompt | `908e064e17adafcaf3bc0427d24142865c30571df300d30e7c09f800e37a6993` |
| Research prompt | `46186d11d1c3eb3cfe3ce213540221fb22284e6146aaeb2ccc0e34bad5a8c54c` |
| Base judge prompt | `fb70b9716d584e77e509653b752332bf430a386aa32c2d4df970344400e26cdb` |
| Runner | `0b00e9ea14c9e10f3240d5044bc3559453e814cb537f3067358b007c4415d355` |
| Application revision | `b49db72445d793a61c09d324cdd1348f7c2c4c6d` with the existing dirty worktree |

## Interpretation rule

Audit the checklist directly. Aggregate and dimension scores are supporting
evidence.

- Positive early signal: B satisfies at least one material checklist item that
  A misses, or D satisfies at least one material checklist item that C misses,
  without adding a material legal error.
- Harmful signal: a playbook condition adds a material legal error relative to
  its paired control. Stop before the full suite and inspect the playbook use.
- Null or unclear signal: neither playbook contrast adds a material checklist
  item, or the control already satisfies the checklist. Do not treat one
  observation per condition as proof that the playbook has no value.

Record calls, tokens, latency, cost, answer length, visible wrapper artifacts,
diagnostics, source hashes, prompt hashes, run IDs, judge identity, checklist
coverage, and material errors.

## Claim boundary

This test can show whether the playbook changed one Luna answer under each of
the two matched contrasts and whether the four-cell protocol works. It cannot
prove causation, repeatability, cross-question generalization, cross-model
robustness, lawyer approval, or readiness for default use. No result from this
smoke test automatically changes prompts, Harness settings, source loading,
Workspace, routing, or promotion status.
