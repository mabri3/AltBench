# Rule-Interaction Diagnostic — Seven-Pair Results

Status: **complete; frozen screen passes**

Luna matched all `7/7` frozen targets. On the five cells with usable keys, it
matched `5/5`. This improved the prior oracle treatment from `6/7` by
repairing FC18-N2 and caused no frozen-target regressions.

| Pair | Prior oracle | Rule-interaction prompt | Result |
|---|---:|---:|---|
| CAL-DENIAL | Target | Target | Preserved |
| CAL-COUNTEROFFER | Target | Target | Preserved diagnostic |
| CAL-RB02 | Target | Target | Preserved |
| BRANCH-TERRA-FC18N2 | Other | Target | Repair |
| BRANCH-LUNA-FC18 | Target | Target | Preserved |
| BRANCH-LUNA-W1 | Target | Target | Preserved diagnostic |
| W1C-ORIGINAL-DENIAL | Target | Target | Preserved |

The FC18-N2 explanation correctly mapped trigger, actor, conduct, and
exception. It stated that required repurchase is permitted, that paragraph
(f)(2) applies to all persons collecting after notice, and that the exception
does not authorize later collection.

## Key limitation

The raw `7/7` score is not a lawyer-validated accuracy score. CAL-COUNTEROFFER
and BRANCH-LUNA-W1 retain known target/fact or target-law concerns. Their
agreement is diagnostic only. The five-cell usable-key result is stronger but
still consists of repeated or previously seen pairs, not held-out questions.

## Resources and integrity

- Luna Medium selector calls: `7`; judge calls: `0`; retries: `0`.
- Summed selector latency: `73.376` seconds.
- A runner mapping defect was fixed before calls; no model call ran during the
  failed preflight attempt.

Decision: the prompt passes this bounded seven-pair screen and repairs the
known FC18-N2 failure. Do not promote it as always correct. Run the same prompt
on an already-correct control, an exception-positive negative control, and
held-out statutory-interaction questions before making a broader claim.
