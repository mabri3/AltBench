# Paste-ready prompt — Build Run History and Experimental Ledger

You are the sole implementation agent for the AltBench Run History checkpoint. Use `gpt-5.6-sol` at medium reasoning effort. Work sequentially in the existing dirty repository at `/Users/bharris/Documents/ChatGPT/AltBench`.

Your goal is to turn AltBench's existing immutable run artifacts into a small experimental ledger: a sortable Run History page, exact-configuration grouping with averages, UTC timestamps, reversible exclusion and operator notes, and CSV export. Existing run artifacts remain canonical. Do not build a database, charting system, general analytics engine, or permanent deletion.

## Authorization boundary

This prompt authorizes the local application changes and verification listed below. It does not authorize commits, pushes, deployment, paid model calls, permanent deletion, prompt changes, harness changes, plugin promotion, or unrelated cleanup.

## Resume protocol

Before starting, read `/Users/bharris/Documents/ChatGPT/AltBench/run-history.handoff-progress.md`.

- Do not redo a step marked `done`. Begin at the first pending step.
- After each step, run its exact verification. Immediately update only that step to `- [x] ... — done`.
- If verification fails, change that line to `— FAILED: <what happened>` and follow the blocker policy.
- If a step is marked done but its verification now fails, stop and report instead of reapplying edits.
- Keep every step idempotent. Describe and implement the desired final state; do not append duplicate routes, types, styles, or decisions on resume.

## Required repository context

Read these files before editing, in this order:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. Relevant entries in `decisions.md`
5. `run-history.handoff-plan.md`
6. `run-history.handoff-progress.md`
7. `src/altbench/trace.py`
8. `src/altbench/api.py`
9. `src/altbench/judge.py`
10. `src/altbench/harness.py` around `_run_pair`, `_record_model_call`, and `_complete_arm`
11. `tests/test_demo_flow.py`
12. `tests/test_run_provenance.py`
13. `web/src/types.ts`
14. `web/src/api.ts`
15. `web/src/App.tsx`
16. `web/src/styles.css`
17. `README.md`

Inspect `git status --short` before every edit wave. The worktree contains user changes. Preserve them.

## Verified existing interfaces

- `create_app()` is in `src/altbench/api.py`. It resolves `project_root` and `runs_root`, owns existing `/api/bootstrap` and `/api/runs` routes, writes `starting-snapshot.json`, and appends `evaluation_resource_delta` after judging.
- `JsonlTrace.append()` in `src/altbench/trace.py` adds a UTC `datetime.now(UTC).isoformat()` timestamp to every event and writes append-only JSONL.
- `ExperimentHarness._run_pair()` appends `turn_started` and `turn_finished` with `turn`.
- Answer events include `type`, `arm`, `turn`, and timestamp.
- `BlindedJudge.evaluate()` writes `judgment-turn-<turn>.json` with `{ "judge": ..., "revealed": ... }`; `revealed` contains `profiles`, `aggregates`, `findings`, `comparison`, and arm mapping.
- The API later appends `evaluation_resource_delta` with per-arm incremental `calls`, `latency_ms`, `tokens`, and `cost`.
- `starting-snapshot.json` contains `question`, `model`, prompt hashes, harness text/hash, research, stage notes, source records, and frozen plugins.
- Historical runs may lack fields introduced later. The reader must degrade gracefully.
- Existing run `4032aa8808434614b7117c80f6c3ad25` has Raw `93.1` and Staged `92.6`.
- Existing repeated runs `724f013377d74bafa74a16f93971f9e1`, `9dcdbf6a545b407f94fd4fd05e0134be`, and `4032aa8808434614b7117c80f6c3ad25` use identical frozen setup hashes. Their expected means are Raw `91.42`, Staged `92.87`, difference `+1.45`.
- The React app has one component and no router. `web/src/api.ts` prefixes requests with `/api`. `web/src/types.ts` defines `Arm`, `DimensionScore`, `ResourceMetrics`, and `RunSnapshot`.

## Fixed design

The observation key is `run_id:turn`. A run can produce more than one evaluated observation through follow-ups.

Run artifacts remain the source of truth. Add one mutable annotation file at `.altbench/run-history.json`; never edit files inside a historical run directory.

Use this annotation shape:

