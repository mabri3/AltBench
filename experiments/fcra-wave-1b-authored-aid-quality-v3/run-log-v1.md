# Wave 1B v3 — Run Log

Status: **focused correction running**

| Time | Attempt | Event | Outcome | Artifact | Deviation? |
|---|---:|---|---|---|---|
| 2026-08-20 | 0 | Ran new authored-aid validator against v2 package. | Failed as expected because no public coverage plan existed. | `../fcra-wave-1b-legal-aids-v2/workspace-v2/validation/authored-aids-validation.json` | No |
| 2026-08-20 | 1 | Fresh public build from skill revision frozen in `freeze-manifest-v1.json`. | Structural and first-generation authored-aid validators passed. | `forward-run-v1/validation/` | No |
| 2026-08-20 | 1 | Independent reviewer made a public source inventory, then reviewed the aids. | Failed: compound exception authority hid § 1022.74(a); multiple-score rule lacked exact authority; score-factor cross-reference was incomplete; several exclusions lacked public-scope support. | `initial-public-review-v1.md` | No |
| 2026-08-20 | 1 | Builder began to correct `forward-run-v1` in place before the stop message took effect. | v1 is retained as diagnostic material but is not valid passing evidence because it no longer exactly matches the reviewed candidate. | `forward-run-v1/` | **Yes: preservation defect** |
| 2026-08-20 | 2 | Froze focused skill and scope correction. | Added atomic authority, source-branch inventory, exact scope linkage, authority dispositions, and new review gates. | `freeze-manifest-v2.json`; `forward-scope-v2.md` | Allowed focused correction |

No candidate-answer or judge call is authorized.
