# Paste-Ready Prompt — Build AltBench Experiment Reliability in Parallel

You are the coordinating Codex agent in `/Users/bharris/Documents/ChatGPT/AltBench`. Implement the approved AltBench experiment-reliability checkpoint completely. The user explicitly authorized this separate implementation run by requesting this build prompt. Use the available `senior-mindset`, `demo-first`, and `parallel-plan-executor` skills. Do not use Codex threads for subtasks; use bounded coding agents in the current task and one shared working tree.

## Goal

Repair the failed lexical-memory experiment and make source relevance an explicit harness variable. A valid run must execute typed memory operations, expose rejected operations, distinguish returned search hits from candidate-model selection and mechanical fetching, stop duplicate/no-progress churn, avoid repeated model notes becoming pseudo-evidence, preserve every usable answer, and show the frozen run condition beside evaluation scores. Keep `first_fetchable` as the checked-in control and add `model_selected` as a switchable experimental condition. Do not add a hidden relevance scorer or legal gate.

## Resume protocol

Before starting, read `experiment-reliability.handoff-progress.md`. Do not redo entries marked done; begin with the first pending entry.

After every wave or accepted correction, run its verification and immediately mark only that progress line done. On failure, record `— FAILED: <what happened>` and follow the blocker policy below. Do not batch progress updates at the end. If a line is marked done but its verification now fails, stop and report rather than reapplying edits.

## Required preflight

1. Read completely, in order: `AGENTS.md`, `current.md`, `contextmap.md`, `experiment-reliability.handoff-plan.md`, and the relevant decisions in `decisions.md`.
2. Inspect `git status --short`. The working tree is expected to contain substantial user-owned modified and untracked work. Preserve it exactly; do not reset, clean, stash, revert, or overwrite unrelated changes.
3. Read the current implementations before editing:
   - `src/altbench/contracts.py`
   - `src/altbench/stages.py`
   - `src/altbench/harness.py`
   - `src/altbench/search.py`
   - `src/altbench/api.py`
   - `src/altbench/memory.py`
   - `tests/test_demo_flow.py`
   - `tests/test_memory_strategies.py`
   - `tests/test_search_transports.py`
   - `web/src/types.ts`
   - `web/src/App.tsx`
   - `config/harness.toml`
   - `prompts/analyze.md`, `prompts/research.md`, and `prompts/core.md`
4. Confirm that Codex workers support `gpt-5.6-sol` at `low` and `high` effort. User-facing “Sol Light” means `gpt-5.6-sol / low`; do not silently substitute.
5. Before application edits, update `current.md` to record this prompt as explicit authorization for the approved checkpoint and mark implementation in progress. Do not change the goal or scope.

## Verified current failure

The live lexical run `56ee741c652145a3a4004af5f5133a3e` emitted requests such as:

```json
{"op":"read","source":"source-6ff70295c8798d89b0f6"}
{"op":"search","query":"CFPB official staff commentary 1002.2(f) prequalification application"}
{"type":"list"}
```

Current `_stage_schema()` describes `memory_operations.items` only as `{ "type": "object" }`. Current `_operations()` accepts only objects with `action` equal to `list`, `search`, or `read`, and expects `source_id`. It silently drops everything else. The trace contains zero `memory_operation` or `memory_operation_error` events, and the final Answer received a source catalog but no source text.

Current `_execute_searches()` both searches and immediately fetches the first hit. It calls that outcome `fetchable`, appends “Search succeeded,” and treats every distinct query as requested work. Different queries fetched the same 3.4 MB Federal Register source three times. Current `RunState.notes` appends every model restatement and `_request()` sends the whole list on every iteration.

Current API snapshots already include `run_id` but not the frozen condition; the React UI does not display the run ID beside the score.

## Frozen implementation contract

Do not redesign this contract inside worker chunks.

### Run and stage state

In `src/altbench/contracts.py`:

- replace active `RunState.notes` with `stage_notes: dict[str, tuple[str, ...]]` and `observations: list[str]`;
- add `fetch_result_ids: tuple[str, ...] = ()` to `StageResult`;
- add `operation_errors: tuple[str, ...] = ()` to `StageResult`;
- retain canonical `MemoryOperation` fields: `action`, `source_id`, `query`, `start`, and `length`.

