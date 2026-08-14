# AltBench Rapid Plugin Experimentation Plan

Status: implemented and verified on 2026-08-13; all candidates remain experimental and disabled by default.

Status: approved on 2026-08-13. The user authorized the initial baseline commit and push in this task and will execute the implementation in a different task.

## 1. Thesis

AltBench can shorten the time from component completion to hands-on testing by making the stable application a narrow repo-local plugin host before building the candidate components. After that one host update and restart, independently developed plugins can carry their own locked dependencies, become visible to the already-running app when marked ready, and be enabled alone or in compatible combinations through Harness TOML. The host must remain smaller than a general plugin platform: fixed local discovery, versioned typed capability slots, no remote installation, no plugin marketplace, no arbitrary workflow graph, and evidence-gated promotion.

## 2. Payoff moment

With AltBench already running, one parallel worker finishes the semantic-retrieval plugin; the operator adds its plugin ID to Harness TOML and starts the next run using it immediately—without recompiling, rebuilding, restarting AltBench, waiting for the other plugin workers, or changing host code.

## 3. Demo script

1. Preserve the current verified AltBench application as the Git baseline in `https://github.com/mabri3/AltBench.git`.
2. Complete and verify the plugin-host wave. Restart AltBench once to begin using that new host; this is the final planned host restart for adding these plugins.
3. Start AltBench and run the built-in Raw/Staged workflow with no external plugins enabled. Existing behavior remains unchanged.
4. While AltBench remains running, place a tested fixture plugin under `plugins/`, prepare its plugin-local dependency environment, and mark its manifest ready.
5. Add the fixture plugin ID to Harness TOML through the existing editor or by updating the file. Start a new run. The host rescans the TOML and ready manifests, launches the plugin, freezes its identity and settings, and records its operations without an application rebuild or restart.
6. Remove the fixture ID and confirm the next run returns to built-in behavior.
7. Start parallel workers for browser search, semantic retrieval, reranking, refinement, and document ingestion. Each worker owns only its plugin directory.
8. As each worker finishes its focused contract test and prepares its dependency environment, it marks the plugin ready. The coordinator verifies that plugin and reports it available immediately; sibling workers continue independently.
9. Enable any compatible subset through TOML, including browser search + semantic retrieval + reranking + refinement together. Contradictory slot selections fail with a short validation error before a run starts.
10. The trace shows each plugin's manifest identity, version, resolved settings, requests, responses, errors, latency, tokens and cost when applicable, and process lifecycle. A plugin failure remains diagnostic and AltBench degrades toward Answer.

The host checkpoint is complete only when steps 2–6 work literally against a running app. Each plugin is independently usable after step 8; completion of the entire plan additionally requires the combined run and repository-wide checks in steps 9–10.

## 4. Build

### 4.1 Exact config-only guarantee

After the plugin host is installed and running:

- Enabling or disabling a delivered ready plugin requires only a Harness TOML change and a new benchmark run.
- The host rereads active TOML and rescans ready manifests at the start of every new run.
- The main Python application is not recompiled or rebuilt.
- The React application is not rebuilt because the existing Harness text editor remains the control surface.
- AltBench is not restarted to discover new plugins or new versions; command plugins launch fresh for the next run, and prompt plugins are reread for the next run.
- A completed plugin may be used without waiting for sibling plugins or final combined review.

“Config-only activation” begins after delivery. A configuration entry cannot create missing plugin code or dependencies. The plugin worker must first deliver the plugin directory, run its tests, prepare its locked local environment, and mark the manifest ready. That preparation may install or compile plugin-specific third-party dependencies, but it must not change or rebuild the main AltBench environment.

### 4.2 Narrow repo-local plugin host

Discover plugins only at `plugins/<plugin-id>/plugin.toml`. Main configuration references plugin IDs; it may not provide commands or arbitrary paths. A plugin directory owns everything needed for its experiment:

```text
plugins/<plugin-id>/
  plugin.toml
  README.md
  pyproject.toml          # command plugins only
  uv.lock                 # command plugins only
  prompts/                # prompt-stage plugins only
  src/                    # command plugins only
  tests/
```

The minimum manifest identifies:

