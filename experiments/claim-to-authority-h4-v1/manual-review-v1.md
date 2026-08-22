# H4 Claim-to-Authority Pilot, Version 1 — Manual Review

Status: complete. I read all three claim ledgers, all three final answers, and
all three blind judgments.

## Main finding

The mechanism failed for two different reasons.

First, DeepSeek found the correct 90-day rule in its ledger and then reversed
that rule in its final answer. This is a transfer failure between the verifier
record and the answer.

Second, the candidate's official source packet contains Regulation B but not
the governing FCRA text. The verifier correctly marked detailed FCRA claims as
unsupported by its supplied official sources. Luna and Gemini then omitted
details that the private evaluator expected from its matched rule summary.
This is a source-coverage mismatch exposed by the verifier.

## Model findings

### Luna

Luna repaired two missing Regulation B items: the initial 30-day counteroffer
notification point and the complete reasons-request procedure. Its score rose
`+1.65`. It still omitted the outside-deadline point and the detailed FCRA
branches.

### Gemini

Gemini repaired the initial 30-day point and the 90-day offer-duration point.
It preserved the unresolved vendor status. It omitted the known-consumer-report
FCRA contents because the verifier marked them outside the official packet.
This changed one formerly correct item to missing. Its score fell `-10.25`.

### DeepSeek

DeepSeek's ledger quoted § 1002.9(a)(1)(iv) correctly: notice is due within 90
days after an unaccepted or unused counteroffer. Its final answer nevertheless
said the 90-day rule applies only after a compliant combined notice. The final
required-item profile was unchanged from control: seven correct, three
incorrect, and two missing. Its small `+0.50` score change does not represent a
repair of the central error.

## Transfer record

| Model | Ledger found correct 90-day rule | Final answer used it correctly |
|---|---|---|
| Luna | Yes | Yes |
| Gemini | Yes | Yes |
| DeepSeek | Yes | No |

This proves that generating a correct intermediate record is not enough. A
weak model can fail when it transfers that record into the answer.

## Manual harm review

No new item became `incorrect`. Gemini did lose one material correct FCRA item
by changing it to `missing`. The frozen no-new-incorrect gate therefore passes
literally, but the omission is still real harm and explains much of Gemini's
score loss.

## Decision

The H4 numerical screen fails, but the mechanism conclusion is confounded. Do
not run the full 15-cell H4 version and do not add the mechanism to the
application. Test a question whose complete evaluated authority is supplied
before deciding whether the verifier itself works.

A future version would need both a complete official source packet for every
evaluated claim and an enforcement step that checks the final answer against
the ledger. That is a different mechanism and needs new authorization.
