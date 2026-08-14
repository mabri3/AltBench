# AltBench Experiment Reliability Handoff Plan

Status: `approved for separate-task execution through experiment-reliability.handoff-prompt.md`

Planning date: `2026-08-13`

Implementation authorization: The user approved this bounded checkpoint and requested a paste-ready prompt for a separate parallel implementation run. This planning task does not edit application code. The execution task must record that authorization in `current.md` before application edits.

## 1. Thesis

AltBench can produce interpretable Raw-versus-Staged evidence only if selected harness capabilities actually execute, failures are visible, and source discovery separates mechanical retrieval from experimental relevance selection. The smallest checkpoint is to repair the typed memory-operation loop, add a switchable `model_selected` source-selection condition beside the frozen `first_fetchable` control, stop no-progress repetition and duplicated working notes, and expose enough run identity to audit a score. It must not hardcode legal relevance, add a stronger hidden model, or promote any selection strategy from one run.

Observed evidence for this checkpoint:

- Lexical run `56ee741c652145a3a4004af5f5133a3e` received model requests shaped as `{"op":"read","source":"..."}`, `{"op":"search",...}`, and `{"type":"list"}`. The host accepted only the undocumented `action` and `source_id` names, silently discarded every request, emitted zero memory-operation events, and gave the Answer stage no source text.
- The same run made six distinct searches, fetched the same 3.4 MB Federal Register source three times under different queries, accumulated repeated model notes, and stopped only at the query bound.
- Full-context run `afa613900d1847dea6a6e05a6306a06c` restored source grounding but automatically loaded archived or collateral material through `first_fetchable`, contributing avoidable legal drift.
- The persisted score artifacts are auditable by run ID, but the browser does not display that run ID or resolved experiment condition beside the score.

## 2. Payoff moment

An operator watches a `lexical_tools` / `model_selected` run execute a real bounded source read, show search hits before any source fetch, fetch only a hit explicitly selected by the candidate model, avoid duplicate/no-progress churn, and display the run ID and effective condition beside the resulting Raw/Staged evaluation.

## 3. Demo script

This literal session is the acceptance gate.

1. Start AltBench with `uv run altbench`; use an alternate Vite port if 5173 is occupied.
2. In Harness TOML select `memory.strategy = "lexical_tools"`, keep `slice_chars = 6000`, and set `research.selection = "model_selected"` with `max_no_progress_iterations = 2`.
3. Use the existing Regulation B starter sources and a test instruction that explicitly asks Staged to inspect the supplied prequalification and counteroffer provisions and, if it identifies a material adjacent FCRA gap, inspect search results before choosing one source to fetch. This instruction is for acceptance only; do not bake it into the product prompt.
4. Run Raw and Staged with one visibly selected provider/model/effort. Do not silently substitute a model.
5. Inspect the trace and verify all of the following:
   - at least one `memory_operation` event contains non-empty text from a frozen starting source;
   - any malformed model operation is represented by a visible rejection event and diagnostic rather than disappearing;
   - search emits a bounded hit catalog with stable result IDs;
   - no discovered source is fetched before the model requests one of those IDs under `model_selected`;
   - the selected fetch records the result ID, URL, final URL, source hash, and outcome;
   - an exact duplicate URL/final URL/content hash is recorded as duplicate and does not count as new progress;
   - two consecutive no-progress iterations stop optional work and proceed toward Answer;
   - the Answer prompt contains only the latest notes from each stage plus explicit tool/research observations, not every repeated prior draft;
   - Raw and Staged both preserve any non-empty final answer.
6. Click **Evaluate both**. Verify that the UI displays the run ID, turn, provider/model/effort, memory strategy, and research-selection condition beside the profiles.
7. Restore the checked-in starter TOML to `research.selection = "first_fetchable"`. The new `model_selected` behavior remains an explicit candidate, not the default.
8. Run `uv run pytest -q`, `npm --prefix web run build`, Python compilation, and `git diff --check`.

