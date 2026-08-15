# AltBench Retrieval Reliability Repair — Handoff Plan

Date: `2026-08-14`

Status: Planned. The user approved this bounded checkpoint and requested a paste-ready implementation prompt. Application edits and reruns belong to the separate execution task.

Target routing: one `gpt-5.6-sol / medium` coordinator, Terra High (`gpt-5.6-terra / high`) implementation workers, and one separate `gpt-5.6-sol / medium` combined reviewer. Do not use Luna. Do not silently substitute models or effort.

## 1. Thesis

The 15 plugin trials cannot measure the value of the Staged harness because source loading, lexical retrieval, plugin candidate generation, browser search, semantic execution, and History diagnostics did not operate as labeled. The smallest useful repair is to make the two CFPB pages yield their main legal text, make both lexical paths return relevant exact source slices, make the two failed command plugins complete their intended work, and expose recorded failures in Run History. Only after direct probes pass should AltBench repeat the matched plugin comparison.

## 2. Payoff moment

The operator opens a repaired run and sees that Staged received the relevant CFPB prequalification, notice, timing, counteroffer, and specific-reasons passages; Run History shows any execution fault; and a new matched comparison can be interpreted without the earlier retrieval contamination.

## 3. Demo script

1. Run the new deterministic retrieval probe before implementation and observe three expected failures.
2. Load the two live CFPB regulation URLs. Confirm that each frozen source begins with its regulation content instead of site navigation.
3. Search with the same natural-language query shape used by the weak model. Confirm that lexical search returns relevant exact source slices from the legal body.
4. Generate built-in candidates. Confirm that multiple relevant passages—not two `0:900` page headers—are available to the reranker.
5. Run browser search for a known Regulation B query. Confirm at least one usable CFPB result.
6. Run semantic retrieval twice over both cleaned sources with `max_chunks = 32`. Confirm both calls complete inside the host's 30-second boundary and the candidate pool covers both sources.
7. Open Run History for historical browser and semantic runs. Confirm that existing trace failures now appear in each observation's Diagnostics section.
8. Run all repository and plugin checks, then run one literal browser smoke test.
9. Run three sequential evaluated trials for each corrected condition: built-in lexical control, browser search, semantic retrieval, cross-encoder reranking, and refinement. Restore the original Harness text afterward.
10. Report quality, calls, tokens, latency, cost, trace diagnostics, and whether each condition supplied relevant legal passages. Make no automatic promotion decision.

## 4. Build

### Block 0 — Coordinator preflight

The coordinator must:

- read `AGENTS.md`, `current.md`, `contextmap.md`, and the relevant entries in `decisions.md`;
- read this plan and `retrieval-reliability-repair.handoff-progress.md`;
- record the user's implementation authorization in `current.md` before application edits;
- capture `git status --short` and preserve every pre-existing change;
- capture the exact current `config/harness.toml` text and SHA-256 so it can be restored after experiments;
- confirm the five worker ownership scopes below do not overlap.

No commit, push, deployment, new dependency, prompt change, rubric change, or historical artifact mutation is authorized.

### Block 1 — Fail-first deterministic retrieval contract

This block runs first and alone.

```yaml
id: retrieval-contract
outcome: three tests reproduce the source-body, natural-language search, and bad-candidate failures
depends_on: []
write:
  - tests/fixtures/cfpb-regulation-page.html
  - tests/test_retrieval_quality.py
read:
  - src/altbench/sources.py
  - src/altbench/memory.py
risk: low
implementer: terra-high
reviewer: sol-medium-combined
check: uv run pytest -q tests/test_retrieval_quality.py
provides: frozen fail-first contract for source and memory workers
```

The compact HTML fixture must contain a site header, a large navigation/sidebar block, `<div id="content__main">`, and representative CFPB legal paragraphs. It must not copy a whole live page.

Create exactly these behavioral tests:

1. `test_cfpb_html_prefers_content_main_over_site_navigation`
   - load fixture HTML through `DirectSourceLoader` with `httpx.MockTransport`;
   - require the regulation heading and legal paragraphs;
   - reject `Submit a Complaint`, `Open the main menu`, `Table of Contents`, and footer text.