Each configured stage name owns one latest tuple in `stage_notes`. Distinct plugin stages remain distinct entries. Host-created memory/search/fetch/rejection messages go in `observations`. Raw model output remains only in the append-only trace.

### Structured model response

In `src/altbench/stages.py`, `_stage_schema()` must require:

```json
{
  "answer": "string",
  "notes": ["string"],
  "search_queries": ["string"],
  "memory_operations": [
    {
      "action": "list | search | read",
      "source_id": "optional string",
      "query": "optional string",
      "start": "optional integer >= 0",
      "length": "optional integer >= 1"
    }
  ],
  "fetch_result_ids": ["string"]
}
```

For each memory-operation item, require `action`, enumerate the three values, define every optional field, and set `additionalProperties: false`. Keep all five outer fields required and outer `additionalProperties: false`.

Parser behavior:

- `list`: valid with `action` alone;
- `search`: requires non-empty `query`;
- `read`: requires non-empty `source_id`;
- malformed objects produce deterministic `operation_errors` and a visible trace/diagnostic later;
- do not silently alias `op`, `type`, `source`, or `path` to canonical fields;
- preserve a non-empty `answer` even when accompanying work is malformed.

Update `PromptStage._request()` so it separately labels latest stage notes and host observations. Update Analyze and Research prompts with one concise canonical example each for list/search/read and result fetching.

### Search and fetch

Allow exactly these `research.selection` values:

- `first_fetchable`: existing control, checked-in default;
- `model_selected`: new experimental condition.

Assign every bounded search hit this exact stable ID:

```python
result_id = "search-hit-" + sha256(f"{transport_id}\0{url}".encode()).hexdigest()[:16]
```

Keep the hit map in Staged current-turn metadata. The hit catalog shown to the model contains result ID, title, URL, snippet, source label, and `archived`, which is true only when `"/archive/"` appears in `urlsplit(url).path`. Do not label a hit legally relevant.

For `model_selected`:

1. `search_queries` return hit metadata only.
2. No hit is fetched automatically.
3. On the next model call, the model may send `fetch_result_ids`.
4. Fetch only IDs present in the current-turn hit map.
5. Reject unknown/stale IDs visibly; never turn a model-supplied arbitrary URL into a fetch.

For `first_fetchable`, keep automatic first-hit selection but route it through the same host fetch function and trace `selector = "first_fetchable"`.

Use these exact trace events while preserving existing compatibility:

- existing `search_attempt`, with `status = results | empty | error` and result IDs on hits;
- `source_fetch_selected` when either selector chooses an ID;
- existing `discovered_source_loaded` for a newly stored source;
- existing `discovered_source_error` for fetch failure;
- `discovered_source_duplicate` for an existing result URL, final URL, or content hash;
- `source_fetch_rejected` for unknown or stale result IDs;
- `memory_operation_rejected` for malformed model memory work;
- `research_no_progress` at the consecutive no-progress bound.

Before counting a source as new progress, deduplicate exact result URL, final URL, and content SHA-256. Duplicate content remains observable but is not appended again and does not produce another success observation.

### Progress and answer preservation

Add validated `research.max_no_progress_iterations`, default `2`.

Count progress only when:

- memory returns non-empty content;
- search returns at least one previously unseen hit;
- fetch adds a previously unseen source.

Rejected operations, empty searches, duplicate-only results/fetches, and unknown result IDs are visible but not progress. Replace notes for the same stage. Keep the consecutive counter stage-local, reset it on progress, and reset it when entering the next stage. At the bound append one `research_no_progress` event/observation and advance toward Answer.

If an Answer call returns non-empty answer text together with malformed or unsuccessful work, store it in a stage-local `pending_answer`. It may retry within the no-progress bound, but if progress never occurs finish with the latest `pending_answer` rather than converting it to no-answer.

### Frozen run condition

Add an immutable `condition` mapping to `RunEntry` when setup freezes the parsed Harness and selected model. API `RunSnapshot` must copy that mapping rather than reconstructing it from current editor state. It contains:

- provider, model, effort;
- memory strategy;
- effective memory policy (`full source text` or `catalog plus list/search/read`);
- research transports;
- research selection;
- configured stages.

