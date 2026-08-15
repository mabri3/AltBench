# Progress — AltBench Retrieval Reliability Repair

Update this file after each accepted block. Do not batch updates.

- [x] Block 0: Reconcile repository state and record authorization — done. Preserved pre-existing changes; original `config/harness.toml` SHA-256 is `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- [x] Block 1: Add and run the fail-first deterministic retrieval contract — done. Baseline failed all three tests for the diagnosed source extraction, natural-language lexical search, and single-header candidate reasons.
- [x] Wave 1A: Extract meaningful HTML source content — done. `uv run pytest -q tests/test_retrieval_quality.py -k cfpb_html` passed.
- [x] Wave 1B: Rank token-based lexical passages and candidates — done. Lexical quality, Memory strategy, and exact-offset checks passed.
- [x] Wave 1C: Project trace diagnostics into Run History — done. `uv run pytest -q tests/test_run_history.py` passed with 9 tests.
- [x] Wave 1 integration check — done. `uv run pytest -q tests/test_retrieval_quality.py tests/test_memory_strategies.py tests/test_run_history.py` passed with 13 tests.
- [x] Wave 2D: Repair browser-search transport — done. Plugin suite passed 7 tests; live Brave returned three usable CFPB results within 20 seconds.
- [x] Wave 2E: Bound and balance semantic retrieval — done. Plugin suite passed 4 tests; two live 32-chunk calls completed in about 15 seconds and returned both source IDs.
- [x] Plugin live readiness gates — done. Both cleaned CFPB URLs loaded with regulation text; named historical runs expose semantic timeout and browser no-result diagnostics.
- [x] Sol Medium combined review — done. Read-only review found extraction priority, response-envelope projection, diagnostic privacy, and malformed-URL defects; all were corrected within approved scopes.
- [x] Routed correction wave — done. Focused regressions passed after the review corrections.
- [x] Full repository and plugin verification — done. Root suite 61 passed; Python compilation, Vite build, diff check, and all four plugin suites passed.
- [x] Literal browser smoke acceptance — done after the authorized default-provider correction. Run `7ad5b44b613f48598ef0e9ad025d99cd` used `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`; both arms returned answers, Evaluate became enabled, cleaned CFPB sources were frozen, and no stage/plugin/memory/source/search error was recorded.
- [ ] Three matched trials for each of five conditions — pending; blocked by required live model credentials and failed answer-producing smoke gate.
- [x] Restore exact original Harness configuration — done. `config/harness.toml` SHA-256 remains `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- [ ] Final comparison — pending; the repaired smoke gate passes, but the matched replacement trials remain a separate run task.
