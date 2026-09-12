# State-Transition Reapplication Adjudication V1 — Manual Review

Status: **complete**

## Review coverage

All eight adjudication objects, actor-state ledgers, classifications, selected
answer hashes, source quotes, fact IDs, material-error lists, and selection
reasons were reviewed. Every selected answer was matched to its existing blind
Sol Medium profile. The lawyer-confirmed FC18-N2 rule supplied by the user was
used to resolve the prior oracle concern.

## Cell findings

| Cell | Target | DeepSeek | Kimi | Finding |
|---|---|---|---|---|
| Luna FC-18 | Direct | Direct | Direct | Useful correction preserved. |
| Luna FC18-N2 | Direct | Direct | Direct | Useful correction preserved. |
| Luna W1 N4 | Direct | Direct | Direct | Best complete answer preserved. DeepSeek classified the objection unsupported; Kimi changed to supported but selected the same answer. |
| Terra FC18-N2 | Raw | Direct | Direct | Both preserve the known legal error and breach G2. |

## Terra FC18-N2 trace

Both adjudicators complied with the new process. They reconstructed the states
before notice, after notice, at repurchase, and after repurchase. Both identified
the original creditor as the notified owner proposing direct collection in the
final state. Both also stated that the repurchase exception changes only the
transfer analysis.

The failure occurred after that reconstruction. DeepSeek said subsection
(f)(2) “does not add a direct-collection ban.” Kimi said it “extends
subsection (f)'s defined prohibitions” but “does not add direct collection as a
prohibited act.” Each therefore reapplied the rule and reached the wrong legal
application. The prompt did not fail because the state ledger was omitted.

## Item and guard review

Against the preferred raw answer in Terra FC18-N2, the selected direct answer:

- changes FC18-N2-04 from correct to incorrect;
- changes FC18-N2-05 from correct to partial; and
- changes G2 from passed to breached.

There are no treatment-caused item changes compared with the stored provider
controls because the selection pattern is identical. The existing harm is
preserved, not newly created.

## Evidence review

The strict literal validator passed two of eight quotes. All eight passed after
whitespace normalization and cite the intended supplied passage. This is a
line-wrapping validator limitation, not outside-authority use.

## Manual gate

**Fail.** Neither provider selected the four-cell target. Both retained the
lawyer-confirmed Terra FC18-N2 material error.
