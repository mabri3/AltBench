# Model-Owned Workspace Candidate — Progress

Status: technically accepted; disabled and unpromoted

Last updated: `2026-08-15`

## Objective

Implement the bounded, disabled `builtin:workspace` Staged condition described
in `model-owned-workspace.handoff-plan.md`.

The selected model owns research choices, exact pins, the persistent draft, and
finish. The host owns only lossless state, tool execution, bounds, tracing, and
publication of the latest draft.

## Authorization

- Planning and creation of the three handoff files are authorized by the user's
  2026-08-15 request.
- Application-code implementation is not authorized until the user starts the
  one-shot prompt in `model-owned-workspace.handoff-prompt.md`.
- Starting that prompt authorizes the bounded implementation, automated checks,
  and one non-evaluated live browser acceptance run.
- It does not authorize commit, push, deployment, or the six-run judged quality
  study.
- The user started the one-shot prompt on 2026-08-15. The bounded application
  implementation is now authorized under these limits.

## Required Agent Routes

- Implementation and corrections: `gpt-5.6-terra`, Medium.
- Combined independent review: `gpt-5.6-sol`, High, read-only.
- No OpenCode Zen.
- No silent model or effort substitution.

## Repository Baseline

- Workspace: `/Users/bharris/Documents/ChatGPT/AltBench`
- Current checked-in Harness SHA-256:
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`
- Current default model:
  `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`
- Current root automated evidence: 63 tests passed and the web production build
  passed during the completed Librarian checkpoint. Re-run both before this
  implementation because the working tree can change.
- Librarian is ready, disabled by default, and unpromoted. Its files are outside
  this checkpoint's write scope.

## Pre-Existing User-Owned Working-Tree State

The planning session observed these paths before implementation:

```text
 M contextmap.md
 M current.md
 M decisions.md
 M librarian.handoff-plan.md
 M librarian.handoff-progress.md
 M librarian.handoff-prompt.md
?? plugins/librarian/
```

The new model-owned workspace handoff files and later control-plane planning
updates are additional project-local planning changes. Do not discard, rewrite,
stage, or commit any pre-existing work.

Fresh launch status preserved the six modified control/Librarian handoff files,
the untracked Librarian plugin directory, and the three untracked workspace
handoff files. No application file or `config/harness.toml` was modified before
dispatch. Repository truth at launch supersedes the older snapshot above.

## Plan Status

- [x] Step 0: Planning and handoff — complete. Three handoff files exist;
  implementation has not started.
- [x] Step 1: Launch preflight and authorization record — complete. The user
  started the one-shot prompt; baseline tests/build and the Harness hash pass.
- [x] Step 2: Block 0 fail-first workspace contract — complete. Collection
  failed because the planned public `history_text` helper did not yet exist.
- [x] Step 3: Block 0 pure workspace implementation — complete. The coordinator
  accepted the focused tests and froze the public API below.
- [x] Step 4: Wave 1 runtime integration — complete after owner correction.
  The no-progress reproducer now stops after two workspace calls, required
  degradation and API-freeze tests pass, and planned trace events are present.
- [x] Step 5: Wave 1 observability integration — complete. History projects all
  five settings, historical runs remain readable, the UI labels are accurate,
  17 corrected focused tests pass, and the web build succeeds.
- [x] Step 6: Combined automated verification — complete. Focused and full
  suites, Python compilation, the web build, whitespace, Harness hash, scope,
  and a fake trace/artifact audit pass.
- [x] Step 7: Combined independent review — complete. Read-only Sol High found
  two high, four medium, and two low actionable items and assigned each to the
  original Terra owner.
- [x] Step 8: Terra correction wave — complete. Original owners corrected all
  eight findings and coordinator-focused/full checks pass.
- [x] Step 9: Material Sol High re-review — complete. All eight original
  findings are resolved, with no new critical/high defect. One coordinator-owned
  stale-control-plane finding is corrected in this progress update.
- [x] Step 10: Literal browser acceptance — complete. One non-evaluated live
  comparison plus the single allowed follow-up proved exact host-resolved pins,
  persistent draft publication, finish/review, Raw isolation, and clean logs.
- [x] Step 11: Control-plane closeout — complete. The four state files agree and
  leave the matched quality study behind a separate authorization gate.

## Frozen Block 0 API

Accepted without a signature correction:

```python
parse_workspace_settings(value: Mapping[str, Any]) -> WorkspaceSettings
workspace_schema(*, memory_enabled: bool, search_enabled: bool,
                 fetch_enabled: bool, review: bool = False) -> dict[str, Any]
