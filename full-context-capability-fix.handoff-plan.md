# Full-Context Capability Fix — Handoff Plan

Status: `approved for separate-task execution through full-context-capability-fix.handoff-prompt.md`

Planning date: `2026-08-13`

Implementation authorization: The user reversed the earlier deferral and explicitly requested a build plan plus a paste-ready prompt for a Sol Medium implementation agent. This planning task creates only handoff and control-plane documentation; it does not edit application code. The execution task must record the authorization in `current.md` before application edits.

Target executor: one `gpt-5.6-sol` agent at `medium` effort. Do not parallelize or substitute another model/effort.

## 1. Thesis

AltBench can compare `full_context` with retrieval strategies only if each model call exposes exactly the capabilities supplied by its prepared `MemoryView`. The smallest correction is to make the existing stage response schema, parser, and request text conditional on `MemoryView.available_operations`. It must remove impossible list/search/read work for Raw and full-context calls, retain the current constrained operations for lexical/plugin-backed calls, and avoid treating a provider's out-of-schema memory field as work when the capability is unavailable.

## 2. Payoff moment

An operator runs the Regulation B matter with the two local sample files, `full_context`, and external research disabled; Raw and Staged both answer, Staged reports zero diagnostics, and every frozen model-call schema omits `memory_operations` while lexical protocol tests still prove list/search/read behavior.

## 3. Demo script

This literal session is the acceptance gate.

1. Before editing, inspect `git status --short`, preserve all existing modified and untracked work, and record execution authorization in `current.md`.
2. Reproduce the preserved failure from `.altbench/runs/f3ecd0bc5f754552b4b720639b0689cd/events.jsonl`: five `memory_operation_error` events occurred even though every `memory_prepared.available_operations` value was empty.
3. Add the focused protocol and assembled-harness regressions described below; observe the new focused regression fail against the old code before implementing the fix.
4. Implement the capability-aware schema, parsing, and request text only in `src/altbench/stages.py`.
5. Run the focused tests, full Python suite, Python compilation, frontend production build, and whitespace validation.
6. Restart the local app. In the browser, remove the starter URLs, attach only `samples/regulation-b-1002-2.txt` and `samples/regulation-b-1002-9.txt`, keep the benchmark question, select `full_context`, and set `[research].transports = []` in the Harness editor. Use the visibly selected `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default` condition unless that credential is unavailable.
7. Run Raw and Staged. Verify both answer artifacts are non-empty, Staged diagnostics are empty, no memory operation error/rejection event exists, all prepared full-context views advertise no operations, and all model-call schemas omit `memory_operations`.

No Judge call or legal-quality threshold is required. This checkpoint repairs experiment mechanics, not legal-answer quality.

## 4. Build

### Step 1 — Preflight and fail-first proof

Reuse the existing trace and test commands; do not mutate historical run artifacts.

- Read `AGENTS.md`, `current.md`, `contextmap.md`, this plan, and the latest relevant entries in `decisions.md`.
- Inspect `git status --short`. The worktree is expected to be heavily dirty; preserve it.
- Confirm the baseline commands currently pass:

  ```sh
  uv run pytest -q tests/test_stage_protocol.py tests/test_research_selection.py
  uv run pytest -q
  npm --prefix web run build
  ```

- Confirm the preserved failure:

  ```sh
  jq -s '[.[] | select(.type == "memory_operation_error")] | length' \
    .altbench/runs/f3ecd0bc5f754552b4b720639b0689cd/events.jsonl
  ```

  Expected output: `5`.

- Update `current.md` before application edits to record that this prompt carries the user's explicit authorization.

### Step 2 — Make the stage protocol capability-aware

Files:

- `src/altbench/stages.py`
- `tests/test_stage_protocol.py`

Use the existing `MemoryView.available_operations`; do not add a field to `StageContext` or another contract.

In `src/altbench/stages.py`:

1. Add a keyword-only `memory_operations_enabled: bool = True` parameter to `_stage_schema()`.
2. Keep `answer` and `notes` always present and required.
3. Add the existing constrained `memory_operations` property and required-field entry only when `memory_operations_enabled` is true.
4. Preserve the independent `search_enabled` and `fetch_selection_enabled` behavior and outer `additionalProperties: false`.
5. In `PromptStage.run()`, derive the flag exactly as `bool(context.memory.available_operations)` and pass it to `_stage_schema()`.
6. Parse `_operations(payload.get("memory_operations"))` only when the flag is true. When false, return empty memory operations and no memory-operation parsing error, even if an unstructured/noncompliant provider includes that forbidden field. This mirrors the existing disabled search/fetch behavior and prevents unsupported work from causing retries.
7. Split the unconditional request sentence into:
   - an always-present instruction telling the model to put a final response in `answer`; and
   - the existing canonical `memory_operations` example only when `context.memory.available_operations` is non-empty.
8. Do not add a new diagnostic, trace event, or retry path for memory operations returned while the capability is absent.

In `tests/test_stage_protocol.py`:

1. Make the existing `_run()` helper use a `MemoryView` with `available_operations=("list", "search", "read")` so existing canonical and malformed-operation tests continue to exercise the lexical-capable path.
2. Change `test_request_uses_latest_per_stage_notes_and_explicit_observations_only()` to use the same available-operations tuple before retaining its canonical-example assertion.
3. Add one focused test proving the unavailable path:
   - `_stage_schema(memory_operations_enabled=False, search_enabled=False, fetch_selection_enabled=False)` has required fields exactly `answer` and `notes`;
   - `memory_operations` is absent from `properties`;
   - a full-context-style request still contains the final-answer instruction but not `memory_operations` or `Canonical work example`.
4. Add hostile-output coverage in the same test or one adjacent test: a fake model may return a non-empty answer plus a `memory_operations` field despite the schema; with `MemoryView.available_operations == ()`, the answer survives, `StageResult.memory_operations == ()`, and `operation_errors == ()`.
5. Keep the existing lexical schema test unchanged in substance: the default/true path still requires and fully constrains `memory_operations`.

Fail-first requirement: add the unavailable-path regression and run it against the old production code. It must fail because the old schema/request expose memory operations. Then implement the production change and rerun the whole file successfully.

Verification:

```sh
uv run pytest -q tests/test_stage_protocol.py
```

### Step 3 — Prove the assembled full-context and lexical paths

File: `tests/test_research_selection.py`

1. Change `RepeatingMemory.prepare()` to return `MemoryView("", available_operations=("list", "search", "read"))`. `AdvancingMemory` inherits this behavior. This makes the test doubles honestly advertise the operations their `execute()` methods support.
2. Pass `memory=RepeatingMemory()` to these existing malformed-work tests so they continue testing visible rejection on a capability-enabled path:
   - `test_malformed_work_is_visible_and_latest_pending_answer_survives_bound`
   - `test_pending_answer_survives_timeout_answer_failure`
3. Add one assembled regression using the existing full-context `harness()` helper and `stages=("answer",)`:
   - return a non-empty Raw answer and Staged answer;
   - deliberately include `operations=[{"action": "list"}]` in both scripted outputs to simulate a provider ignoring the omitted schema;
   - assert Raw and Staged each make exactly one call;
   - assert `memory_operations` is absent from both recorded schemas;
   - assert `memory_operations` and `Canonical work example` are absent from both recorded requests;
   - assert both answers survive;
   - assert Staged diagnostics are empty;
   - assert the trace contains no `memory_operation`, `memory_operation_error`, or `memory_operation_rejected` event.
4. Do not change `ExperimentHarness`, `FullContextMemoryStrategy.execute()`, the no-progress loop, or trace semantics. The unsupported work must disappear at the stage capability boundary.

Verification:

```sh
uv run pytest -q tests/test_stage_protocol.py tests/test_research_selection.py
```