2. `test_natural_language_lexical_search_finds_regulation_passages`
   - use a descriptive multi-term query whose words are separated in the source;
   - require non-empty labeled results containing prequalification/application/adverse-action authority;
   - verify every label's offsets reproduce the unchanged `SourceRecord.text` slice exactly.
3. `test_builtin_lexical_candidates_cover_distinct_relevant_passages`
   - use the benchmark-style full question;
   - require more than one distinct candidate;
   - require candidates for prequalification and specific reasons or counteroffer timing;
   - reject candidates made only from navigation/header text;
   - verify exact source offsets.

The current code must fail all three tests for the observed reasons. If it does not, stop and report the mismatch.

### Wave 1 — Three disjoint Terra High repairs

Run these workers concurrently only after Block 1 fails as expected. Maximum active workers: three.

#### Chunk A — Main-content source extraction

```yaml
id: source-main-content
outcome: fetched HTML prefers its meaningful content container and removes site chrome
depends_on: [retrieval-contract]
write: [src/altbench/sources.py]
read: [tests/fixtures/cfpb-regulation-page.html, tests/test_retrieval_quality.py]
risk: normal
implementer: terra-high
reviewer: sol-medium-combined
check: uv run pytest -q tests/test_retrieval_quality.py -k cfpb_html
provides: cleaned frozen URL source text with unchanged provenance rules
```

Required final behavior:

- For HTML containing `id="content__main"`, return visible text only from that element while ignoring nested `nav`, `aside`, `header`, and `footer` elements.
- Otherwise, if HTML contains `<main>`, return visible text from `<main>` with the same nested chrome exclusions.
- Otherwise preserve the current full visible-text fallback.
- Continue ignoring `script`, `style`, and `noscript`.
- Do not apply CFPB-host-specific URL checks.
- Do not change local-text loading, URL security, redirect handling, size limits, source IDs, hashing, timestamps, or provenance fields.
- Do not store or expose raw HTML in a new contract. Historical source artifacts stay untouched.

#### Chunk B — Token-based lexical passage ranking

```yaml
id: lexical-passages
outcome: model-style queries and plugin candidate generation return ranked exact legal passages
depends_on: [retrieval-contract]
write: [src/altbench/memory.py]
read: [tests/test_retrieval_quality.py, tests/test_memory_strategies.py]
risk: normal
implementer: terra-high
reviewer: sol-medium-combined
check: uv run pytest -q tests/test_retrieval_quality.py -k 'lexical_search or lexical_candidates' && uv run pytest -q tests/test_memory_strategies.py
provides: one shared deterministic lexical passage ranker for tool search and reranker inputs
```

Required final behavior:

- Add one private shared passage-ranking helper. Both `LexicalToolsMemoryStrategy._search` and `_lexical_candidates` must use it.
- Tokenize case-insensitively with `[A-Za-z0-9]+`, remove terms shorter than three characters, and remove a small fixed English stop-word set containing at least `the`, `and`, `for`, `that`, `with`, `from`, `what`, `when`, `where`, `which`, `this`, `into`, `uses`, and `provide`.
- Create 900-character windows centered 225 characters before each meaningful term occurrence, clamped to source bounds. Permit multiple windows from one source. Deduplicate identical `(source_id, start, end)` windows.
- Rank by distinct query-term coverage first, then total query-term occurrences, then exact normalized phrase presence, then source order and start offset for deterministic ties.
- Preserve exact raw `SourceRecord.text[start:end]`; do not rewrite passages.
- `_search` must honor the existing total character budget and `max_search_results` and keep offset labels.
- `_lexical_candidates` must return up to eight ranked 900-character candidates across all sources, not one earliest-common-word candidate per source.
- A query with no meaningful terms must return no candidates honestly.
- Add no dependency, embedding, database, helper model, or hardcoded legal phrase list.

#### Chunk C — Trace diagnostics in Run History

```yaml
id: history-trace-diagnostics
outcome: existing trace failures appear as safe observation diagnostics and CSV values
depends_on: [retrieval-contract]
write: [src/altbench/history.py, tests/test_run_history.py]
read: [web/src/App.tsx, web/src/types.ts]
risk: normal
implementer: terra-high
reviewer: sol-medium-combined
check: uv run pytest -q tests/test_run_history.py
provides: visible per-turn execution-fault summaries without a frontend contract change
```

