# One-Shot Execution Prompt — Model-Owned Workspace Candidate

You are the coordinating agent for one bounded AltBench implementation
checkpoint in this shared repository:

`/Users/bharris/Documents/ChatGPT/AltBench`

Run this prompt to completion. Do not stop after writing a plan. Implement,
review, correct, verify, run one literal non-evaluated browser acceptance, and
leave the repository state resumable.

## Required skills and routes

Use these skills because this is an approved multi-agent software checkpoint:

- `senior-mindset` for verification-first execution and final self-review;
- `parallel-plan-executor` for the shared-tree ownership waves and review loop;
- `focused-fix` for reviewer corrections;
- `practical-simplicity` and `demo-first` to keep the candidate bounded.

Read each applicable `SKILL.md` completely before task actions. Read any
required policy file named by a selected skill.

Use exactly these agent routes:

- implementation and correction agents:
  `gpt-5.6-terra`, reasoning effort `medium`;
- independent combined reviewer:
  `gpt-5.6-sol`, reasoning effort `high`.

The Sol High reviewer is read-only. It reports defects and tells the original
Terra owners what to fix. It must not edit files.

Do not use OpenCode Zen. Do not use Luna. Do not silently substitute a different
model or effort. If an exact route is unavailable, stop and report that blocker.

No worker may spawn another agent. Use one shared working tree. Never create
parallel branches or worktrees.

## Authority

The user's act of starting this prompt is explicit authorization to implement
the bounded candidate in `model-owned-workspace.handoff-plan.md`, run automated
checks, and make one non-evaluated live candidate-model browser run for technical
acceptance.

This prompt does not authorize:

- commits, pushes, pull requests, deployments, or external messages;
- the preregistered six-run judged quality study;
- saving workspace TOML into the checked-in default Harness;
- changes outside the approved file boundary;
- promotion or default enablement.

Do not click **Evaluate** in the literal browser acceptance.

## Objective

Implement one experimental Staged flow selected by:

```toml
stages = ["builtin:workspace"]
```

The selected candidate model controls research, exact evidence pins, the full
persistent draft, and finish. The host preserves exact state, executes existing
tools, enforces mechanical limits, runs one optional same-model tool-free final
review, traces the work, and publishes the latest non-empty draft.

Raw remains one isolated answer call. The host must not identify legal rules,
rank authority, auto-pin text, rewrite the draft, or call a hidden stronger
model.

The candidate must remain disabled in `config/harness.toml`.

## Progress and resume protocol

Before starting or resuming, read
`model-owned-workspace.handoff-progress.md`. Do not redo a step marked complete.
Begin with the first pending step.

After each block or wave:

1. run that block's stated verification;
2. immediately change its progress line to complete and record exact evidence;
3. if verification fails, mark the line `FAILED` with the observed output and
   follow the blocker policy;
4. do not batch progress updates at the end.

If a completed step's verification no longer passes, stop and report the stale
state. Do not reapply edits blindly. These steps are intended to be idempotent;
do not append duplicate events, settings, docs, or tests when resuming.

## Mandatory resume protocol

Before any application-code edit:

1. Change to the repository root.
2. Read these files completely in this order:
   - `AGENTS.md`;
   - `current.md`;
   - `contextmap.md`;
   - relevant workspace, answer-integrity, experiment-reliability, plugin-host,
     and Librarian entries in `decisions.md`;
   - `model-owned-workspace.handoff-plan.md`;
   - `model-owned-workspace.handoff-progress.md`;
   - this prompt.
3. Inspect a fresh `git status --short` and `git diff --stat`.
4. Inspect the smallest relevant code and tests named in the plan.
5. Compute `shasum -a 256 config/harness.toml` and inspect
   `git diff -- config/harness.toml`.
6. Run the baseline:

   ```sh
   uv run pytest -q
   npm --prefix web run build
   ```

7. Update `current.md` and `model-owned-workspace.handoff-progress.md` to record:
   - that starting this prompt authorizes implementation;
   - the fresh dirty-tree inventory;
   - exact baseline test/build evidence;
   - the Harness hash;
   - the next block.
