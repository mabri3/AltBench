# SQLite Adaptive Multi-Query Retrieval V1 — Run Log

Status: `complete`

- User authorization recorded on 2026-08-25.
- The target directory was new. The system Python 3.9 availability check could
  not import `tomllib`; the unchanged check passed under repository Python 3.12.
  This was a no-call runtime selection correction.
- `chatgpt` exposes `medium` effort. The exact configured model is
  `gpt-5.6-luna`; no fallback is allowed.
- The prompt diff and all four complete resolved initial prompts passed their
  nonnumeric construction review before evaluator access.
- All 47 qrels are exact candidate-visible spans inside the supplied known-law
  subsets. The exact B0 control and every control span passed hash and
  reconstruction checks.
- Nine focused no-call tests pass. Search, read, submission, duplicate merge,
  invalid-span, 8,000-character, candidate separation, and output-path gates
  pass. The ninth test is frozen to recompute all exact metrics and 47 paired
  qrel transitions after analysis.
- Four independent treatment sessions ran concurrently. All four produced a
  valid packet on attempt 1. No full-session retry occurred.
- The treatment used 15 model calls, 25 searches, 12 source-read requests, and
  four submissions. Three read requests were rejected because they exceeded
  4,000 characters. The sessions continued and submitted valid packets. These
  were bounded tool-use errors, not technical model failures.
- Packet sizes were 7,564, 7,699, 7,792, and 6,683 characters. All selected
  spans passed exact source, offset, text, and hash checks.
- The separate analyzer ran only after packets and traces were frozen. It
  evaluated 94 qrel cells and 47 paired transitions.
- Mean recall changed from `0.283333` to `0.583333`. The numeric gate passed.
  Manual review found one material recovered-to-missed loss, so the complete
  advancement gate failed.
- The post-run focused suite passed: `9 passed`.
- The full repository Python suite passed: `167 passed`. The frontend
  production build also passed. No browser demo was required because this
  experiment changed no application behavior.