```json
{
  "version": 1,
  "observations": {
    "<run-id>:<turn>": {
      "excluded": true,
      "exclusion_reason": "Contaminated setup",
      "operator_note": "Optional experiment note",
      "updated_at": "2026-08-14T20:00:00+00:00"
    }
  }
}
```

Write it atomically through a sibling temporary file and `Path.replace()`.

Setup ID groups configured conditions, not time or code revision. Construct canonical JSON from:

- question;
- provider/model/effort;
- sorted prompt hash mapping;
- harness hash;
- frozen research;
- frozen stage notes;
- ordered source descriptors: kind, name, origin, final URL, SHA-256;
- frozen plugin records, including settings and file hashes.

Exclude run ID, turn, timestamps, scores, resources, annotations, and application revision. Serialize with `sort_keys=True`, compact separators, and `ensure_ascii=False`. Expose the first 12 SHA-256 characters as `setup_id` and the full value as `setup_sha256`.

For new runs add `app_revision` to `starting-snapshot.json`:

```json
{"git_commit": "<full hash or null>", "worktree_dirty": true}
```

If Git is unavailable or the project is not a Git repository, use null values and do not block the run.

Timestamp selection:

- `run_started_at`: `run_requested`, fallback `run_started`.
- `turn_started_at`: matching `turn_started`, fallback run start for turn 0.
- `response_completed_at`: matching `turn_finished`, fallback latest matching `answer`.
- `evaluated_at`: matching `evaluation_finished` or `evaluation_error`.

Keep these API values as UTC ISO 8601 strings. Display them locally through `Intl.DateTimeFormat`.

Judgment data comes first from `judgment-turn-<turn>.json` under `revealed`; fall back to compatible `evaluation_finished` event values and add a diagnostic. Resources come from `evaluation_resource_delta`.

Return `configuration` with exactly `prompt_hashes`, `harness_hash`, `stages`, `memory`, `research`, `stage_notes`, `sources`, and `plugins`. Read `stages` and `memory` from `run_started`. Sources contain only kind, name, origin, final URL, and SHA-256.

Use statuses `evaluated`, `evaluation_error`, `not_evaluated`, and `no_answer`. Missing scores stay missing; never make them zero.

Status precedence is: complete judgment or `evaluation_finished` → `evaluated`; `evaluation_error` → `evaluation_error`; matching `turn_finished` with both arms `no_answer` → `no_answer`; otherwise `not_evaluated`. Read arm status from `arm_finished` or `turn_finished`.

Groups use included observations only. Average each arm from observations with a numeric score for that arm. Compute from unrounded scores, then round display values to two decimals. Difference is Staged minus Raw when both exist.

## Step 1 — Add the history projection and regression tests

Add:

- `src/altbench/history.py`
- `tests/test_run_history.py`

Implement `RunHistoryStore(runs_root, annotations_path, project_root=None)` with direct functions for reading observations, grouping, updating annotations, and creating CSV.

It must scan only immediate child directories with 32 lowercase hexadecimal names. Ignore symlinks and non-directories. Do not follow artifact paths outside each fixed directory.

Create one observation for every `turn_started`. If no turn event exists, create turn 0 when a snapshot or events exist. Read JSON and JSONL defensively. One broken run must not hide valid runs.

Never return or export prompt text, source text, raw answers, raw model output, or judge input.

Test all of these:

1. Two turns in one run become two observations.
2. Three identical configurations group with correct Raw/Staged averages.
3. Model, harness, prompt, source, and plugin hash changes each change Setup ID.
4. Timestamp event precedence is exact.
5. Exclude changes means and default CSV; restore returns them.
6. Notes persist and no run artifact changes.
7. `csv.DictReader` parses commentary with commas and newlines.
8. Formula-like text such as `=HYPERLINK(...)` stays exact in JSON but is prefixed with one apostrophe in CSV.
9. Malformed judgment, malformed event line, missing snapshot fields, unknown annotation entries, and missing Git do not crash history.
10. Symlinks and non-directories are ignored.

Before implementation run:

```sh
uv run pytest -q tests/test_run_history.py
```

It must fail because `altbench.history` does not exist. After implementation, run it again and require all tests to pass.

Then update the progress file immediately.

## Step 2 — Wire history, annotations, CSV, and revision into the API

