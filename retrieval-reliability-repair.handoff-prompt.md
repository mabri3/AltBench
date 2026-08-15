# Paste-Ready Prompt — Repair AltBench Retrieval Reliability and Repeat the Plugin Comparison

You are the coordinating Codex agent in `/Users/bharris/Documents/ChatGPT/AltBench`. Implement the approved retrieval-reliability checkpoint completely, verify it, then run the authorized matched replacement experiment. The user explicitly approved source cleanup, token-based lexical search, repaired reranker candidates, visible Run History diagnostics, a fail-first retrieval probe, and the matched rerun. They also require Terra High implementers and Sol Light or Medium review. Use `gpt-5.6-terra / high` for every implementation worker and one separate `gpt-5.6-sol / medium` worker for combined review. Do not use Luna. Do not silently substitute any model or effort.

Use the `senior-mindset`, `demo-first`, `parallel-plan-executor`, `practical-simplicity`, and `progressive-context-shaping` skills. Read every selected skill fully. Use bounded coding agents in this task and one shared working tree. Workers must not spawn agents.

## Resume protocol

Before starting, read `retrieval-reliability-repair.handoff-progress.md`. Do not redo a line marked `done`; start at the first pending line. If a completed line's verification now fails, stop and report instead of reapplying it.

After each block, run its verification and immediately change only that progress line from `- [ ] ... — pending` to `- [x] ... — done`. On failure, write `— FAILED: <specific evidence>` and follow the blocker policy. Do not batch progress updates.

## Required repository preflight

Read, in order:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. relevant entries in `decisions.md`, including the invalidated plugin score batch
5. `retrieval-reliability-repair.handoff-plan.md`
6. `src/altbench/sources.py`
7. `src/altbench/memory.py`
8. `src/altbench/history.py`
9. `src/altbench/plugins.py`
10. `tests/test_memory_strategies.py`
11. `tests/test_run_history.py`
12. `plugins/browser-search/src/browser_search.py`
13. `plugins/browser-search/tests/test_browser_search.py`
14. `plugins/semantic-retrieval/src/plugin.py`
15. `plugins/semantic-retrieval/tests/test_retrieval.py`

Run `git status --short`. Preserve every pre-existing change. Current known user changes include Run History comparison work in `src/altbench/history.py`, `tests/test_run_history.py`, `web/src/App.tsx`, `web/src/styles.css`, and `web/src/types.ts`, plus control-plane and Harness edits. Recheck actual status; do not assume this list is complete.

Capture the exact current `config/harness.toml` text and SHA-256. Restore those exact bytes after the experiments. Record this task's implementation authorization in `current.md` before application edits. Do not commit, push, deploy, delete historical runs, rewrite judgments, or change annotations.

## Routing and ownership

Use this fixed policy:

```yaml
parallel:
  optimize_for: quality
  max_agents: 3
  workers:
    - name: terra-high
      role: implementer
      provider: codex
      model: gpt-5.6-terra
      effort: high
      max_concurrent: 3
    - name: sol-medium-review
      role: reviewer
      provider: codex
      model: gpt-5.6-sol
      effort: medium
      max_concurrent: 1
  review:
    policy: risk-based
```

Report the resolved pools, ownership, waves, and runtime cap before dispatch. A worker edits only its listed files. No worker reviews its own work.

## Block 1 must run first and alone

Send one Terra High worker this exact ownership:

- write: `tests/fixtures/cfpb-regulation-page.html`, `tests/test_retrieval_quality.py`
- read: `src/altbench/sources.py`, `src/altbench/memory.py`
- do not edit implementation files

It must create a compact representative CFPB HTML fixture with header/navigation/sidebar noise and a `div#content__main` containing the regulation heading plus prequalification, 30-day notice, 90-day counteroffer, and specific-reasons paragraphs.

It must create exactly these tests:

- `test_cfpb_html_prefers_content_main_over_site_navigation`
- `test_natural_language_lexical_search_finds_regulation_passages`
- `test_builtin_lexical_candidates_cover_distinct_relevant_passages`

The tests must enforce meaningful main-content extraction, descriptive multi-term search over separated words, multiple relevant built-in candidates, and exact source offsets. Run:

```bash
uv run pytest -q tests/test_retrieval_quality.py
```

The current code must fail all three tests for the diagnosed reasons. Save the output in the progress file summary. If any test passes unexpectedly or fails for an environment/import reason, stop and correct the contract or environment before implementation.

## Wave 1 — three Terra High implementers

After the expected failures, dispatch these three chunks concurrently.

### Source owner

Write only `src/altbench/sources.py`.

- If HTML contains `id="content__main"`, return visible text only from that element while ignoring nested `nav`, `aside`, `header`, and `footer`.
- Otherwise, if it contains `<main>`, return visible text from `<main>` with the same nested chrome exclusions.
- Otherwise keep the current full visible-text fallback.
- Continue ignoring `script`, `style`, and `noscript`.
- Do not add host-specific URL checks or dependencies.
- Do not change local text, URL security, redirects, limits, IDs, hashes, timestamps, or provenance contracts.

