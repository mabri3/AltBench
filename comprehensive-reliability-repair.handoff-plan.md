# Comprehensive Reliability Repair — Build Plan

Status: authorized for implementation through the one-shot handoff prompt

Last updated: `2026-08-15`

## 1. Thesis

Fix every reproduced defect that can lose a usable answer, hide a material
failure, misstate an experiment condition, corrupt an evaluation baseline, or
waste bounded runtime resources. Preserve historical artifacts, legal prompts,
model selection, Raw/Staged isolation, and the current saved Harness bytes.
Reject reported defects that do not fail a reproduction. Keep product-policy
questions and new harness experiments outside this repair.

## 2. Payoff Moment

An operator completes a degraded experiment and can still see each usable
answer, every material failure, the exact frozen condition, and a correct
evaluation record without opening raw run files.

## 3. Acceptance Script

The repair is complete only when this combined automated and browser script
succeeds:

1. Record the dirty worktree and hashes of the affected historical artifacts.
2. Start a run with one valid source and one deliberately invalid source.
3. Confirm both arms can answer and the source failure is plainly visible.
4. In the assembled automated lifecycle, confirm a Workspace response that uses
   `answer` instead of `draft` preserves the prose and records the wrapper
   defect.
5. In that lifecycle, confirm a one-answer run can be evaluated without
   inventing a missing-arm profile.
6. Make one automated evaluation fail, then evaluate successfully. Confirm
   score and resource deltas use the last successful evaluation.
7. Confirm through a focused test that duplicate source selection does not
   consume the fetch limit.
8. Confirm plugin and partial-search errors appear in diagnostics and Run
   History.
9. Confirm through frozen fixtures that each lexical range label matches the
   exact returned source text.
10. Poll an active run with a large trace. Confirm polling stays bounded and
    the complete trace loads only on demand.
11. Confirm `workspace.min_iterations` appears in the frozen condition and CSV.
12. Run the complete automated checks and the ordinary browser demo.
13. Confirm the saved Harness and historical artifact hashes are unchanged.

## 4. Authorization and Boundaries

The user's 2026-08-15 request authorizes:

- The bounded code repair in this plan.
- Three `gpt-5.6-terra` implementers at Medium effort.
- One `gpt-5.6-sol` reviewer at Medium effort.
- Automated tests, local compilation, the frontend production build, and one
  literal local browser acceptance.
- A correction wave in which review findings return to the original Terra
  owner.

It does not authorize:

- Commits, pushes, pull requests, deployment, or external communication.
- Destructive cleanup or replacement of user-owned changes.
- Legal-prompt changes, deterministic legal rules, or a stronger hidden model.
- A new service, scheduler, workflow engine, retrieval platform, or dependency.
- Changes to `config/harness.toml` or resolution of the default-Harness policy
  conflict.
- Rewriting historical traces, answers, judgments, sources, or snapshots.
- The separate discovered-source size-bound experiment.

## 5. Planning Baseline

Observed before these handoff files were created:

- `uv run pytest -q`: `91 passed in 3.28s`.
- `npm --prefix web run build`: success; Vite `8.2.1`, 17 modules.
- `uv run python -m compileall -q src`: exit 0.
- `git diff --check`: exit 0.
- `config/harness.toml` SHA-256:
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

This evidence is not the launch baseline. The implementation task must record a
fresh baseline before any production edit.

## 6. Invariants

- Preserve all pre-existing tracked and untracked work.
- Never reset, replace, or broadly reformat dirty files.
- Use one shared working tree. Do not create worktrees, clones, temporary
  commits, or patch-transfer branches.
- Keep one owner for each writable file through implementation and corrections.
- Workers must not spawn agents.
- The Sol reviewer is read-only. It must never edit code, tests, documents,
  configuration, or progress files.
- The Sol reviewer sends each actionable finding to the original Terra owner
  and the coordinator. The coordinator then triggers that owner for correction.
- Preserve non-empty provider text unless a later valid answer replaces it.
- A tool, source, search, trace, or evaluation diagnostic does not turn a
  usable answer into `no_answer`.
- Do not hold a lock across a model, network, source, or plugin call.
- Do not change candidate prompts, judge policy, the saved Harness, or
  historical artifacts.
- Each accepted defect needs a failing reproduction before its production fix.
- A disputed finding receives no production change unless its reproduction
  fails against the current code.