Modify:

- `src/altbench/api.py`
- `tests/test_demo_flow.py`
- `tests/test_run_provenance.py`

Create one `RunHistoryStore` inside `create_app()` after `project_root` and `runs_root` are resolved. With the default runs path, annotations are `project_root / ".altbench" / "run-history.json"`. With a supplied `trace_root`, annotations are `Path(trace_root).parent / "run-history.json"`.

Add:

- `GET /api/history`
- `PATCH /api/history/{run_id}/turns/{turn}`
- `GET /api/history.csv?include_excluded=false`

PATCH accepts only `excluded`, `exclusion_reason`, and `operator_note`. Reject unknown keys, malformed run IDs, negative turns, wrong types, text over 2,000 characters, and missing observations with plain HTTP errors. Excluding requires a non-empty reason. Return refreshed history.

Use standard-library `csv` and `fastapi.responses.Response`. CSV must be UTF-8 with `Content-Disposition: attachment; filename="altbench-run-history.csv"`.

Add a small best-effort Git helper. Do not log command output. Freeze its result in `starting-snapshot.json` as `app_revision`.

Extend the existing complete demo-flow lifecycle: evaluate turn 0, read history, evaluate turn 1, read two observations, exclude turn 0, verify group change, restore, and parse CSV. Extend provenance testing for `app_revision`.

Run:

```sh
uv run pytest -q tests/test_run_history.py tests/test_demo_flow.py tests/test_run_provenance.py
```

Update progress immediately after it passes.

## Step 3 — Add browser contracts and API requests

Modify:

- `web/src/types.ts`
- `web/src/api.ts`

Add typed history observation, group, response, status, revision, and annotation patch shapes. Reuse `Arm`, `ModelChoice`, `DimensionScore`, and `ResourceMetrics`.

Add `api.history()`, `api.updateHistory(runId, turn, patch)`, and `api.historyCsvUrl(includeExcluded)`. Use a normal same-origin download URL rather than loading CSV into React state.

Run:

```sh
npm --prefix web run build
```

Update progress immediately after it passes.

## Step 4 — Build the minimal Run History page

Modify:

- `web/src/App.tsx`
- `web/src/styles.css`

Keep one React entry point. Add top navigation for **New Run** and **Run History**. Do not install routing, state, table, or chart libraries.

Run History has **Grouped setups** and **Individual runs** views.

Grouped columns:

- Setup ID
- Trials
- First run
- Latest run
- Configuration
- Raw average
- Staged average
- Difference

Individual columns:

- Included
- Started
- Evaluated
- Run ID/Turn
- Setup ID
- Provider/model
- Raw
- Staged
- Difference
- Commentary

Default sort is Started descending. Sort only Started, Evaluated, Provider/model, Setup ID, Raw, Staged, and Difference. Click once for ascending and again for descending. Use `aria-sort`, a visible direction marker, deterministic null-last behavior, and observation key as the final tie-breaker.

Add **Show excluded**, unchecked by default. Add a normal **Download CSV** link that includes that setting.

Each observation uses native `<details>` for the full frozen configuration, revision, exact UTC times, five dimension profiles and rationales, resources, findings, judge comparison, diagnostics, exclusion reason, and operator note.

Save annotations explicitly per row. Do not autosave. Exclude requires a reason. Restore keeps the note. Never delete artifacts.

Use horizontal table overflow on narrow screens and preserve focus indicators. Do not show source text, prompt text, answers, or trace payloads.

Use this exact CSV column order in the backend:

```text
included,exclusion_reason,operator_note,run_id,turn,status,setup_id,setup_sha256,
run_started_at_utc,turn_started_at_utc,response_completed_at_utc,evaluated_at_utc,
app_git_commit,app_worktree_dirty,question,provider,model,effort,stages,
memory_strategy,carry_stage_notes,research_transports,research_selection,plugin_ids,
prompt_hashes,harness_hash,source_names,source_hashes,
raw_aggregate,staged_aggregate,score_difference,
raw_legal_accuracy,staged_legal_accuracy,
raw_material_issue_coverage,staged_material_issue_coverage,
raw_practical_usefulness_actionability,staged_practical_usefulness_actionability,
raw_source_support_traceability,staged_source_support_traceability,
raw_communication_quality,staged_communication_quality,
raw_calls,staged_calls,raw_tokens,staged_tokens,raw_latency_ms,staged_latency_ms,
raw_cost,staged_cost,raw_findings,staged_findings,judge_comparison,diagnostics
```

