# Wave 1B: Offline FCRA corpus skill — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-20 | local | 1 | Main build | valid: 11 artifacts, 12 anchored rules, 3 packets | no | `main-run-v1/validation.json` | no |
| 2026-08-20 | /root/forward_test | 2 | Fresh-context build | setup failure: exit 126; script lacked execute permission | yes, setup only | no output created | no |
| 2026-08-20 | /root/forward_retry | 3 | Fresh-context retry | valid: exit 0; 12 anchored rules and 3 packets | no | `fresh-run-v1/validation.json` | no |
| 2026-08-20 | local | 4 | Recursive comparison | 11/11 files and all bytes identical | no | corpus tree hash `c479c0bb147867a3102f9218df901e08a326b907b258fe9b2101ed73414997d4` | no |

## Deviations from frozen protocol

The first fresh attempt used the executable path supplied by the skill and
failed before corpus creation because the new script did not have execute
permission. The owner corrected the file mode and reran only the failed setup.
Source text and script content did not change. The failed setup remains above.
