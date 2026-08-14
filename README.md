# AltBench

AltBench is a local experiment for comparing a direct Raw model answer with a staged legal-assistant workflow. It is designed for in-house product counsel advising a U.S. consumer-lending product team.

## Start the local app

From this repository:

```sh
uv run altbench
```

That command starts the loopback API and Vite interface, then opens the browser. To run them separately while developing:

```sh
uv run uvicorn altbench.api:app --host 127.0.0.1 --port 8765
npm --prefix web run dev
```

If port 5173 is already used by another local app, run `uv run altbench --web-port 5174`.

## Regulation B starter demo

The app opens with this editable starter question:

> We’re launching an automated prequalification flow that uses credit-report and bank-transaction data. If the system declines an applicant or offers a smaller loan than requested, what notices and specific reasons must we provide under Regulation B, and how quickly must we provide them?

It also preloads these editable CFPB sources:

- <https://www.consumerfinance.gov/rules-policy/regulations/1002/9/>
- <https://www.consumerfinance.gov/rules-policy/regulations/1002/2/>

You can change the question, remove either source, add URLs, or add local UTF-8 `.txt`/`.md` text. When the disabled document-ingestion plugin is enabled, the same picker also accepts `.pdf` and `.docx`. **Clear** resets only the question and selected sources; it keeps the provider, model, effort, prompts, and harness settings.

Choose a provider, model, effort, and Staged memory strategy, then run both panels. Raw makes one answer call. Staged uses the configured `analyze`, `research`, and `answer` stages and may request bounded source reads or focused CFPB/Federal Register discovery. Follow-up messages are sent verbatim to both isolated conversations. The compact run strip preserves the run ID and frozen model, memory, and research-selection condition beside the answers and evaluation.

AltBench observes rather than gates: source, search, memory, or intermediate-stage failures are recorded but do not suppress a non-empty final answer. Evaluation begins only after you choose **Evaluate**; it blinds the candidate identities, scores available answers independently, and does not rewrite either answer.

Run artifacts are stored locally under `.altbench/runs/<run-id>/`, including the append-only `events.jsonl` trace and frozen source, prompt, configuration, answer, and judgment artifacts. Do not place credentials in these files.

User-provided URLs are the primary evidence path. The checked-in Harness TOML also enables the free `builtin:official_federal` transport, which searches CFPB and Federal Register sources for the Staged arm only. Set `transports = []` for a strictly URL-only run. AltBench does not enable a general-web search service by default.

`research.selection = "first_fetchable"` is the checked-in mechanical control: it loads the first retrievable bounded hit. `research.selection = "model_selected"` is an explicit, disabled-by-default experiment: search first returns a current-turn catalog, then the selected candidate model may request a listed result ID for fetching on its next call. Neither mode applies a hidden legal-relevance score. `research.max_no_progress_iterations = 2` bounds repeated, duplicate, rejected, or otherwise fruitless work, and `research.max_iterations_per_stage = 3` prevents changing tool requests from keeping any one stage alive indefinitely.

## Experimental plugins

AltBench discovers manifests only from `plugins/<plugin-id>/plugin.toml` at the start of each new run. Delivered plugins are experimental and disabled by default. Enable a ready plugin by adding its `plugin:` reference and settings to Harness TOML; disable it by removing that reference. The running host does not need a rebuild or restart.

The host supports prompt stages plus isolated JSONL command plugins in the `source_loader`, `research_transport`, `retriever`, and `reranker` slots. It validates readiness, protocol/host compatibility, slot use, declared settings, paths, provenance, timeouts, cancellation, and output bounds. Every active manifest and file hash is frozen in `plugins.json`, and process operations and diagnostics are appended to the run trace. Plugin-local dependencies live in each plugin's locked environment and never enter AltBench's root environment.

The checked-in `config/harness.toml` uses only built-ins. Each plugin README includes a copyable opt-in TOML example.

Replay recorded queries without model or judge calls:

```sh
uv run python -m altbench.search_replay \
  --run cd1c50bd70194f788ab69027b8542a76 \
  --limit 5 \
  --transports official_federal
```

Replay artifacts are appended under `.altbench/replays/<replay-id>/`; the source run is never modified.

## Verify

Run the automated checks after installation:

```sh
uv run pytest -q
npm --prefix web run build
```

For the full manual check, use the Regulation B starter to run Raw and Staged, send one follow-up, select **Evaluate**, and inspect the resulting trace.
