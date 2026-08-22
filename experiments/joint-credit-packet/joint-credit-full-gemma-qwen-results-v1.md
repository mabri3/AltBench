# Gemma and Qwen Joint-Credit Full-Packet Experiment

Date: `2026-08-17`

## Decision

Do not advance the complete packet for Gemma or Qwen.

The source-grounded audit over authority and matched rules, condition C, was
the most consistent useful treatment. The casebook and playbook added little
on their own and did not reliably improve the audited answer.

## Completion

- Frozen candidate cells: `64`.
- Candidate answers: `63`.
- Preserved Qwen provider timeout: `1` (`RB-16`, repetition 1, condition D).
- Gemma provider timeouts: `3`, all retried at the user's express direction.
- Gemma dependent revisions after retry: `3`, all completed from the exact
  retry drafts.
- Blinded Sol Medium calls: `80/80` complete.
- Complete paired contrasts: `77/80`.
- The three unpaired contrasts all require the missing Qwen D answer.
- Judge errors: `0`.

## Paired Judge Factors

All values are numerator minus denominator within the same blinded pair.

### Gemma

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | +0.950 | +1.500 | +2.500 | +2.500 | -4.000 | -0.250 |
| C-A | +3.438 | +3.500 | +3.750 | +3.375 | +4.000 | +1.750 |
| D-B | +1.725 | -0.250 | +3.125 | +4.375 | +2.125 | -1.750 |
| D-C | +0.913 | +3.000 | +0.500 | +1.875 | -2.500 | -1.125 |
| D-A | +4.412 | +5.375 | +5.500 | +6.875 | +0.750 | -0.625 |

### Qwen

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | +0.631 | +3.250 | +1.375 | -1.875 | -1.750 | -0.500 |
| C-A | +3.181 | -0.750 | +7.750 | +4.000 | +4.375 | +0.125 |
| D-B | +0.350 | +1.857 | +1.143 | -4.286 | +2.143 | +0.429 |
| D-C | -0.736 | +9.000 | -6.714 | -11.000 | +0.286 | +4.000 |
| D-A | +1.350 | +1.714 | +4.429 | -6.429 | +4.571 | +3.286 |

Qwen D-B, D-C, and D-A contain seven pairs rather than eight because the
missing candidate was Qwen `RB-16` repetition 1 D.

### Equal-model result

| Contrast | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| B-A | +0.790 | +2.375 | +1.938 | +0.312 | -2.875 | -0.375 |
| C-A | +3.309 | +1.375 | +5.750 | +3.688 | +4.188 | +0.938 |
| D-B | +1.038 | +0.803 | +2.134 | +0.045 | +2.134 | -0.660 |
| D-C | +0.089 | +6.000 | -3.107 | -4.562 | -1.107 | +1.438 |
| D-A | +2.881 | +3.545 | +4.965 | +0.223 | +2.660 | +1.331 |

The passive full packet, B-A, gained only `+0.790` and reduced source support
by `2.875`. The rules-only audit, C-A, gained `+3.309` and `+5.750` coverage.
Adding the casebook and playbook after audit, D-C, gained only `+0.089` while
reducing coverage by `3.107` and usefulness by `4.562`.

## Manual Private-Checklist Review

Neither model passed every required issue check on three of four D matters.

| Model | Matters fully passed in D | Main result |
|---|---:|---|
| Gemma | 0 of 4 | Core conclusions were often safe, but every matter retained material branch or control gaps. |
| Qwen | 0 of 4 | Coverage was unstable, with serious notice-routing and practical-action errors. |

Repeated gaps matched the original Luna, Gemini, and DeepSeek result:

- `FC-07`: both models often selected a safe separate-notice design but did
  not first classify approval, denial, or less-favorable pricing. They omitted
  Regulation V exceptions, mortgage triggers, same-address limits, or full
  notice content, form, and timing.
- `CX-12`: both models rejected automatic spouse treatment but did not fully
  apply permissible purpose, purpose certification, already-obtained-report
  remediation, the business-credit notice branch, and consumer-specific FCRA
  notice duties.
- `RB-16`: answers often omitted the guarantor-to-applicant link, past-practice
  review, or complete neutral additional-party analysis.
- `RB-17`: answers often omitted the later-note distinction, qualification for
  other contemporaneous communications, role correction, or complete record
  preservation. Some answers misapplied E-SIGN or notice rules.

No direct copied held-out fact was found. The failure was incomplete branch
selection and legal application, not example leakage.

## Advancement Screen

| Requirement | Result |
|---|---|
| D-A aggregate at least +3 and coverage at least +5 | Fail: `+2.881` and `+4.965`. |
| D-B aggregate at least +2 and coverage at least +3 | Fail: `+1.038` and `+2.134`. |
| D-C positive, accuracy nonnegative, and no repeated material error | Fail: numeric aggregate was `+0.089`, but repeated errors remained. |
| D-A positive for at least three matters and both models | Pass. |
| Communication no worse than -1 | Pass: `+1.331`. |
| No repeated forbidden error in D | Fail. |
| Two models complete on at least three matters in D | Fail: both were `0/4`. |
| Resource and review burden proportionate | Fail for advancement. |

## Comparison With the Original Three Models

| Scope | B-A | C-A | D-B | D-C | D-A |
|---|---:|---:|---:|---:|---:|
| Luna, Gemini, DeepSeek | +0.494 | +3.377 | +2.458 | +0.771 | +3.042 |
| Gemma and Qwen | +0.790 | +3.309 | +1.038 | +0.089 | +2.881 |

Both groups support the same conclusion. The audit over authority and rules is
useful. The casebook and playbook do not show a reliable independent gain or a
reliable interaction with the audit. The five-model evidence does not support
making the full packet a default treatment.

## Resources

Mean one-call metrics:

| Model | Condition | Tokens | Latency | Answer words |
|---|---|---:|---:|---:|
| Gemma | A | 73,175 | 50.57 s | 395 |
| Gemma | B | 77,031 | 38.54 s | 399 |
| Gemma | C revision call | 74,519 | 44.40 s | 446 |
| Gemma | D revision call | 78,370 | 43.05 s | 438 |
| Qwen | A | 74,454 | 37.60 s | 376 |
| Qwen | B | 78,518 | 37.54 s | 394 |
| Qwen | C revision call | 77,777 | 59.51 s | 549 |
| Qwen | D revision call | 80,684 | 44.54 s | 388 |

C and D require both the direct draft call and the listed revision call. Their
mean total candidate paths were about 148,000 to 159,000 reported tokens.
Provider cost was not reported. Sol token use and cost were not reported.

## Conclusion

Keep condition C, the source-grounded audit over authority and matched rules,
as the leading small treatment. Do not promote the casebook and playbook as a
quality mechanism for these models. A later test should target action-first
branch selection without adding more source text.

## Artifacts

- Protocol: `gemma-qwen-test-protocol-v1.md`
- Extension freeze: `gemma-qwen-extension-v1.json`
- Runner: `run_joint_credit_gemma_qwen_v1.py`
- Retry record and runner: append-only Gemma manifest and
  `retry_joint_credit_gemma_v1.py`
- Analysis: `joint-credit-full-gemma-qwen-analysis-v1.json`
- Candidate and judge artifacts: `joint-credit-full-gemma-qwen-v1/`
- Candidate and judge manifests and logs: `joint-credit-full-*-{gemma,qwen}-v1.*`
