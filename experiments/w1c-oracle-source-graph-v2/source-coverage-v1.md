# W1C Oracle Source Graph V2 — Source Coverage and Closure Audit

Status: **pass — deterministic no-call audit**

The three packets are derived from the frozen reviewed Oracle packets. The
Regulation B excerpts and authority-unit quotations are copied as exact text.
The packets contain no private evaluator controls, answers, scores, or audit
findings.

| Matter | Retained graph authority | Removed or not copied | Closure additions |
|---|---|---|---|
| W1C-DENIAL | Regulation B denial, timing, content, reasons; FCRA A1-A10 and A24-A25 | A20-A23, A26-A29 and unrelated Regulation V material | A1, A7-A10, A24-A25 parents retained |
| W1C-COUNTEROFFER | Regulation B counteroffer and notice; FCRA A1-A10 and A24-A25; Regulation V A11-A21 and A27-A29 | A22-A23, A26, and unrelated account-review material | A14 parent duty, A27-A29 exception components, A24-A25 purpose chain |
| W1C-ACCOUNT | Regulation B account action, timing, content; FCRA A1-A10 and A24-A26; Regulation V A22 and A20 | A15-A21 and A23, except A11-A14 parent duty text needed by A22's cross-reference | A11-A14 parent duty and A24-A26 purpose chain |

W1C-DENIAL and W1C-COUNTEROFFER do not contain A26. This avoids the
unrelated account-review unit in those matters.

The no-call audit checks the exact retained unit set, dependency closure,
unique unit identifiers, and SHA-256 hashes for the four clean official source
files. The machine-readable result is in
`graph-authority/source-selection-audit-v1.json`.
