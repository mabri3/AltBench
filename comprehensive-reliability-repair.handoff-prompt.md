# One-Shot Prompt — Build the Comprehensive Reliability Repair

Paste everything below into a new Codex task.

---

You are the coordinator for an authorized reliability repair in this repository:

`/Users/bharris/Documents/ChatGPT/AltBench`

Build the smallest correct repair that preserves usable answers, makes material
failures visible, keeps evaluation and experiment records correct, and prevents
known bounded-resource failures. Use exactly three Terra Medium implementers
and one Sol Medium reviewer. The Sol reviewer is read-only. If it finds a defect,
it must send the finding to the original Terra owner. The original Terra owner,
not Sol and not the coordinator, makes the code correction.

Starting this prompt is explicit authorization for the bounded implementation,
automated checks, correction wave, and one local browser acceptance described
below. It does not authorize commits, pushes, deployment, external messages,
saved-Harness changes, legal-prompt changes, or historical-artifact rewrites.

## Resume protocol

Immediately read:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. Relevant entries in `decisions.md`
5. `comprehensive-reliability-repair.handoff-progress.md`

Before starting:

- Do not redo a progress step marked `done`.
- Begin at the first pending step.
- If a done step's verification now fails, stop and report. Do not repeat its
  edit blindly.

After each step:

- Run its stated verification.
- Immediately update only that line in
  `comprehensive-reliability-repair.handoff-progress.md` to `done`.
- Record exact commands, exit codes, test counts, and concise output in the
  matching verification-log section.
- On failure, mark the line `FAILED: <evidence>` and follow the blocker policy.
- Do not batch progress updates at the end.

## Required agent configuration

The coordinator remains the root agent. Use the shared working tree. Set
`fork_turns: "none"` for every spawned agent. Workers may not spawn agents.
Maximum active workers is three because the runtime has four total slots
including the coordinator.

Spawn and retain these exact task roles:

1. `terra_runtime_repair`
   - Model: `gpt-5.6-terra`
   - Reasoning effort: `medium`
   - Role: implementation and later corrections

2. `terra_retrieval_repair`
   - Model: `gpt-5.6-terra`
   - Reasoning effort: `medium`
   - Role: implementation and later corrections

3. `terra_ledger_ui_repair`
   - Model: `gpt-5.6-terra`
   - Reasoning effort: `medium`
   - Role: implementation and later corrections

4. `sol_reliability_review`
   - Spawn only after the three Terra agents are idle.
   - Model: `gpt-5.6-sol`
   - Reasoning effort: `medium`
   - Role: combined read-only code review and, only when needed, read-only
     re-review.
   - It must never edit any file.

Do not silently substitute another model, effort, or provider. Stop if a
required route is unavailable.

## Goal and observable proof

The repair is successful when an operator can complete a degraded experiment
and still see each usable answer, every material failure, the exact frozen
condition, and a correct evaluation record without opening raw run files.

The combined automated and browser acceptance must prove:

1. One valid and one invalid starting source do not prevent answers.
2. The invalid source is plainly visible as a diagnostic.
3. An assembled automated lifecycle proves that a Workspace wrong-key response
   preserves usable prose.
4. The automated lifecycle proves one-answer evaluation does not invent a
   missing peer profile.
5. Automated failed then successful evaluation uses the last successful
   score/resource baseline.
6. A focused test proves duplicate discovery does not consume unused fetch
   quota.
7. Plugin and partial-search failures are visible.
8. Lexical labels exactly match returned source slices.
9. Polling remains bounded for a large trace.
10. `workspace.min_iterations` is visible in the frozen condition and CSV.
11. The saved Harness and historical artifacts are byte-unchanged.

## Repository facts verified during planning

Planning evidence before handoff creation:

- `uv run pytest -q` returned `91 passed in 3.28s`.
- `npm --prefix web run build` succeeded with Vite `8.2.1` and 17 modules.
- `uv run python -m compileall -q src` exited 0.
- `git diff --check` exited 0.
- `config/harness.toml` SHA-256 was
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

