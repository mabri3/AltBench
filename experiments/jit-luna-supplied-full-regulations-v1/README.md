# Luna JIT with supplied full Regulation B and Regulation V texts

Status: **failed setup; no hypothesis result**

## Decision

The no-call source gate failed. The supplied files contain full Regulation B
and Regulation V text, but not the operative FCRA statute needed by three of
the four questions. No model or judge call ran. Read `results-v1.md` first.

## Purpose

Test whether promoted JIT map v24 with revision v19 can use complete, uncut
legal texts for the four established Luna Medium questions without source
reduction.

## Standard record

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | Discussion history and reason for the test. |
| `test-protocol-v1.md` | Planned design and mandatory no-call gate. |
| `source-coverage-v1.md` | Exact reason the source packet failed. |
| `freeze-manifest-v1.json` | Source, prompt, model, and no-call record. |
| `run-log-v1.md` | Promotion and source-preflight events. |
| `analysis-v1.json` | Machine-readable failed-setup result. |
| `manual-review-v1.md` | Manual source-review status. |
| `results-v1.md` | Decision, integrity, and smallest valid repair. |

## Scope boundary

Only the two user-supplied files were eligible as candidate sources. Adding
FCRA statutory text, narrowing the evaluator, or dropping questions requires a
new experiment version.