Verify:

```bash
uv run pytest -q tests/test_retrieval_quality.py -k cfpb_html
```

### Memory owner

Write only `src/altbench/memory.py`.

- Add one private deterministic lexical passage helper used by both `_search` and `_lexical_candidates`.
- Tokenize with `[A-Za-z0-9]+`, casefold, remove terms shorter than three characters, and remove a small fixed English stop-word set that includes `the`, `and`, `for`, `that`, `with`, `from`, `what`, `when`, `where`, `which`, `this`, `into`, `uses`, and `provide`.
- Create 900-character windows centered 225 characters before each meaningful term occurrence and clamp them to source bounds. Allow multiple windows per source and deduplicate identical bounds.
- Rank by distinct term coverage, total term occurrences, exact normalized phrase presence, source order, then start offset.
- Preserve exact `SourceRecord.text[start:end]` slices.
- Keep `_search` within its existing total character/result bounds and offset-label format.
- Return up to eight 900-character `_lexical_candidates` across all sources.
- Return no result for a query with no meaningful terms.
- Add no embedding, database, helper model, legal phrase list, or dependency.

Verify:

```bash
uv run pytest -q tests/test_retrieval_quality.py -k 'lexical_search or lexical_candidates'
uv run pytest -q tests/test_memory_strategies.py
```

### History owner

Write only `src/altbench/history.py` and `tests/test_run_history.py`. Preserve the accepted readable-comparison changes already present in both files.

- Reuse the existing observation `diagnostics: string[]` and frontend UI. Do not edit frontend files.
- Associate trace events with the turn window between `turn_started` and its last `turn_finished`, preferring explicit matching `turn` fields.
- Project: `plugin_error`, `stage_error`, `stage_iteration_bound`, `memory_operation_error`, `memory_operation_rejected`, `search_error`, `source_fetch_rejected`, `research_no_progress`, and `search_bound_reached`.
- Project non-empty `response.result.errors` inside successful `plugin_operation` events.
- Format only safe short fields: event type, arm, stage, plugin, status, error/reason, and limits.
- Never expose requests, queries, payloads, prompts, sources, answers, raw output, credentials, or headers.
- Bound each message at 500 characters and each observation at 50 messages, with one truncation message.
- Keep malformed history nonfatal and CSV safe.
- Add focused tests for event families, plugin result errors, turn isolation, truncation, and private-content exclusion.

Verify:

```bash
uv run pytest -q tests/test_run_history.py
```

At the wave boundary, inspect all diffs and ownership, then run:

```bash
uv run pytest -q tests/test_retrieval_quality.py tests/test_memory_strategies.py tests/test_run_history.py
```

Do not start Wave 2 unless this passes.

## Wave 2 — two Terra High plugin owners

### Browser-search owner

Write only:

- `plugins/browser-search/src/browser_search.py`
- `plugins/browser-search/tests/test_browser_search.py`

Replace the blocked DuckDuckGo HTML page with Brave Search fetched through Playwright's bounded `APIRequestContext`. Parse the server-rendered HTML in a local page with JavaScript disabled. Do not navigate the Chromium page to Brave because preflight proved that path receives a CAPTCHA. Extract external result anchors and nearby result text, reject Brave/internal/navigation links, and pass all rows through `normalize_hits`.

Preserve the protocol, result limits, 20-second maximum, one external-call count, error reporting, no-credential manifest, and process isolation. Add a compact fixture or mocked-response test. Automated tests must not use live search.

Verify:

```bash
(cd plugins/browser-search && uv run pytest -q)
```

### Semantic owner

Write only:

- `plugins/semantic-retrieval/src/plugin.py`
- `plugins/semantic-retrieval/tests/test_retrieval.py`

Keep the current BGE model and protocol. Replace first-source-until-global-cap chunk collection with deterministic round-robin chunk collection across valid sources. Add a test showing a tight global cap covers both sources and preserves exact offsets. Do not add a daemon, persistent service, host timeout change, new model, dependency, or external cache.

Verify:

```bash
(cd plugins/semantic-retrieval && uv run pytest -q)
```

## Live readiness gates

After Wave 2:

1. Run browser search for `site:consumerfinance.gov Regulation B 1002.9 adverse action notice specific reasons`. Require at least one usable `consumerfinance.gov` result within 20 seconds.
2. Load the two CFPB URLs through the repaired `DirectSourceLoader`.
3. Invoke semantic retrieval twice with the benchmark question, both cleaned sources, `max_results = 8`, `chunk_chars = 900`, and `max_chunks = 32`. Each call must finish in under 25 seconds. The focused tests must prove source-balanced chunk sampling; the live output must include relevant authority and no timeout.
4. Read existing runs `70c81c765ea4440a967ad377e287fce4` and `3d6989d12ef84979a7485031b41dabca` through `RunHistoryStore`. Their observation diagnostics must now expose the recorded semantic timeout and browser no-result conditions.

