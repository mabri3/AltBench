# Run History and Experimental Ledger — Sol Medium Handoff Plan

Status: `ready for separate Sol Medium execution; implementation not started`

Target executor: `gpt-5.6-sol` at `medium` effort

## 1. Thesis

AltBench already preserves the exact frozen inputs, candidate outputs, evaluation results, resources, and timestamps for each run under `.altbench/runs/`. Prove that these artifacts can serve as a useful experimental notebook by projecting them into one small Run History page and one CSV export. Do not create a second canonical data store. Keep trace artifacts append-only. Store only reversible operator annotations outside the run directories.

The experimental observation is one `(run_id, turn)` pair. This matters because a run can contain an initial evaluated response and later evaluated follow-up responses with different scores and resource use.

## 2. Payoff moment

The operator opens **Run History**, sees three identical trials grouped under one Setup ID with correct Raw and Staged averages, sorts the individual observations by time or score, excludes one observation and sees the averages update, restores it, and downloads a CSV containing the same experimental records.

## 3. Demo script

1. Start AltBench with the existing `uv run altbench` command.
2. Open **Run History** from a two-item top navigation: **New Run** and **Run History**.
3. Confirm that existing run artifacts appear without migration or manual import.
4. Select **Grouped setups**. Confirm that the three replay runs `724f013377d74bafa74a16f93971f9e1`, `9dcdbf6a545b407f94fd4fd05e0134be`, and `4032aa8808434614b7117c80f6c3ad25` share one Setup ID and show Raw average `91.42`, Staged average `92.87`, and difference `+1.45` when all three are included.
5. Select **Individual runs**. Confirm that each row shows local display times, run ID, turn, Setup ID, provider/model, Raw score, Staged score, score difference, and judge commentary.
6. Sort individual rows by **Started**, **Evaluated**, **Provider/model**, **Setup ID**, **Raw**, **Staged**, and **Difference**. Confirm that each header toggles ascending and descending order.
7. Expand one row. Confirm that the frozen configuration, five per-arm scores, findings, judge comparison, incremental calls/tokens/latency/cost, exact UTC timestamps, application revision, and optional operator note are visible.
8. Exclude one of the three replay observations with a short reason. Confirm that the run trace remains on disk, the observation remains available under **Show excluded**, and the grouped trial count and averages update.
9. Restore the observation. Confirm that the original count and averages return.
10. Download CSV. Confirm that it contains one row per `(run_id, turn)`, uses ISO 8601 UTC timestamps, includes excluded state and commentary, and matches the visible scores and configuration.

## 4. Build

### 4.1 Fixed product and data decisions

- The immutable artifacts in `.altbench/runs/<run-id>/` remain the source of truth.
- Do not append a canonical CSV after every run. Generate CSV from the same history projection used by the page so it cannot drift from the artifacts.
- A history observation key is `"<32-lowercase-hex-run-id>:<nonnegative-turn>"`.
- Show unevaluated and failed observations with blank scores and a plain status. Do not hide operational failures or assign them a legal-quality zero.
- A Setup ID groups operator-controlled experimental configuration. It deliberately excludes timestamps, run ID, scores, resources, annotations, and application revision so the same configured condition can be tracked across time and code revisions.
- The Setup ID input is canonical JSON containing:
  - question;
  - model provider, model, and effort;
  - sorted prompt-name to SHA-256 mapping from `starting-snapshot.json`;
  - harness SHA-256;
  - frozen research object;
  - frozen stage-notes object;
  - ordered starting-source descriptors limited to `kind`, `name`, `origin`, `final_url`, and `sha256`;
  - frozen plugin records from `starting-snapshot.json`, including settings and file hashes.
- Serialize the Setup ID input with `json.dumps(..., sort_keys=True, separators=(",", ":"), ensure_ascii=False)`, calculate SHA-256, and expose the first 12 hexadecimal characters as `setup_id` plus the full hash as `setup_sha256`.
- Record application revision separately. Add `app_revision` to new `starting-snapshot.json` files with `git_commit: str | null` and `worktree_dirty: bool | null`. A repository that is not readable as Git records both values as `null` and still starts normally. Historical snapshots without this field display `unknown`.
- Use UTC ISO 8601 values from existing trace events:
  - `run_started_at`: `run_requested`, falling back to `run_started`;
  - `turn_started_at`: `turn_started` for the row turn, falling back to `run_started_at` for turn 0;
  - `response_completed_at`: `turn_finished` for the row turn, falling back to the latest `answer` event for that turn;
  - `evaluated_at`: `evaluation_finished` or `evaluation_error` for the row turn.