- Existing passing tests may not be weakened or deleted.

## 7. Required Agent Routes

### Terra Runtime — `terra_runtime_repair`

- Model: `gpt-5.6-terra`
- Effort: Medium
- Role: implementer and correction owner
- Writable production files:
  - `src/altbench/workspace.py`
  - `src/altbench/harness.py`
  - `src/altbench/api.py`
  - `src/altbench/judge.py`
  - `src/altbench/providers.py`
  - `src/altbench/trace.py`
  - `src/altbench/cli.py`
- Writable tests:
  - `tests/test_workspace.py`
  - `tests/test_workspace_flow.py`
  - `tests/test_stage_protocol.py`
  - `tests/test_demo_flow.py`
  - `tests/test_research_selection.py`

### Terra Retrieval — `terra_retrieval_repair`

- Model: `gpt-5.6-terra`
- Effort: Medium
- Role: implementer and correction owner
- Writable production files:
  - `src/altbench/sources.py`
  - `src/altbench/search.py`
  - `src/altbench/search_replay.py`
  - `src/altbench/memory.py`
  - `src/altbench/plugins.py`
  - `src/altbench/plugin_contracts.py`
  - `plugins/document-ingestion/**`
  - `plugins/fixture-command/**`
- Writable tests:
  - `tests/test_memory_strategies.py`
  - `tests/test_retrieval_quality.py`
  - `tests/test_search_transports.py`
  - `tests/test_plugin_host.py`
  - `plugins/document-ingestion/tests/**`

### Terra Ledger/UI — `terra_ledger_ui_repair`

- Model: `gpt-5.6-terra`
- Effort: Medium
- Role: implementer and correction owner
- Writable files:
  - `src/altbench/history.py`
  - `tests/test_run_history.py`
  - `tests/test_run_provenance.py`
  - `web/src/App.tsx`
  - `web/src/api.ts`
  - `web/src/types.ts`
  - `web/src/styles.css`

### Sol Reviewer — `sol_reliability_review`

- Model: `gpt-5.6-sol`
- Effort: Medium
- Role: read-only combined code reviewer
- Writable files: none
- It may inspect diffs and run read-only checks.
- It must review correctness, regression risk, security, experiment integrity,
  concurrency, failure behavior, and missing tests.
- For each actionable finding it must name the original Terra owner, send the
  finding to that owner and the coordinator, and provide a reproduction or
  tight file/line evidence.
- It must not implement a correction.

The coordinator alone owns:

- `AGENTS.md`, `current.md`, `contextmap.md`, and `decisions.md`.
- This plan, prompt, and progress file.
- `README.md` and `config/harness.toml`, which must remain byte-unchanged unless
  the user gives separate direction.
- Cross-owner scope audits, repository-wide tests, browser acceptance, and
  historical annotations.

## 8. Dependency-Safe Execution

Runtime capacity is four active agents including the coordinator. The maximum
worker concurrency is three. Use `fork_turns: "none"`. Do not substitute a
model or effort.

### Step 0 — Preservation and proof gate

Coordinator only. Do not edit production code.

1. Read `AGENTS.md`, `current.md`, `contextmap.md`, and relevant `decisions.md`.
2. Read this plan and `comprehensive-reliability-repair.handoff-progress.md`.
3. Record `git status --short`, `git diff --stat`, and the full changed-path
   inventory in the progress file.
4. Hash every modified or untracked path that an agent may edit.
5. Hash `config/harness.toml` and the affected run artifact directories:
   `333d4a6d326e4bdf960e707c287c5bfb`,
   `bfe14b5a30eb4cdaa060271f7831c84b`,
   `508294ff13e546adaad592950067d1e5`,
   `d8b951b24f094ac38849a3c224e1f8d7`, and
   `67d50390816d4b90b62cca960862088f` when present.
6. Run the baseline commands in Section 11.
7. Stop if repository truth materially contradicts this plan or the baseline
   cannot be separated from user-owned changes.

Verification: baseline commands pass and the preservation inventory is written
before any production edit.

### Step 1 — Wave 1 fail-first tests

Spawn all three Terra owners in parallel. Each owner writes only its tests and
must report the exact failures produced by the current implementation.

Terra Runtime reproduces:

- Workspace JSON with non-empty `answer` but no `draft` loses usable prose.
- `finish=true` with no draft makes unnecessary Workspace calls instead of the
  existing best-effort Answer path.
- Non-empty raw Answer-stage output is lost at iteration/no-progress bounds.
- One-answer evaluation still requires both candidate schema fields.
- A returned judge error becomes the next score/resource baseline.
- A follow-up exception leaves an arm in `running` state.
- `schema=None` sends JSON response formatting.
- PromptStore can read a mixed multi-file save.
- An invalid starting source is not visible in the normal run snapshot.
- A known duplicate result URL consumes fetch quota before a load.

Terra Retrieval reproduces:

- `<br/>` or another self-closing void element truncates selected HTML.
- An IPv6 literal produces an invalid `Host` header.
- Replay extracts a Memory query as an external search query.
- Lexical range headers differ from emitted text near a budget edge.
- `search.start` filters source offsets rather than paginating ranked results.
- Plugin `errors` do not reach `last_errors`; null snippets become `"None"`.
- Plugin Memory slices a catalog line or instruction in the middle.
- A plugin descendant survives timeout or cancellation.
- Manifest hashing depends on whole-file `Path.read_bytes()`.
- Nested CFPB result containers or unclosed anchors lose a result.
- Nested DOCX table text is omitted.

Terra Ledger/UI reproduces:

- `workspace.min_iterations` is absent from condition text and CSV. The
  `WorkspaceCondition` TypeScript field already exists and must remain intact.
- `run_setup_error` projects as `not_evaluated`.
- `plugin_operation` with `ok=false` is absent from history diagnostics.
- An old polling response can overwrite a newer action response.
- Each normal poll includes the full trace.
- The Memory selector misreads or rewrites valid TOML formatting.
- PDF/DOCX are offered while no active loader accepts them.

Disputed findings must be tested separately. A passing reproduction closes the
finding with no production change:

Terra Runtime:

- Shared cancellation callback leakage under current per-run transports.
- Mixed live snapshot state during controlled concurrent arm completion.
- Answer-only `ArmSnapshot` state without an assistant history message.

Terra Retrieval:

- Stray/unbalanced HTML closing-tag truncation.
- Plugin output-limit polling through `TemporaryFile.tell()`.
- Uppercase HTTPS handling.

Terra Ledger/UI:

- SortHeader focus loss.

Verification: each accepted defect has a named failing assertion. Each rejected
finding has a passing reproduction or a recorded current-code proof.

### Step 2 — Wave 1 integrity implementation

Trigger the same three Terra owners in parallel.

Terra Runtime implements:

- In `parse_workspace_output`, use `draft` first. If it is missing, preserve one
  non-empty string from the narrow ordered allowlist `answer`, `response`, then
  `content`. Record the unsupported/missing-field diagnostics. Do not infer from
  arbitrary keys and do not add a repair call.
- Treat `finish=true` with no draft as terminal for Workspace work and invoke
  the existing one best-effort Answer attempt.
- Retain the latest non-empty Answer-stage raw output and use it only when no
  valid structured final answer exists at a bound.
- Build the judge output schema from only the neutral labels that have answers.
  Require all properties that are present; do not define a missing candidate.
- Append `entry.evaluations` and replace `resource_at_evaluation` only when the
  returned judgment has `status == "complete"`.
- Mirror initial-run failure handling in the follow-up worker.
- For OpenAI-compatible calls with `schema is None`, send no schema instruction
  and no response format.
- Hold one PromptStore lock across each complete disk read/cache refresh and
  each complete validated save.
- Reject literal credential values in provider configuration with a plain error
  that never repeats the value. Continue environment-variable redaction.
- Freeze starting-source failures as run-level diagnostics and project them in
  the normal snapshot without making an answering arm fail.
- Reject a known duplicate result URL before increasing fetch count. A fetch
  that discovers a content/final-URL duplicate still counts because it
  performed a load.

Terra Retrieval implements:

- Make self-closing void elements no-ops for target depth. Do not change
  multiple-`main` extraction policy without a failing approved reproduction.
- Bracket IPv6 literals in the HTTP `Host` header and retain an explicit port.
- Filter replay by external-search event type.
- Define lexical `search.start` as a zero-based offset into the final
  deterministic ranked result list. Keep `read.start` as a source offset.