Required final behavior:

- Reuse the existing `HistoryObservation.diagnostics: string[]` and current Diagnostics UI. Do not edit frontend files.
- Associate events to a turn by their position between `turn_started` and that turn's last `turn_finished`; use explicit matching `turn` values when available.
- Project these event types: `plugin_error`, `stage_error`, `stage_iteration_bound`, `memory_operation_error`, `memory_operation_rejected`, `search_error`, `source_fetch_rejected`, `research_no_progress`, and `search_bound_reached`.
- Also project non-empty `response.result.errors` from successful `plugin_operation` events. This is required for browser search's recorded “no usable results” condition.
- Produce short human-readable strings containing only type, arm, stage, plugin, status, bounded error/reason text, and configured limit when present.
- Never expose prompts, source text, answer text, search payloads, request bodies, raw plugin output, credentials, or headers.
- Limit each message to 500 characters and each observation to 50 trace diagnostics. Add one final truncation message if more exist.
- Keep malformed historical data nonfatal and keep CSV formula protection.
- Add tests for every included event family, plugin `response.result.errors`, turn isolation, truncation, and private-content exclusion.

After Wave 1, the coordinator runs:

```bash
uv run pytest -q tests/test_retrieval_quality.py tests/test_memory_strategies.py tests/test_run_history.py
```

All tests must pass before Wave 2.

### Wave 2 — Two disjoint Terra High plugin repairs

#### Chunk D — Browser-search transport

```yaml
id: browser-search-reliability
outcome: the browser-search plugin returns usable current CFPB results on this machine
depends_on: [source-main-content, lexical-passages]
write:
  - plugins/browser-search/src/browser_search.py
  - plugins/browser-search/tests/test_browser_search.py
read:
  - plugins/browser-search/src/plugin.py
  - plugins/browser-search/plugin.toml
risk: normal
implementer: terra-high
reviewer: sol-medium-combined
check: cd plugins/browser-search && uv run pytest -q
provides: a bounded search transport that no longer relies on the blocked DuckDuckGo HTML page
```

Required final behavior:

- Replace the blocked DuckDuckGo HTML navigation with Brave Search fetched through Playwright's bounded `APIRequestContext`.
- Parse the returned server-rendered HTML in a local page with JavaScript disabled. Do not navigate the Chromium page to Brave because that path currently receives a CAPTCHA.
- Extract bounded external result anchors and nearby result text, reject Brave/internal/navigation links, and pass rows through the existing `normalize_hits` validation.
- Preserve the current one-call count, limits, timeout, error reporting, JSON protocol, no-credential manifest, and process boundary.
- Add a compact local Brave-result fixture or mocked response test. Do not make the automated plugin suite depend on live search.
- The live acceptance query must find at least one `consumerfinance.gov` Regulation B result within 20 seconds. If Brave blocks the bounded request during acceptance, stop and report; do not add another engine or provider silently.

#### Chunk E — Semantic source balance and latency bound

```yaml
id: semantic-retrieval-bound
outcome: a 32-chunk semantic call samples both sources and completes well inside the host timeout
depends_on: [source-main-content]
write:
  - plugins/semantic-retrieval/src/plugin.py
  - plugins/semantic-retrieval/tests/test_retrieval.py
read: [plugins/semantic-retrieval/plugin.toml]
risk: normal
implementer: terra-high
reviewer: sol-medium-combined
check: cd plugins/semantic-retrieval && uv run pytest -q
provides: deterministic fair source coverage at the bounded rerun setting
```

Required final behavior:

- Keep the current embedding model and command protocol.
- Replace first-source-until-global-cap chunk collection with deterministic round-robin collection across valid sources.
- Use `max_chunks = 32` explicitly in the replacement semantic trials.
- Add a test proving a tight global cap includes chunks from both of two sources and preserves exact offsets.
- Keep malformed source validation, deterministic ranking, cost/tokens reporting, and plugin isolation.
- Do not add a daemon, persistent model server, host timeout change, new model, new dependency, or cache outside the plugin directory.

After Wave 2, the coordinator runs both plugin suites and two live readiness probes. The browser probe must return a CFPB hit. Two semantic calls over the cleaned CFPB sources must each finish in less than 25 seconds. If either gate fails twice for distinct diagnosed reasons, record the blocker and stop before benchmark runs.

