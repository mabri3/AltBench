# Swappable SQLite law-level retrieval probe — Run Log, Version 1

Status: **complete; no retries or deviations**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-24 | setup | 1 | FTS5 gate | SQLite 3.51.0 FTS5 passed | n/a | In-memory probe | No |
| 2026-08-24 | plugin | fail-first | Focused tests | 29 failed, 1 passed against stub | n/a | Expected fail-first evidence | No |
| 2026-08-24 | plugin | completed | Focused and host tests | 31 plugin tests and 18 existing host/Memory tests passed | n/a | Plugin ready for explicit selection | No |
| 2026-08-24 | preflight | 1 | Source, qrel, contract, separation, and schedule gates | Passed; frozen, not run | no | Freeze manifest | No |
| 2026-08-24 | W1C-DENIAL::L0 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json` | No |
| 2026-08-24 | W1C-DENIAL::S0 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json`, `host-trace-v1.json` | No |
| 2026-08-24 | W1C-DENIAL::S1 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json`, `host-trace-v1.json` | No |
| 2026-08-24 | W1C-COUNTEROFFER::L0 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json` | No |
| 2026-08-24 | W1C-COUNTEROFFER::S0 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json`, `host-trace-v1.json` | No |
| 2026-08-24 | W1C-COUNTEROFFER::S1 | 1 | Retrieval | Usable; exact provenance; same source set as S0 by frozen route | no | `raw-results-v1.json`, `host-trace-v1.json` | No |
| 2026-08-24 | RB-02::L0 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json` | No |
| 2026-08-24 | RB-02::S0 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json`, `host-trace-v1.json` | No |
| 2026-08-24 | RB-02::S1 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json`, `host-trace-v1.json` | No |
| 2026-08-24 | FCRA-AN-01::L0 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json` | No |
| 2026-08-24 | FCRA-AN-01::S0 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json`, `host-trace-v1.json` | No |
| 2026-08-24 | FCRA-AN-01::S1 | 1 | Retrieval | Usable; exact provenance | no | `raw-results-v1.json`, `host-trace-v1.json` | No |
| 2026-08-24 | analysis | 1 | Frozen analyzer | 12 cells reproduced; S1 observed leader | no | `analysis-v1.json` | No |

## Deviations from frozen protocol

None. A direct `python3` repository-discovery probe failed because
the system interpreter did not include the project package. The same read-only
probe passed under `uv run python`. This was not an experimental call or a
protocol change. The direct experiment runner uses the already-installed
`tomli` compatibility import because system Python 3.9 lacks `tomllib`.
