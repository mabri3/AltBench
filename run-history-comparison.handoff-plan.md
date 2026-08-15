# Run History Readable Setup Comparison — Sol Medium Handoff Plan

Status: `planned; implementation not started`

Target executor: `gpt-5.6-sol` at `medium` effort

## 1. Thesis

AltBench already groups exact run conditions with a stable Setup ID, but the hash does not tell the operator what changed. Add one small, read-only comparison to the existing **Grouped setups** view. The operator selects exactly two setup groups and sees only their differing experimental fields. Keep hashes available as audit identifiers, but do not use them as the main explanation.

Do not build an all-pairs matrix, arbitrary query tool, saved comparison, experiment-label system, or new data store. Two selected setups are enough for the current one-variable experiments and remain usable as history grows.

## 2. Payoff moment

The operator selects setup `46b7655fbdeb` and setup `519cfb4e5552` and sees:

> 1 variable changed  
> Carry stage notes: Off → On

The different Harness hashes remain available in exact details but do not appear as a second independent variable.

## 3. Demo script

1. Start AltBench with `uv run altbench` and open **Run History**.
2. Confirm that **Grouped setups** lists the newest setups first.
3. Confirm that each setup row shows a short readable summary for model, Memory, stage notes, research selection/transports, and plugins. The Setup ID remains visible.
4. Select setup `46b7655fbdeb` and setup `519cfb4e5552`.
5. Confirm that the comparison panel identifies the two setups and reports exactly one changed variable: **Carry stage notes**, `Off` versus `On`.
6. Confirm that the Harness hash is not counted because it is derived from the readable TOML selection change.
7. Select two materially different setup groups. Confirm that every readable difference is listed and a clear warning says that more than one variable changed.
8. Select a historical setup with a missing field. Confirm that the readable summary or comparison displays **Unknown** rather than inventing a default.
9. Confirm that **Exact configuration** still exposes the existing safe configuration JSON and hashes.
10. Confirm that comparison selection does not edit run artifacts, annotations, scores, or configuration.

## 4. Fixed design

### 4.1 Comparison unit and scope

- Compare setup groups, not individual turns. Repeated observations already belong to one exact setup group.
- Let the operator select at most two groups. Do not compute or display all pairwise comparisons.
- Keep selection in React memory only. Do not persist it and do not add an API endpoint.
- Selecting one group shows `Select one more setup to compare.`
- When two groups are selected, disable unchecked selectors until the operator clears or deselects one. Include **Clear comparison**.
- Sort group rows by `latest_run_at` descending. Missing times sort last. Break ties with `setup_id`.
- Excluded observations keep their existing behavior. A setup group that is absent because all its observations are excluded is not added back by this checkpoint.

### 4.2 Group data

The history API already returns safe frozen configuration data. Add only `question` and `model` to each `HistoryGroup`, copied from the first observation in that exact group. All observations in a group share these Setup ID inputs.

Do not add a comparison endpoint or duplicate normalized condition record. The browser can derive fields from:

- `group.question`;
- `group.model`;
- `group.configuration.prompt_hashes`;
- `group.configuration.stages`;
- `group.configuration.memory`;
- `group.configuration.research`;
- `group.configuration.stage_notes`;
- `group.configuration.sources`;
- `group.configuration.plugins`;
- `group.configuration.harness_hash` only as the fallback described below.

Historical missing fields remain missing and display as **Unknown**. Do not coerce missing `stage_notes.carry` to `false` or missing transports to an empty list.

### 4.3 Readable summary

Each grouped row shows these compact values before the existing exact details:

- model: `provider / model / effort`, with **Unknown** for missing parts;
- Memory strategy;
- carry stage notes: **On**, **Off**, or **Unknown**;
- research selection;
- research transports: comma-separated names, **None** for a known empty list, or **Unknown** when absent;
- plugin IDs: comma-separated IDs, **None** for a known empty list, or **Unknown** when absent.