The checkpoint passes when that session is observed directly and its append-only run artifacts prove each event. A high legal score is not an acceptance criterion; the checkpoint repairs experimental operation, not answer quality.

## 4. Build

### 4.1 Freeze the stage protocol

Reuse `MemoryOperation`, `StageResult`, `PromptStage`, the provider-neutral structured-call boundary, and the append-only trace. Do not add a tool framework.

Make these exact contract changes:

- In `src/altbench/contracts.py` replace the undifferentiated active `RunState.notes` list with:
  - `stage_notes: dict[str, tuple[str, ...]]`, holding only the latest notes for each configured stage name;
  - `observations: list[str]`, holding host-created memory/search/fetch/rejection observations.
- Add `fetch_result_ids: tuple[str, ...] = ()` and `operation_errors: tuple[str, ...] = ()` to `StageResult`.
- Keep `MemoryOperation` fields and canonical names unchanged: `action`, `source_id`, `query`, `start`, and `length`.

In `src/altbench/stages.py`, make `_stage_schema()` specify the exact memory-operation object:

- `action`: required enum `list | search | read`;
- `source_id`: optional string;
- `query`: optional string;
- `start`: optional integer, minimum 0;
- `length`: optional integer, minimum 1;
- `additionalProperties: false`.

Also add required `fetch_result_ids`, an array of strings. Keep the outer required fields `answer`, `notes`, `search_queries`, `memory_operations`, and `fetch_result_ids`.

Parsing remains defensive because provider output is hostile external input:

- `list` accepts no action-specific field requirement;
- `search` requires a non-empty `query`;
- `read` requires a non-empty `source_id`;
- malformed objects produce deterministic `operation_errors`; they are never silently normalized from aliases and never silently dropped;
- a non-empty answer remains available even if an accompanying operation is rejected.

Update `PromptStage._request()` and the Analyze/Research prompts with one compact canonical example for `list`, `search`, `read`, and `fetch_result_ids`. The prompt must separately label latest stage notes and host observations. Raw model output remains in the trace, not in active context.

Focused proof in new `tests/test_stage_protocol.py`:

- the exact observed `op/source/type/path` variants are rejected visibly;
- canonical operations parse;
- invalid read/search arguments are rejected;
- a usable answer survives malformed accompanying work;
- the generated schema names and constrains every field.

### 4.2 Separate search results, model selection, and fetching

Reuse `SearchHit`, configured transports, `DirectSourceLoader`, run-scoped metadata, source provenance, and existing query/fetch bounds.

Extend `research.selection` validation to accept exactly:

- `first_fetchable`: preserved control and checked-in default;
- `model_selected`: candidate condition.

For every search hit, derive `result_id = "search-hit-" + sha256(f"{transport_id}\0{url}".encode()).hexdigest()[:16]`. Store the bounded hit metadata in the Staged run state for the current turn and append it as a host observation. Set `archived = true` only when `"/archive/"` appears in the parsed URL path. A returned hit is not called relevant and is not a loaded source.

Under `model_selected`:

1. `search_queries` perform discovery only.
2. The next model call sees result IDs, titles, URLs, snippets, source labels, and obvious mechanical metadata such as an archived URL.
3. The model may return zero or more `fetch_result_ids`.
4. The host fetches only IDs present in the frozen current-turn hit map.
5. Unknown or stale IDs produce `source_fetch_rejected` plus a diagnostic/observation.

Under `first_fetchable`, preserve the baseline selection rule but route the selected hit through the same host-owned fetch function and trace it with `selector = "first_fetchable"`. Do not implement a relevance scorer or legal gate.

Preserve existing trace compatibility and use these exact events:

- `search_attempt` for transport discovery, with `status = results | empty | error` and result IDs on hits;
- `source_fetch_selected` for either selector choosing a result ID;
- existing `discovered_source_loaded` when a new source is fetched and stored;
- existing `discovered_source_error` when retrieval fails;
- `discovered_source_duplicate` when URL/final URL/content is already present;
- `source_fetch_rejected` for unknown or stale result IDs.

