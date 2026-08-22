# Wave 1B v4: Question-first indexed legal aids — Source Coverage

Status: **public preflight passed**

The frozen raw-source pool contains the relevant FCRA adverse-action definition
and notice provision plus Regulation V scope, definitions, and general trigger.
It also contains many unrelated provisions. That breadth is deliberate. The
builder must select the smallest sufficient subset after reading Q1.

## Leakage gate

- No private answer, required-item map, critical guard, or oracle selection is
  available to the builder.
- No prior FCRA candidate aid or review is available to the builder.
- Missing Regulation B authority must be recorded as a source boundary.
- The public question itself is candidate-visible by design.

## Gate

Pass for a public-only skill forward test. Final question coverage and legal
accuracy require independent source-grounded review.