- Display timestamps in the browser with `Intl.DateTimeFormat` in the operator's local timezone. Keep UTC strings in API and CSV.
- Scores, profiles, findings, comparison, and mapping come first from `judgment-turn-<turn>.json` under `revealed`. If that artifact is missing or malformed, use compatible `evaluation_finished` event fields when available and add a row diagnostic. Never invent missing findings or scores.
- Incremental resources come from the turn's `evaluation_resource_delta` event.
- Build the public `configuration` object with exactly these keys: `prompt_hashes`, `harness_hash`, `stages`, `memory`, `research`, `stage_notes`, `sources`, and `plugins`. Read `stages` and `memory` from the run's `run_started` event; use empty values plus a diagnostic when historical events do not contain them. The `sources` value contains only the five descriptors used by Setup ID, never source text.
- Observation status is `evaluated` when a complete judgment or `evaluation_finished` event exists; otherwise `evaluation_error` when that event exists; otherwise `no_answer` only when the matching `turn_finished` reports both arms as `no_answer`; otherwise `not_evaluated`. Read per-arm status from matching `arm_finished` or `turn_finished` events and never infer a quality score from status.
- Store mutable annotations in `.altbench/run-history.json`, not inside a run directory. Shape:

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

- Missing annotation file means no annotations. Write changes through a sibling temporary file followed by `Path.replace()` so a partial write does not corrupt the file.
- Exclusion affects group counts, group averages, and default CSV export. It never deletes or edits a run trace. **Show excluded** reveals excluded rows. **Restore** clears excluded state while retaining the operator note unless the operator edits it.
- No permanent delete endpoint or control.
- Basic sorting belongs in AltBench. Advanced filtering, arbitrary grouping, charts, and statistical analysis belong in the exported CSV until observed use justifies more UI.

### 4.2 Public history response

Add these conceptual shapes to `web/src/types.ts`; Python may return plain dictionaries matching them.

```ts
type HistoryStatus = "evaluated" | "evaluation_error" | "not_evaluated" | "no_answer";

interface HistoryObservation {
  key: string;
  run_id: string;
  turn: number;
  status: HistoryStatus;
  included: boolean;
  exclusion_reason: string;
  operator_note: string;
  setup_id: string;
  setup_sha256: string;
  run_started_at?: string;
  turn_started_at?: string;
  response_completed_at?: string;
  evaluated_at?: string;
  app_revision: { git_commit?: string | null; worktree_dirty?: boolean | null };
  question: string;
  model: ModelChoice;
  configuration: Record<string, unknown>;
  raw_status: string;
  staged_status: string;
  profiles: Partial<Record<Arm, Record<string, DimensionScore>>>;
  aggregates: Partial<Record<Arm, number>>;
  score_difference?: number;
  findings: Partial<Record<Arm, string[]>>;
  comparison: string;
  resources: Partial<Record<Arm, ResourceMetrics>>;
  diagnostics: string[];
}

interface HistoryGroup {
  setup_id: string;
  setup_sha256: string;
  included_trials: number;
  first_run_at?: string;
  latest_run_at?: string;
  configuration: Record<string, unknown>;
  raw_average?: number;
  staged_average?: number;
  score_difference?: number;
  observation_keys: string[];
}

interface RunHistory {
  observations: HistoryObservation[];
  groups: HistoryGroup[];
  diagnostics: string[];
}
```

Round displayed group averages to two decimal places. Compute averages from unrounded stored scores and only from included observations that have a numeric score for that arm. `score_difference` is `staged - raw` when both values exist.

### 4.3 API surface

Add only these endpoints:

- `GET /api/history` → `RunHistory`.
- `PATCH /api/history/{run_id}/turns/{turn}` with any subset of `excluded: boolean`, `exclusion_reason: string`, and `operator_note: string`; reject unknown fields, invalid run IDs, negative turns, non-boolean `excluded`, and non-string text values. Require the observation to exist. Limit each text field to 2,000 characters. Return the refreshed `RunHistory`.
- `GET /api/history.csv?include_excluded=false` → UTF-8 CSV with a header and `Content-Disposition: attachment; filename="altbench-run-history.csv"`. When `include_excluded=true`, include excluded observations.

