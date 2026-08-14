# Search Reliability Checkpoint

> Historical checkpoint: implemented and verified on 2026-08-13, then superseded by the approved URL-first decision. `official_federal` is now the sole/default automated transport; DDGS and Serper are no longer installed choices, and `search_transports = []` enables strict URL-only runs.

Status: `implemented and verified — 2026-08-13; promotion remains evidence-gated`

Research date: `2026-08-13`

## Thesis

AltBench can recover dependable, provider-neutral legal research without a browser-search framework by making search transport selection real, testing two small disabled candidates through the existing `SearchTransport` contract, and degrading once—visibly and promptly—when discovery is unavailable.

The first candidate combination is:

1. `official_federal`: free direct discovery across CFPB and Federal Register sources, optimized for the current U.S. consumer-finance benchmark.
2. `serper`: a broad-web experimental fallback using Serper's one-time 2,500-query free credit, with an operator-supplied key and explicit supply/terms risk.
3. `ddgs_duckduckgo`: the preserved frozen baseline, attempted only when explicitly configured.

These are ordinary in-process transports behind the contract that already exists. This checkpoint does not require the proposed plugin host, a search service, a public proxy, or browser automation.

## Payoff moment

During the Regulation B demo, Staged asks for adjacent authority. AltBench tries the configured transports in a frozen, visible order, retrieves at least one non-empty public source, adds it to Staged's isolated context, and records exactly which transport and fetch succeeded. If every transport fails, Staged sees one plain failure observation, stops repeating equivalent searches at the configured bound, and still attempts Answer.

## Demo script

1. Preserve the existing failed run as the replay fixture. Its trace contains 68 `search_error` events across 34 research iterations.
2. Extract the first five unique search queries from that trace without changing their wording.
3. Replay those queries against each candidate independently and against the proposed fixed-order combination.
4. Confirm that every transport attempt records transport ID/version, query, latency, result count, error or status, and downstream fetch outcome without recording credentials.
5. Accept a query as successful only when at least one returned public URL produces non-empty text through the existing source loader.
6. Run the existing two-arm browser demo with the same frozen candidate model, effort, sources, and core answer prompt. Only Staged receives discoveries made by its configured research transports.
7. Trigger paired blinded evaluation manually and compare answer quality and search resource deltas with the frozen DDGS-only run.

The live checkpoint is successful when:

- at least four of the five frozen queries return plausible hits from the combined candidate configuration;
- at least three of the five yield a directly fetched, non-empty source;
- a simulated all-transports-fail run produces one model-visible observation, makes no more than six distinct search queries in that turn, and still reaches Answer;
- duplicate queries do not cause another external request in the same turn;
- Raw receives no Staged discovery, and the judge receives no search result until candidate answers are frozen;
- `uv run pytest -q`, `npm --prefix web run build`, live source fetch, and the literal browser workflow pass.

Promotion is separate from construction. Keep both new transports disabled in the default baseline until replay plus lawyer review shows that their answer-quality or learning-speed benefit justifies their dependencies, quota, terms, and maintenance cost.

## Build

### 1. Confirm the DuckDuckGo diagnosis once under a changed condition

Run one stock `ddgs==9.14.4`, explicit-`duckduckgo` probe through an operator-owned changed egress such as a phone hotspot. The current machine resolves DuckDuckGo but times out connecting to its HTTPS endpoint, so query syntax, region, safe-search, client reuse, and result limits cannot correct the observed failure.

- If the unchanged client works on changed egress, record an environment/IP-path limitation; do not build a replacement DuckDuckGo parser.
- If it still fails, retain DDGS only as the frozen baseline and proceed with the transport candidates.
- Do not use public proxies, DDGS `auto`, invalid `html`/`lite` backend labels, or an apparently explicit Bing backend. DDGS may silently fall back to shuffled automatic engines, which makes those results unsuitable for a controlled baseline.

### 2. Make research configuration executable and frozen

Change the inert `[research].search_backend` setting into a validated configuration such as:

```toml
[research]
search_transports = ["official_federal", "serper", "ddgs_duckduckgo"]
selection = "first_fetchable"
max_queries_per_turn = 6
max_results_per_transport = 5
max_fetches_per_query = 3
```

Freeze the resolved transport order and bounds in each run snapshot. Reject unknown or contradictory IDs plainly. Do not infer, randomize, or silently add a fallback. Keep `SERPER_API_KEY` in the existing external environment allowlist and redact it from all persistence.

Likely shared edits:

- `src/altbench/api.py`: validate and freeze research configuration; build the selected transports explicitly.
- `src/altbench/contracts.py`: retain the existing `SearchTransport`/`SearchHit` boundary; add fields only if trace attribution cannot otherwise be expressed.
- `config/harness.toml`: preserve DDGS-only as the starter baseline and include a commented candidate configuration.
- `web/src/App.tsx`: no new selector; the existing Harness editor is sufficient.

### 3. Add two direct transport candidates

Create `src/altbench/search.py` and move or re-export the existing DDGS adapter there so acquisition remains distinct from direct page loading.

`official_federal`:

- query CFPB's public search and the Federal Register v1 API;
- normalize only title, public URL, snippet, and source identity into `SearchHit`;
- make no legal-policy decision and do not label an official result as sufficient merely because it is official;
- require no key and remain complementary rather than an official-source-only evidence policy.

`serper`:

- call the documented JSON search endpoint with an external API key;
- normalize ordinary organic results only;
- report unavailable quota or missing credentials as a normal transport failure;
- remain experimental because the free allowance is one-time and the service depends on an unofficial Google-results supply chain.