Take a fresh baseline. The worktree is dirty and has user-owned Workspace,
Librarian, history, API, Memory, UI, test, config, and control-plane changes.
Do not reset, replace, stage, commit, or reformat unrelated content.

Current code context that must be verified before editing:

- `src/altbench/workspace.py`
  - `parse_workspace_output(text, *, memory_enabled, search_enabled,
    fetch_enabled, review=False) -> WorkspaceModelStep`
  - It reads only `payload["draft"]`; unsupported fields are diagnostic.
  - `update_draft(state, candidate)` preserves an existing draft when the
    candidate is missing, empty, or unchanged.

- `src/altbench/harness.py`
  - `_run_staged` keeps `pending_answer` only from `final_answer`.
  - `_run_workspace` owns Workspace iteration, finish, tools, and fallback.
  - `_finish_stage` chooses structured answer before raw output, sets
    `arm.answer`, and appends the same assistant message to history.
  - `_execute_searches` reads transport diagnostics.
  - Duplicate fetch accounting occurs in the research-selection path.

- `src/altbench/api.py`
  - `PromptStore.save` writes under a lock; refresh/load needs the same full
    read boundary.
  - `_snapshot(entry)` currently includes `trace.events()` on every poll.
  - The initial worker has exception handling; the follow-up worker has only a
    `try/finally` around `_run_pair`.
  - `evaluate` currently chooses `entry.evaluations[-1]` and updates the
    resource baseline after returned results.

- `src/altbench/judge.py`
  - `_output_schema` currently assumes both candidates.
  - One-arm evaluation is required by `AGENTS.md`.

- `src/altbench/providers.py`
  - `_structured_once(provider, messages, schema)` sends `json_object` for an
    OpenAI-compatible non-strict or missing schema.

- `src/altbench/trace.py`
  - `JsonlTrace.events()` reads and parses the complete JSONL file.
  - Environment secrets are redacted. Project policy requires credentials from
    allowlisted environment variables, not literal provider config values.

- `src/altbench/sources.py`
  - `_VisibleTextParser` tracks target depth and has a void-tag set.
  - Self-closing void elements can produce a start/end callback pair.
  - Direct URL requests construct the Host header from `parsed.hostname`.

- `src/altbench/memory.py`
  - `LexicalToolsMemoryStrategy._search` emits labeled source ranges.
  - `PluginMemoryStrategy.prepare` currently slices base text by characters.

- `src/altbench/plugins.py`
  - `_hash_files` uses `path.read_bytes()`.
  - `CommandPlugin.call` owns child lifecycle and output limits.
  - `PluginSearchTransport.search` parses hits and currently does not preserve
    plugin `errors`.

- `src/altbench/history.py`
  - `CSV_COLUMNS` omits `workspace_min_iterations`.
  - `_trace_diagnostics` treats successful plugin operations specially but can
    omit `ok=false` plugin operations.
  - `_observation` has no `setup_error` status.

- `web/src/App.tsx`
  - Polling calls `api.run(...).then(setRun)` every second.
  - The source picker advertises PDF and DOCX.
  - The Staged-memory selector uses substring/regex editing of Harness TOML.
  - Clear Matter intentionally clears only question and selected sources.
  - The Trace section renders `run.events`.

- `web/src/types.ts`
  - `WorkspaceCondition` already includes `min_iterations`; condition text and
    CSV output still omit it.
  - `RunSnapshot` contains the full events array.

Use `rg` to verify these symbols and enumerate callers before changing a shared
signature. If a symbol or behavior differs materially, stop and report instead
of adapting around the plan.

## Global invariants

- Preserve all pre-existing tracked and untracked work.
- Use one shared tree. Do not create worktrees, clones, snapshots, temporary
  commits, or patch-transport branches.
- One Terra owner keeps each writable file through all correction waves.
- Preserve non-empty provider text unless a later valid answer replaces it.
- Tool, search, source, trace, or judge diagnostics do not make an answering arm
  fail.