### Combined Sol Medium review and correction wave

One separate `gpt-5.6-sol / medium` reviewer performs a read-only combined review. It must check:

- HTML fallback and source provenance;
- exact source offsets and deterministic lexical ranking;
- no hidden legal policy or hardcoded benchmark answers;
- diagnostic privacy and historical turn assignment;
- browser result validation and honest empty/error behavior;
- semantic source fairness and runtime bound;
- preservation of all pre-existing user changes and ownership scopes.

Route each material finding to the original Terra High owner. Corrections stay inside the original write scope. The coordinator owns only integration, control-plane files, temporary Harness changes for the approved experiments, and final verification.

### Repository acceptance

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

Then perform the live source, lexical, candidate, browser, semantic, and historical-diagnostic checks from the demo script. Start AltBench and complete one literal browser smoke run before the comparison matrix.

### Matched replacement experiment

Run three sequential evaluated trials for each condition. Use:

- provider/model/effort: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`;
- the same benchmark question and two CFPB URLs;
- the same prompt hashes;
- `lexical_tools` Memory;
- `carry_stage_notes = true`;
- `first_fetchable` research selection;
- one named plugin condition at a time;
- semantic `max_chunks = 32`;
- no document-ingestion plugin.

Conditions:

1. built-in lexical control;
2. browser-search replacing the built-in research transport;
3. semantic-retrieval with built-in lexical candidates;
4. cross-encoder-reranker over the repaired built-in candidates;
5. refinement stages with no other external plugin.

Use the frozen Harness files from these prior runs as the exact condition templates: control `9ae80ca82f664053a352bd1714eceef5`, browser `3d6989d12ef84979a7485031b41dabca`, semantic `c530b3ce9dd14c79b8f4502a3f372184`, reranker `5043891d9d2d40f887b7a7eb00759502`, and refinement `22bc03bb7c9d4d4f933f46b76fa8c263`. Change only semantic `max_chunks` from `256` to `32` and the plugin code/provenance hashes produced by this checkpoint.

Use this exact run order:

1. repetition 1: control, browser, semantic, reranker, refinement;
2. repetition 2: semantic, reranker, refinement, control, browser;
3. repetition 3: refinement, control, browser, semantic, reranker.

Run only one benchmark at a time. Evaluate both answers after each run. Record run IDs immediately. Abort a condition after a plugin crash or timeout; diagnose it before repeating. Do not count a failed execution as a quality trial.

For every run, verify:

- both answers exist;
- starting sources exclude site navigation and contain the named legal passages;
- lexical/plugin candidates are exact source slices;
- browser searches expose their hits or honest errors;
- semantic has no timeout;
- reranker receives multiple relevant candidates;
- History shows every trace diagnostic;
- judge input contains the exact saved answers and mapping is revealed only after judgment.

Restore the exact original `config/harness.toml` text after the last run. Compare the new trials with each other, not with the invalidated old quality means. Report the old runs only as defect evidence.

## 5. Parked backlog

- General article extraction or readability scoring beyond `content__main`/`main` fallback is parked. Add it only if another selected site still supplies material navigation noise.
- BM25, embeddings in the built-in Memory strategy, a vector database, query expansion, and a helper model are parked. Add one only if the repaired deterministic lexical probe still misses named authority.
- Persistent plugin processes and shared embedding services are parked. Add one only if the 32-chunk semantic condition remains valuable but repeated process startup dominates measured latency.
- Additional browser search engines and paid search services are parked. Add one only if Brave fails the live acceptance gate and the operator approves a new candidate.
- Charts, statistical significance claims, automatic winner selection, and plugin promotion remain parked. Promotion requires the new traces plus lawyer review.

## Stop conditions

Stop and report instead of improvising if:

- a named path or contract differs materially;
- a worker would need to edit outside its ownership;
- a requested model or effort is unavailable;
- the fail-first tests do not fail for the expected reasons;
- live browser or semantic readiness fails after two distinct correction attempts;
- full verification fails because of the accepted changes;
- rerunning requires credentials, payment, deployment, commit, push, or destructive action not already authorized.