8. Use the task plan tracker. Only one plan item can be in progress.

If the control-plane files or repository truth materially contradict the
checkpoint, do not guess. Update the progress file with evidence and ask for
user direction.

Preserve all pre-existing user changes. In particular, do not edit or discard:

- `plugins/librarian/`;
- `librarian.handoff-plan.md`;
- `librarian.handoff-progress.md`;
- `librarian.handoff-prompt.md`.

Do not stage or commit any file.

## Product and architecture rules

Follow these rules throughout:

- The candidate is a removable harness experiment, disabled by default.
- It replaces the ordinary Staged stage chain only when it is the sole stage.
- `build_stages` and `STAGE_REGISTRY` must not be generalized into a workflow
  engine for it.
- All candidate calls use the operator-selected provider, model, and effort.
- The exact frozen `core.md` legal instructions govern the displayed draft.
- Workspace mechanics can explain that the schema renames `answer` to `draft`.
  They cannot hardcode Regulation B rules or a legal checklist.
- The judge remains isolated and non-mutating.
- Use current Memory/search/fetch/source/plugin contracts. Do not change plugin
  protocols or Librarian.
- Preserve every non-empty model draft even when structured parsing or a tool
  operation fails.
- A failed tool or review cannot erase the latest draft.
- Exact pin text comes from the immutable host source/history store, never from
  model-supplied text.
- Keep all active-context selection explicit and traceable.
- Do not add a database, service, daemon, kernel, graph, legal-rule IR,
  deterministic support checker, automatic pin ranking, or workspace editor.

## Exact implementation contract

The complete design and acceptance rules are in
`model-owned-workspace.handoff-plan.md`. The following points are mandatory and
are repeated here so worker prompts are self-contained.

### TOML

Add `workspace_settings` to `HarnessConfig` and parse an optional `[workspace]`
table.

The opt-in values are:

```toml
[workspace]
max_iterations = 8
max_pins = 24
max_pin_chars = 24000
max_pin_slice_chars = 6000
review_on_finish = true
```

Validation must enforce:

- a non-empty `[workspace]` table requires
  `stages = ["builtin:workspace"]`;
- `builtin:workspace` must be the sole stage;
- workspace initially requires lexical Memory, only the built-in lexical
  retriever, no reranker, and the bounded assembler;
- settings have correct positive-integer/Boolean types;
- `max_pin_slice_chars <= max_pin_chars`;
- research transports and source loaders remain existing compatible slots.

Do not edit `config/harness.toml`.

### Pure module

Add `src/altbench/workspace.py` with these names:

```python
WorkspaceSettings
WorkspacePinRequest
WorkspacePin
WorkspaceModelStep
WorkspaceState
WorkspaceMutation
parse_workspace_settings
workspace_schema
parse_workspace_output
build_workspace_messages
update_draft
apply_pin_operations
start_workspace_turn
workspace_snapshot
```

The serial core worker may make one small signature correction before it freezes
the API. Record the exact accepted signatures in the progress file. Wave 1 must
not change them.

Promote the existing Memory history formatter to a shared public
`history_text(run_state)` helper. Lexical Memory and workspace history pins must
use the identical offset space.

Pins contain deterministic IDs, source/history identity, offsets, exact text,
provenance, and model-written label/reason. Duplicate pins are idempotent.
Reject bad offsets, empty or unknown ranges, per-pin overflow, total-character
overflow, and pin-count overflow. Never evict another pin automatically.

Normal output fields are full `draft`, Memory operations, search queries, fetch
IDs, pin operations, and `finish`. Review output fields are only `draft` and
`finish`.

Non-empty non-JSON output becomes the exact draft and records a parse error. An
empty or malformed draft field never erases stored work.

### Prompt contents

Normal calls receive:

- exact core instructions;
- the starting question and current user turn;
- complete current draft;
- exact pins with provenance;
- compact lexical catalog;
- only results/errors created after the prior workspace call.