- stable plugin ID and version;
- `ready` status;
- capability kind and slot;
- protocol version;
- compatible AltBench host-contract version;
- settings schema or accepted setting names;
- prompt files for a prompt-stage plugin, or a repository-relative executable entry point for a command plugin;
- minimum allowlisted environment-variable names, normally none.

The host rejects duplicate IDs, unknown kinds or protocol versions, incompatible slots, non-ready plugins, paths outside the plugin directory, undeclared settings, and incompatible combinations. It discovers nothing outside the fixed `plugins/` root and never downloads plugins.

### 4.3 Two deliberately small plugin forms

Use two forms because reasoning stages and dependency-heavy tools have different trust and runtime needs:

1. **Prompt-stage plugin.** The manifest names one or more stage prompts. AltBench uses its existing selected model, effort, model-call tracing, stage mechanics, and shared final Answer prompt. The plugin receives no credentials and contains no model adapter.
2. **Command plugin.** AltBench starts a plugin-local child process from its prepared locked environment. The host and plugin exchange bounded versioned JSON Lines request/response envelopes over standard input/output. Standard error becomes diagnostics. The host applies timeouts, cancellation, output limits, provenance validation, secret allowlisting, and trace capture, and terminates the child when the run ends.

Do not import command-plugin Python modules into the host. Process isolation prevents plugin dependencies from changing AltBench and makes fresh plugin code visible on the next run without restarting the host. Do not expose an HTTP port, daemon, background scheduler, or general bidirectional host API.

The first contract version supports only these typed slots:

| Slot | Input | Output | Composition |
|---|---|---|---|
| `source_loader` | selected file metadata and bytes/text | provenance-preserving source candidate | loaders coexist by declared input kind |
| `research_transport` | bounded query | discovery hits | ordered `fallback` or `all` mode |
| `retriever` | query plus frozen source material/handles | bounded provenance-preserving candidates | multiple retrievers may run together |
| `reranker` | query plus retrieval candidates | reordered bounded candidates | zero or one active reranker |
| `prompt_stage` | host-owned stage context plus plugin prompt | host-owned `StageResult` | explicit order; built-in Answer remains final |

Context assembly remains host-owned and exactly one assembler is selected. Plugins provide candidates or stages; they do not mutate the frozen source store, candidate history, trace, evaluation, prompts, or configuration.

### 4.4 Configuration shape

Built-ins and plugins use explicit names in the existing TOML surface:

```toml
stages = [
  "builtin:analyze",
  "builtin:research",
  "plugin:refinement/draft",
  "plugin:refinement/critique",
  "builtin:answer",
]

[research]
transports = ["builtin:duckduckgo", "plugin:browser-search"]
mode = "fallback"

[memory]
retrievers = ["builtin:lexical", "plugin:semantic-retrieval"]
reranker = "plugin:cross-encoder-reranker"
assembler = "builtin:bounded"
max_context_chars = 18000

[sources]
loaders = ["builtin:url", "builtin:text", "plugin:document-ingestion"]

[plugins.semantic-retrieval]
max_results = 8
```

The current starter configuration is translated to equivalent `builtin:` names so no-plugin runs remain behaviorally unchanged. The host freezes the resolved manifest, plugin files or hashes, configuration, and settings into every run.

### 4.5 Wave 0 — Git baseline

The coordinator adds the empty GitHub repository as `origin`, creates the initial verified baseline commit, renames the stable branch to `main`, and pushes it. This requires explicit permission. No component worker starts before the baseline exists.

### 4.6 Wave 1 — plugin host first

The coordinator owns all shared files in this wave:

```yaml
id: plugin-host
outcome: running AltBench discovers, validates, activates, traces, and deactivates a newly delivered local plugin without rebuild or restart
depends_on: [git-baseline]
write:
  - src/altbench/plugin_contracts.py
  - src/altbench/plugins.py
  - src/altbench/contracts.py
  - src/altbench/harness.py
  - src/altbench/stages.py
  - src/altbench/memory.py
  - src/altbench/sources.py
  - src/altbench/api.py
  - config/harness.toml
  - plugins/fixture-stage/
  - plugins/fixture-command/
  - tests/test_plugin_host.py
  - tests/test_demo_flow.py
  - tests/test_memory_strategies.py
  - README.md
risk: high
implementer: coordinator
reviewer: dedicated read-only reviewer after focused verification
check: start AltBench, add a ready fixture after startup, enable it by TOML, observe it in the next run, disable it, and repeat without host or frontend restart
provides: frozen plugin contract and zero-central-integration path for all component workers
```