- Recompute the emitted lexical end after the final budget calculation and
  emit exactly `source.text[start:end]`.
- Validate plugin `errors` as a list of non-empty strings and assign
  `last_errors`; normalize missing/null/non-string snippets to an empty string.
- Budget complete plugin catalog lines/sections. Never cut a source ID or tool
  instruction in the middle.
- Start plugin children in a POSIX session and terminate the process group on
  timeout/cancel, with a direct-child fallback where groups are unavailable.
- Stream SHA-256 in fixed-size chunks.
- Correct only reproduced CFPB parser nesting defects.
- Recurse through nested DOCX tables while preserving ordinary paragraph/table
  content. Keep the plugin disabled.

Terra Ledger/UI implements:

- Add `min_iterations` to `workspaceSettingsText`, CSV columns, and CSV rows.
  Keep the existing `WorkspaceCondition.min_iterations` field unchanged.
- Add a distinct `setup_error` history status for `run_setup_error`.
- Add hard plugin-operation failures to row-local trace diagnostics.
- Render the Runtime-owned run-level source-failure diagnostic contract without
  changing its semantics or answer-failure behavior.
- Remove PDF/DOCX from the default file picker. Do not enable the plugin.
- Remove the unsafe Staged-memory selector. The Harness TOML editor remains the
  single approved configuration surface.

Verification: each owner's focused failing set passes. Run owner-adjacent
existing suites. Run compilation or the frontend build for the changed area.

### Step 3 — Wave 2 runtime and observability

Run Terra Runtime first because it owns the API contract. Terra Retrieval may
work concurrently on lexical performance. Start Terra Ledger/UI's polling work
only after the coordinator freezes the new snapshot/trace API fields.

Terra Runtime:

- Add a small immutable published snapshot in `RunEntry`.
- Publish at action start, after each arm completes, and at action completion.
- Keep cancellation as a separate thread-safe signal.
- Never hold `RunEntry.lock` across external or model work.
- Remove the complete event list from normal run snapshots.
- Return an event count and a bounded recent diagnostic/event summary.
- Add one on-demand run-trace endpoint that reads the canonical JSONL only when
  requested.
- Ensure partial search/plugin `last_errors` become visible diagnostics while
  preserving returned hits and best-effort Answer behavior.

Terra Retrieval:

- Freeze golden lexical output fixtures before optimization.
- Replace repeated full-list rescoring with compiled terms, deterministic
  bounded candidate windows, one ranked/diversity pass, and set membership.
- Preserve source IDs, ordering, offsets, and text byte-for-byte on the frozen
  fixtures. If output changes, stop: that is a retrieval ablation, not this
  repair.
- Add a large repeated-term fixture with a generous runtime ceiling.

Terra Ledger/UI, after API freeze:

- Add a monotonically increasing request generation. Apply a poll response only
  if it belongs to the current run and generation.
- Load the complete trace only when the Trace control is opened or refreshed.
- Show total event count separately from the loaded event page.
- Do not change Clear Matter behavior; it clears only question and selected
  sources.

Verification: barrier-controlled concurrency tests prove stable snapshots and
responsive cancellation. A large trace is absent from 1-second poll payloads.
An old delayed poll cannot replace a newer Evaluate/follow-up/cancel response.

### Step 4 — Coordinator integration

1. Wait for all Terra owners to finish.
2. Compare reported files with their exact ownership.
3. Inspect the shared diff against the Step 0 baseline.
4. Reject or reassign any out-of-scope edit before continuing.
5. Resolve only coordinator-owned contract seams. Do not absorb a worker's
   correction into coordinator code.
6. Run focused combined suites, then all commands in Section 11.
7. Run a fake assembled lifecycle covering start, degraded source load, arm
   completion, one-answer evaluation, failed then successful evaluation,
   follow-up failure, trace-on-demand, and reuse for a new turn.

### Step 5 — Sol Medium combined review

Spawn `sol_reliability_review` only after the three Terra agents are idle.

Give it:

- The original preservation inventory.
- The complete accepted diff.
- This plan and the issue ledger.
- Each Terra owner's task name and file ownership.
- Focused and full verification output.

The Sol reviewer must be read-only. For every actionable finding it must:

1. State severity, file/line, failure mechanism, and reproduction.
2. Name exactly one original Terra owner.
3. Send the finding to that Terra owner and the coordinator before completing.
4. Never edit the finding itself.