parse_workspace_output(text: str, *, memory_enabled: bool,
                       search_enabled: bool, fetch_enabled: bool,
                       review: bool = False) -> WorkspaceModelStep
build_workspace_messages(*, core_prompt: str, run_state: RunState,
                         memory_view: MemoryView, state: WorkspaceState,
                         review: bool = False) -> list[dict[str, str]]
update_draft(state: WorkspaceState, candidate: str | None) -> bool
apply_pin_operations(state: WorkspaceState,
                     operations: Sequence[WorkspacePinRequest],
                     run_state: RunState,
                     settings: WorkspaceSettings) -> WorkspaceMutation
start_workspace_turn(state: WorkspaceState) -> None
workspace_snapshot(state: WorkspaceState,
                   settings: WorkspaceSettings, *, turn: int) -> dict[str, Any]
```

## Agent Registry

Record canonical task names or IDs at launch:

- `terra_workspace_core`: `/root/terra_workspace_core` — implementation and correction complete, Terra Medium
- `terra_workspace_runtime`: `/root/terra_workspace_runtime` — implementation and correction complete, Terra Medium
- `terra_workspace_observability`: `/root/terra_workspace_observability` — implementation and correction complete, Terra Medium
- `sol_workspace_reviewer`: `/root/sol_workspace_reviewer` — combined review and material re-review complete, Sol High, read-only

The coordinator must pass the Terra task names to the read-only reviewer so the
reviewer can identify the correct owner for each finding.

## Verification Log

Record exact commands, exit codes, and concise outputs here after each block.
Do not write “passed” without the observed count or build result.

### Launch baseline

- `git status --short` records the pre-existing control-plane/Librarian work and
  the three new workspace handoff files; there are no application-code changes.
- `git diff --stat` reports six tracked files changed with 517 insertions and 54
  deletions before workspace implementation.
- `uv run pytest -q` exited 0: `63 passed in 3.36s`.
- `npm --prefix web run build` exited 0 with Vite `8.2.1`, 17 transformed
  modules, and a successful production bundle.
- `shasum -a 256 config/harness.toml` is
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- `git diff -- config/harness.toml` is empty.

### Block 0 fail-first

- `uv run pytest -q tests/test_workspace.py` stopped during collection with
  `ImportError: cannot import name 'history_text' from 'altbench.memory'` and
  `1 error in 0.08s` before the pure implementation existed.

### Block 0 pass

- Terra Medium task `/root/terra_workspace_core` changed only
  `src/altbench/workspace.py`, `src/altbench/memory.py`, and
  `tests/test_workspace.py`.
- The worker reported `6 passed in 0.02s` for the new focused suite.
- Coordinator verification ran `uv run pytest -q tests/test_workspace.py
  tests/test_memory_strategies.py`: `7 passed in 0.09s`.
- `uv run python -m compileall -q src/altbench/workspace.py
  src/altbench/memory.py` exited 0.
- `git diff --check -- src/altbench/workspace.py src/altbench/memory.py
  tests/test_workspace.py` exited 0.

### Wave 1 focused checks

- Runtime fail-first reported two failures: unknown `builtin:workspace` and a
  stale non-workspace `[workspace]` table was accepted.
- Runtime's first implementation reported 28 focused tests passing in 0.78s,
  compilation success, and clean whitespace in its owned files.
- Observability fail-first reported five workspace-setting projection failures
  with 11 existing History tests passing.
- Observability then reported `16 passed in 0.06s`; the Vite `8.2.1` production
  build and owned-file whitespace check passed.
- Coordinator first combined checks passed: workspace/core flow `9 passed in
  0.10s`; provenance/History `18 passed in 0.35s`; and Vite built 17 modules in
  106 ms.
- Acceptance defect: a direct scripted no-progress probe with
  `max_no_progress_iterations = 2` made three workspace calls plus one fallback
  call. It should make two workspace calls plus fallback. The probe printed
  `staged_calls: 4` and an iteration-bound event instead of a no-progress stop.
- Required cancellation, timeout, search/tool-failure, malformed-output,
  no-draft-fallback, and API-freeze evidence was also absent. Correction is
  assigned to `/root/terra_workspace_runtime` within its original files.
- Runtime correction added the no-progress guard, distinct planned lifecycle
  events, exact added-pin provenance, lossless observations/diagnostics, state
  error retention, compact degradation tests, and API freeze/editor-isolation
  coverage. Its focused set reported `32 passed in 0.42s`; compilation and
  whitespace checks passed.
- Coordinator corrected focused checks report: workspace/core flow `12 passed
  in 0.12s`; provenance/History `19 passed in 0.40s`; research/Memory `17
  passed in 0.20s`.
- The original no-progress probe now prints three total Staged calls: two
  workspace calls plus one fallback, with `workspace_steps: 2` and
  `workspace_no_progress: true`.

### Full checks

- `uv run pytest -q` exited 0: `82 passed in 3.61s`.
- `uv run python -m compileall -q src` exited 0.
- `npm --prefix web run build` exited 0 with Vite `8.2.1`, 17 transformed
  modules, and a successful production bundle in 159 ms.
- `git diff --check` exited 0.
- `config/harness.toml` has no diff and keeps SHA-256
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- Changed-path inspection found only preserved starting work, coordinator-owned
  control files, and the exact accepted core/runtime/observability paths.
- A coordinator fake trace produced one Raw answer call, two normal workspace
  calls, one same-model tool-free review with schema fields only `draft` and
  `finish`, no Raw workspace event, a host-resolved exact source pin, and a
  `workspace-state-staged-turn-0.json` artifact whose reviewed draft equals the
  published Staged answer. No fallback or error occurred in that audit.

### Sol High findings and corrections

- HIGH core: review prompt assembly removed tools but did not explicitly tell
  the same model to review and correct the persistent draft. Owner must add one
  short policy-free instruction and a content/omission regression.
- HIGH runtime: cancellation and emergency deadline were not rechecked before
  the optional review call. Owner must skip review and publish the in-flight
  draft when either condition applies, with timeout/cancel regressions.
- MEDIUM core: parser ignored unexpected fields, disabled capability fields,
  missing required fields, and tool fields in review output. Owner must report
  these nonfatally while preserving valid draft text.
- MEDIUM runtime: plain `stages = ["workspace"]` passed the Harness parser even
  though only exact `builtin:workspace` is valid. Owner must reject the alias.
- MEDIUM observability: History read workspace settings only from `run_started`
  instead of preferring the authoritative starting snapshot with event fallback
  and conflict diagnostics.
- MEDIUM observability: setup comparison labeled stage-note handoff On/Off for
  workspace although workspace does not use notes. It must say not used while
  retaining the frozen configured value clearly.
- LOW core evidence: add unknown-source, apply-time negative, empty/out-of-range,
  and no-eviction pin-bound regressions.
- LOW runtime evidence: follow-up coverage must preserve an exact pin and prove
  Raw/Staged history and state isolation.
- The reviewer made no edits and did not run the browser. The default Harness
  remained unchanged at its recorded SHA-256.
- Core correction: added a policy-free final-review instruction; nonfatal schema
  defect reporting; and complete pin rejection/no-eviction regressions. Its
  fail-first run reported 3 failures and 6 passes; final core/Memory checks
  reported 10 passes.
- Runtime correction: added the pre-review cancellation/deadline safe point,
  exact built-in stage validation, and stronger pin/follow-up/Raw-isolation
  evidence. Three focused regressions failed first, then passed; the runtime
  relevant suite reported 28 passes.
- Observability correction: History now prefers snapshot workspace settings,
  uses the event as fallback, and records conflicts; Run History says stage
  notes are not used for workspace while retaining the configured value. The
  fail-first run reported 1 failure and 16 passes; final History reported 17
  passes and the web build succeeded.
- Coordinator post-correction focused checks: workspace/core flow `17 passed in
  0.14s`; provenance/History `20 passed in 0.50s`; research/Memory `17 passed in
  0.23s`; Vite built 17 modules in 114 ms.
- Coordinator post-correction full checks: `88 passed in 3.41s`, Python
  compilation and `git diff --check` exited 0, and the Harness remains unchanged
  at SHA-256 `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- Sol High material re-review inspected each correction and marked all eight
  original findings resolved. It found no new critical/high defect and cleared
  literal browser acceptance. It reported one medium process finding: the
  Active Goal and Next Action were stale. This update corrects both before the
  browser run.