The CSV must use Python's standard `csv` module. Do not hand-escape commas or newlines. Use the column order listed in section 4.7.
Before passing any string cell to `csv.writer`, prevent spreadsheet formula execution: if the first character is `=`, `+`, `-`, `@`, tab, carriage return, or newline, prefix the cell with one apostrophe. The history API keeps the original text. Add a regression with malicious model commentary such as `=HYPERLINK(...)`.

### 4.4 Step 1 — Add the history projection and regression tests

Files:

- Add `src/altbench/history.py`.
- Add `tests/test_run_history.py`.

Implement a focused `RunHistoryStore` initialized with `runs_root`, `annotations_path`, and optional `project_root`. It must:

1. Read every immediate child directory of `runs_root` whose name is a 32-character lowercase hexadecimal run ID.
2. Read `starting-snapshot.json` and `events.jsonl` defensively.
3. Produce observations for every `turn_started` turn. If no `turn_started` event exists, produce turn 0 when the run has a snapshot or events.
4. Load compatible judgment and resource data per turn.
5. Compute Setup IDs and groups.
6. Read and atomically update annotations.
7. Produce CSV text from observations.
8. Never expose source text, prompt text, raw candidate answers, judge input, or secrets in history responses or CSV.

Tests must cover:

- Two turns from one run produce two observations.
- Three runs with identical configuration produce one group with the expected means.
- A changed model, harness hash, prompt hash, source hash, or plugin hash changes the Setup ID.
- Timestamp selection uses the specified event types and preserves UTC strings.
- Exclude changes group count/means and default CSV; restore returns the prior values.
- Annotation writes preserve an operator note and do not modify any file under a run directory.
- CSV parses with `csv.DictReader`, has the required header, and preserves commas/newlines in commentary.
- CSV prefixes a formula-like question or commentary cell with an apostrophe while the JSON history response preserves its original text.
- A malformed judgment, malformed event line, missing snapshot field, unknown annotation key, and absent Git repository do not crash the full history request. Return a diagnostic and preserve other valid observations.
- A symlink or non-directory under `runs_root` is ignored. Do not follow artifact paths outside the fixed run directory.

Fail-first check before implementation:

```sh
uv run pytest -q tests/test_run_history.py
```

Expected before the change: collection fails because `altbench.history` does not exist. Expected after Step 1: all history tests pass.

### 4.5 Step 2 — Wire history, annotations, CSV, and application revision into the API

Files:

- Modify `src/altbench/api.py`.
- Modify `tests/test_demo_flow.py`.
- Modify `tests/test_run_provenance.py`.

Exact integration points:

- `create_app()` already resolves `project_root` and `runs_root` near its start. Create one `RunHistoryStore` there with annotations at `project_root / ".altbench" / "run-history.json"` when the default trace root is used; when a test supplies `trace_root`, place annotations beside that supplied runs directory as `Path(trace_root).parent / "run-history.json"` so tests stay isolated.
- Add the three API routes beside the existing bootstrap/run routes.
- Use `fastapi.responses.Response` for CSV.
- Before `start_run()` launches its worker, compute application revision through one small helper. Do not make Git availability a run gate.
- Add `app_revision` to `snapshot_value` before `starting-snapshot.json` is written.

Extend the assembled demo-flow test through the real API lifecycle:

1. Create and evaluate turn 0.
2. Confirm `/api/history` contains the evaluated observation and correct profiles, aggregates, resources, timestamps, and comparison.
3. Create and evaluate follow-up turn 1.
4. Confirm the same run now has two observations.
5. Exclude turn 0 through PATCH and confirm it remains present but excluded and group averages use turn 1 only.
6. Restore turn 0.
7. Download and parse CSV.

Extend run-provenance coverage to assert that a new snapshot contains the two-key `app_revision` object. In the `tmp_path` fixture repository, null Git fields are acceptable.

Verification:

```sh
uv run pytest -q tests/test_run_history.py tests/test_demo_flow.py tests/test_run_provenance.py
```

### 4.6 Step 3 — Add browser data contracts and requests

Files:

- Modify `web/src/types.ts`.
- Modify `web/src/api.ts`.

Add the types in section 4.2. Add:

- `api.history()`;
- `api.updateHistory(runId, turn, patch)` using `PATCH`;
- `api.historyCsvUrl(includeExcluded)` returning a same-origin URL string. The browser must use a normal anchor/download navigation for CSV; do not load the whole CSV into React state.

Verification:

```sh
npm --prefix web run build
```

### 4.7 Step 4 — Build the minimal Run History page

Files:

- Modify `web/src/App.tsx`.
- Modify `web/src/styles.css`.

Keep one React entry point. Do not add React Router, a table library, charting, or state-management dependencies.