React must show a compact strip whenever a run exists: run ID, turn, model/effort, memory strategy, and research selection. Do not build run history or analytics.

## Parallel routing

Use this exact routing:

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
```

Use one shared tree and task-local worker context. Workers may not spawn agents. Dispatch all three Sol Light chunks concurrently because the interface above is frozen and write scopes are disjoint.

### Sol Light chunk 1 — protocol

Outcome: exact structured operations/fetch selection protocol, hostile-output handling, and latest-note request assembly.

Write only:

- `src/altbench/contracts.py`
- `src/altbench/stages.py`
- `prompts/analyze.md`
- `prompts/research.md`
- new `tests/test_stage_protocol.py`

Read as needed: contracts/stages callers, provider bridge, memory contracts, plugin prompt stages.

Required tests:

- observed `op/source/type/path` variants are rejected visibly;
- canonical operations parse;
- missing read/search arguments are rejected;
- usable answer survives malformed accompanying work;
- schema fully constrains operation fields and requires `fetch_result_ids`;
- request assembly contains only latest per-stage notes plus explicit observations.

Focused check:

```sh
uv run pytest -q tests/test_stage_protocol.py
```

### Sol Light chunk 2 — research-runtime

Outcome: model-selected discovery/fetch, common first-fetchable path, dedupe, progress-aware looping, latest-note replacement, and answer preservation.

Write only:

- `src/altbench/harness.py`
- `src/altbench/search.py`
- new `tests/test_research_selection.py`

Read as needed: frozen contract above, sources/memory/trace, current search tests, plugin search adapter.

Do not edit the contract if the other worker has not yet landed it. Code to the frozen fields. A temporary import/test failure is a dependency observation, not permission to edit another chunk.

Required tests:

- `model_selected` does not fetch before selection;
- valid result ID fetches once and enters only Staged context;
- unknown result ID is rejected visibly;
- URL/final-URL/content duplicates are not progress;
- two no-progress iterations advance to Answer;
- same-stage notes replace while distinct stage/plugin notes remain;
- first-fetchable uses the common fetch path;
- usable Answer text survives unsuccessful work;
- Raw remains one call and receives no Staged observations.

Focused check after the protocol chunk is available:

```sh
uv run pytest -q tests/test_research_selection.py tests/test_search_transports.py
```

### Sol Light chunk 3 — provenance-ui

Outcome: frozen condition in API snapshots and compact visible run identity.

Write only:

- `src/altbench/api.py`
- `web/src/types.ts`
- `web/src/App.tsx`
- `web/src/styles.css`
- new `tests/test_run_provenance.py`

Required tests:

- API snapshot reports the run-frozen condition;
- later Harness editor changes do not mutate an existing run condition;
- UI types compile and build.

Focused check:

```sh
uv run pytest -q tests/test_run_provenance.py
npm --prefix web run build
```

## Wave-boundary coordination

Before dispatch, record baseline status. After all three agents finish:

1. Require each to report summary, exact files changed, checks actually run, uncertainty, and risks.
2. Compare reported writes with ownership and inspect the shared diff.
3. Do not guess attribution for unexpected paths; investigate before continuing.
4. Run all three focused checks from the coordinator after the wave.
5. Update the three chunk progress lines and wave-boundary line only after accepted checks.

## Sol High combined review

After all implementations are accepted, dispatch exactly one read-only `gpt-5.6-sol / high` agent to review the combined diff. The reviewer must not edit files and must not spawn agents.

Give it the goal, frozen contract, combined diff, focused test output, and these mandatory review questions:

- Can malformed provider output still disappear without an event or diagnostic?
- Is non-empty model output preserved on every degraded path?
- Is `model_selected` an explicit condition rather than a hidden relevance gate?
- Can a result ID be forged, reused from another turn, or converted into arbitrary URL fetching?
- Are source identity, provenance, and arm isolation preserved?
- Can duplicates or query reformulations still create unbounded progress?
- Does note replacement preserve distinct plugin-stage outputs?
- Are Raw and Judge histories still isolated?
- Do tests exercise search → selection → fetch → context → Answer through the assembled harness?
- Does the API report frozen effective values rather than current editor values?

Require findings with priority, exact file/line, reproduction or reasoning, and owning chunk. “No findings” is acceptable only after direct inspection.

## Correction routing

Send each material finding back to the original Sol Light agent that owns the affected files. Different owners correct in parallel. Each agent stays within original ownership and reruns focused checks. The coordinator handles only integration-file findings.

If a finding requires a cross-contract or materially different design change, stop that correction and reconcile it centrally against this prompt. After material cross-contract corrections, ask the same Sol High reviewer for one final read-only re-review. Do not re-review cosmetic-only changes.

## Coordinator-owned integration

Only after correction acceptance may the coordinator edit:

- `config/harness.toml`
- `README.md`
- `tests/test_demo_flow.py`
- `current.md`
- `contextmap.md`
- `decisions.md`
- `experiment-reliability.handoff-plan.md`
- `experiment-reliability.handoff-progress.md`

Required integration:

1. Add `max_no_progress_iterations = 2` to starter TOML.
2. Keep starter `selection = "first_fetchable"`; document `model_selected` as an explicit disabled-by-default experiment.
3. Update all fixture model outputs to include `fetch_result_ids`.
4. Add an assembled regression proving canonical lexical read → returned source slice → Answer and model-selected search → explicit selected fetch → Answer.
5. Record that lexical run `56ee741c652145a3a4004af5f5133a3e` is invalid for comparing memory quality because no operation executed. Record full-context run `afa613900d1847dea6a6e05a6306a06c` as valid current behavior but affected by first-fetchable collateral research and repeated staged notes.
6. Keep every external plugin disabled by default.
7. Update the control-plane files immediately after consequential findings and leave one concrete next action.

## Required verification

Run:

```sh
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Then perform this literal browser acceptance:

1. Start with `uv run altbench`; use `--web-port 5174` or another free port if needed.
2. Set `memory.strategy = "lexical_tools"`, `research.selection = "model_selected"`, and `max_no_progress_iterations = 2` in the Harness editor for the run.
3. Use the Regulation B starter sources and explicitly ask Staged to inspect supplied prequalification/counteroffer provisions and inspect search results before fetching adjacent FCRA authority. This is an acceptance instruction only; do not save it into the default legal prompt.
4. Run with a visibly selected provider/model/effort; do not silently fall back.
5. Verify in the persisted trace:
   - non-empty canonical memory operation;
   - any malformed request visible;
   - bounded hit catalog before fetch;
   - explicit model result-ID selection;
   - selected fetch provenance;
   - duplicate/no-progress behavior;
   - bounded latest stage notes;
   - preserved Raw and Staged answers.
6. Click Evaluate and verify the displayed run ID and frozen condition.
7. Restore checked-in default selection to `first_fetchable` if the browser editor was saved.

Do not claim completion from compilation or worker reports alone. The browser behavior and trace are the acceptance proof.

## Do not

- Do not add legal-relevance rules, source suppression, a stronger helper model, automatic judge repair, or hidden routing.
- Do not promote `model_selected`, semantic retrieval, reranking, browser search, or any plugin to default.
- Do not add services, databases, queues, a workflow engine, saved-run dashboards, run history, or a repeated-trial scheduler.
- Do not add dependencies unless the named files make the checkpoint impossible without one; stop and report first.
- Do not weaken tests, remove trace evidence, or suppress usable model output.
- Do not commit, push, deploy, create a PR, create worktrees/clones, or perform destructive Git/filesystem operations.
- Do not overwrite or reformat unrelated user changes.

## Blocker policy

Continue through safe, reversible uncertainty by reading the named code and choosing the smallest interpretation consistent with this frozen contract. Stop and report if model/effort routing is unavailable, a named signature differs materially, preserving usable output conflicts with loop mechanics, arbitrary URL fetching would be required, overlapping user changes cannot be preserved, focused verification still fails after diagnosis, or implementation requires a material product decision not made here.

Work through the preflight, parallel implementation, Sol High review, routed correction wave, integration, repository checks, and literal browser acceptance. Update `experiment-reliability.handoff-progress.md` after every accepted step. At completion, report verified behavior, routing actually used, files changed, checks actually run, review findings and corrections, remaining risks, and the next measured experiment. If any supplied path or contract differs materially, stop rather than adapting around it silently.
