# Joint-Credit Full-Packet Manual Review, Version 1

Status: complete

## Decision

Do not advance the complete packet as a default AltBench treatment.

The full audited packet improved the paired Sol score, but it did not produce
complete issue coverage. It failed the frozen coverage threshold and the
private-checklist gate. The audit over authority plus matched rules was the
most consistent useful treatment. The casebook and playbook did not show a
reliable independent gain or a reliable interaction with the audit.

This is an experiment result. It is not legal advice and does not establish
complete Regulation B, FCRA, Regulation V, privacy, state-law, or circuit-law
coverage.

## Completed design

- Four held-out matters: `RB-16`, `RB-17`, `FC-07`, and `CX-12`.
- Two repetitions per matter.
- Three models: Luna, Gemini, and DeepSeek.
- Four conditions:
  - A: frozen official authority plus matched rules, direct answer.
  - B: A plus casebook and playbook, direct answer.
  - C: same-model audit and revision of the exact A draft.
  - D: same-model audit and revision of the exact B draft.
- Candidate calls: `96/96` answered and schema-valid.
- Fresh blinded Sol Medium judgments: `120/120` complete.
- Retries, replacements, exclusions, and validation errors: `0`.

## Paired score result

All values are numerator minus denominator within the same fresh blinded pair.

| Scope | B-A | C-A | D-B | D-C | D-A |
|---|---:|---:|---:|---:|---:|
| Luna | +0.875 | +5.156 | +1.750 | +0.688 | +3.944 |
| Gemini | -1.744 | +2.013 | +4.769 | +1.819 | +1.944 |
| DeepSeek | +2.350 | +2.962 | +0.856 | -0.194 | +3.237 |
| Equal-model combined | +0.494 | +3.377 | +2.458 | +0.771 | +3.042 |

The combined D-A dimension changes were:

- legal accuracy: `+3.083`;
- material issue coverage: `+3.292`;
- practical usefulness: `+3.250`;
- source support: `+2.875`; and
- communication quality: `+2.125`.

The combined interaction, `(D-C) - (B-A)`, was only `+0.277`. It was positive
for Gemini (`+3.563`) and negative for Luna (`-0.187`) and DeepSeek (`-2.544`).
This does not show a stable casebook/playbook and audit synergy.

## Manual private-checklist result

No model passed every required issue check on at least three of four matters
in D.

| Model | Matters fully passed in D | Main result |
|---|---:|---|
| Luna | 0 of 4 | Correct and concise headline answers, but missing lower-salience branches in every matter. |
| Gemini | 1 of 4 across both repetitions | `RB-17` passed. `RB-16` passed in only one repetition. `FC-07` and `CX-12` remained incomplete. |
| DeepSeek | 0 of 4 | Core conclusions were often correct, but D retained material errors and missed branch analysis. |

The exact frozen gate required at least two models to pass every private issue
check on at least three of four matters. The result fails that gate.

## Repeated legal gaps

### FC-07

All three models often reached a safe separate-notice or access-control result.
They did not reliably classify the action first or execute the correct notice
branch. Repeated omissions included the Regulation V trigger definitions,
the adverse-action and risk-based-pricing branches, the residential-mortgage
question, complete content/form/timing, the limited same-address no-score rule,
and the distinction between multiple scores for one consumer and scores for
different consumers.

Gemini repeatedly stated a categorical FCRA privacy rule that the packet did
not support. DeepSeek D retained an incorrect use of § 1022.75(c) for an FCRA
adverse-action notice. Luna's audited rules-only answers also overstated when
§ 1022.75(c) applies.

### CX-12

The models usually rejected automatic spouse designation and found no clear
permissible purpose on the stated facts. They did not reliably complete the
response to a report already obtained, including stopping use, preserving the
record, investigating purpose certification and downstream access, and making
a remediation decision. They also missed parts of the Regulation B business-
credit branch and the consumer-specific §§ 1681a(k) and 1681m(a) analysis.

DeepSeek D retained an invented statement in one repetition that no property
was offered and the owner was qualified. It also treated written instructions
as the only possible report-purpose route in several answers. Gemini D did not
consistently separate Regulation B reasons from consumer-specific FCRA score
and key-factor disclosures.

### RB-16 and RB-17

These clearer single-path matters performed better. Remaining strict gaps
included the § 1002.2(e) guarantor link, review of prior blanket-guarantee
practice, and the full contrast between application-stage joint intent and a
later note or security-instrument signature.

## Example leakage

No reviewer found a held-out answer that copied a distinctive casebook fact.
The models reused some control patterns, but did not treat the teaching facts
as matter facts. This part of the casebook design worked as intended.

## Model behavior

### Luna

The audit over authority and rules was Luna's strongest treatment: C-A was
`+5.156`, with `+8.375` coverage. The passive packet gain was small. D was
clear and concise, but it often lost coverage compared with C. The packet did
not make Luna use every relevant branch.

### Gemini

The passive packet reduced quality: B-A was `-1.744`. The audit repaired much
of that loss: D-B was `+4.769`. Gemini had the strongest positive interaction,
but its total D-A gain was the smallest at `+1.944`. It was strong on a clear
rule path and weak when it first had to select a legal regime.

### DeepSeek

Both the passive packet and rules-only audit helped compared with A. Adding the
full packet to the audited path did not help: D-C was `-0.194`. DeepSeek often
improved organization and communication without correcting the underlying
legal branch. It also retained the most serious factual and doctrinal errors.

## Frozen advancement screen

| Requirement | Result |
|---|---|
| D-A aggregate at least +3 and coverage at least +5 | Fail: aggregate `+3.042`; coverage `+3.292`. |
| D-B aggregate at least +2 and coverage at least +3 | Pass: `+2.458`; coverage `+3.875`. |
| D-C positive, accuracy nonnegative, and no repeated material error | Fail: numeric parts pass, but repeated D errors remain. |
| D-A positive in at least 3 of 4 matters and 2 of 3 models | Pass. |
| Communication no worse than -1 | Pass: `+2.125`. |
| No repeated forbidden error in D | Fail: unsupported privacy/purpose and notice-branch errors remained. |
| Two models complete on at least 3 of 4 matters in D | Fail. |
| Resource and review burden proportionate | Fail for advancement: D doubled calls and still required full lawyer correction of material gaps. |

## Resource effect

D used two candidate calls instead of A's one call.

| Model | A mean latency | D mean latency | A mean words | D mean words | Token evidence |
|---|---:|---:|---:|---:|---|
| Luna | 31.8 s | 61.6 s | 227 | 240 | Provider did not report tokens. |
| Gemini | 56.6 s | 109.2 s | 681 | 599 | 128,093 to 228,354 mean path tokens. |
| DeepSeek | 36.2 s | 41.0 s | 814 | 655 | 67,131 to 142,660 mean path tokens. |

Provider cost was not reported. Sol judge token and cost data were also not
reported. The judge made 120 calls under the same frozen model and effort.

## Conclusion

Keep the source-grounded audit as the leading small treatment for a wider
test. Do not treat the current casebook and playbook as proven score-maximizing
components. Their best supported value is practical framing and safe example
transfer, not complete legal branch selection.

The next test should isolate a small, explicit branch-selection instruction or
decision table for the action-first failures. It should compare that treatment
with the audited rules condition C. It should not add more source text first,
because the missing rules were already present.
