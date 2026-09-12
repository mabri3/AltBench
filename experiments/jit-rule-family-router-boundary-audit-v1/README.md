# JIT rule-family boundary and router audit

Status: **complete**

## Decision

The eight old question families are too coarse as single router destinations.
Six contain multiple process bundles, and 18 of 48 questions require more
than one translator. Use a multi-label process router. Keep prompts bounded by
actor, initiating event, required output, and clock origin.

## Main artifacts

| Artifact | Purpose |
|---|---|
| `results-v1.md` | Result and next test. |
| `router-cases-v1.json` | Frozen 48-question labels and 17 provisional translator scope cards. |
| `router-audit-output-v1.json` | Deterministic metrics and integrity result. |
| `run_router_audit_v1.py` | Reproducible no-model validator. |
| `historical-heldout-routes-v1.json` | Published held-out colors used in the post-hoc diagnostic. |
| `freeze-manifest-v1.json` | Exact input hashes and zero-call schedule. |

## Scope boundary

No model call, prompt mutation, legal answer, application change, commit,
push, or deployment was part of this audit.
