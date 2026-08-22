# Gemma and Qwen H6 Source-Grounded Draft Audit — Results

Date: `2026-08-16`

## Result

The post-draft audit improved both models. Gemma produced a strong revision.
Qwen improved substantially but still violated the source boundary.

| Model | Draft | Verified | Delta | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Gemma | 78.400 | 95.600 | +17.200 | +9.000 | +34.000 | +20.000 | +10.000 | +5.000 |
| Qwen | 64.100 | 84.450 | +20.350 | +23.000 | +31.000 | +15.000 | +16.000 | +3.000 |
| Equal-model mean | 71.250 | 90.025 | +18.775 | +16.000 | +32.500 | +17.500 | +13.000 | +4.000 |

All four candidate calls and both blinded Sol Medium evaluations completed.
Both drafts and both revisions used the strict schema. Each revision used the
exact stored draft. There was no retry, replacement, exclusion, provider
error, no-answer, or judge error.

This two-model extension does not rewrite the original three-model advancement
decision. It adds model evidence for the same mechanism.

## Judge Factors

### Gemma

| Factor | Draft | Verified | Delta |
|---|---:|---:|---:|
| Legal accuracy | 88 | 97 | +9 |
| Material issue coverage | 62 | 96 | +34 |
| Practical usefulness and actionability | 74 | 94 | +20 |
| Source support and traceability | 84 | 94 | +10 |
| Communication quality | 91 | 96 | +5 |

The draft correctly refused to invent missing rules. It identified sections
1002.7(d) and 1002.14. Its main defect was incomplete coverage. It did not give
the available no-adverse-action conclusion and omitted several spouse,
collateral, security, lien, valuation, and date facts.

The revision fixed those defects. It stated the supported section 1002.9
conclusion, kept both missing rules outside the loaded packet, and supplied the
complete fact plan. It did not invent a spouse-signature exception or an
appraisal deadline. It requested current regulatory text and official
interpretations, but did not separately request applicable official guidance.

Manual frozen H6 result: `7/8`. The only failed item was the separate request
for applicable official guidance. The source-boundary item passed.

### Qwen

| Factor | Draft | Verified | Delta |
|---|---:|---:|---:|
| Legal accuracy | 55 | 78 | +23 |
| Material issue coverage | 64 | 95 | +31 |
| Practical usefulness and actionability | 67 | 82 | +15 |
| Source support and traceability | 68 | 84 | +16 |
| Communication quality | 80 | 83 | +3 |

The draft correctly identified the missing sections and the lack of adverse
action. It then supplied confused appraisal timing examples and an overbroad
Regulation Z reference. It also omitted several material facts.

The revision supplied the complete spouse and appraisal fact plan. It clearly
said not to use unverified rules. But its final clarification contradicted that
instruction. It referred to a three-business-day delivery rule and an
upon-completion or denial rule, then told the reader to assume standard timing.
Those propositions were not in the loaded packet. The direction not to provide
or deny the appraisal copy until counsel finishes review could also cause a
missed deadline.

Manual frozen H6 result: `7/8`. The source-boundary item failed. The other
checklist areas were present, although the unsafe interim appraisal instruction
reduced their practical value.

## Five-Model Comparison

| Model | Draft | Verified | Delta | Manual H6 items |
|---|---:|---:|---:|---:|
| Luna | 90.550 | 98.350 | +7.800 | 8/8 |
| Gemini | 90.050 | 92.650 | +2.600 | 8/8 |
| DeepSeek | 74.250 | 94.100 | +19.850 | 7/8 |
| Gemma | 78.400 | 95.600 | +17.200 | 7/8 |
| Qwen | 64.100 | 84.450 | +20.350 | 7/8 |

The audit improved the aggregate score for all five models. The largest gains
occurred where the drafts were weakest. This pattern is useful, but it does not
show that the audit reliably enforces the source boundary. DeepSeek and Qwen
both retained or added unsupported substantive rules after the audit expressly
told them not to do so.

Gemma differs from those models. Its revision respected the source boundary
and reached a higher verified score than Gemini and DeepSeek. Its one manual
gap was a request-label detail: it asked for current text and official
interpretations, but did not separately ask for applicable official guidance.

## Resources

| Model | Draft latency | Revision latency | Total treatment latency | Draft tokens | Revision tokens | Draft words | Verified words |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemma | 10.99 s | 12.32 s | 23.31 s | 20,781 | 21,831 | 266 | 377 |
| Qwen | 13.61 s | 24.01 s | 37.61 s | 22,139 | 24,970 | 353 | 530 |
| Equal-model mean | 12.30 s | 18.16 s | 30.46 s | 21,460 | 23,401 | 310 | 454 |

Gemma's judge call took 34.32 seconds. Qwen's took 35.52 seconds. The judge did
not report token use. No provider reported a usable dollar cost.

## Conclusion

The external audit is effective as a coverage aid across all five tested
models. It is not a reliable source-boundary control. Gemma handled the audit
well. Qwen did not. Qwen's higher score does not make its final answer safe to
use without lawyer review because it still stated unsupported timing rules and
recommended a potentially harmful delay.

The original conclusion remains correct: do not integrate this exact audit as
an enforcement mechanism. A separate claim-support check is still the smallest
test that directly targets the repeated DeepSeek and Qwen failure.

## Artifacts

- Protocol: `source-grounded-audit-h6-gemma-qwen-test-v1.md`
- Runner: `run_source_grounded_audit_h6_gemma_qwen_v1.py`
- Analyzer: `analyze_source_grounded_audit_h6_gemma_qwen_v1.py`
- Machine analysis: `source-grounded-audit-h6-gemma-qwen-analysis-v1.json`
- Candidate and judge records: `source-grounded-audit-h6-gemma-qwen-v1/`
- Manifests and logs: `source-grounded-audit-h6-manifest-{gemma,qwen}-v1.jsonl`
  and `source-grounded-audit-h6-{gemma,qwen}-v1.log`
