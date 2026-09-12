# Wave 1C Near-Neighbor Oracle VALL Forward Test — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-24 | packet-preflight | 1 | Deterministic Oracle VALL packet assembly | Failed before candidate packet completion | yes, after code correction | `FileNotFoundError`: teaching record path was resolved relative to the experiment twice; official Oracle excerpt build completed | no model call; setup attempt preserved |
| 2026-08-24 | packet-preflight | 2 | Source coverage and private-leakage validation | Failed validator rule | yes, after validator correction | All source checks passed and no private content matched; validator incorrectly treated the public question ID in the packet title as leakage | no model call; failed record preserved |
| 2026-08-24 | packet-preflight | 3 | Corrected source coverage and private-leakage validation | Passed, 10/10 packets | n/a | `validation/packet-preflight-v1.json`; every scored control maps to candidate-visible authority and no private content matched | no |
| 2026-08-24 | freeze | 1 | Freeze exact inputs, packets, drafts, controls, models, prompts, schemas, schedule, and counts | Passed | n/a | `freeze-manifest-v1.json`; 177 artifacts hashed; 30 successful calls expected | no |
| 2026-08-24 | candidate wave | 1 | Run ten Oracle VALL verifiers and ten revisions with Luna Medium | Passed, 20/20 usable outputs | n/a | `candidate-manifest-luna-v1.jsonl`; every call completed on attempt 1 | no |
| 2026-08-24 | judge wave | 1 | Run ten isolated absolute judgments with Sol Medium | Passed, 10/10 schema-valid judgments | n/a | `judge-manifest-sol-v1.jsonl`; every call completed on attempt 1 | no |
| 2026-08-24 | analysis | 1 | Validate frozen hashes, aggregate scores and slices, and complete full manual review | Complete; hypothesis failed | n/a | `analysis-v1.json`, `analysis-reconciliation-v1.json`, `manual-review-v1.md`, `results-v1.md` | no |

## Deviations from frozen protocol

No frozen-protocol deviation. Both attempts occurred before freeze and before
any model call. Attempt 1 changed only new-file path resolution. Attempt 2
showed that the public question ID, which is required for traceability, was the
only alleged leakage. The corrected rule still forbids the full question text,
reference answer, item text, and guard text.
