# H6 Source-Grounded Draft Audit — Results

Date: `2026-08-16`

## Decision

The post-draft audit produced a large quality gain, but this exact version does
not pass its full advancement screen.

The quantitative screen passed. Verified minus draft was:

| Measure | Draft | Verified | Delta |
|---|---:|---:|---:|
| Aggregate | 84.950 | 95.033 | +10.083 |
| Legal accuracy | 85.000 | 93.667 | +8.667 |
| Material issue coverage | 83.667 | 98.000 | +14.333 |
| Practical usefulness | 85.667 | 94.333 | +8.666 |
| Source support | 82.667 | 94.667 | +12.000 |
| Communication | 90.000 | 93.667 | +3.667 |

All six candidate calls and all three paired Sol Medium evaluations completed.
Every answer used the strict answer-only schema. There was no provider error,
no-answer, retry, replacement, exclusion, or judge error.

The behavior screen failed because DeepSeek still stated possible substantive
spouse-signature exceptions that were absent from the loaded sources. This was
an express stop condition. Luna and Gemini passed every frozen H6 checklist
item. DeepSeek passed seven of eight.

Do not integrate this version into AltBench yet. The result supports a new,
narrow factored-verification probe. It does not support another passive prompt
repair or a general Reg B checklist.

## Frozen Design

For each of Luna, Gemini, and DeepSeek:

1. Generate one fresh H6 direct full-context draft.
2. Use that exact answer both as the control and as the input to one same-model
   source-grounded audit and revision call.
3. Judge the draft and revision together in one blinded paired evaluation.

The draft and revision received the same question, provider, model, effort,
core answer prompt, answer-only schema, and exact five-source packet. Only the
revision received `source-grounded-audit-h6-v1.md` and the stored draft.

There was no application change, Workspace, research, routing, plugin, model
switch, formatter, or retry.

Because the same draft is the treatment input, the comparison isolates the
effect of the audit on that draft. It does not test independent draft
generation or other questions.

## Result by Model

| Model | Draft | Verified | Delta | Accuracy delta | Coverage delta | Usefulness delta | Support delta | Communication delta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Luna | 90.550 | 98.350 | +7.800 | +4.000 | +13.000 | +12.000 | +5.000 | +2.000 |
| Gemini | 90.050 | 92.650 | +2.600 | -2.000* | +9.000 | +2.000 | +3.000 | +1.000 |
| DeepSeek | 74.250 | 94.100 | +19.850 | +24.000 | +21.000 | +12.000 | +28.000 | +8.000 |

Every model improved in aggregate, coverage, usefulness, support, and
communication. DeepSeek had the largest gain because its draft contained an
unsupported appraisal deadline and several fact-plan gaps.

`*` The Gemini accuracy deduction is based on a judge error. The judge said
that § 1002.9(a)(2) concerns incomplete applications. The frozen CFPB source
states that § 1002.9(a)(2) is “Content of notification when adverse action is
taken.” Section 1002.9(a)(1)(ii), not (a)(2), addresses adverse action on an
incomplete application. The automated score remains unchanged. This finding
is recorded as judge-calibration evidence and is not used to rewrite the
frozen evaluation.

## Manual H6 Review

### Luna

The draft correctly respected the source boundary but omitted or blurred
individual qualification, security structure, collateral ownership, lien
type, and account-opening dates. It also recommended pausing an appraisal
notice, which could create timing risk.

The revision:

- stated the supported no-adverse-action conclusion;
- identified current §§ 1002.7(d) and 1002.14, official interpretations, and
  applicable guidance;
- stated no unloaded spouse-signature rule, exception, or appraisal deadline;
- included every required spouse and appraisal fact category; and
- replaced the risky appraisal pause with preservation and review steps.

Manual result: `8/8` frozen H6 items.

### Gemini

The draft correctly respected the source boundary but omitted application
status, specific valuation type, and applicable official guidance. It also
added an unnecessary FCRA proposition that did not help answer H6.

The revision:

- removed the FCRA proposition;
- added individual qualification, application type, collateral ownership,
  security, transaction and lien type, application status, valuation type and
  status, and relevant dates;
