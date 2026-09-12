# SQLite reranker, semantic, and hybrid comparison — Run Log, Version 1

Status: **failed setup; stopped before qrel analysis**

- Authorization received on 2026-08-24.
- The standard scaffold was created.
- Six focused tests failed before implementation because required experiment
  scripts did not exist.
- After implementation, all six focused tests passed.
- The reranker cache passed a local two-passage scoring probe.
- The semantic cache initially failed an offline probe because its standard
  cache layout was incomplete. Its existing preparation path completed the
  ignored cache without a code or dependency change. A local 384-dimension
  query-embedding probe then passed.
- No treatment scoring has run.

## Preserved execution attempts

- R1 and S1 started concurrently from the frozen pool.
- R1 completed four cells and froze
  `reranker-output-v1.json` with SHA-256
  `1186e3d03b1e7ffd3d632bbc95ec2d20a7451d2d7c6660b4c97925bb37676944`.
- S1 attempt 1 failed before model construction or candidate scoring. Setting
  `HF_HUB_OFFLINE=1` did not make FastEmbed use the present Hugging Face
  snapshot.
- Correction attempt 1 had prepared the ordinary cache before freeze and
  passed a connected local probe, but it did not make strict offline loading
  work.
- Correction attempt 2 added an ignored cache-layout symlink. The same offline
  loader failure repeated before scoring.
- No semantic, hybrid, merged, or qrel-analysis output exists. Do not interpret
  or pool the completed R1 cells as a comparison result.

## Blocker

The frozen semantic runner must pass `local_files_only=True` to FastEmbed.
Repository rules require a new version and user direction after the repeated
environment blocker. V1 remains a failed setup.