Review scope: correctness, usable-output preservation, experiment validity,
race behavior, cancellation, secret handling, subprocess cleanup, exact source
ranges, historical immutability, UI/API contract alignment, and missing tests.

### Step 6 — Terra correction wave

After the Sol reviewer completes and frees its slot, the coordinator triggers
each original Terra owner that received findings. Up to three corrections may
run in parallel because ownership remains disjoint.

Each owner must:

- Reproduce each finding first.
- Correct only its owned files.
- Run the focused regression and adjacent suite.
- Report files changed, commands, outputs, uncertainty, and remaining risk.

The coordinator inspects the correction diff and reruns all checks. If a
correction materially changes design or risk, trigger the same Sol reviewer for
one read-only re-review. The Sol reviewer again sends defects back; it never
edits code.

### Step 7 — Literal browser acceptance and evidence audit

1. Record the current saved Harness hash.
2. Use an unsaved temporary Harness condition when the demo needs a special
   setting. Never save it.
3. Run the Acceptance Script in Section 3.
4. Confirm the browser console contains no error.
5. Restore any temporary UI/editor state without writing Harness bytes.
6. Re-run all Section 11 commands.
7. Re-hash the saved Harness and historical artifacts.
8. Record only trigger-supported, reversible Run History annotations:
   - `333d4a6d...`: discarded Workspace revision.
   - `bfe14b5a...`: duplicate fetch accounting.
   - Browser-plugin error runs: observability note only.
   - `508294ff...`: keep `evaluation_error`; do not backfill a judgment.
   - `d8b951b2...`: note the one-character lexical mismatch; do not exclude
     without evidence of material effect.
   - `67d50390...`: keep as evidence of full-context source growth, not lexical
     performance.
9. Do not rerun the 15-run matrix. Rerun a condition only if the defect occurred,
   changed the claimed evidence, and the condition remains decision-relevant.

### Step 8 — Control-plane closeout

Coordinator only:

- Update `current.md` with the verified result and next action.
- Update `contextmap.md` only if authoritative interfaces or paths changed.
- Append one durable repair decision to `decisions.md`.
- Complete the progress file with exact commands and outcomes.
- Confirm the default-Harness conflict remains unresolved and unchanged.

## 9. Finding Ledger

### Fix in this build

- Workspace alternate JSON key loses prose.
- Finish with no Workspace draft wastes calls.
- Answer-stage raw output is lost at a bound.
- One-arm judge schema requires two candidates.
- Failed judgment becomes the next score/resource baseline.
- Follow-up exception leaves arms running.
- `schema=None` still requests JSON.
- PromptStore can read during a write.
- Starting-source failure is hidden.
- Setup failure appears as `not_evaluated`.
- Hard plugin failure is absent from history.
- Plugin-reported and partial-search errors are hidden.
- Null plugin snippets become `"None"`.
- Duplicate source selection uses fetch quota.
- Lexical range headers differ from returned text.
- Lexical `search.start` has undefined cross-source behavior.
- `workspace.min_iterations` is absent from UI/CSV.
- Self-closing void tags truncate selected source text.
- Replay treats Memory queries as web searches.
- Lexical search is superlinear on large sources.
- Plugin Memory can cut catalog instructions.
- Plugin cancellation can orphan descendants.
- Plugin hashing reads entire files.
- IPv6 literal Host headers are malformed.
- Reproduced CFPB parser nesting defects.
- Nested DOCX table text is omitted while the plugin remains disabled.
- Each poll transfers the complete trace.
- An old poll can overwrite newer action state.
- Live snapshot consistency lacks a safe publication boundary.
- PDF/DOCX are shown while their loader is inactive.
- The Memory selector rewrites TOML unsafely.
- Literal provider credentials conflict with the environment-only credential
  boundary.

### Reproduce before any production change

- Shared mutable cancellation callback leakage.
- Mixed snapshot state during concurrent arm completion.
- Stray or unbalanced HTML closing-tag truncation.
- SortHeader focus loss.
- Plugin output-limit polling through `TemporaryFile.tell()`.

### Rejected based on current evidence

- Uppercase HTTPS failure: `urlsplit()` normalizes the scheme.
- Answer-only `ArmSnapshot` rendering: `_finish_stage` sets the answer and
  appends the same assistant message.
