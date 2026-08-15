# Paste-Ready Prompt — Add Readable Run History Setup Comparison

You are the sole implementation agent for the AltBench Run History comparison checkpoint. Use `gpt-5.6-sol` at medium reasoning effort. Work sequentially in the existing dirty repository at `/Users/bharris/Documents/ChatGPT/AltBench`. Do not spawn subagents or create another task.

Your goal is to let the operator select two exact setup groups in **Run History** and see only the experimental fields that differ. Keep the Setup ID and hashes for audit work, but make readable selected values the main explanation. The current experiments usually change one variable, so the UI must say when exactly one variable changed and warn when more than one changed.

## Authorization boundary

The user's act of pasting this prompt authorizes only the local planning-file and application changes, tests, builds, and read-only browser acceptance listed below. It does not authorize commits, pushes, deployment, paid model or judge calls, permanent deletion, prompt changes, harness changes, plugin changes, or unrelated cleanup.

## Resume protocol

Before starting, read `/Users/bharris/Documents/ChatGPT/AltBench/run-history-comparison.handoff-progress.md`.

- Do not redo a step marked `done`. Begin at the first pending step.
- After each step, run its exact verification. Immediately update only that step to `- [x] ... — done; <concise evidence>`.
- If verification fails, change that line to `— FAILED: <what happened>` and follow the blocker policy.
- If a step is marked done but its verification now fails, stop and report instead of reapplying edits.
- Keep every step idempotent. Do not append duplicate helpers, controls, styles, tests, or decisions on resume.

## Required preflight

Read these files completely before application edits:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. The latest Run History entries in `decisions.md`
5. `run-history-comparison.handoff-plan.md`
6. `run-history-comparison.handoff-progress.md`
7. `src/altbench/history.py`, especially `_read_run()`, `_observation()`, and `_groups()`
8. `tests/test_run_history.py`
9. `web/src/types.ts`, especially `HistoryObservation`, `HistoryGroup`, and `RunHistory`
10. `web/src/App.tsx`, especially `HistoryDetails` and `RunHistoryPage`
11. `web/src/styles.css`, especially the Run History styles
12. `README.md`

Run `git status --short` before editing. Preserve the dirty worktree. In particular, `config/harness.toml` has user-owned changes to both Memory strategy and research selection. Do not edit, restore, or reformat it.

Run the baseline checks:

```sh
uv run pytest -q tests/test_run_history.py tests/test_demo_flow.py
npm --prefix web run build
git diff --check
```

At handoff creation, the focused Python command passed with 10 tests and the web build passed. Record actual current results. If a completed baseline now fails for a reason unrelated to this checkpoint, stop and report; do not hide it.

Before application-code edits, update `current.md` to record that the pasted prompt explicitly authorizes this checkpoint, its exact write scope, and that implementation is in progress.

## Verified code context

- `RunHistoryStore.read()` returns `observations`, `groups`, and `diagnostics` from immutable `.altbench/runs/<run-id>/` artifacts.
- Every observation already contains safe `question`, `model`, and `configuration` fields.
- `RunHistoryStore._groups()` groups included observations by full Setup SHA-256. Each group currently contains Setup ID/hash, trial count, first/latest times, safe configuration, averages, and observation keys. It does not yet copy `question` or `model`.
- `configuration` contains exactly `prompt_hashes`, `harness_hash`, `stages`, `memory`, `research`, `stage_notes`, `sources`, and `plugins`.
- Historical runs can omit newer fields. Missing is not the same as `false`, an empty list, or the current default.
- `HistoryGroup` in `web/src/types.ts` matches the current group response and lacks `question` and `model`.
- `RunHistoryPage` in `web/src/App.tsx` has **Grouped setups** and **Individual runs**. Group rows currently show the Setup ID and a `View` disclosure containing JSON. There is no comparison state or control.
- The project has no frontend unit-test framework. Do not add one. Use the production build plus literal browser acceptance for the UI behavior.
- Existing setup `46b7655fbdeb` and setup `519cfb4e5552` use the same question, model, local sources, full-context Memory, disabled research, prompts, stages, and plugins. Their readable selected difference is `stage_notes.carry`: `false` versus `true`. Their Harness hashes also differ, but that hash is derived and must not count as a second variable.
- Setup IDs are setup prefixes, not run IDs. Resolve their run directories through `GET /api/history` and group `observation_keys`.

