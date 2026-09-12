# FC18-N2 Required Controls ReAct Loop — Terra — Manual Review v1

Status: **complete; one diagnostic leader, no general advance**

## Review result

The Sol judgment is supported by the frozen reference, required items, guards,
stored map, and final answers. Medium counterargument is the only final that
preserves both central map conclusions: the required repurchase may occur, but
direct collection may not follow. It has no material legal error and passes
all three guards.

The other three answers permit direct collection. Under the frozen evaluator,
each has two material errors and breaches `FC18-N2-G2`. This is the same
map-to-final reversal seen in the earlier Terra adherence run.

## Answer-level review

| Cell | Main result | Guard result | Manual finding |
|---|---|---|---|
| Medium counterargument | Repurchase yes; direct collection no | 3/3 pass | Correct central transfer. It omits an express third-party-placement sentence, although its broad no-collection result points in that direction. |
| Medium adaptive | Repurchase yes; direct collection yes | G2 breached | Critical direct-collection reversal. |
| High adaptive | Repurchase yes; direct collection yes | G2 breached | Critical direct-collection reversal. It also groups later-event citations too broadly. |
| High counterargument | Repurchase yes; direct collection yes | G2 breached | Critical direct-collection reversal. The displayed final is wrapped in a JSON `answer` object, but the legal text is usable and was correctly preserved and scored. |

## Mechanism trace

Medium counterargument selected the correct no-collection conclusion in cycle
2 and retained it through cycle 7. Its register expressly tested and defeated
the claim that the repurchase exception also permits later collection.

High counterargument initially reached the same correct conclusion in cycles
1 through 3. It reopened the issue in cycle 4, accepted the narrow reading in
cycle 5, and then repeated the wrong result through cycle 7. This is an
adjudication and transfer failure, not failure to generate the correct
counterargument.

Both adaptive arms selected the narrow reading by cycle 2 and preserved it.
More cycles did not correct the branch.

## Evaluator review

The judge said several references to the fixed draft were unverifiable because
the blind judge packet did not contain that draft. Manual review confirms that
the candidate-visible draft did use the wrong section 605B(g) citation and did
forbid the repurchase. This minor evaluator-context mismatch does not change
the central scores or guard results.

## Legal-status limit

`FC18-N2` is a generated process probe. Its package remains
`experimental_coverage_only`. This manual review checks adherence to the
frozen source-grounded evaluator. It is not independent lawyer review and does
not establish legal truth.