Do not include accumulated stage notes or all old host observations.

Review receives core instructions, current turn, complete draft, and exact pins.
It has no tools and edits the same draft.

### Runtime

Branch `ExperimentHarness._run_staged` to `_run_workspace` only for the exact
workspace condition. Ordinary stages must retain existing behavior.

Each workspace turn must:

1. preserve state across calls and follow-ups;
2. record every selected-model call through the existing observed-model trace;
3. save every non-empty draft revision immediately;
4. apply exact pin changes;
5. execute existing Memory/search/fetch operations;
6. carry only the newest results into the next call;
7. respect iteration, no-progress, cancellation, and emergency-timeout bounds;
8. run at most one tool-free same-model review after a valid finish;
9. publish the latest draft;
10. use and trace the existing best-effort Answer fallback only when no draft
    exists.

The first finish request without a draft is nonfatal no-progress work.

### Trace and UI

Record workspace started, step, draft update, pin add/remove/rejection, finish,
review, and publication events. The existing `model_call` event remains the
exact call record.

Write `workspace-state-staged-turn-<N>.json` after each Staged turn. Keep the
normal `answer-staged-turn-<N>.md` artifact.

Freeze workspace settings in API condition, starting snapshot, run-started event,
and Run History configuration/setup identity.

The browser must show Workspace for the Staged flow and stage notes as not used.
Run History must compare individual workspace settings. Do not add a new
workspace management screen.

## Multi-agent schedule and ownership

Use at most three implementation workers at one time. Because the runtime has
four total slots including the coordinator, Wave 1 has only two workers.

Workers can read any relevant file. They can write only their assigned paths.
The coordinator alone writes handoff and control-plane files.

### Block 0 — serial Terra Medium core worker

Spawn task name `terra_workspace_core` with:

- model `gpt-5.6-terra`;
- reasoning effort `medium`;
- enough recent context to include the user route requirement and this contract;
- no permission to spawn agents.

Exclusive write scope for the whole checkpoint:

- `src/altbench/workspace.py`;
- `src/altbench/memory.py`;
- `tests/test_workspace.py`.

Its worker prompt must require:

1. read `AGENTS.md`, control-plane files, and the full handoff plan/progress;
2. inspect `contracts.py`, `memory.py`, `stages.py`, and relevant tests;
3. write focused fail-first tests before runtime behavior;
4. run the focused tests and report the expected failure;
5. implement only the pure workspace contract and shared history formatter;
6. run focused tests to green;
7. run `git diff --check` for owned files;
8. report exact public signatures, changed files, tests, and risks;
9. do not edit the progress file, application integration, Harness, prompts,
   plugins, frontend, or control plane.

Wait for this worker to complete. Inspect its diff and evidence. Run its focused
tests yourself. Record the frozen API in the progress file. Do not start Wave 1
until Block 0 passes.

### Wave 1 — two parallel Terra Medium workers

Spawn both after Block 0 acceptance.

#### `terra_workspace_runtime`

Route: `gpt-5.6-terra`, Medium.

Exclusive writes:

- `src/altbench/harness.py`;
- `src/altbench/api.py`;
- `tests/test_workspace_flow.py`;
- `tests/test_run_provenance.py`;
- `tests/test_research_selection.py` only for narrow workspace configuration
  validation when that file is the existing authoritative location.

Require this worker to implement TOML validation, exact workspace branching,
lifecycle, fallback, trace/artifacts, frozen API condition, and snapshot behavior
against the frozen core API. It must write integration regressions first. It may
not change core module signatures, Memory, History, frontend, README, prompts,
Harness default, plugins, or control-plane files.

#### `terra_workspace_observability`

Route: `gpt-5.6-terra`, Medium.

Exclusive writes:

- `src/altbench/history.py`;
- `web/src/App.tsx`;
- `web/src/types.ts`;
- `tests/test_run_history.py`;
- `README.md`.