- Never hold a lock across a model, network, source, or plugin call.
- Do not change prompts, legal policy, model routing, the saved Harness, or
  historical artifacts.
- Do not add a dependency, service, scheduler, workflow engine, vector store,
  database, or generalized retrieval system.
- Every accepted defect needs a failing test before the production fix.
- A disputed finding receives no production change unless its reproduction
  fails against the current code.
- Never weaken or delete a passing test.

## Exact file ownership

### Terra Runtime writable scope

- `src/altbench/workspace.py`
- `src/altbench/harness.py`
- `src/altbench/api.py`
- `src/altbench/judge.py`
- `src/altbench/providers.py`
- `src/altbench/trace.py`
- `src/altbench/cli.py`
- `tests/test_workspace.py`
- `tests/test_workspace_flow.py`
- `tests/test_stage_protocol.py`
- `tests/test_demo_flow.py`
- `tests/test_research_selection.py`

### Terra Retrieval writable scope

- `src/altbench/sources.py`
- `src/altbench/search.py`
- `src/altbench/search_replay.py`
- `src/altbench/memory.py`
- `src/altbench/plugins.py`
- `src/altbench/plugin_contracts.py`
- `plugins/document-ingestion/**`
- `plugins/fixture-command/**`
- `tests/test_memory_strategies.py`
- `tests/test_retrieval_quality.py`
- `tests/test_search_transports.py`
- `tests/test_plugin_host.py`

### Terra Ledger/UI writable scope

- `src/altbench/history.py`
- `tests/test_run_history.py`
- `tests/test_run_provenance.py`
- `web/src/App.tsx`
- `web/src/api.ts`
- `web/src/types.ts`
- `web/src/styles.css`

### Coordinator-only scope

- `AGENTS.md`, `current.md`, `contextmap.md`, and `decisions.md`
- `comprehensive-reliability-repair.handoff-*.md`
- `README.md` and `config/harness.toml`; keep both unchanged during this build
  unless the user gives separate direction.
- Cross-owner integration, complete tests, browser acceptance, and reversible
  historical annotations.

If an agent needs another owner's file, it must stop and tell the coordinator.
The coordinator must revise ownership before any edit. Never make an informal
cross-file edit.

## Step 0 — Preservation and fresh baseline

Coordinator only. Do not spawn workers yet.

1. Read the required control files and progress file.
2. Record `git status --short` and `git diff --stat` in the progress file.
3. Record every changed/untracked path and hash each path that a worker may edit.
4. Hash `config/harness.toml`.
5. When present, hash all files under these affected run directories:
   - `333d4a6d326e4bdf960e707c287c5bfb`
   - `bfe14b5a30eb4cdaa060271f7831c84b`
   - `508294ff13e546adaad592950067d1e5`
   - `d8b951b24f094ac38849a3c224e1f8d7`
   - `67d50390816d4b90b62cca960862088f`
6. Run:

```bash
uv run pytest -q
uv run python -m compileall -q src
npm --prefix web run build
git diff --check
shasum -a 256 config/harness.toml
```

7. Record exact results. Stop if the baseline fails or cannot be separated from
   user-owned changes.
8. Mark Step 0 done immediately after verification.

## Step 1 — Three-owner fail-first wave

Spawn all three Terra Medium agents in parallel with their exact ownership,
invariants, required tests, and return fields. Explicitly forbid out-of-scope
edits, commits, deployment, destructive actions, and nested agents.

Each agent must return:

- Summary.
- Files changed.
- Exact fail-first commands and observed failures.
- Unreproduced findings.
- Risks and uncertainty.

### Terra Runtime fail-first set

Add focused tests proving the old behavior fails for:

- Workspace JSON with `answer` but no `draft` loses non-empty prose.
- `finish=true` with no draft makes unnecessary Workspace calls instead of the
  existing best-effort Answer path.
