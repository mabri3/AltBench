# Five unseen FCRA pair selections with Sol Medium ranking — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-09-01 | packet-build FC-01–FC-05 | 1 | Sol Light packet construction (`low` adapter effort) | 5/5 packets | no | `packet-build-v1/` | no |
| 2026-09-01 | Luna answers FC-01–FC-05, both arms | 1 | 10 fresh answer calls | 10 usable answers | no | `run-v1/luna/` | no |
| 2026-09-01 | Luna selector FC-01–FC-05 | 1 | 5 blinded selection calls | 5 usable selections | no | `run-v1/selector/` | no |
| 2026-09-01 | Sol Medium judge FC-01–FC-05 | 1 | 5 blinded ranking calls | 5 usable rankings | no | `run-v1/sol-medium-judge/` | no |

## Deviations from frozen protocol

The repository adapter does not expose the literal `light` effort label. The
requested Sol Light packet-builder role therefore used `gpt-5.6-sol` at its
lowest supported `low` effort. The unsupported `light` preflight attempt made
no model call and was corrected before packet construction. This mapping is
recorded in `preflight-v1.json` and `freeze-manifest-v1.json`.

Sol returned 0–10-looking numeric profiles in FC-02 through FC-05 although the
frozen schema permits 0–100. The outputs were non-empty and the ranked labels
were valid, so no quality retry was allowed. Numeric profiles are reported as
raw per-cell observations and are not pooled or compared across cells.