Deduplicate before treating a fetch as new progress using:

- exact result URL before fetch;
- final URL after fetch;
- source content SHA-256 after fetch.

Do not add duplicate source text or a repeated “search succeeded” observation.

### 4.3 Make loop continuation evidence-based

Reuse the existing emergency timeout, explicit query/fetch bounds, cancellation, and best-effort Answer fallback.

- Add validated `research.max_no_progress_iterations`, default `2`.
- Make memory execution report progress only for a non-empty returned slice/catalog.
- Make search report progress only when it returns at least one previously unseen hit.
- Make fetch report progress only when it adds a previously unseen source.
- Rejected operations, empty searches, duplicate-only searches/fetches, and unknown result IDs are visible observations but not progress.
- Replace latest notes for the same stage after each iteration; do not append restatements. Track no-progress separately per configured stage and reset it when entering the next stage.
- Reset the consecutive no-progress count on real progress.
- At the bound, append one `research_no_progress` event/observation and proceed to the next configured stage or Answer.
- Preserve the latest non-empty Answer candidate in a stage-local `pending_answer` whenever the same Answer call also requests malformed or unsuccessful work; after the no-progress bound, finish with `pending_answer` rather than converting it to no-answer.

Focused proof in new `tests/test_research_selection.py`:

- `model_selected` search does not fetch before selection;
- a valid result ID fetches exactly once and enters Staged context;
- unknown IDs are rejected visibly;
- repeated URL/final URL/content does not count as progress;
- two no-progress iterations advance to Answer;
- stage notes replace same-stage notes while observations remain available;
- `first_fetchable` still auto-selects through the common fetch path;
- Raw remains one call and receives no Staged observations.

### 4.4 Expose effective run provenance

Reuse the existing API snapshot and React comparison/evaluation sections.

Add an immutable `condition` mapping to `RunEntry` when run setup freezes the parsed Harness and selected model. Copy that mapping into one `condition` object on every `RunSnapshot`; never reconstruct it from the current editor. It contains only resolved, already-frozen values:

- provider, model, effort;
- memory strategy;
- effective memory policy (`full source text` or `catalog plus list/search/read`);
- research transports;
- research selection;
- configured stages.

Display a compact run strip whenever a run exists: run ID with copyable text, turn, model/effort, memory strategy, and selection. Do not build run history, saved matters, dashboards, or analytics.

Focused proof in new `tests/test_run_provenance.py` plus the frontend build:

- API snapshots report the frozen condition rather than current editor state;
- a later Harness edit does not mutate an existing run condition;
- TypeScript compiles with the condition display.

### 4.5 Coordinator integration

The coordinator alone owns shared integration files after worker implementation:

- `config/harness.toml`;
- `README.md`;
- `tests/test_demo_flow.py`;
- `current.md`, `contextmap.md`, and `decisions.md`;
- this plan and its progress file.

Integration work:

- add `max_no_progress_iterations = 2` to the starter TOML while retaining `selection = "first_fetchable"`;
- update the demo-flow fixture schema outputs with `fetch_result_ids`;
- add one assembled regression that proves canonical memory read → returned source text → Answer, and model-selected search → explicit fetch → Answer;
- document `first_fetchable` as a control and `model_selected` as a disabled-by-default experimental condition;
- record the failed lexical run as invalid for memory comparison and the full-context run as valid but contaminated by current staged behavior;
- keep all existing plugins disabled by default.

## 5. Parallel execution

Use one shared working tree. Preserve all existing modified and untracked files. No worker may commit, push, deploy, create a worktree, spawn agents, or edit outside its ownership.

```yaml
parallel:
  optimize_for: speed
  max_agents: 3
  workers:
    - name: sol-light-implementers
      role: implementer
      provider: codex
      model: gpt-5.6-sol
      effort: low
      max_concurrent: 3
    - name: sol-high-reviewer
      role: reviewer
      provider: codex
      model: gpt-5.6-sol
      effort: high
      max_concurrent: 1
  review:
    policy: combined-after-implementation
```