- Non-empty raw Answer-stage output is lost at a stage bound.
- One-answer evaluation still requires two candidate fields.
- A returned judge error becomes the next score/resource baseline.
- A follow-up exception leaves an arm `running`.
- `schema=None` sends JSON response formatting.
- PromptStore can observe a mixed multi-file save.
- An invalid starting source is absent from the normal run snapshot.
- A known duplicate result URL consumes fetch quota without a load.

### Terra Retrieval fail-first set

Add focused tests proving the old behavior fails for:

- `<main>A<br/><p>B</p></main>` loses `B`.
- An IPv6 literal has an unbracketed Host header.
- Replay extracts a Memory query as a web query.
- A near-budget lexical result body is not exactly
  `source.text[start:end]`.
- `search.start=1` suppresses document offsets rather than selecting the second
  final ranked result.
- Plugin errors do not reach `last_errors`; null snippet becomes `"None"`.
- Plugin Memory cuts a catalog line/instruction.
- A plugin descendant survives timeout/cancel.
- Manifest hashing requires `Path.read_bytes()`.
- Nested CFPB result markup loses a valid result.
- Nested DOCX table text is omitted.

### Terra Ledger/UI fail-first set

Add focused tests or precise browser reproductions proving the old behavior
fails for:

- `min_iterations` missing from condition text and CSV. Confirm the existing
  `WorkspaceCondition.min_iterations` field stays intact.
- `run_setup_error` displayed as `not_evaluated`.
- `plugin_operation` with `ok=false` absent from row diagnostics.
- A delayed old poll overwrites a newer action response.
- A normal poll contains the complete trace.
- Valid TOML formatting desynchronizes or misdirects the Memory selector.
- PDF/DOCX are offered without an active loader.

The owners must separately test these disputed findings. If the test passes,
record rejection and make no production change:

Terra Runtime:

- Shared cancellation callback leakage in current per-run transport creation.
- Mixed snapshot state during a barrier-controlled arm completion.
- An `ArmSnapshot.answer` state without the assistant history message.

Terra Retrieval:

- Stray/unbalanced HTML closing-tag truncation.
- Plugin output-limit polling through `TemporaryFile.tell()`.
- Uppercase HTTPS handling.

Terra Ledger/UI:

- SortHeader focus loss.

Wait for all owners. Inspect the path list before allowing production edits.
Update Step 1 immediately.

## Step 2 — Three-owner integrity implementation

Trigger the same Terra agents. Keep ownership unchanged.

### Terra Runtime implementation

1. In `parse_workspace_output`, prefer `draft`. If missing, preserve one
   non-empty string from this exact ordered allowlist: `answer`, `response`,
   `content`. Keep missing/unsupported-field diagnostics. Do not infer from
   arbitrary keys. Do not add a repair call.
2. Treat `finish=true` with no draft as terminal for Workspace iteration and use
   the existing one best-effort Answer attempt.
3. Keep the latest non-empty Answer-stage raw output and publish it only if no
   valid structured final answer exists at a bound.
4. Build the judge schema only from the neutral labels with answers. Require all
   fields that are present. Do not define or score a missing label.
5. Append evaluation history and replace the resource baseline only for a
   result whose status is `complete`. Keep a failed result visible as the
   current evaluation error.
6. Mirror initial-run exception handling in the follow-up worker. Mark still-
   running arms terminal, add a visible diagnostic, trace the failure, and
   clear action state.
7. For OpenAI-compatible `schema=None`, send no schema instruction and no
   response format.
8. Hold one PromptStore lock across each complete load/refresh and complete
   validated save.
9. Enforce the environment-only credential boundary. Reject a literal secret
   value with a plain error that never includes the value. Do not scan, copy,
   persist, or log external configuration to build a redaction list.
10. Freeze starting-source failures as run-level diagnostics and project them
    in the normal snapshot without making an answering arm fail.
11. Reject a known duplicate result URL before increasing fetch quota. A fetch
    that later proves duplicate by content or final URL still counts.

### Terra Retrieval implementation

