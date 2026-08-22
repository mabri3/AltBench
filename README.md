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

AltBench reads model-provider credentials from
`/Users/bharris/Programs/PlayMaker/.env`. To use Polaris, add a
`POLARIS_API_KEY` value there. Polaris appears as provider `polaris`, model
`polaris-advisor`, with `default` effort. AltBench does not copy or log the key.

## Regulation B starter demo

The app opens with this editable starter question:

> We’re launching an automated prequalification flow that uses credit-report and bank-transaction data. If the system declines an applicant or offers a smaller loan than requested, what notices and specific reasons must we provide under Regulation B, and how quickly must we provide them?

It also preloads these editable CFPB sources:

- <https://www.consumerfinance.gov/rules-policy/regulations/1002/9/>
- <https://www.consumerfinance.gov/rules-policy/regulations/1002/2/>

You can change the question, remove either source, add URLs, or add local UTF-8 `.txt`/`.md` text. The same picker accepts text-based `.pdf` files. Scanned image-only and encrypted PDFs are rejected with a visible source diagnostic. **Clear** resets only the question and selected sources; it keeps the provider, model, effort, prompts, and harness settings.

Choose a provider, model, effort, and Staged memory strategy, then run both panels. Raw makes one answer call. Staged uses the configured `analyze`, `research`, and `answer` stages and may request bounded source reads or focused CFPB/Federal Register discovery. Follow-up messages are sent verbatim to both isolated conversations. The compact run strip preserves the run ID and frozen model, memory, and research-selection condition beside the answers and evaluation.

AltBench observes rather than gates: source, search, memory, or intermediate-stage failures are recorded but do not suppress a non-empty final answer. Evaluation begins only after you choose **Evaluate**; it blinds the candidate identities, scores available answers independently, and does not rewrite either answer.

Run artifacts are stored locally under `.altbench/runs/<run-id>/`, including the append-only `events.jsonl` trace and frozen source, prompt, configuration, answer, and judgment artifacts. Do not place credentials in these files.

## Run History

Select **Run History** in the top navigation to inspect prior evaluated turns after a restart. Existing files under `.altbench/runs/` remain the source of truth. The page projects one observation per run and turn without copying prompt text, source text, or answers into a second ledger.

**Grouped setups** combines observations with the same operator-controlled question, model, prompt hashes, harness hash, research and note settings, starting-source descriptors, and plugin records. The short Setup ID is the first 12 characters of the full SHA-256 hash for that exact configuration. Application revision is shown separately, so the same setup can be compared across code revisions.

Grouped rows also show readable model, Memory, stage-note, research, and plugin selections. Select any two setup groups to see only their differing frozen fields. AltBench reports when exactly one variable changed and warns when a pair changes more than one. Missing historical fields display as **Unknown**. Comparison selection is read-only and is not saved; exact safe hashes remain available under **Exact configuration** for audit work.

**Individual runs** supports basic sorting, operator notes, and reversible exclusion. Excluding an observation removes it from group averages and the default CSV. It does not edit or delete run artifacts. Mutable annotations are stored in `.altbench/run-history.json`.

**Download CSV** derives a current UTF-8 export from the run artifacts and annotations. Timestamps remain UTC in the API and CSV. The page displays them in the browser's local timezone. Historical runs created before revision capture show the application revision as unknown.

User-provided URLs are the primary evidence path. The checked-in Harness TOML also enables the free `builtin:official_federal` transport, which searches CFPB and Federal Register sources for the Staged arm only. Set `transports = []` for a strictly URL-only run. AltBench does not enable a general-web search service by default.

`research.selection = "first_fetchable"` is the checked-in mechanical control: it loads the first retrievable bounded hit. `research.selection = "model_selected"` is an explicit, disabled-by-default experiment: search first returns a current-turn catalog, then the selected candidate model may request a listed result ID for fetching on its next call. Neither mode applies a hidden legal-relevance score. `research.max_no_progress_iterations = 2` bounds repeated, duplicate, rejected, or otherwise fruitless work, and `research.max_iterations_per_stage = 3` prevents changing tool requests from keeping any one stage alive indefinitely.

## Workspace candidate

`builtin:workspace` is experimental, disabled, and unpromoted. It is a lexical, bounded-only candidate. It does not use semantic retrieval, reranking, or a host legal-rule checker. Do not change the checked-in Harness file to enable it.

To test it, paste this unsaved example into the Harness editor for a new run:

```toml
stages = ["builtin:workspace"]
carry_stage_notes = true

[workspace]
max_iterations = 8
min_iterations = 1
max_pins = 24
max_pin_chars = 24000
max_pin_slice_chars = 6000
review_on_finish = true
first_pass_instruction = ""
second_pass_instruction = ""
```

The Staged panel then shows `Workspace`. The frozen run strip shows its bounds and says stage notes are not used. The model can keep one draft and exact source or conversation slices. The host only applies the bounds and records the result.

The two optional pass instructions apply only to the matching Staged Workspace call. They do not change Raw or the shared core prompt. Keep them empty for the original condition. Their exact text freezes with the run and changes its Run History setup identity.

## Experimental plugins

AltBench discovers manifests only from `plugins/<plugin-id>/plugin.toml` at the start of each new run. The checked-in Harness enables `plugin:document-ingestion` for text-based PDF sources. Other delivered plugins remain experimental and disabled by default. Enable or disable a ready plugin by adding or removing its `plugin:` reference in Harness TOML. The running host does not need a rebuild or restart.

The host supports prompt stages plus isolated JSONL command plugins in the `source_loader`, `research_transport`, `retriever`, and `reranker` slots. It validates readiness, protocol/host compatibility, slot use, declared settings, paths, provenance, timeouts, cancellation, and output bounds. Every active manifest and file hash is frozen in `plugins.json`, and process operations and diagnostics are appended to the run trace. Plugin-local dependencies live in each plugin's locked environment and never enter AltBench's root environment.

Each plugin README includes a copyable TOML example.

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

For the full manual check, use the Regulation B starter to run Raw and Staged, send one follow-up, select **Evaluate**, and inspect the resulting trace. Then open **Run History**, inspect both observations, exclude and restore one observation, and parse the downloaded CSV.