Keep `ddgs_duckduckgo` explicit. Do not substitute DDGS `auto`, Brave scraping, Yandex, or Bing when DuckDuckGo fails.

### 4. Add deterministic fallback and graceful stop behavior

Update `src/altbench/harness.py` to:

- try configured transports in fixed order for each unique query;
- treat a transport as useful only after at least one hit fetches to non-empty text;
- expose success, empty results, fetch rejection, and transport failure to the Staged model as concise tool observations;
- memoize exact duplicate queries within the turn;
- stop external search after six distinct queries, append one bound-reached observation, and continue to Answer;
- preserve every attempt and discovery in the append-only trace;
- never expose these observations or discoveries to Raw or to the pre-freeze judge.

The six-query bound is a targeted regression correction justified by the preserved 68-error run, not a general model-call budget.

### 5. Add a non-UI replay path

Add `src/altbench/search_replay.py`, runnable as:

```bash
uv run python -m altbench.search_replay \
  --run cd1c50bd70194f788ab69027b8542a76 \
  --limit 5 \
  --transports official_federal,serper,ddgs_duckduckgo
```

The replay reads queries only, performs no model or judge calls, and writes a separate append-only replay artifact. It never mutates the source run. Report per transport: attempts, fetchable-query count, latency, status/errors, and external calls. Report zero cash cost only while a documented free entitlement actually covers the calls.

### 6. Verify proportionately

- Extend `tests/test_demo_flow.py` with the concrete regression: failed search becomes model-visible, duplicates are cached, the six-query bound stops research, Answer still runs, and arm/judge isolation holds.
- Add one focused `tests/test_search_transports.py` only because the CFPB/Federal Register and Serper parsers are a genuinely new external contract. Use saved minimal response fixtures; do not call the network in pytest.
- Keep `tests/test_memory_strategies.py` unchanged unless the search work reveals a real Memory regression.
- Run the replay, full Python suite, frontend build, one live direct-fetch check, and the literal browser demo.

### 7. Stop or promote from evidence

- Promote `official_federal` to supported if it meets the replay threshold with stable direct fetches and adds useful authority in lawyer review. It still must not become an exclusive evidence policy.
- Promote `serper` to supported only if it meets the replay threshold and its current terms, trace retention, and practical quota are acceptable for AltBench's experimental use. Do not silently incur paid overage.
- Keep DDGS as a diagnostic baseline if the changed-egress probe confirms environmental fragility; remove it from recommended candidate configurations if it remains unreliable across egresses.
- Park the entire combination if it does not improve work product or learning speed enough to justify added calls and maintenance.

## Parked backlog

- A repo-local plugin implementation of search transports. The existing contract is enough for this checkpoint; use the separately approved plugin-host lane only after the host itself is implemented and hot discovery is the actual experiment.
- Playwright or in-app-browser search. Direct HTTP is still sufficient for the selected candidates, and browser automation would add a second runtime before it proves additional value.
- Self-hosted SearXNG. Public instances commonly rate-limit or disable JSON, while self-hosting adds operations and does not remove upstream blocking.
- Brave Search API. Its current free credits require payment setup and its terms need explicit clearance for retained benchmark traces and evaluation use.
- Tavily. Its free allowance is attractive, but current terms are a poor fit for legal-advice or regulatory-compliance outputs.
- Exa, Mojeek, and You.com. Revisit only if the selected broad-web candidate fails and current terms clearly permit AltBench's retention and evaluation behavior.
- Google Custom Search and Bing Search APIs, which are closed/retired paths rather than durable new integrations.
- Yandex scraping, public proxies, rotating proxy pools, CAPTCHA evasion, and DDGS DHT/API extras.
- Semantic retrieval, reranking, graph retrieval, PDF/Word/OCR, critique/refinement, and other candidates governed by `RAPID_EXPERIMENTATION_PLAN.md`; they are not necessary to answer this transport hypothesis.

## Research basis

Three independent `gpt-5.6-sol / high` read-only web reviews covered (1) DDGS failure diagnosis, (2) free current search alternatives and their terms, and (3) the smallest AltBench integration and replay design. Coordinator probes checked the installed dependency, individual DDGS backends, direct endpoint connectivity, the current code/config path, and the preserved failed run.

Primary references:

- [DDGS repository and current backend documentation](https://github.com/deedy5/ddgs)
- [DDGS v9.14.4 release](https://github.com/deedy5/ddgs/releases/tag/v9.14.4)
- [DDGS explicit DuckDuckGo failure report](https://github.com/deedy5/ddgs/issues/390)
- [DDGS multi-backend early-failure bug](https://github.com/deedy5/ddgs/issues/427)
- [DuckDuckGo non-JavaScript search documentation](https://duckduckgo.com/duckduckgo-help-pages/features/non-javascript)
- [DuckDuckGo URL-parameter usage guidance](https://duckduckgo.com/duckduckgo-help-pages/settings/params)
- [CFPB search](https://www.consumerfinance.gov/search/)
- [Federal Register API](https://www.federalregister.gov/developers/documentation/api/v1)
- [Serper free-credit description](https://serper.dev/)
- [Serper terms](https://serper.dev/terms)
- [SearXNG search API documentation](https://docs.searxng.org/dev/search_api.html)
- [Brave Search API pricing](https://brave.com/search/api/)
- [Tavily API credits](https://docs.tavily.com/documentation/api-credits)
- [Bing Search API retirement](https://learn.microsoft.com/en-us/lifecycle/announcements/bing-search-api-retirement)
- [Google Custom Search JSON API status](https://developers.google.com/custom-search/v1/overview)