1. Make self-closing void elements no-ops for selected-target depth. Do not
   change multiple-main policy without an approved failing reproduction.
2. Bracket IPv6 literal Host headers and preserve explicit ports.
3. Replay only external-search event types.
4. Define lexical `search.start` as a zero-based offset into the final
   deterministic ranked result list. Keep `read.start` as a source offset.
5. Recompute lexical `end` after final budget calculation and emit exactly the
   corresponding source slice.
6. Validate plugin `errors` into `last_errors`; normalize missing/null/non-string
   snippets to an empty string.
7. Budget complete plugin catalog sections. Never split an instruction or
   source ID.
8. Start child plugins in a POSIX session and terminate the process group on
   timeout/cancel. Keep a direct-child fallback where groups are unavailable.
9. Stream SHA-256 in fixed-size chunks.
10. Correct only reproduced CFPB parser defects.
11. Extract nested DOCX tables. Keep the plugin disabled.

Do not change plugin output-limit polling if the fail-first test proves
`TemporaryFile.tell()` already observes output on the supported platform.

### Terra Ledger/UI implementation

1. Add `min_iterations` to condition display, CSV column, and CSV row. Keep the
   existing `WorkspaceCondition.min_iterations` field unchanged.
2. Add a distinct `setup_error` history status for `run_setup_error`.
3. Include hard plugin-operation failures in row-local diagnostics.
4. Render the Runtime-owned run-level starting-source diagnostic contract. Do
   not change its meaning or answer-failure behavior.
5. Remove PDF/DOCX from the default picker. Do not activate document ingestion.
6. Remove the Staged-memory regex selector. Keep the Harness TOML editor as the
   single configuration surface.

Each owner runs its failing set and adjacent suites. Wait for all owners. Audit
paths against ownership. Update Step 2 immediately.

## Step 3 — Runtime publication, bounded trace, and lexical equivalence

Run Terra Runtime first. Terra Retrieval may run concurrently. Start Terra
Ledger/UI polling work only after Terra Runtime finishes and the coordinator
freezes the snapshot/trace field names.

### Terra Runtime

- Add a small immutable published snapshot in `RunEntry`.
- Publish at action start, after each arm completion, and at action completion.
- Keep cancellation in a separate thread-safe signal.
- Never hold the entry lock across a model, source, search, network, or plugin
  call.
- Remove the complete event list from ordinary run snapshots.
- Return event count plus a bounded recent summary.
- Add one on-demand trace endpoint that reads canonical JSONL only when called.
- Make partial search/plugin `last_errors` visible while preserving hits and the
  best-effort Answer path.

Test with barriers. A snapshot must be a complete pre- or post-publication DTO,
never a mixed state. Cancellation must remain responsive.

### Terra Retrieval

- Freeze golden lexical outputs before optimization.
- Compile terms once, build bounded deterministic windows, and perform one
  ranked/diversity pass with set membership.
- Preserve source IDs, order, ranges, and text byte-for-byte on golden fixtures.
- Add a large repeated-term runtime fixture with a generous ceiling.
- If golden output changes, stop. The proposed change became an experiment and
  is outside this repair.

### Terra Ledger/UI after API freeze

- Add a monotonically increasing request generation.
- Apply poll responses only for the current run and generation.
- Load full trace only when Trace is opened or refreshed.
- Show total event count separately.
- Keep Clear Matter unchanged: only question and selected sources are cleared.

Wait for all work, inspect paths, and update Step 3.

## Step 4 — Coordinator integration and lifecycle proof

1. Compare each worker report with exact ownership.
2. Inspect the complete diff against the Step 0 baseline.
3. Stop on unexplained or cross-owner changes.
4. Resolve coordinator-owned seams only. Return owner defects to their owner.
5. Run focused combined suites.
6. Run an assembled fake lifecycle through:
   - create run;
   - one source failure plus one valid source;
   - both arms complete;
   - one-answer evaluation;
   - failed then successful evaluation;
   - follow-up exception;
   - on-demand trace;
   - reuse for a later turn.