### Literal browser acceptance

- Started a fresh loopback app with `uv run altbench --no-browser` and used an
  unsaved sole-stage Workspace TOML. `config/harness.toml` was not saved or
  edited. The in-app browser froze run
  `d4573fc2e84d4cf3aaf9aa28003882c1` at
  `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, lexical Memory,
  Workspace limits `8 / 24 / 24000 / 6000`, review on, no research transport,
  and stage notes correctly labeled `not used`.
- Turn 0 produced non-empty Raw and Staged answers. Raw used one Answer call.
  Staged used three normal Workspace calls plus one same-model tool-free review.
  Because the model created no pin, the coordinator sent the one allowed
  verbatim follow-up to both arms.
- Turn 1 again produced non-empty isolated answers. Raw used one Answer call.
  Staged used one normal Workspace call plus one same-model tool-free review.
  The model requested two pins at exact offsets `0:100`; the host resolved and
  persisted both against the frozen CFPB § 1002.9 and § 1002.2 sources, including
  URL and source SHA-256 provenance. The saved slices are exact page headers,
  not the substantive provisions the answer discusses. Record this as a
  quality/usefulness risk for the later study, not as successful passage choice.
- `workspace-state-staged-turn-1.json` contains the two exact pins and an
  8,990-character draft. The draft equals `answer-staged-turn-1.md`; the
  displayed Staged article has the same 8,990 characters and FNV-32
  `f7aafee8`. No error, fallback, cancellation, or timeout event exists.
- The trace contains eight candidate calls across two turns: two Raw Answer
  calls and six Staged calls. Every call used the frozen selected provider,
  model, and effort. Each review schema contains only `draft` and `finish`.
  Turn-level Staged totals were 9,078 tokens on turn 0 and 8,269 on turn 1;
  Raw totals were 11,298 and 12,592. Provider cost was not reported.
- The UI showed the accurate Workspace subtitle and frozen condition. The
  browser console contained no warning or error. Evaluate was never clicked.
  The browser tab and fresh local processes were closed after the audit.
- Final repository checks keep `config/harness.toml` byte-unchanged at SHA-256
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- Final closeout verification reports `88 passed in 3.33s`; Python compilation
  exits 0; Vite `8.2.1` builds 17 modules in 115 ms; `git diff --check` exits 0;
  and the changed-path list contains only preserved prior work, the approved
  workspace implementation/test paths, and coordinator control files.

## Blocker Policy

- Stop if a required Terra Medium or Sol High route is unavailable. Do not
  substitute another model or effort.
- Stop if repository truth contradicts the plan in a way that changes the
  candidate hypothesis, stage exclusivity, prompt boundary, or default-disabled
  rule.
- Stop if a worker needs another worker's file. Reassign ownership explicitly
  before any edit.
- After two distinct failed corrections for the same environment, dependency,
  or compilation blocker, record both attempts in `decisions.md`, update
  `current.md`, and ask for user direction.
- Tool, search, source, or review-call failures are not arm failures when the
  workspace publishes a non-empty draft.

## Completion Conditions

- All technical success conditions in the plan pass.
- The Sol High reviewer has no unresolved critical/high finding.
- One literal browser run proves the workspace route with a non-empty stored
  draft, at least one exact pin, a tool-free final review, and no hidden model.
- The checked-in Harness bytes and SHA-256 are unchanged.
- `current.md`, `contextmap.md`, this progress file, and `decisions.md` agree.
- The candidate remains disabled and unpromoted.

## Next Action

Wait for separate user authorization before running three alternating matched
control/workspace pairs. Hold the matter, starting sources, provider, model,
effort, prompts, and limits constant. Preserve pin usefulness and pre-review
versus reviewed-draft evidence. Do not promote or default-enable the candidate
from this technical checkpoint alone.