Run:

```sh
npm --prefix web run build
```

Update progress immediately after it passes.

## Step 5 — Documentation and durable context

Modify:

- `README.md`
- `current.md`
- `contextmap.md`
- `decisions.md` by appending only

Document the Run History path, artifact source of truth, reversible exclusion, derived CSV, UTC/local timestamp behavior, Setup ID meaning, and missing revision on historical runs. Record `src/altbench/history.py`, the endpoints, `.altbench/run-history.json`, and browser history surface as authoritative paths. Keep charts, statistics, arbitrary grouping, saved filters, a database, and permanent deletion parked.

Run:

```sh
git diff --check
```

Update progress immediately after it passes.

## Required CSV output

Use Python's `csv` module. Do not concatenate CSV manually. Flatten list or object fields as compact JSON strings so their values are lossless and machine-readable. Preserve commentary through CSV quoting. Blank values represent unavailable data. Before writing any string cell, protect spreadsheet users from formula execution: when the first character is `=`, `+`, `-`, `@`, tab, carriage return, or newline, prefix one apostrophe. Keep the unmodified text in the JSON history API.

## Full verification

Run exactly:

```sh
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Mark **Full automated verification** done only after all four commands pass.

Restart the local backend and frontend after implementation. Then perform this browser acceptance:

1. Open Run History.
2. Confirm existing runs load after restart, proving reconstruction does not depend on in-memory run entries.
3. Confirm the three known replay runs form one group with Raw `91.42`, Staged `92.87`, difference `+1.45`.
4. Confirm all seven sorts work in both directions.
5. Expand one row and inspect configuration, timestamps, scores, findings, resources, and commentary.
6. Record hashes for that run's `events.jsonl`, `starting-snapshot.json`, answer files, and judgment file.
7. Exclude it with a reason, confirm averages and default CSV update, then restore it.
8. Confirm the run artifact hashes are unchanged.
9. Download CSV, parse it as UTF-8, and confirm its values match the page.
10. Confirm the browser console has no new warnings or errors.
11. Confirm history API and CSV contain no prompt text, source text, answer text, raw model output, judge input, or credentials.

Do not run a new paid candidate or judge evaluation for acceptance; existing evaluated artifacts are sufficient.

Mark **Literal browser acceptance** done only after this succeeds.

## Do not

- Do not modify prompts, harness defaults, candidate stages, judging policy, scoring weights, source acquisition, Memory, provider adapters, or plugin protocols.
- Do not modify or delete historical run artifacts.
- Do not add dependencies, a database, a cache, a background indexer, React Router, table libraries, chart libraries, or state frameworks.
- Do not add general grouping, saved filters, pivot tables, trend charts, significance claims, winner automation, or permanent deletion.
- Do not make history parsing a dependency of candidate execution or evaluation.
- Do not expose source text, prompts, candidate answers, raw output, or judge input.
- Do not commit, push, deploy, or spend money.
- Do not overwrite unrelated dirty-worktree changes or reformat unrelated files.

## Blocker policy

Continue through safe, reversible uncertainty by reading the named code and taking the smallest conservative action consistent with this prompt.

Stop and report when:

- required input, permission, dependency, or access is unavailable;
- repository instructions conflict materially with this handoff;
- a named file, symbol, artifact shape, or route differs materially from the verified context;
- a focused verification still fails after one focused diagnosis and correction attempt;
- continuing requires an irreversible action or a new user product decision.

Do not stop for unrelated pre-existing dirty files, warnings already present before this work, or ambiguity resolved by the named source files.

## Final instruction

Work through the steps in order. Run each verification before moving on. Update `/Users/bharris/Documents/ChatGPT/AltBench/run-history.handoff-progress.md` immediately after each verified step. Do not batch progress updates. If a named file, symbol, or data shape differs materially, stop and report instead of adapting around it. Finish only after full automated verification and literal browser acceptance pass, then report changed files, exact verification results, the three-run group values, any diagnostics, and all intentionally deferred items.
