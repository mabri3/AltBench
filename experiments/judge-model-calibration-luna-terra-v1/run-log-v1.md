# Luna and Terra Medium judge calibration against Sol Medium — Run Log, Version 1

Status: **stopped after failed Sol first pass**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-23 | preflight-terra | 1 | Exact model and effort probe | `gpt-5.6-terra / medium` returned `TERRA_OK`; 11,677 reported tokens; 5.15 s. | No | Task execution trace | No |
| 2026-08-23 | sol-package-r1-all | 1 | Four package-only judgments | All four model outputs were schema-valid, but local normalization raised `KeyError: 'label_map'` because the new schedule stores the map directly. | No model retry | Exact attempt output files and manifest | Runner defect; local normalization repair only. |
| 2026-08-23 | sol-package-r1-all | local repair | Normalize four exact stored outputs | All four became complete; no score, ranking, prose, or model output changed. | Not applicable | Manifest `local_recovery` records | No model retry. |
| 2026-08-23 | sol-sample-r1-all | 1 | Four sample-only judgments | All four completed. | No | Exact attempt outputs and manifest | No. |
| 2026-08-23 | first-pass-analysis | 1 | Apply frozen gates | Both contexts `not_ready`; stop repetition 2 and all Luna/Terra calls. | No | `analysis-v1.json` | No. |

## Deviations from frozen protocol

The package-only runner expected a nested `label_map` field even though this
experiment froze the label map directly. The model outputs were complete and
schema-valid. The repair changed only local normalization and reused the exact
stored outputs. It caused no model retry and changed no score, ranking, or
finding text. This does not affect the legal comparison, but it is preserved as
an execution defect.
