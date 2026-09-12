# SQLite reranker, semantic, and hybrid comparison V2 — Run Log

Status: **complete**

- User authorized V2 on 2026-08-25.
- V1 remains a failed setup. No V1 output will be reused.
- Seven focused V2 tests pass.
- The exact semantic runner passed under `HF_HUB_OFFLINE=1`: it loaded with
  `local_files_only=True`, embedded one frozen question and candidate into
  384-dimension vectors, and produced a finite score.
- The reranker cache remains ready and its pinned model hash matches.
- No V2 treatment scoring has run.

## Execution

- Fresh R1 and S1 processes started concurrently.
- S1 completed first: 172 unique chunks embedded once and four full semantic
  rankings frozen.
- R1 completed four fresh top-ten rankings from 392 candidate inputs.
- No V1 candidate output was read or reused.
- The first H1 command used system Python 3.9 and stopped before output because
  `zip(..., strict=True)` requires Python 3.10+. The unchanged frozen builder
  then ran with repository Python 3.12. This invocation correction changed no
  input, method, or candidate.
- Four full hybrid rankings and 16 top-ten comparison cells froze.
- The analyzer completed 188 qrel-cell evaluations and selected C0 BM25.
- The primary analysis JSON retained summary and transition records but
  omitted its local full detail table. A separate reviewer-side builder wrote
  `qrel-review-v1.json` with all 188 rows and exact provenance. It changed no
  primary metric or decision.
- No model API call, paid call, scored-cell retry, replacement, or exclusion
  occurred.
