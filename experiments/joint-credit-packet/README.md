# Joint-Credit Full Packet, Version 1

Status: draft for user and lawyer review; not frozen; no model calls authorized

Review date: `2026-08-16`

## Purpose

This packet tests whether a source-grounded audit helps a model use matched
rules, analogous examples, and an ordered playbook on a new legal family. The
held-out family covers spouse signatures, joint-application intent, notices to
multiple consumers, and a spouse consumer-report pull.

## Exact definition of the full packet

For this experiment, **full packet** means the following four candidate-facing
pieces and nothing else:

1. The official sources listed in `authority-manifest-v1.md`, loaded as the
   frozen authority packet.
2. `matched-rule-summary-v1.md`.
3. `casebook-v1.md`.
4. `playbook-v1.md`.

The full packet does not include:

- `audit-instructions-v1.md`;
- a candidate draft or prior answer;
- the held-out matter checklist or reference analysis;
- the judge prompt or judgment;
- a worksheet or claim ledger;
- Workspace, research, routing, or plugins; or
- any source not listed in the frozen protocol.

The audit conditions receive the same underlying candidate packet as their
paired draft, plus the exact stored draft and `audit-instructions-v1.md`.

## Pieces for review

| File | Audience | Function |
|---|---|---|
| `authority-manifest-v1.md` | Candidate and reviewer | Exact official sources and provisions to fetch and freeze. |
| `matched-rule-summary-v1.md` | Candidate and reviewer | Concise legal propositions matched to the test family. |
| `casebook-v1.md` | Candidate and reviewer | Different-fact analogous and non-analogous examples. |
| `playbook-v1.md` | Candidate and reviewer | Ordered method for analyzing a new matter. |
| `audit-instructions-v1.md` | Audit conditions only | Generic source-grounded review and revision instructions. |
| `evaluator-controls-v1.md` | Reviewer and judge only | Held-out matters, private issue checks, and packet-coverage audit. |
| `test-protocol-v1.md` | Operator and reviewer | Proposed A/B/C/D comparison and later parallel execution. |

## Held-out matters

- `RB-16`: blanket spouse guarantee for business credit.
- `RB-17`: evidence of intent for joint credit.
- `FC-07`: multiple consumers and score disclosures.
- `CX-12`: spouse consumer-report pull in business lending.

The teaching examples use different facts. No candidate-facing packet file may
identify a held-out ID, reproduce a held-out question, or provide a canned
answer to one.

## Review boundary

This is experiment content, not legal advice or a complete statement of ECOA,
Regulation B, FCRA, Regulation V, privacy law, state property law, or current
circuit law. Review and correct the packet before it is frozen. No packet item
becomes an application default merely because the later experiment scores
well.