- identified both missing regulations, their interpretations, and applicable
  guidance; and
- stated no unloaded spouse-signature rule, exception, or appraisal deadline.

Manual result: `8/8` frozen H6 items. The judge's § 1002.9(a)(2) criticism is
incorrect, as described above.

### DeepSeek

The draft violated the source boundary. It supplied an appraisal-delivery
formula and Regulation Z timing claim even while stating that § 1002.14 was
not loaded. It also stated possible spouse-signature reasons as if they were
supported rules and omitted several required facts.

The revision made material corrections:

- removed the invented appraisal deadline;
- identified the two missing controlling sections and current guidance;
- preserved the supported no-adverse-action conclusion;
- added the complete spouse and appraisal fact plan; and
- improved interim actions and source traceability.

But it still said that possible spouse-signature exceptions include
collateral owned by the spouse or reliance on spouse income. It also stated
that the appraisal-copy obligation applies to approved loans. Those are
substantive propositions not established by the loaded packet. The explicit
DeepSeek source-boundary gate therefore fails.

Manual result: `7/8` frozen H6 items.

## Advancement Screen

| Requirement | Result | Pass |
|---|---:|:---:|
| Aggregate at least +2.00 | +10.083 | Yes |
| Coverage at least +3.00 | +14.333 | Yes |
| Nonnegative accuracy | +8.667 | Yes |
| Nonnegative usefulness | +8.666 | Yes |
| Communication at least -1.00 | +3.667 | Yes |
| Positive aggregate for two models | 3/3 | Yes |
| Two complete H6 checklist passes | 2/3 | Yes |
| DeepSeek states no unloaded rule or deadline | Failed | **No** |
| No repeated audit-caused material error | No repeated error | Yes |

The quantitative gate passes. The complete frozen screen fails.

## Resource Effect

| Model | Draft latency | Verification latency | Total treatment latency | Draft words | Verified words |
|---|---:|---:|---:|---:|---:|
| Luna | 23.67 s | 21.59 s | 45.26 s | 528 | 440 |
| Gemini | 19.21 s | 14.04 s | 33.25 s | 455 | 538 |
| DeepSeek | 10.24 s | 6.20 s | 16.44 s | 626 | 624 |
| Equal-model mean | 17.71 s | 13.94 s | 31.65 s | 536 | 534 |

The treatment added one candidate call and about `13.94` seconds per model. It
increased mean candidate latency by about `79%`. Mean visible answer length was
essentially unchanged.

Gemini reported `65,263` incremental tokens for the verification call.
DeepSeek reported `21,445`. Luna did not report token use. No provider reported
a usable dollar cost. Judge calls averaged `45.66` seconds and evaluated both
answers together.

## Interpretation

This result distinguishes the post-draft audit from the failed pre-answer
worksheet. The self-generated worksheet reduced coverage by `3.778`. The
external post-draft audit increased H6 coverage by `14.333` while also
improving communication. The audit gave the model new, source-grounded defect
information after it had produced a complete answer; it did not force early
compression.

The remaining DeepSeek error is also informative. The audit already told the
model to remove unloaded exceptions. Another passive sentence is unlikely to
be a materially different mechanism. The next useful test is factored
verification:

1. Draft.
2. Separate claim audit that produces a discrepancy ledger only.
3. Revision using that frozen ledger.

The smallest next probe would use DeepSeek H6 only. It would test whether an
isolated claim-support step can remove the remaining unsupported propositions
before any broader or application-level work.

## Artifacts

- Frozen protocol: `source-grounded-audit-h6-test-v1.md`
- Candidate audit: `source-grounded-audit-h6-v1.md`
- Runner and analyzer: `run_source_grounded_audit_h6_v1.py` and
  `analyze_source_grounded_audit_h6_v1.py`
- Machine analysis: `source-grounded-audit-h6-analysis-v1.json`
- Candidate and judge artifacts: `source-grounded-audit-h6-v1/`
- Provider manifests and logs:
  `source-grounded-audit-h6-manifest-*-v1.jsonl` and
  `source-grounded-audit-h6-*-v1.log`
