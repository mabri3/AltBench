# Paste-Ready Prompt — Fix AltBench Full-Context Capability Exposure

You are a single `gpt-5.6-sol` implementation agent running at `medium` effort in `/Users/bharris/Documents/ChatGPT/AltBench`. Implement the approved full-context capability fix completely. The user explicitly authorized this separate implementation by asking for this build prompt. Use the `focused-fix` and `senior-mindset` skills if available. Do not spawn subagents, create Codex threads, or substitute another model/effort; this is a small sequential correction.

## Goal

Make each stage's structured response schema, parser, and request text expose `memory_operations` only when the prepared `MemoryView.available_operations` is non-empty. Raw and `full_context` calls already receive their complete active text and advertise no operations, so they must not be told or allowed to request list/search/read work. Lexical/plugin-backed calls must retain the existing constrained memory operations and visible malformed-work behavior. Finish with a strict local-file-only full-context browser run that produces both answers with zero memory-operation diagnostics.

## Resume protocol

Before starting, read `full-context-capability-fix.handoff-progress.md`. Do not redo steps marked `done`; begin at the first pending step.

After each step, run its verification and immediately change only that line to `- [x] ... — done`, adding a short evidence note. On failure, change it to `— FAILED: <what happened>` and follow the blocker policy. Do not batch updates. If a completed step's verification now fails, stop and report instead of reapplying edits.

## Required preflight

1. Read completely, in order: `AGENTS.md`, `current.md`, `contextmap.md`, `full-context-capability-fix.handoff-plan.md`, and the latest relevant entries in `decisions.md`.
2. Inspect `git status --short`. The worktree is expected to contain substantial user-owned modified and untracked work. Preserve it exactly; never reset, clean, stash, revert, or overwrite unrelated changes.
3. Read before editing:
   - `src/altbench/contracts.py` — especially `MemoryView`, `StageContext`, and `StageResult`;
   - `src/altbench/stages.py` — `_stage_schema`, `PromptStage.run`, and `PromptStage._request`;
   - `src/altbench/harness.py` — every `StageContext(...)` caller and the requested-work loop;
   - `src/altbench/memory.py` — both built-in strategies and `PluginMemoryStrategy.prepare`;
   - `tests/test_stage_protocol.py`;
   - `tests/test_research_selection.py`.
4. Run the current baseline:

   ```sh
   uv run pytest -q tests/test_stage_protocol.py tests/test_research_selection.py
   uv run pytest -q
   npm --prefix web run build
   ```

   At planning time these passed with `27 passed`, `42 passed`, and a successful Vite build. If they now fail for reasons unrelated to this task, record the exact evidence and follow the blocker policy; do not weaken tests.
5. Reproduce the preserved defect without modifying its artifact:

   ```sh
   jq -s '[.[] | select(.type == "memory_operation_error")] | length' \
     .altbench/runs/f3ecd0bc5f754552b4b720639b0689cd/events.jsonl
   ```

   Expected output: `5`.
6. Before any application edit, update `current.md` to state that this prompt carries the user's explicit authorization, the exact bounded write scope below, and that implementation is in progress.

## Verified code context

`src/altbench/contracts.py` already contains the capability signal; do not change this file:

```python
@dataclass(frozen=True)
class MemoryView:
    content: str
    available_operations: tuple[str, ...] = ()
    included_source_ids: tuple[str, ...] = ()

@dataclass(frozen=True)
class StageContext:
    name: str
    prompt: str
    run_state: RunState
    memory: MemoryView
    search_enabled: bool = True
    fetch_selection_enabled: bool = True
```

`FullContextMemoryStrategy.prepare()` and `ExperimentHarness._raw_memory()` return `MemoryView` objects with empty `available_operations`. `LexicalToolsMemoryStrategy.prepare()` returns:

```python
MemoryView(
    content=...,
    available_operations=("list", "search", "read"),
)
```

`PluginMemoryStrategy.prepare()` preserves `view.available_operations`, so the same signal already works for plugin composition.

The defect is entirely in `src/altbench/stages.py`:

- `_stage_schema()` always defines and requires `memory_operations`.
- `PromptStage.run()` always calls `_operations(payload.get("memory_operations"))`.
- `PromptStage._request()` always includes `Use memory_operations only when useful` and the canonical list/search/read example.

Every real stage call already receives the prepared `MemoryView` through `StageContext`; no harness or contract change is necessary.

## Step 1 — Preflight and authorization

Complete the required preflight above. Record its evidence in `current.md`, then mark Step 1 done in the progress file.

