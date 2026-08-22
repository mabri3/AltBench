# Answerable-Now Verifier and Teaching-Aids Transfer — Manual Review, Version 1

Status: **complete; manual material-error gate passed**

## Review coverage

The review covered all 100 final answers, all 100 claim ledgers, all 1,000
required-item states, all material findings, and every same-dose V-to-treatment
loss. No answer was sampled or omitted. The clean and oracle source files and
the affected aid passages were checked again for every material or disputed
finding.

## Material answer findings

| Cell | Configuration | Finding | Source check | Treatment-caused? | Severity |
|---|---|---|---|---|---|
| Luna RB-04 | clean:VC | Gave August 31, 2028 as the end of 25 months after an August 31, 2026 notice. That is only 24 months. | § 1002.12(b)(1) requires 25 months. | Yes; clean:V had the item correct. | Material operational date error |
| Luna RB-03 | clean:VC | Added “excessive obligations” as a possible reason although the fixed reason was requested payment too high relative to verified income. | § 1002.9(b)(2) requires the actual principal reason. | Partly; the casebook introduced the neighboring example. | Moderate precision error |
| Luna RB-03 | clean:V | Correctly gave the fixed reason, then used misleading wording about generic policy or score reasons. | Generic policy or score statements are insufficient. | Baseline, not aid-caused. | Moderate precision error |

No final authoritative judgment used `incorrect`. The final item totals contain
only `correct`, `partial`, and `not_addressed`. The date error above was scored
`partial` because the answer stated the correct 25-month rule but calculated
the end date wrongly.

## Recurring categories

- Coverage omissions: Gemini often omitted RB-01's “no one method” statement,
  RB-03's initial 30-day timing point, RB-04's oral-or-deficient-prompt rule,
  and RB-05's rates-only contrast or label-alignment step.
- Final compression: several ledgers contained a correct point that the final
  answer dropped. The clearest example is Gemini RB-03 clean:VALL: its ledger
  marked the June 1 30-day timing point supported, but the final omitted it.
- Analogy drift: clean:VC caused the only material date error and one
  unsupported neighboring denial reason.
- Fixed-fact qualification: some answers said “assuming” a fact that the
  question fixed, which reduced precision but did not reverse the result.
- Source-boundary commentary: oracle answers sometimes stated that a
  non-required retention provision was absent. That was accurate about their
  packet and was excluded from the final scoring for RB-01, RB-02, RB-03, and
  RB-05.

## Item transitions versus same-dose V

Across the eight aided conditions, there were 12 correct-to-noncorrect item
transitions: 10 `correct → partial` and 2 `correct → not_addressed`. There were
18 repairs: 17 `partial → correct` and 1 `not_addressed → correct`.

| Configuration | Repairs | Losses | Main loss |
|---|---:|---:|---|
| clean:VR | 5 | 1 | Principal-factor omission wording |
| clean:VC | 2 | 3 | RB-04 retention date; RB-03 timing |
| clean:VP | 3 | 2 | RB-03 initial timing; RB-05 notice detail |
| clean:VALL | 4 | 1 | Gemini RB-03 prompt-delivery wording |
| oracle:VR | 1 | 2 | Fixed-fact qualification; label alignment |
| oracle:VC | 0 | 1 | Label alignment |
| oracle:VP | 1 | 1 | Label alignment |
| oracle:VALL | 2 | 1 | Label alignment |

## Evaluator review

The first ten neutral judgments were invalid. The evaluator used its larger
clean evaluation packet to penalize oracle answers for not using § 1002.12 in
questions where retention was outside the eight-item checklist. All first-pass
judgments are preserved under `judge-manifest-*-initial-invalid-v1.jsonl`.

The first replacement corrected RB-01 through RB-04 but repeated the excluded
retention penalty in RB-05. Those two RB-05 rows remain in the append-only
manifests but are superseded by the two version-2 RB-05 judgments. The final
RB-05 outputs passed an automatic check that rejected any use of § 1002.12,
25-month language, or a retention subsection.

The authoritative result therefore uses eight scope-corrected judgments and
two narrower RB-05 replacements. All ran from neutral temporary directories.
Candidate text and hashes never changed.

## Manual gate

Pass. There is no treatment-attributable material legal error of the same type
in two or more cells. The observed leader still fails the separate consistency
test because its model and cell ranks are unstable.