“Sol Light” is normalized to the Codex `low` effort label. Do not substitute another model or effort.

### Parallel implementation wave

| Chunk | Outcome | Exact write ownership | Focused check |
|---|---|---|---|
| `protocol` | Exact structured operation/fetch protocol, hostile-output handling, and latest-note request assembly | `src/altbench/contracts.py`, `src/altbench/stages.py`, `prompts/analyze.md`, `prompts/research.md`, `tests/test_stage_protocol.py` | `uv run pytest -q tests/test_stage_protocol.py` |
| `research-runtime` | Model-selected discovery/fetch, common first-fetchable path, dedupe, progress-aware looping, answer preservation | `src/altbench/harness.py`, `src/altbench/search.py`, `tests/test_research_selection.py` | `uv run pytest -q tests/test_research_selection.py tests/test_search_transports.py` |
| `provenance-ui` | Frozen condition in API snapshots and compact visible run identity | `src/altbench/api.py`, `web/src/types.ts`, `web/src/App.tsx`, `web/src/styles.css`, `tests/test_run_provenance.py` | `uv run pytest -q tests/test_run_provenance.py && npm --prefix web run build` |

The contract in sections 4.1–4.3 is frozen before dispatch, so these chunks may run concurrently despite `research-runtime` consuming the new fields. `research-runtime` must not edit the contract if the live file has not yet been updated; it reports a temporary dependency failure and the coordinator reruns its focused check after the wave.

### Sol High combined review

After all three implementations finish, dispatch exactly one read-only `gpt-5.6-sol / high` reviewer over the combined accepted diff. Require findings with priority, file/line references, reproduction evidence, and owning chunk. The review must specifically test:

- malformed provider output cannot disappear;
- usable output is preserved;
- model selection is experimental and does not become a hidden relevance gate;
- result IDs cannot fetch arbitrary URLs;
- source provenance and run isolation remain intact;
- duplicate/no-progress behavior cannot loop indefinitely;
- latest-note replacement does not erase plugin-stage outputs from distinct stages;
- Raw and Judge isolation remain unchanged;
- tests exercise the assembled lifecycle, not only direct helpers.

The reviewer edits nothing.

### Parallel correction wave

The coordinator sends every material finding back to the original owning Sol Light agent. Agents correct only their owned files and rerun focused checks. Corrections for different chunks run concurrently. Integration-only findings remain coordinator-owned. Material cross-contract corrections receive one final Sol High re-review; cosmetic findings do not.

### Coordinator verification

After corrections:

```sh
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Then run the literal browser demo in section 3 and inspect its persisted trace/artifacts. Worker reports are not proof; the coordinator must observe the combined behavior.

## 6. Parked backlog

- Automatic legal-relevance scoring or source suppression: build only after the explicit `first_fetchable` versus `model_selected` comparison shows a named residual retrieval failure.
- Semantic selection, reranking, or browser search changes: use the existing disabled plugins in separate measured conditions; do not promote or modify them in this checkpoint.
- A repeated-trial scheduler or statistics dashboard: first run at least three repetitions manually per condition and build automation only if manual repetition becomes the bottleneck.
- Search-hit replay and a saved benchmark library: add only when live-result variance prevents a specific selection comparison from being interpreted.
- Additional arms, routing controls, generalized workflow graphs, a relevance service, or a source-approval workflow: none appears in the acceptance demo.
- Production monitoring, deployment, remote users, or plugin distribution: outside AltBench's current local experiment boundary.

## 7. Stop conditions

Stop and report instead of improvising if:

- `gpt-5.6-sol` does not support the requested `low` or `high` effort in the available worker runtime;
- current source signatures differ materially from those named in this plan;
- preserving usable Answer text conflicts with the proposed retry/progress mechanics;
- implementing model selection would require arbitrary URL fetching rather than selection from run-frozen hits;
- the dirty working tree contains overlapping user changes that cannot be preserved;
- repository-wide verification exposes evidence that weakens this checkpoint's thesis.
