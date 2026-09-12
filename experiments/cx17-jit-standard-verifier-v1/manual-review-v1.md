# CX-17 law-neutral verifier rerun — Manual Review, Version 1

Status: **complete**

## Review coverage

Reviewed all six stored JIT answers, six JIT maps, six verifier ledgers, six
constrained revisions, and six paired Sol judgments. Hashes were checked for
all answer pairs. The relevant frozen source packet and prior N3/N4 findings
were also checked. No sampling was used. This is a research review, not lawyer
review.

## Material answer findings

| Cell | Finding | Treatment-caused? | Severity |
|---|---|---:|---|
| CX-17 | The judge found that “reasons must come from the lower scoring system” is too categorical and that the answer does not state the unresolved exact ECOA wording clearly enough. | No; both texts are identical | Material |
| CX17-N1 | No material finding. | No | None |
| CX17-N2 | No material finding. | No | None |
| CX17-N3 | The verifier did not flag or change the previously identified statement about a score provider's possible disclosure duty under § 1681g(f)(5). | No new error; known issue retained | Material detection miss |
| CX17-N4 | The verifier did not repeat the broad verifier's immediate-notice rewrite. The judge still found one ambiguous sentence about the 30-day written-confirmation timing. | No; both texts are identical | Partial item |
| CX17-N5 | No material finding. | No | None |

## Verifier-ledger findings

- All six ledgers said `Authorized changes: None`.
- The ledgers preserved useful uncertainty and did not convert missing facts
  into assumed triggers.
- N3 discussed missing contact data and documentation advice. It did not test
  the actor attached to § 1681g(f)(5), which was the target repair.
- The constrained revision followed its instruction exactly and reproduced
  each JIT answer without a byte change.

## Item transitions

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 56 | All correct items stayed correct |
| partial → partial | 2 | CX-17 reason wording; N4 confirmation timing |
| incorrect or missing → correct | 0 | None |
| correct → incorrect or missing | 0 | None |

## Evaluator review

The paired judge handled identical texts correctly and returned identical
scores, findings, and required-item states in every cell. It did not repeat the
prior run's N3 material-error classification. This is cross-call judge
variation, not evidence of a repair, because the N3 answer hash is unchanged.
The same-call paired result remains valid: delta `0.000`.

## Manual gate

**Fail.** The treatment caused no new material error, but it did not produce a
positive mean delta, did not win four questions, and did not remove the target
N3 issue.