Do not edit application code until this step is done.

## Step 2 — Capability-aware stage protocol

Files allowed in this step:

- `src/altbench/stages.py`
- `tests/test_stage_protocol.py`

### Add fail-first tests

In `tests/test_stage_protocol.py`:

1. Change `_run()` so its `MemoryView` advertises `("list", "search", "read")`. Existing canonical and malformed-operation tests are capability-enabled tests and must remain so.
2. Change `test_request_uses_latest_per_stage_notes_and_explicit_observations_only()` to advertise the same operations before retaining its `Canonical work example` assertion.
3. Add focused unavailable-capability coverage proving:
   - `_stage_schema(memory_operations_enabled=False, search_enabled=False, fetch_selection_enabled=False)` requires exactly `answer` and `notes`;
   - `memory_operations` is absent from `properties`;
   - a request built with `MemoryView(content="active source")` contains the final-answer instruction but contains neither `memory_operations` nor `Canonical work example`;
   - when a fake/noncompliant provider returns a non-empty answer plus `"memory_operations": [{"action": "list"}]`, the answer survives, `StageResult.memory_operations == ()`, and `StageResult.operation_errors == ()` because the capability is absent.
4. Keep the existing `test_schema_fully_constrains_memory_operations_and_fetch_ids` behavior for the enabled/default path.

Run the new unavailable-capability test before editing production code. It must fail against the current unconditional implementation. Preserve the failure output in your progress evidence; do not weaken the test.

### Implement the smallest production change

In `src/altbench/stages.py` only:

1. Change the signature to:

   ```python
   def _stage_schema(
       *,
       memory_operations_enabled: bool = True,
       search_enabled: bool = True,
       fetch_selection_enabled: bool = True,
   ) -> dict[str, Any]:
   ```

2. Build `properties` initially with only `answer` and `notes`. Add the existing `memory_operations` schema object and append its required field only when `memory_operations_enabled` is true. Preserve the current required-field ordering on the enabled/default path: `answer`, `notes`, `search_queries`, `memory_operations`, `fetch_result_ids`.
3. In `PromptStage.run()`, derive exactly:

   ```python
   memory_operations_enabled = bool(context.memory.available_operations)
   ```

   Pass it to `_stage_schema()`.
4. Parse memory operations only when enabled:

   ```python
   if memory_operations_enabled:
       operations, operation_errors = _operations(payload.get("memory_operations"))
   else:
       operations, operation_errors = (), ()
   ```

   Do not execute, diagnose, or count as requested work a forbidden memory field returned by a provider when the capability is absent. This matches the existing disabled search/fetch behavior and prevents the old retry loop.
5. In `_request()`, keep `For a final answer, put the response in answer` for every call. Include the existing memory-operation instruction and canonical example only when `context.memory.available_operations` is non-empty.
6. Do not add a new contract, capability registry, trace event, diagnostic, or flag outside `stages.py`.

Verify:

```sh
uv run pytest -q tests/test_stage_protocol.py
```

Only after it passes, mark Step 2 done.

## Step 3 — Assembled full-context regression and honest lexical fixtures

File allowed in this step: `tests/test_research_selection.py`.

1. Change `RepeatingMemory.prepare()` to:

   ```python
   return MemoryView("", available_operations=("list", "search", "read"))
   ```

   `AdvancingMemory` inherits this. Do not change production memory classes.
2. Pass `memory=RepeatingMemory()` to:
   - `test_malformed_work_is_visible_and_latest_pending_answer_survives_bound`;
   - `test_pending_answer_survives_timeout_answer_failure`.

   Those are capability-enabled malformed-output tests and must continue to produce visible rejection behavior.
3. Add one assembled full-context regression using the existing `harness()` helper with `stages=("answer",)`:
   - script one Raw response and one Staged response, each with a non-empty answer and `operations=[{"action": "list"}]` to simulate a provider violating the omitted schema;
   - assert both answers survive;
   - assert Raw and Staged each make exactly one call;
   - assert `memory_operations` is absent from both `ScriptModel.schemas[0]["properties"]` mappings;
   - assert `memory_operations` and `Canonical work example` are absent from both requests;
   - assert `run.staged.diagnostics == []`;
   - assert there are no `memory_operation`, `memory_operation_error`, or `memory_operation_rejected` events.
4. Do not edit `src/altbench/harness.py` or `src/altbench/memory.py`. If the regression appears to require either, stop and report the mismatch instead of broadening the fix.

Verify:

```sh
uv run pytest -q tests/test_stage_protocol.py tests/test_research_selection.py
```

Only after it passes, mark Step 3 done.

## Step 4 — Full verification and control-plane consistency

Run exactly:

```sh
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Every command must exit zero. Do not change frontend or dependency files merely because the build runs.

Then:

- update `current.md` with the actual changed files and verification output, marking browser acceptance pending;
- append a new milestone to `decisions.md` that supersedes the earlier parked decision without deleting or rewriting that history;
- do not edit `contextmap.md` unless an authoritative path changed (none is expected);
- mark Step 4 done with exact check results.

## Acceptance check — strict local-file-only browser run

Restart the running AltBench backend so it loads the edited Python. Use the in-app browser-control skill if it is available.

In the UI:

1. Keep the existing Regulation B benchmark question.
2. Remove both starter URLs.
3. Attach only:
   - `/Users/bharris/Documents/ChatGPT/AltBench/samples/regulation-b-1002-2.txt`
   - `/Users/bharris/Documents/ChatGPT/AltBench/samples/regulation-b-1002-9.txt`
4. Select `full_context`.
5. In Harness TOML, set `transports = []` for this run without changing the checked-in starter permanently.
6. Select `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`. If unavailable, stop and report rather than silently substituting another candidate.
7. Run Raw and Staged. A Judge call is not required.

Use the displayed run ID in the following commands:

```sh
test -s .altbench/runs/<RUN_ID>/answer-raw-turn-0.md
test -s .altbench/runs/<RUN_ID>/answer-staged-turn-0.md
jq '[.sources[].kind] | all(. == "local_text")' .altbench/runs/<RUN_ID>/starting-snapshot.json
jq '.research.search_transports == []' .altbench/runs/<RUN_ID>/starting-snapshot.json
jq -s '[.[] | select(.type == "memory_prepared" and .arm == "staged") | .available_operations] | all(. == [])' .altbench/runs/<RUN_ID>/events.jsonl
jq -s '[.[] | select(.type == "model_call") | (.schema.properties | has("memory_operations"))] | any' .altbench/runs/<RUN_ID>/events.jsonl
jq -s '[.[] | select(.type == "memory_operation" or .type == "memory_operation_error" or .type == "memory_operation_rejected")] | length' .altbench/runs/<RUN_ID>/events.jsonl
jq -s '[.[] | select(.type == "arm_finished" and .arm == "staged")][0].diagnostics' .altbench/runs/<RUN_ID>/events.jsonl
```

Expected outputs: both answer checks succeed; `true`; `true`; `true`; `false`; `0`; `[]`.

After this proof:

- update `current.md` with the run ID and observed outputs;
- mark the acceptance line done;
- ensure `current.md`, `contextmap.md`, and `decisions.md` agree;
- run `git diff --check` once more.

## Do NOT

- Do not touch application code outside `src/altbench/stages.py`, `tests/test_stage_protocol.py`, and `tests/test_research_selection.py`.
- Do not edit `contracts.py`, `harness.py`, `memory.py`, API/frontend files, prompts, plugins, manifests, dependencies, or checked-in Harness TOML.
- Do not change `first_fetchable`, `model_selected`, relevance policy, source extraction, context limits, stage budgets, model routing, or legal prompts.
- Do not add a generalized capability registry, new dataclass field, feature flag, abstraction layer, dependency, or UI control.
- Do not weaken or delete existing tests. Capability-enabled malformed operations must remain visible.
- Do not mutate historical run artifacts.
- Do not reset, clean, stash, revert, reformat unrelated files, commit, push, deploy, create a branch, or create a worktree.

## Blocker policy

Continue through safe, reversible uncertainty using the smallest implementation consistent with this prompt. Do not stop for unrelated dirty files, warnings, or ambiguity resolvable by reading the named code.

Stop and report when required access or credentials are unavailable; the named code differs materially from the verified context; a focused verification still fails after one evidence-based correction attempt; proceeding requires editing a prohibited file; instructions materially conflict; or an irreversible action/user decision is required. Never adapt around a material mismatch silently.

## Final instruction

Work through the steps in order. Run every verification and update `full-context-capability-fix.handoff-progress.md` immediately after each successful step. Re-read your diff before acceptance, preserve all unrelated work, and report changed files, fail-then-pass evidence, automated results, browser run ID, zero-diagnostic proof, and anything skipped. If a named file, symbol, signature, or expected fixture differs materially from this prompt, stop and report instead of improvising a broader architecture.