The host wave must also prove that a malformed, incompatible, non-ready, timed-out, oversized, or crashing fixture plugin produces a plain diagnostic and does not prevent best-effort Answer. Do not start component work until the literal hot-discovery path and the existing Raw/Staged demo pass.

### 4.7 Wave 2 — independently releasable parallel plugins

After Wave 1 freezes the contract, dispatch up to three component workers concurrently. Each worker receives one disjoint plugin directory and may not edit the host, shared tests, root manifests, config, prompts, frontend, or control-plane files. A worker may not spawn agents.

```yaml
- id: browser-search
  outcome: ready research-transport plugin providing browser-backed fallback
  write: [plugins/browser-search/]
  check: focused contract test plus one live result or honest no-result

- id: semantic-retrieval
  outcome: ready retriever plugin returning bounded provenance-preserving source candidates
  write: [plugins/semantic-retrieval/]
  check: focused frozen-source retrieval comparison with prepared local dependencies

- id: cross-encoder-reranker
  outcome: ready reranker plugin over lexical, semantic, or combined candidates
  write: [plugins/cross-encoder-reranker/]
  check: focused deterministic ordering and bounds test with prepared local dependencies

- id: refinement
  outcome: ready prompt-stage plugin providing optional draft and critique before built-in Answer
  write: [plugins/refinement/]
  check: no added baseline call; enabled flow records draft and critique before one direct final Answer

- id: document-ingestion
  outcome: ready source-loader plugin for text PDF and DOCX with provenance
  write: [plugins/document-ingestion/]
  check: focused PDF/DOCX extraction test with prepared local dependencies
```

Run the first three ready chunks. As a worker slot opens, dispatch the next chunk. Completion protocol for every plugin:

1. Run its local focused tests and one standalone invocation.
2. Prepare and verify its locked environment.
3. Mark `plugin.toml` ready only after those checks pass.
4. Have the coordinator run the host contract check for that plugin without changing shared code.
5. Report the plugin ID and example TOML immediately so the operator can use it while other workers continue.

### 4.8 Wave 3 — combined review without delaying individual use

After all desired plugin workers drain, the coordinator runs the existing Python suite, frontend production build, one replay matrix, and the literal browser demo with browser search + semantic retrieval + reranking + refinement enabled together. A dedicated reviewer inspects the combined host and plugin set; material corrections are made within the owning plugin directory or centrally for host defects.

This final wave determines whether the whole checkpoint is complete, but it is not a gate on experimental use of a plugin that already passed its own completion protocol. No central registry edit, root dependency change, host rebuild, or frontend rebuild occurs as plugins arrive.

### 4.9 Promotion rules

Every plugin begins experimental and disabled. Replay and lawyer testing may classify it as:

- `supported`: retained and selectable;
- `default`: enabled in the starter configuration;
- `parked`: disabled or removed because it does not justify its quality, learning-speed, latency, cost, dependency, or maintenance burden.

Promotion is an explicit human decision recorded in `decisions.md`. Evaluation never mutates the configuration or promotes a plugin automatically.

## 5. Parked backlog

- Remote plugin download, installation, updates, signing, marketplace, or third-party distribution: add only when a real external plugin author or distribution need exists.
- Network plugin services, daemons, queues, and health-monitoring infrastructure: add only when a plugin cannot reasonably execute as a bounded per-run child process.
- Arbitrary plugin-to-plugin calls, dependency graphs, branching workflows, and visual composition: add only when the typed slots cannot express a validated experiment.
- Hot mutation inside an already-started benchmark run: keep each run immutable; new config or plugin versions apply only to the next run.
- Automatic runtime dependency installation: plugin workers prepare locked environments before marking ready so operator runs do not unexpectedly download or compile software.
- OCR and image-based document understanding: add as another source-loader plugin when selected documents require it.
- Automated scheduling, dashboards, and winner selection: add only when manual replay matrices become the demonstrated bottleneck.