Keep the full safe JSON under a native `<details>` labeled **Exact configuration**.

### 4.4 Difference rules

Create small pure helpers in `web/src/App.tsx`. Do not add a new module or dependency for this amount of logic.

Build a stable list of named experiment fields from both groups:

1. Question.
2. Model selection as one value containing provider, model, and effort.
3. One field per prompt name, labeled `<Prompt name> prompt version`, with the hash shortened to eight characters for display. The full hash remains in exact configuration.
4. Stage order as one ordered-list value.
5. Each Memory key as one field, with friendly labels for `strategy`, `retrievers`, `reranker`, `assembler`, `slice_chars`, and `max_context_chars`. Include unknown future Memory keys using a readable title.
6. Each Research key as one field, with friendly labels for `search_transports`, `transports`, `mode`, `selection`, and the existing numeric bounds. Treat historical `search_transports` and current `transports` as the same **Research transports** field; use whichever exists in that group. Do not count both aliases.
7. `stage_notes.carry` as **Carry stage notes**.
8. Starting sources as one ordered value made from safe source descriptors. Display source names plus eight-character content hashes so same-name content changes remain visible.
9. Plugins as one value that preserves IDs, settings, readiness/version fields, and file hashes from the safe frozen records. Use readable compact JSON when details differ.
10. Unknown future top-level configuration keys, except `harness_hash`, as their own readable fields.

Use an explicit missing-value sentinel so missing and empty are different:

- missing → **Unknown**;
- known empty list → **None**;
- boolean → **On** or **Off**;
- scalar → its string value;
- array → ordered comma-separated values;
- object → stable compact JSON with recursively sorted keys.

Compare canonical values, not display strings. Show only fields whose canonical values differ.

`harness_hash` is derived from the TOML file and normally changes when a readable harness selection changes. Therefore:

- never count Setup ID or Setup SHA-256 as an experimental variable;
- when at least one readable field differs, omit `harness_hash` from the difference count and list;
- when no readable field differs but Harness hashes differ, show one fallback field named **Harness file version** with eight-character hashes;
- when neither readable fields nor Harness hash differ, say `No readable configuration difference was found.` Do not claim the setups are identical because historical data can be incomplete.

The panel heading is:

- `1 variable changed` when there is exactly one difference;
- `<N> variables changed` plus a warning, `This is not a clean one-variable comparison.`, when there are two or more;
- the no-readable-difference message above when there are none.

Do not infer causation or name a winning setup.

### 4.5 Comparison panel

Place the panel above the grouped table. It must show:

- Setup A and Setup B IDs;
- trial counts;
- Raw and Staged averages already computed by history;
- the difference list with columns **Variable**, **Setup A**, and **Setup B**;
- the one-variable or multi-variable status;
- **Clear comparison**.

Use ordinary buttons, checkboxes, and a table or definition list. Preserve keyboard focus indicators and horizontal overflow on small screens. Add an accessible label such as `Select setup <setup_id> for comparison` to every selector.

## 5. Implementation steps

### Step 1 — Add safe group identity fields with fail-first coverage

Files:

- Modify `tests/test_run_history.py` first.
- Modify `src/altbench/history.py` second.

Add fail-first assertions that a projected group contains the exact `question` and `model` from its first observation. Add a historical partial-snapshot case showing missing model members remain absent rather than receiving defaults.

Then add these two keys inside `RunHistoryStore._groups()`:

```python
"question": items[0]["question"],
"model": items[0]["model"],
```

Do not change Setup ID calculation, grouping, score averages, CSV, annotations, or observation fields.

Fail-first and passing verification:

```sh
uv run pytest -q tests/test_run_history.py
```

Before production code changes, the new assertions must fail because groups lack `question` and `model`. After the two-key projection change, all history tests must pass.

### Step 2 — Add readable summaries and two-setup comparison

Files:

- Modify `web/src/types.ts`.
- Modify `web/src/App.tsx`.
- Modify `web/src/styles.css`.

In `web/src/types.ts`, add `question: string` and `model: ModelChoice` to `HistoryGroup`.

In `web/src/App.tsx`:

- import `HistoryGroup` as a type;
- add the pure canonicalization, field extraction, labeling, summary, and difference helpers described in section 4;
- add `selectedSetupIds: string[]` state to `RunHistoryPage`;
- remove selected IDs that are no longer present after a history refresh;
- derive groups sorted newest-first without mutating `history.groups`;
- add a selection column and readable condition summary to the grouped table;
- retain Setup ID and exact configuration details;
- add the comparison panel above the grouped table;
- enforce the two-selection limit and include **Clear comparison**;
- leave the Individual runs view, annotation behavior, CSV download, and existing sorting unchanged.

In `web/src/styles.css`, add only focused styles for selected rows, summary text/chips, comparison status/warning, the difference table, and narrow-screen overflow.

Verification:

```sh
npm --prefix web run build
```

The TypeScript build and Vite production build must pass without a new dependency.

### Step 3 — Document and verify the completed checkpoint

Files:

- Modify `README.md`.
- Modify `current.md`.
- Modify `contextmap.md` only if authoritative paths changed beyond those already recorded.
- Append to `decisions.md`.
- Update `run-history-comparison.handoff-progress.md` after each step.

Document that Run History can compare two exact setup groups, shows only independent changes, treats missing historical values as unknown, and retains hashes for audit work. Record that all-pairs matrices, saved comparisons, experiment labels, arbitrary filtering, and statistical claims remain parked.

Full automated verification:

```sh
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Then restart the backend and frontend and complete the literal demo script in section 3 against existing artifacts. This acceptance is read-only. Do not run a model or judge.

Before and after browser acceptance, hash every file under these two run directories and confirm no hash changed:

```text
.altbench/runs/46b7655fbdeb...  (resolve the full matching run directory from the selected group)
.altbench/runs/519cfb4e5552...  (resolve the full matching run directory from the selected group)
```

Setup IDs are prefixes, not run IDs. Resolve the exact run directories through `GET /api/history` and each group's `observation_keys`. Do not guess paths from Setup IDs.

## 6. Guardrails

- Preserve the existing dirty `config/harness.toml`. At planning time it contains user-owned changes to both Memory strategy and research selection. Do not edit, restore, or reformat it.
- Do not change prompts, candidate execution, judging, evaluation weights, Memory behavior, research behavior, plugins, Setup ID inputs, CSV columns, annotations, or run artifacts.
- Do not add an endpoint, data store, cache, router, test framework, table library, state library, or dependency.
- Do not expose prompt text, source text, candidate answers, raw model output, or judge input.
- Do not compare all setups at once. Do not persist comparison selections.
- Do not treat hashes as independent experimental variables when a readable selected value explains their change.
- Do not convert missing historical values into current defaults.
- Do not make a commit, push, deployment, paid model call, evaluation call, or destructive change.

## 7. Blocker policy

Continue through safe, reversible uncertainty by reading the named code and choosing the smallest behavior consistent with this plan. Stop and report if a named interface differs materially, a focused verification still fails after diagnosis, the required existing artifacts are unavailable, the comparison would expose private content, or continuing requires a new product decision or irreversible action.

## 8. Parked backlog

- All-pairs comparison matrix: add only if selecting two setups becomes a repeated bottleneck.
- Saved comparisons or named experiment labels: add only if operators repeatedly need to reopen the same pair and Setup IDs plus notes are insufficient.
- Arbitrary filtering, grouping, charts, confidence intervals, and statistical claims: continue to use CSV until repeated runs and a defined protocol justify them.
- Automatic experimental-variable inference beyond frozen fields: add only after a real run contains an important selection that the current safe configuration does not record.
