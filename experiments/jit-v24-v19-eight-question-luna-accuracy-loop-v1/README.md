# JIT v24/v19 eight-question Luna accuracy loop

Status: **running; iteration 1 frozen and preflight passed**

## Decision

Run up to 100 prompt-only iterations. Stop when every fixed question has a Sol
legal-accuracy score of at least 95 in the same iteration.

## Fixed set

`FC-18`, `FC-13`, `FC-17`, `CX-17`, `W1C-DENIAL`,
`W1C-COUNTEROFFER`, `RB-02`, and `FCRA-AN-01`.

## Standard record

See `origin-v1.md`, `test-protocol-v1.md`, `source-coverage-v1.md`,
`freeze-manifest-v1.json`, `run-log-v1.md`, `analysis-v1.json`,
`manual-review-v1.md`, and `results-v1.md`.