- Clear Matter should remove or cancel the frozen run: accepted behavior clears
  only question and sources.
- Empty loader/retriever lists are always invalid: no-source and built-in-only
  conditions intentionally use empty lists.
- Setup ID collision from omitted parsed Memory/stages: `harness_hash` already
  covers modern Harness changes; changing IDs is separate hardening.
- Multiple `<main>` elements must all be concatenated: this is extractor policy,
  not a reproduced defect.
- History diagnostic statement order is currently wrong: row-local behavior is
  intentional.

### Safe cleanup only in already-owned files

- Remove the unused `_persist_discoveries(..., turn)` parameter.
- Remove the unused `plugin_id(..., slot=...)` parameter.
- Remove the overwritten initial `manifest_path` assignment.

### Not part of this build

- Windows process management. Trigger: Windows becomes a supported platform.
- Default-Harness correction. Trigger: the user selects the intended default.
- `carry_stage_notes` cleanup under Workspace. Trigger: resolve it with the
  default-Harness decision.
- Document upload reactivation and binary encoding. Trigger: document ingestion
  is approved for the supported UI.
- Multiple-target HTML extraction. Trigger: a required source proves first-
  target extraction loses material text.
- Setup-ID hardening. Trigger: a real collision bypasses `harness_hash`.
- Discovered-source size/slice bound. Trigger: separate user approval for the
  disabled `full_context` research experiment.

## 10. Historical Artifact Rules

- Run artifacts are immutable.
- Annotations are reversible and separate from artifacts.
- Do not exclude a run because a defect merely existed in its application
  version. Require trace evidence that the defect triggered and affected the
  claim.
- Never recompute or overwrite an old answer, judgment, source, or trace.
- Never convert a no-answer arm into a legal-quality zero.
- Do not backfill run `508294ff...` with a new judgment.

## 11. Verification Commands

Run focused tests after each owner step. At integration and completion run:

```bash
uv run pytest -q
uv run python -m compileall -q src
npm --prefix web run build
git diff --check
shasum -a 256 config/harness.toml
```

Run changed plugin suites from their plugin-local environments:

```bash
uv run --directory plugins/document-ingestion pytest -q
```

If another plugin directory changes, run its local `uv run pytest -q` as well.

Expected baseline before implementation: 91 root tests and a successful Vite
build. The final count may be higher because regression tests are added. Any
failure must be diagnosed; do not lower assertions or skip tests.

## 12. Blocker Policy

- Stop if any required Terra Medium or Sol Medium route is unavailable. Do not
  substitute a model or effort.
- Stop if the repository differs materially from the named interfaces or the
  dirty baseline cannot be preserved.
- Stop if an owner needs another owner's file. The coordinator must revise
  ownership before an edit.
- Stop if a production change requires editing `config/harness.toml`, prompts,
  legal policy, or historical artifacts.
- Continue through safe, reversible uncertainty by reading the named code and
  choosing the smallest behavior already fixed by this plan.
- After two distinct failed corrections for the same environment, dependency,
  or compilation blocker, record both in `decisions.md`, update `current.md`,
  and request user direction.
- Do not treat unrelated pre-existing dirty files or warnings as failure.

## 13. Completion Conditions

- Every accepted defect has fail-then-pass proof.
- Rejected findings have a passing reproduction or direct current-code proof.
- Each changed file belongs to its original Terra owner or the coordinator's
  declared control-plane scope.
- Root tests, changed plugin tests, compilation, frontend build, and whitespace
  checks pass.
- The automated lifecycle and literal browser portions of the Acceptance
  Script pass with no console error.
- The Sol Medium reviewer has no unresolved critical, high, or correctness-
  affecting medium finding.
- Every Sol finding was corrected by the original Terra owner, not the reviewer.
- Saved Harness and historical artifact hashes are unchanged.
- No commit, push, deployment, or external communication occurred.

## 14. Parked Backlog

- Windows termination support after Windows is accepted as a target platform.
- Document upload UI and efficient binary encoding after document ingestion is
  approved for the supported surface.
- Multiple-main extraction after a required page proves the current policy
  loses material content.
- Explicit parsed fields in Setup IDs after a demonstrated collision.
- Default-Harness and inert stage-note cleanup after user direction.
- A separate disabled discovered-source bound experiment before any new live-
  research `full_context` quality claim.