Require this worker to project readable workspace settings, include them in
setup identity, compare each field, keep historical data graceful, make flow and
stage-note labels accurate, type the API condition, document the disabled
candidate, and run focused History tests plus the web build. It may not edit API,
Harness, workspace core, prompts, default TOML, plugins, or control-plane files.

Pass both workers the frozen Block 0 signatures and each other's task names.
Tell them not to resolve cross-owner problems by editing another owner's file.

Wait for both workers. Read their final reports. Inspect the combined diff and
run the focused checks yourself.

## Coordinator combined verification

After Wave 1, run:

```sh
uv run pytest -q tests/test_workspace.py tests/test_workspace_flow.py
uv run pytest -q tests/test_run_provenance.py tests/test_run_history.py
uv run pytest -q
uv run python -m compileall -q src
npm --prefix web run build
git diff --check
shasum -a 256 config/harness.toml
git diff -- config/harness.toml
git status --short
```

Inspect at least one fake integration trace and workspace state artifact. Confirm
that the final review schema has only `draft` and `finish`; all candidate calls
use the selected Staged model; Raw has no workspace data; exact pin text equals
the host slice; and an error path preserves the draft.

Update the progress file with exact evidence before review.

Do not repair application code yourself. Route defects to the correct Terra
owner.

## Combined Sol High read-only review

After the combined automated checks, spawn `sol_workspace_reviewer` with:

- model `gpt-5.6-sol`;
- reasoning effort `high`;
- read-only instructions;
- no permission to spawn agents;
- the full plan, progress file, combined diff, verification evidence, and the
  canonical Terra task names.

The reviewer must not use `apply_patch`, formatters that write files, or any
state-changing command.

It must inspect:

- plan compliance and unnecessary scope;
- workspace-only stage exclusivity;
- legal-policy versus execution-mechanics boundary;
- same-model/no-hidden-intelligence behavior;
- exact draft persistence and follow-up persistence;
- exact source/history pin resolution and provenance;
- parse, bounds, duplicate, and unpin behavior;
- prompt context, especially absence of old notes/observations;
- review schema and exactly-once review behavior;
- timeout, cancellation, no-progress, tool failure, malformed output, and
  no-draft fallback behavior;
- trace/artifact completeness and redaction;
- frozen condition, History identity, and UI truth;
- Raw isolation and ordinary-flow regressions;
- default-Harness byte preservation;
- test quality, including lazy tests that only assert event names.

Every finding must include severity, file and line, failure mode, exact required
fix, owner, and missing test/evidence. The reviewer must send its findings to the
coordinator. If collaboration messaging permits, it must also send each finding
directly to the named Terra owner. It remains read-only.

## Correction protocol

For each finding:

1. Verify it against code and evidence.
2. Route it to the original owner:
   - core/pin/prompt/parser/Memory -> `terra_workspace_core`;
   - Harness/API/runtime/provenance -> `terra_workspace_runtime`;
   - History/UI/docs -> `terra_workspace_observability`.
3. Use `followup_task` on that same Terra Medium agent.
4. Require a failing regression or concrete reproduction before the fix when
   practical.
5. Require focused pass evidence after the fix.
6. Run combined checks again.

Do not let one Terra worker edit another worker's files. If a finding crosses
owners, split it into explicit sub-fixes and sequence them by dependency.

Run a Sol High read-only re-review for any critical/high fix or material contract
change. A low editorial correction does not need re-review.

No unresolved critical/high finding can pass the checkpoint.

## Literal browser acceptance

After automated checks and review corrections, use the
`browser:control-in-app-browser` skill. Start or reuse the loopback app from this
same workspace. Restart only when needed to load backend/frontend code.

Use:

- `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`;
- the starter Regulation B question;
- both starter CFPB sources;
- unsaved Harness TOML with:

```toml
stages = ["builtin:workspace"]
carry_stage_notes = true

[workspace]
max_iterations = 8
max_pins = 24
max_pin_chars = 24000
max_pin_slice_chars = 6000
review_on_finish = true

[memory]
strategy = "lexical_tools"
slice_chars = 6000
retrievers = ["builtin:lexical"]
assembler = "builtin:bounded"
max_context_chars = 18000

[research]
transports = []
mode = "fallback"
selection = "first_fetchable"
max_queries_per_turn = 6
max_results_per_transport = 5
max_fetches_per_query = 3
max_no_progress_iterations = 2
max_iterations_per_stage = 3
emergency_timeout_seconds = 600

[sources]
loaders = ["builtin:url", "builtin:text"]
```

Do not save this TOML. Do not click **Evaluate**.

Run the paired comparison. Wait for both answers. If Staged does not add an exact
pin, send one ordinary broadcast follow-up:

`Re-check the exact source support for each material rule you rely on, pin the passages you use, and revise the response.`

Use at most that one follow-up for technical acceptance.

Inspect the browser and files. Record:

- run ID and turn;
- exact frozen model and workspace settings;
- Raw/Staged answer status and call/resource counts;
- all workspace step, pin, finish, review, and publication events;
- exact review schema;
- workspace state artifact path and contents;
- equality of published draft, displayed Staged answer, and answer artifact;
- whether any fallback occurred;
- browser console errors;
- Harness hash and diff after the run.

Acceptance requires:

- non-empty Raw and Staged answers;
- Raw one call and no workspace event;
- Staged uses only the selected model;
- at least one exact model-requested pin resolved by the host;
- one valid finish and at most one tool-free review;
- final answer equals the stored draft;
- no hidden candidate or judge call;
- accurate Workspace and stage-note UI labels;
- unchanged checked-in Harness bytes.

If the live provider returns no answer or rate limits, record it as an environment
failure. Do not weaken automated acceptance or silently use another provider.

## Control-plane closeout

After technical acceptance:

1. Update `model-owned-workspace.handoff-progress.md` after every completed block
   and with final evidence.
2. Update `current.md` with the implemented behavior, evidence, limits, blockers,
   and one next action.
3. Update `contextmap.md` with the authoritative workspace paths and selective
   reading guidance.
4. Append to `decisions.md` only when the checkpoint is accepted, when a durable
   choice was corrected/superseded, or when a failed approach must not be
   repeated.
5. Verify that all four control-plane files agree.

The next action must be to request separate user authorization for the
preregistered three matched control/workspace pairs. Do not start that study in
this prompt.

## Blocker policy

- Ask only when a missing choice would materially change the result or requires
  new authority.
- Do not ask about implementation details already fixed by the plan.
- If the required agent route is unavailable, stop immediately. Do not
  substitute.
- If two distinct attempts fail on the same environment, dependency, or
  compilation blocker, record both attempts in `decisions.md`, mark the blocker
  in `current.md` and the progress file, and ask for direction.
- If evidence weakens the workspace hypothesis or requires a legal compiler,
  multi-model candidate, generalized workflow engine, or default enablement,
  stop affected work and propose a revised plan.

## Final verification and report

Before answering the user, re-read `senior-mindset` and self-review the complete
diff and evidence.

Work through the progress steps in order. After every block, run its verification
and update the progress file immediately. Follow the blocker policy. If a named
file, symbol, signature, or repository assumption differs materially from this
prompt, stop and report the evidence instead of adapting around the conflict.

Your final report must put the result first and include:

- whether the candidate is technically accepted;
- what the model now controls and what the host preserves;
- exact files changed and any planned file not changed;
- Terra Medium agent assignments and outputs;
- every Sol High finding, owner, correction, and re-review result;
- fail-first, focused, full-suite, compile, build, and whitespace evidence;
- literal browser run ID and observed workspace events/artifacts;
- call/token/latency evidence available from the live run;
- default Harness SHA-256 before and after;
- any fallback, error, or test that should not count;
- remaining risk and the one next action;
- a clear statement that the workspace remains experimental, disabled by
  default, and unpromoted.

Do not claim the workspace improves legal quality from technical acceptance.
That claim requires the separately authorized matched study and lawyer review.