Required behavior:

- Add top navigation buttons **New Run** and **Run History**.
- Load history when Run History is opened and after an evaluation finishes while the history view is active.
- Add view buttons **Grouped setups** and **Individual runs**.
- Grouped table columns: Setup ID, Trials, First run, Latest run, Configuration, Raw average, Staged average, Difference.
- Individual table columns: Included, Started, Evaluated, Run ID/Turn, Setup ID, Provider/model, Raw, Staged, Difference, Commentary.
- Default individual sort is Started descending.
- Only the seven named headers in the demo script are sortable. One click selects ascending; a second click reverses direction. Use `aria-sort` and a visible arrow.
- Use stable comparison rules: missing timestamp sorts after present timestamp; missing numeric score sorts after present score; strings use `localeCompare`; ties use observation key.
- **Show excluded** is an unchecked checkbox by default.
- Each observation row has a native `<details>` section. Show configuration, revision, UTC timestamps, five per-arm dimensions and rationales, resources, findings, comparison, diagnostics, exclusion reason, and operator note.
- The annotation form saves one row at a time. **Exclude** requires a non-empty exclusion reason. **Restore** does not delete the note. Do not autosave on each keystroke.
- Display local times with timezone abbreviation. Keep exact UTC time in the expanded details.
- Provide **Download CSV**. Its URL includes the current Show excluded value.
- Use horizontal scrolling for the table on narrow screens. Keep focus indicators and real buttons.
- Do not render raw source text, prompt text, candidate answers, or raw trace events on the history page.

CSV column order:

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

Verification:

```sh
npm --prefix web run build
```

### 4.8 Step 5 — Document the operator path and reconcile context

Files:

- Modify `README.md`.
- Modify `current.md`.
- Modify `contextmap.md`.
- Append to `decisions.md`.
- Update `run-history.handoff-progress.md` after each step.

README must explain:

- Run artifacts remain canonical.
- Run History groups and sorts projected observations.
- Exclude is reversible and does not delete artifacts.
- CSV is generated from current artifacts and annotations.
- Timestamps are stored as UTC and displayed locally.
- Historical runs can lack application revision.

Context files must name `src/altbench/history.py`, the history endpoints, `.altbench/run-history.json`, and the browser history surface as authoritative paths. Record that charts, general analytics, and deletion remain parked.

Verification:

```sh
git diff --check
```

### 4.9 Full verification and literal acceptance

Run:

```sh
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Then restart the backend and frontend so the browser is not using stale code. Complete the literal demo in section 3. Also verify:

- Browser console has no errors or warnings caused by Run History.
- `GET /api/history` succeeds after an application restart and reconstructs existing history without in-memory run entries.
- Excluding and restoring an observation does not change its `events.jsonl`, `starting-snapshot.json`, answer artifacts, or judgment artifact hashes.
- CSV opens as valid UTF-8 and its three known trial values match the UI.
- No credential values, source contents, prompts, or candidate answer text appear in the history API or CSV.

Do not make a commit, push, deployment, paid model run, or permanent deletion.

## 5. Parked backlog

- Trend charts: add only after enough timestamped observations exist to identify a chart the operator actually uses.
- Statistical significance and confidence intervals: add only after repeated trials and a defined experimental protocol justify them.
- Arbitrary grouping, saved filters, pivot tables, and multi-column sort: use CSV first; add only after spreadsheet work becomes a repeated bottleneck.
- Automatic winner or promotion claims: retain human legal review and explicit experimental decisions.
- Permanent deletion: add only after storage pressure is observed and only with separate confirmation and recovery design.
- Database, search index, cache, or background materialization: scan the local run directories until measured page latency becomes unacceptable.
- Provider-side model revision detection: AltBench can record configured model identity and time but cannot infer an undisclosed provider update.

## Guardrails and blocker policy

- Preserve the dirty worktree. Do not overwrite or reformat unrelated changes.
- Do not change prompts, harness defaults, candidate execution, judging, source acquisition, Memory behavior, plugin protocols, or evaluation weights.
- Do not modify historical run artifacts.
- Do not expose source or answer contents through history.
- Do not add dependencies.
- Do not make history parsing a requirement for candidate answer delivery or evaluation. History is an observational projection and must fail independently.
- Continue through safe uncertainty by reading the named files and choosing the smallest behavior consistent with this plan.
- Stop and report if a named interface differs materially, a focused verification fails after diagnosis, required files are unavailable, or continuing needs an irreversible action or a new product decision.