## Fixed product behavior

Compare setup groups, not individual turns. Let the operator select at most two groups. Keep selection only in React memory. Do not add an endpoint or persistence.

Sort grouped rows by latest run descending, with missing times last and Setup ID as the tie-breaker.

Each group row must show a compact readable summary:

- model as `provider / model / effort`;
- Memory strategy;
- carry stage notes as **On**, **Off**, or **Unknown**;
- research selection;
- research transports as names, **None**, or **Unknown**;
- plugin IDs as names, **None**, or **Unknown**.

Retain safe JSON and hashes under **Exact configuration**.

When one group is selected, show `Select one more setup to compare.` When two are selected, show Setup A and B IDs, trials, Raw/Staged averages, and only the fields that differ. Include **Clear comparison**. Disable unchecked group selectors while two are selected.

Build the difference list from these frozen values:

1. Question.
2. Model selection as one combined provider/model/effort field.
3. One prompt-version field per prompt name, showing eight hash characters.
4. Stage order as one ordered field.
5. Each Memory key as one field. Give friendly labels to known keys and include future keys.
6. Each Research key as one field. Treat historical `search_transports` and current `transports` as the same **Research transports** field and do not count both.
7. `stage_notes.carry` as **Carry stage notes**.
8. Starting sources as one ordered field using safe names plus eight-character hashes.
9. Plugins as one field preserving safe IDs, settings, version/readiness data, and file hashes in stable compact JSON when needed.
10. Future top-level configuration keys except `harness_hash` as readable fields.

Use an explicit missing sentinel:

- missing → **Unknown**;
- known empty list → **None**;
- boolean → **On** or **Off**;
- scalar → string;
- array → ordered comma-separated values;
- object → compact JSON with recursively sorted keys.

Compare canonical values, not display strings. Show only changed fields.

Do not count Setup ID or Setup SHA-256 as variables. Omit `harness_hash` whenever at least one readable field differs. If no readable field differs but Harness hashes differ, show one fallback difference named **Harness file version**, with eight-character hashes. If neither is found, say `No readable configuration difference was found.` Do not claim incomplete historical setups are identical.

For exactly one difference, show `1 variable changed`. For two or more, show `<N> variables changed` and `This is not a clean one-variable comparison.` Do not infer causation or name a winner.

## Step 1 — Fail first, then expose safe group identity

Allowed files:

- `tests/test_run_history.py`
- `src/altbench/history.py`

First add assertions that the group in `test_turns_grouping_averages_and_exact_timestamp_precedence` contains the fixture question and exact model object. Add coverage for a partial historical snapshot showing missing model members remain missing.

Run:

```sh
uv run pytest -q tests/test_run_history.py
```

The new assertions must fail because groups do not have `question` and `model`. Confirm that this is the failure cause.

Then change only `RunHistoryStore._groups()`. Add:

```python
"question": items[0]["question"],
"model": items[0]["model"],
```

Do not change Setup ID input, grouping, averages, observations, annotations, or CSV.

Run the same command and require every history test to pass. Immediately mark Step 1 done in the progress file.

## Step 2 — Add readable summaries and two-setup comparison

Allowed files:

- `web/src/types.ts`
- `web/src/App.tsx`
- `web/src/styles.css`

In `web/src/types.ts`, add `question: string` and `model: ModelChoice` to `HistoryGroup`.

In `web/src/App.tsx`:

1. Import `HistoryGroup` as a type.
2. Add small pure helpers in this file for stable recursive object ordering, canonical field values, display values, readable labels, group summaries, and group differences. Do not create a general diff library.
3. Add `selectedSetupIds: string[]` in `RunHistoryPage`.
4. After history refresh, remove selected IDs that no longer exist.
5. Derive a non-mutating newest-first group list. Missing dates sort last. Break ties with Setup ID.
6. Add a **Compare** selector column. Use `aria-label="Select setup <setup_id> for comparison"`.
7. Enforce a maximum of two selected groups. Disable unchecked selectors while two are selected. Deselecting remains possible.
8. Add the compact summary and rename the disclosure to **Exact configuration**.
9. Add the comparison panel above the grouped table. Show the required setup identity, trials, scores, changed-field table, status, warning, and **Clear comparison**.
10. Do not change the Individual runs view, annotation forms, CSV behavior, or individual sort.

In `web/src/styles.css`, add only styles needed for the selected rows, readable summary, comparison panel, warning, difference table, and small-screen overflow. Preserve focus outlines.

Run:

```sh
npm --prefix web run build
```

Require TypeScript and Vite to pass with no new dependency. Immediately mark Step 2 done.

## Step 3 — Documentation and durable context

Allowed files:

- `README.md`
- `current.md`
- `contextmap.md` only if an authoritative path changed beyond its existing Run History entry
- `decisions.md`, append-only
- `run-history-comparison.handoff-progress.md`

Document the two-setup comparison, readable summaries, changed-field-only display, one-variable warning, unknown historical values, and retained exact hashes. Record that comparisons are read-only and not persisted. Keep all-pairs matrices, saved comparisons, named experiment labels, arbitrary filters, charts, and statistical claims parked.

Run:

```sh
git diff --check
```

Immediately mark Step 3 done.

## Full verification

Run exactly:

```sh
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Mark **Full automated verification** done only after all four commands pass.

## Literal browser acceptance

Restart the backend and frontend so the browser uses the changed code. Do not call a model or judge. Use existing artifacts only.

1. Open **Run History** and **Grouped setups**.
2. Confirm the newest setup is first and compact summaries are readable.
3. Select setups `46b7655fbdeb` and `519cfb4e5552`.
4. Confirm the panel says `1 variable changed` and lists only **Carry stage notes**, **Off** to **On**.
5. Confirm the Harness hash is available in **Exact configuration** but absent from the difference count.
6. Select two materially different groups and confirm the multi-variable warning appears with all readable differences.
7. Confirm a historical missing value displays **Unknown**.
8. Confirm a third unchecked selector is disabled while two are selected; deselection and **Clear comparison** work.
9. Confirm keyboard focus is visible, the narrow layout scrolls horizontally where needed, and the browser console has no new errors or warnings.

Before acceptance, resolve the full run directories for the two one-variable setup groups through `/api/history` and hash every file in those directories. Hash them again afterward. Require exact equality. The Setup IDs are not directory names. Do not write annotations during acceptance.

Mark **Literal browser acceptance** done only after every observation passes and the run-artifact hashes remain unchanged.

## Do not

- Do not edit, restore, or format `config/harness.toml`.
- Do not change prompts, candidate execution, judging, Memory/research behavior, plugins, Setup ID inputs, annotations, CSV, or immutable run artifacts.
- Do not add APIs, persistence, routers, test frameworks, libraries, or dependencies.
- Do not expose prompt text, source text, candidate answers, raw model output, or judge input.
- Do not compare all setup pairs or save comparison selections.
- Do not count a derived Harness hash as another variable when readable values explain its change.
- Do not turn missing historical values into defaults.
- Do not infer causation, choose a winner, commit, push, deploy, or make paid calls.

## Blocker policy

Continue through safe and reversible uncertainty by reading the named files and using the smallest behavior consistent with this prompt. Stop and report if a named interface differs materially, a focused verification fails after diagnosis, existing artifacts needed for acceptance are unavailable, private content would be exposed, or continuing needs an irreversible action or a new user decision.

Work through the steps in order. Run each verification and update `/Users/bharris/Documents/ChatGPT/AltBench/run-history-comparison.handoff-progress.md` immediately after each step. If a named file, symbol, or data shape differs materially from this verified context, stop and report instead of adapting around it.
