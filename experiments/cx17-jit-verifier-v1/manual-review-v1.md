# CX-17 JIT plus verifier paired experiment — Artifact Review, Version 1

Status: **complete for experiment evidence; not lawyer review**

## Review coverage

Root read all six verifier ledgers, all twelve scored answers, all six paired
judgments, the stop-relevant source passages, and the derived reference records
for N3 and N4. No lawyer or Opus review occurred.

## Material findings

| Question | Finding | Treatment effect |
|---|---|---|
| CX-17 | The verifier reopened a fixed score classification and added unsupported mortgage/AUS and small-volume uncertainty. | Aggregate -1.400; accuracy -3. |
| N1 | The verifier caught a map locator typo. The final answer gained no scored item and lost minor usefulness/support points. | Aggregate -0.350. |
| N2 | The ledger raised a narrow combined-system issue, but the final added a distracting aside. | Aggregate -0.600. |
| N3 | The verifier correctly removed a § 1681g(f)(5) creditor-duty error. | Aggregate +1.750; accuracy +3; source support +5; material error removed. |
| N4 | The verifier incorrectly said the immediate placement of the oral-confirmation disclosure was unresolved. The final copied that mistake. | Aggregate -3.900; accuracy -8; one new material error. |
| N5 | No legal defect needed repair. The rewrite remained correct but was slightly less precise and useful. | Aggregate -0.750. |

## Item transitions

The number of correct required items did not change. N4 item `CX17-05` was
partial in both arms. No critical guard changed from passed to breached.

## Evaluator review

The paired judgments are internally consistent with the stored answers and
controls. The key N4 judgment is supported by the frozen reference and the
text and structure of 12 C.F.R. § 1002.9(a)(2)(ii): the selected disclosure
must include the written-confirmation right when the creditor chooses oral
reasons. No score or gate was manually overridden.

The numeric scores remain Sol Medium judgments. They are not legal truth. The
derived controls retain their `experimental_coverage_only` limit.

## Mechanism conclusion

The verifier can repair an actor-and-duty attribution error, as N3 shows. The
same broad verifier also invents uncertainty and can overrule a correct map or
answer. Because the N4 ledger itself introduced the error, stronger final
transfer instructions alone would not repair this treatment.