### Step 4 — Repository verification and state updates

Run exactly:

```sh
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Expected result: every command exits zero. The pre-plan baseline was 42 passing Python tests; the implementation should add only the focused regressions above, not weaken or delete existing coverage.

Update repository state after the automated checks:

- `current.md`: mark the correction implemented but browser acceptance pending; after the browser proof, record the run ID and zero-diagnostic evidence and set the next experiment action.
- `decisions.md`: append one durable milestone that supersedes the parked status without deleting the historical parked decision.
- `contextmap.md`: update only if authoritative paths or selective-reading guidance changed. They should not change for this fix.
- `full-context-capability-fix.handoff-progress.md`: update immediately after each completed step.

### Step 5 — Literal browser acceptance

Restart the AltBench backend so it runs the edited Python code. Use the in-app browser when available.

Run conditions:

- question: the existing Regulation B benchmark question;
- sources: only `samples/regulation-b-1002-2.txt` and `samples/regulation-b-1002-9.txt`;
- no URL sources;
- memory: `full_context`;
- research transports: `[]`;
- candidate: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, unless unavailable, in which case stop and report rather than substituting silently;
- stages: built-in Analyze → Research → Answer;
- no Judge call required.

After the run, use its displayed run ID in these checks:

```sh
test -s .altbench/runs/<RUN_ID>/answer-raw-turn-0.md
test -s .altbench/runs/<RUN_ID>/answer-staged-turn-0.md
jq '[.sources[].kind] | all(. == "local_text")' \
  .altbench/runs/<RUN_ID>/starting-snapshot.json
jq '.research.search_transports == []' \
  .altbench/runs/<RUN_ID>/starting-snapshot.json
jq -s '[.[] | select(.type == "memory_prepared" and .arm == "staged") | .available_operations] | all(. == [])' \
  .altbench/runs/<RUN_ID>/events.jsonl
jq -s '[.[] | select(.type == "model_call") | (.schema.properties | has("memory_operations"))] | any' \
  .altbench/runs/<RUN_ID>/events.jsonl
jq -s '[.[] | select(.type == "memory_operation" or .type == "memory_operation_error" or .type == "memory_operation_rejected")] | length' \
  .altbench/runs/<RUN_ID>/events.jsonl
jq -s '[.[] | select(.type == "arm_finished" and .arm == "staged")][0].diagnostics' \
  .altbench/runs/<RUN_ID>/events.jsonl
```

Expected outputs, in order: both `test` commands succeed; `true`; `true`; `true`; `false`; `0`; `[]`.

## 5. Guardrails

- Preserve all user-owned modified and untracked files. Never reset, clean, stash, revert, or overwrite unrelated work.
- Application-code write scope is only `src/altbench/stages.py`, `tests/test_stage_protocol.py`, and `tests/test_research_selection.py`.
- State/progress write scope is only `current.md`, `decisions.md`, and `full-context-capability-fix.handoff-progress.md`; update `contextmap.md` only if an authoritative path changes.
- Do not edit `contracts.py`, `harness.py`, `memory.py`, API/frontend files, prompts, plugin files, dependency manifests, or checked-in Harness TOML.
- Do not change `first_fetchable`, `model_selected`, source relevance, URL extraction, context budgets, stage limits, or legal prompts.
- Do not add dependencies, abstractions, feature flags, provider fallbacks, or UI controls.
- Do not weaken tests, remove diagnostics from capability-enabled paths, rewrite historical run artifacts, commit, push, deploy, or create a branch/worktree.

## 6. Parked backlog

- URL-page cleanup and context-size controls remain separate experiments. Revisit only after a clean full-context run shows that source noise, rather than the capability mismatch, materially harms quality.
- `first_fetchable` relevance remains a separate controlled comparison with `model_selected`; do not mix it into this correction.
- No generalized capability registry is needed. Revisit only if a third stage-tool family cannot be represented by the existing `MemoryView` and independent search/fetch flags.
