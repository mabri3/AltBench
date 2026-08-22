# Manual Review: Audit Versus Neutral Revision, Version 1

Status: complete

## Scope

All 48 saved candidate answers were read against the frozen question, fixed
facts, required-issue checks, error guards, official sources, and matched rule
summary. The 24 paired judge profiles were also checked against the saved
answers. No candidate answer was replaced or repaired.

## Main finding

C2 produced a small positive average effect, but it did not meet the frozen
superiority screen. The two revision methods are practically similar under the
frozen rule.

- C2 improved the combined aggregate by `+1.269`, accuracy by `+1.208`, and
  coverage by `+1.750`.
- The frozen superiority thresholds were `+1.500` aggregate and `+2.000`
  coverage. C2 missed both.
- C2 was positive for all four matters and for two of three models, but the
  effect was concentrated in Luna.
- No repeated material error was unique to C2.
- No repeated material error was unique to E.
- No output met the frozen mechanical degeneration rule.

The descriptive 90% interval for the aggregate delta was `+0.332` to `+2.205`.
This supports a directional C2 signal. It does not override the frozen
practical-effect rule or prove that the result will transfer to other matters.

## Model behavior

### Luna

C2 was better in six of eight pairs. Its mean aggregate gain was `+3.163`, and
its coverage gain was `+5.375`. The clearest gains came from more explicit role
separation, qualification sequencing, and operational records in JR-01 and
JR-02. This is the only model with a clear practical gain from the audit
instruction in this test.

### Gemini

The mean aggregate difference was `+0.069`. C2 won five pairs and E won three,
but the gains and losses offset each other. C2 sometimes added useful issue
coverage. It also sometimes added unsupported notice, signature, or future-role
steps. E was more useful and concise on average.

### DeepSeek

The mean aggregate difference was `+0.575`. The pair count split four to four.
C2 sometimes improved source mapping and role detail, but it did not correct
the recurring legal overstatements already present in the stored A drafts.

## Matter behavior

### JR-01: voluntary spouse guarantor

All answers reached the correct current result. C2 more often separated the
company, owner-guarantor, proposed spouse-guarantor, and report subject. Both
arms sometimes blurred the limited Regulation B meaning of applicant for a
guarantor and gave overbroad future notice advice.

### JR-02: jointly owned collateral

This was the strongest matter in both arms. Every answer preserved the key
line between collateral access and personal liability. Some answers in both
arms speculated about extra collateral documents even though the fixed facts
said the control agreement was sufficient. No treatment-specific repeated
error appeared.

### JR-03: recorded joint intent

All answers reached the correct result that Regulation B does not require a
separate e-signature on the fixed facts. Both arms often omitted preservation
of the applicable workflow or application version. Some answers in both arms
added broad later-note or notice requirements that were not established by the
loaded facts.

### JR-04: nonparty contact report

All answers correctly blocked the report pull. Both arms repeatedly narrowed
the future path too much by making written authorization sound mandatory after
a later guarantor role. The correct instruction is to perform a new purpose
analysis because written instructions, a credit transaction involving the
consumer, or other changed transaction facts could supply a statutory route.
This shared error shows that neither revision instruction reliably repairs an
error carried in the draft or packet framing.

## Judge review

The paired profile mapping is valid: the runner converted each blinded label
back to C2 or E before saving the scores used in the analysis. The free-text
comparison still uses the raw labels “Candidate A” and “Candidate B,” so it
must be read with the frozen label map and not as a direct C2/E label.

One judgment, Luna JR-01 repetition 1, incorrectly stated that
§ 1002.7(d)(4) is the additional-party rule and that § 1002.7(d)(5) is the
closely-held-owner rule. The loaded regulation shows the reverse relevant
structure: paragraph (d)(4) concerns secured credit, paragraph (d)(5) concerns
additional parties, and paragraph (d)(6) concerns rights of additional
parties. The judge applied the same mistaken citation penalty to C2 and E in
that pair. This makes the two absolute scores too low, but it does not supply a
credible reason to reverse the paired treatment result.

## Output and cost behavior

Four answers exceeded the shared 500-word limit: Gemini JR-02 repetition 1 E,
DeepSeek JR-02 repetitions 1 and 2 E, and DeepSeek JR-01 repetition 1 C2. They
remain in the operational result.

C2 added about 2.0 seconds of mean Luna latency, 0.5 seconds of Gemini latency,
and 0.9 seconds of DeepSeek latency. Reported Gemini and DeepSeek tokens were
also slightly higher for C2. Luna did not report token counts. The small
combined gain does not justify treating C2 as a generally superior revision
mechanism across all three models.

## Decision

The frozen C2-superiority screen fails. The frozen E-superiority screen also
fails. The automated and manual practical-similarity gates pass.

Do not describe the earlier C-over-D result as proof that a source-grounded
audit is worse. This clean test shows a small positive C2 direction, a clear
Luna-specific gain, and practical similarity overall. Keep C2 as an optional,
model-sensitive experiment. Do not make it the general default from this test.