If either live plugin gate fails, make at most two distinct correction attempts inside that plugin owner's original files. If the second attempt fails, update `current.md` and `decisions.md`, mark progress failed, and stop before benchmark runs.

## Combined review

Dispatch one separate read-only Sol Medium reviewer over the accepted combined diff. Give it the request, this prompt, worker reports, focused results, and live gate evidence. Require concrete findings with file and line references for:

- extraction fallback and provenance;
- exact offsets and lexical determinism;
- hidden legal policy or benchmark hardcoding;
- diagnostic privacy and turn isolation;
- browser validation and honest failures;
- semantic source balance and latency;
- lost pre-existing changes or ownership violations;
- missing hostile-output or assembled-lifecycle tests.

Route material fixes to the original Terra High owner. Keep corrections inside original scopes. Re-run affected focused checks.

## Full acceptance

Run:

```bash
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
(cd plugins/browser-search && uv run pytest -q)
(cd plugins/semantic-retrieval && uv run pytest -q)
(cd plugins/cross-encoder-reranker && uv run pytest -q)
(cd plugins/refinement && uv run pytest -q)
```

Then start AltBench and perform one literal browser smoke run. Confirm both answers, relevant cleaned source text, relevant lexical candidates, visible diagnostics, successful evaluation, and no browser console errors.

## Authorized matched replacement experiment

Run three sequential evaluated trials for each of five conditions. Use the same:

- `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`;
- Regulation B benchmark question;
- two CFPB URLs;
- prompt hashes;
- `lexical_tools` Memory;
- `carry_stage_notes = true`;
- `first_fetchable` selection.

Run only one external plugin condition at a time. Exclude document ingestion. Set semantic `max_chunks = 32`.

Conditions:

1. built-in lexical control;
2. browser-search instead of built-in research transport;
3. semantic-retrieval plus built-in lexical candidates;
4. cross-encoder-reranker over repaired built-in candidates;
5. refinement stages by themselves.

Use these frozen prior Harness files as the exact condition templates:

- control: `.altbench/runs/9ae80ca82f664053a352bd1714eceef5/harness.toml`
- browser: `.altbench/runs/3d6989d12ef84979a7485031b41dabca/harness.toml`
- semantic: `.altbench/runs/c530b3ce9dd14c79b8f4502a3f372184/harness.toml`
- reranker: `.altbench/runs/5043891d9d2d40f887b7a7eb00759502/harness.toml`
- refinement: `.altbench/runs/22bc03bb7c9d4d4f933f46b76fa8c263/harness.toml`

Change only semantic `max_chunks = 256` to `max_chunks = 32` and the code/plugin hashes naturally produced by this repair.

Use this exact order:

1. repetition 1: control, browser, semantic, reranker, refinement;
2. repetition 2: semantic, reranker, refinement, control, browser;
3. repetition 3: refinement, control, browser, semantic, reranker.

Run one benchmark at a time. Evaluate both answers after each run. Record run IDs immediately. Do not count a crash or timeout as a quality trial. Diagnose before retrying.

For each run, audit source contents, retrieval/candidate offsets, browser hits/errors, semantic timeouts, reranker inputs, trace diagnostics, exact judge inputs, and blinded mapping. Then report per-condition means for Raw, Staged, delta, calls, tokens, latency, and cost. Also report diagnostic counts and whether relevant legal passages reached Staged. Do not promote or reject a plugin automatically.

Restore the exact original `config/harness.toml` bytes and verify its saved SHA-256 after the last run.

## Do not

- Do not use Luna.
- Do not silently substitute Terra High or Sol Medium.
- Do not edit files outside assigned ownership.
- Do not change prompts, legal policy, rubric, judge, model, provider, effort, stage-note behavior, research selection, plugin contracts, or source provenance schemas.
- Do not add dependencies, a database, BM25 package, vector service, persistent plugin daemon, monitoring service, generalized extraction framework, or another search provider.
- Do not delete or rewrite historical artifacts or annotations.
- Do not weaken tests, hide failures, or count failed executions as scored trials.
- Do not commit, push, deploy, or send external communications.

## Blocker policy

Continue through small reversible uncertainty by reading the named code and choosing the smallest solution consistent with this prompt. Stop and report if a named path or signature differs materially, a required model is unavailable, ownership would overlap, fail-first behavior differs, a live plugin gate fails after two distinct corrections, full checks fail because of this work, or proceeding needs a new dependency, credential, payment, destructive action, deployment, commit, push, or material product decision.

Work through the progress file in order. Run each verification before marking a line done. At completion, reconcile `current.md`, `contextmap.md`, and append-only `decisions.md`. Report verified behavior, actual worker routing, files changed, checks run, live readiness evidence, review findings and corrections, all 15 new run IDs, comparison results, diagnostics, remaining uncertainty, and confirmation that the original Harness was restored. If supplied code context differs materially, stop instead of adapting silently.