7. Confirm non-empty answer preservation and terminal statuses at every step.
8. Update Step 4.

## Step 5 — Full verification before review

Run:

```bash
uv run pytest -q
uv run python -m compileall -q src
npm --prefix web run build
git diff --check
shasum -a 256 config/harness.toml
uv run --directory plugins/document-ingestion pytest -q
```

Run any other changed plugin's local suite. Record exact counts and outputs.
Confirm the Harness hash equals the Step 0 launch hash. Update Step 5.

## Step 6 — Sol Medium combined review only

After all three Terra agents are idle, spawn `sol_reliability_review` with
`gpt-5.6-sol`, Medium, `fork_turns: "none"`.

Tell it explicitly:

- You are a read-only code reviewer.
- Do not edit code, tests, docs, config, or progress files.
- Inspect the complete accepted diff, baseline, plan, tests, and worker reports.
- Review correctness, regression risk, concurrency, cancellation, security,
  experiment validity, exact ranges, error visibility, API/UI alignment,
  historical immutability, and missing tests.
- For each actionable finding state severity, file/line, mechanism,
  reproduction, and exactly one original Terra owner.
- Before completing, send each finding to the named Terra owner and the
  coordinator using collaboration messaging.
- Do not fix the defect.

Record its canonical task name and findings. Update Step 6.

## Step 7 — Original-owner correction wave

Wait until Sol completes and frees its slot. Trigger only the original Terra
owners that received findings. Up to three may run in parallel.

Each owner must reproduce, fix only owned files, run the focused regression and
adjacent suite, and report exact changes and checks. The coordinator must not
implement their findings. Run the full verification again. Update Step 7.

## Step 8 — Material Sol re-review

If any correction changes behavior, concurrency, security, evaluation, or a
public contract, trigger the same Sol reviewer for one read-only re-review. It
again sends any defect to the original owner and edits nothing. Repeat owner
correction only for material unresolved findings. Update Step 8.

## Step 9 — Literal browser acceptance and hash audit

1. Record the saved Harness hash.
2. Start the local app and use an unsaved temporary condition only if required.
3. Execute the observable proof at the start of this prompt.
4. Confirm browser console has no errors.
5. Do not click Evaluate automatically except where the acceptance explicitly
   tests evaluation.
6. Never save the temporary Harness.
7. Run all full verification commands again.
8. Re-hash Harness and affected historical artifact directories.
9. Stop if any immutable artifact changed.
10. Update Step 9.

## Step 10 — Historical audit and closeout

Historical files stay immutable. Add only reversible, trigger-supported Run
History annotations:

- `333d4a6d...`: discarded Workspace revision.
- `bfe14b5a...`: duplicate fetch accounting.
- Browser-plugin error runs: observability note only.
- `508294ff...`: retain `evaluation_error`; do not backfill a judgment.
- `d8b951b2...`: note the one-character lexical mismatch; do not exclude without
  material-effect evidence.
- `67d50390...`: retain as full-context source-growth evidence.

Do not rerun the repaired 15-run matrix. Rerun a condition only when the defect
triggered, affected the claimed conclusion, and the condition remains decision-
relevant.

Coordinator updates `current.md`, `contextmap.md` when paths/contracts changed,
`decisions.md`, and the progress file. Preserve the unresolved default-Harness
decision. Update Step 10.

## Complete issue disposition

Fix in this build:

- Workspace alternate-key prose loss.
- Empty-draft finish call waste.
- Raw Answer-stage output loss at bounds.
- One-arm judge schema.
- Failed-evaluation score/resource baseline poisoning.
- Follow-up worker terminal failure handling.
- OpenAI-compatible `schema=None` JSON forcing.
- PromptStore read/write consistency.
- Starting-source failure visibility.
- Setup-error Run History status.
- Hard plugin failure history diagnostics.
- Plugin and partial-search diagnostic visibility.
- Null snippet normalization.
- Duplicate fetch accounting.
- Exact lexical range headers.
- Defined lexical search pagination.
- Workspace minimum-iteration UI/CSV display.
- Self-closing void-tag source truncation.
- Search replay event filtering.
- Lexical large-source performance with identical golden output.
- Whole-section plugin Memory budgeting.
- Plugin process-tree cancellation.
- Streaming plugin hashes.
- IPv6 Host headers.
- Reproduced CFPB parser nesting errors.
- Nested DOCX tables while plugin stays disabled.
- Bounded polling and on-demand trace.
- Stale poll response suppression.
- Stable published run snapshots.
- Honest default document availability.
- Removal of unsafe Memory TOML regex control.
- Rejection of literal provider credentials.

Reproduce before change:

- Shared cancellation callback leakage.
- Concurrent mixed snapshot state.
- Stray closing-tag truncation.
- SortHeader focus loss.
- TemporaryFile output-limit polling failure.

Reject unless new evidence contradicts current code:

- Uppercase HTTPS failure; URL parsing normalizes it.
- Answer-only ArmSnapshot rendering; `_finish_stage` appends the answer message.
- Clear Matter should remove the run; accepted behavior changes only matter
  inputs.
- Empty loader/retriever lists are always invalid.
- Setup ID has a proven Memory/stage collision; modern Harness hash covers it.
- Multiple main elements must all be concatenated.
- Current row-local history diagnostic order is wrong.

Safe cleanup only in an already-owned file:

- Unused `_persist_discoveries` turn parameter.
- Unused `plugin_id` slot parameter.
- Overwritten first `manifest_path` assignment.

Parked with triggers:

- Windows termination: when Windows becomes supported.
- Document upload UI/binary encoding: when document ingestion is approved for
  the supported UI.
- Multiple-main extraction: when a required page proves loss.
- Setup-ID hardening: after a demonstrated collision.
- Default Harness and inert stage-note cleanup: after explicit user choice.
- Discovered-source size/slice bound: separate approved disabled experiment
  before any new live-research `full_context` quality claim.

## Do not do these things

- Do not commit, push, open a PR, deploy, or send external messages.
- Do not reset or discard any dirty worktree change.
- Do not edit a file outside the assigned ownership.
- Do not let Sol edit any file.
- Do not let the coordinator fix a Terra-owned review finding.
- Do not change `config/harness.toml`, README defaults, or prompts.
- Do not alter frozen run artifacts or backfill judgments.
- Do not add a dependency or generalized framework.
- Do not weaken, delete, or skip a test to get green output.
- Do not silently broaden Windows, document, or source-size scope.
- Do not claim a reported defect was fixed if its reproduction never failed.

## Blocker policy

- Stop if a required model/effort route is unavailable.
- Stop if named files or signatures differ materially.
- Stop if preserving the dirty baseline is not possible.
- Stop if an edit needs another owner's file until ownership is explicitly
  revised.
- Stop if a correction requires prompts, saved Harness, legal policy, or
  historical-artifact changes.
- Continue through safe, reversible details by reading the named code and using
  the smallest behavior fixed above.
- For one environment/dependency/compiler blocker, try at most two distinct
  corrections. Then record both in `decisions.md`, update `current.md`, and ask
  the user.

## Done when

- Every accepted defect has fail-then-pass proof.
- Rejected findings have passing reproduction or direct code proof.
- All changed files remain within stable ownership.
- Root tests, changed plugin tests, compilation, frontend build, and whitespace
  checks pass.
- The literal browser acceptance passes without console errors.
- The Sol Medium reviewer has no unresolved critical, high, or correctness-
  affecting medium finding.
- Every Sol finding was corrected by its original Terra owner.
- Saved Harness and historical artifact hashes are unchanged.
- Control-plane and progress files contain exact final evidence and one next
  action.

Work through the steps in order. Run each verification. Update
`comprehensive-reliability-repair.handoff-progress.md` immediately after each
step. Follow the blocker policy. If a named file, symbol, or signature differs
materially from this prompt, stop and report instead of adapting around it.
