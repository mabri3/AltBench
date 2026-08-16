# Model-Owned Workspace Candidate — Implementation Plan

Status: proposed; implementation is not yet authorized

Last verified: `2026-08-15`

## 1. Result to Build

Build one disabled-by-default Staged candidate named `builtin:workspace`.

The selected candidate model will own all legal judgment. It will decide what to
search, what exact evidence to keep, how to revise the current response, and when
the response is ready. The host will preserve the model's choices without trying
to identify legal rules itself.

The candidate replaces the ordinary Analyze -> Research -> Answer telephone
chain for one experimental condition. It does not change Raw.

The exact operator payoff is:

1. Select `stages = ["builtin:workspace"]` in unsaved Harness TOML.
2. Start the same Raw-versus-Staged comparison used today.
3. Watch Staged research and revise one persistent draft.
4. Inspect exact source or conversation slices that the model pinned.
5. Receive the final reviewed version of that same draft.
6. If the loop stops early, receive the latest non-empty draft instead of losing
   the work.

This is a bounded harness experiment. It is not a new product architecture and
it is not a default behavior.

### Simple explanation

The current flow is like three people passing a message down a line. Details can
fall out at each handoff.

The workspace is like one person using a desk. The person keeps one paper draft
and clips exact source passages beside it. The app keeps the paper and clips
safe. The app does not decide what the law means.

## 2. Why This Candidate Is the Next Test

The repaired 15-run experiment found two separate losses:

- Some controlling text never reached the Staged final Answer input. For
  example, the 60-day request window reached only 5 of 15 Staged Answer inputs.
- Some rules reached every Staged Answer input but disappeared from the output.
  The 90-day rule reached 15 of 15 inputs but only 7 answers. The right to
  request reasons reached 15 inputs but only 6 answers.

Raw received the complete source packet in one final call. Staged received a
variable reconstruction made from stage notes, selected slices, and plugin
context. Staged answers were also much shorter on average.

This candidate tests a different harness shape:

- do not ask one stage to summarize for another stage;
- keep one full draft across model calls;
- let the model mark exact evidence for continued use;
- review the same draft once before publishing it;
- keep all legal selection and writing decisions with the selected model.

The hypothesis is not “more host logic makes law safer.” The hypothesis is
“lossless host state lets the model use its tools without forgetting its own
work.”

## 3. Hypothesis and Decision Rule

### Hypothesis

For the same weak model, matter, sources, prompts, and research availability, a
persistent model-owned draft plus exact model-selected pins will improve legal
coverage and final-answer fidelity enough to justify its extra calls and tokens.

### Technical success

The checkpoint is technically accepted when all of these statements are true:

- `builtin:workspace` is valid only as the sole configured flow stage.
- It is disabled in the checked-in `config/harness.toml`.
- Normal workspace calls use the run's selected provider, model, and effort.
- The model can request existing Memory list/search/read work and existing
  search/fetch work.
- The model can pin and unpin exact source or conversation slices by ID and
  offset.
- The host resolves pin text from the immutable source/history store. It never
  accepts model-supplied evidence text as canonical.
- The full current draft and all exact pins persist across workspace calls.
- Only new tool results from the prior iteration enter the next active prompt.
  Old tool observations and stage notes do not accumulate in workspace prompts.
- The first finish request triggers at most one same-model final review when
  `review_on_finish = true`.
- The review call can edit the same draft but has no research, Memory, fetch, or
  pin fields.
- A timeout, cancellation, tool failure, parse failure, or review failure cannot
  erase the latest non-empty draft.
- If no workspace draft exists, the current same-model best-effort Answer path
  remains available and is clearly traced as a fallback.
- Exact settings, calls, drafts, pins, errors, finish reason, and final state are
  present in the append-only run record.
- Raw remains one isolated model-only answer call.

### Quality promotion rule

Technical acceptance does not promote the candidate.

After separate approval for model and judge calls, run three alternating matched
control/workspace pairs. Compare each Staged result against its same-run Raw
sentinel, then compare the Staged-minus-Raw deltas inside each pair.

Advance the candidate to a second-matter test only when:

- workspace wins at least two of three paired deltas;
- its mean paired delta is at least `+5` quality points;
- it has no repeated material legal-accuracy or coverage regression;
- all included workspace runs use the workspace path without a fallback answer;
- its call, token, latency, pin, and maintenance cost is reported plainly.

Do not default-enable it after this small study. A lawyer must review the answers
and a second matter or follow-up must test facts and rules that were not designed
into the Regulation B example.

Park or revise the candidate when it does not meet the rule. A negative result is
a valid outcome.

## 4. Exact Candidate Boundary

### The model controls

- research queries;
- result selection when `model_selected` is configured;
- Memory list/search/read requests;
- exact source/history ranges to pin;
- pin labels and reasons, which remain model inference;
- the complete current draft;
- when to request finish;
- corrections made during the one final review.

### The host controls only mechanics

- immutable source and conversation storage;
- exact offset resolution and source provenance;
- deterministic pin IDs;
- pin count and character limits;
- existing search, fetch, and Memory execution;
- loop, cancellation, and emergency-timeout boundaries;
- same-model routing;
- append-only trace events and artifacts;
- publication of the latest stored draft.

### The host must not do

- identify legal rules;
- decide which authority is controlling;
- auto-pin evidence;
- score or rank pins by legal importance;
- create a claim graph, legal-rule IR, checklist, or support-closure gate;
- decide that research is complete;
- rewrite the model's draft;
- call a stronger or hidden helper model;
- send judge findings into the candidate history;
- convert a missing citation or unsupported proposition into a no-answer state.

## 5. TOML Contract

The opt-in example is:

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

Validation rules:

- A `[workspace]` table is optional.
- If `builtin:workspace` is absent, a non-empty `[workspace]` table is rejected
  so stale settings cannot look active.
- If `builtin:workspace` is present, it must be the only item in `stages`.
- Workspace initially requires `memory.strategy = "lexical_tools"`,
  `retrievers = ["builtin:lexical"]`, no reranker, and the existing bounded
  assembler. This isolates the workspace mechanism from automatic retrieval and
  reranking plugins.
- Research-transport and source-loader plugins remain compatible through their
  existing slots. The workspace implementation must not change their protocols.
- Each integer above must be a positive integer, not a Boolean.
- `max_pin_slice_chars` must not exceed `max_pin_chars`.
- `review_on_finish` must be a Boolean.
- Validation errors must name the field and the required correction in plain
  language.

`carry_stage_notes` remains part of the frozen run condition for backward
compatibility, but workspace does not generate or consume stage notes. The UI
must label it as not used for a workspace run instead of implying that notes were
carried.

The checked-in Harness must keep its current bytes and SHA-256:

`c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`

## 6. Core Python Contract

Add `src/altbench/workspace.py`. Keep workspace-only types out of the shared
`contracts.py` file.

The module must expose these stable names before harness integration begins:

```python
@dataclass(frozen=True)
class WorkspaceSettings:
    max_iterations: int = 8
    max_pins: int = 24
    max_pin_chars: int = 24_000
    max_pin_slice_chars: int = 6_000
    review_on_finish: bool = True

@dataclass(frozen=True)
class WorkspacePinRequest: ...

@dataclass(frozen=True)
class WorkspacePin: ...

@dataclass(frozen=True)
class WorkspaceModelStep: ...

@dataclass
class WorkspaceState: ...

@dataclass(frozen=True)
class WorkspaceMutation: ...

def parse_workspace_settings(value: Mapping[str, Any]) -> WorkspaceSettings: ...
def workspace_schema(*, memory_enabled: bool, search_enabled: bool,
                     fetch_enabled: bool, review: bool = False) -> dict[str, Any]: ...
def parse_workspace_output(text: str, *, memory_enabled: bool,
                           search_enabled: bool, fetch_enabled: bool,
                           review: bool = False) -> WorkspaceModelStep: ...
def build_workspace_messages(*, core_prompt: str, run_state: RunState,
                             memory_view: MemoryView, state: WorkspaceState,
                             review: bool = False) -> list[dict[str, str]]: ...
def update_draft(state: WorkspaceState, candidate: str | None) -> bool: ...
def apply_pin_operations(state: WorkspaceState,
                         operations: Sequence[WorkspacePinRequest],
                         run_state: RunState,
                         settings: WorkspaceSettings) -> WorkspaceMutation: ...
def start_workspace_turn(state: WorkspaceState) -> None: ...
def workspace_snapshot(state: WorkspaceState,
                       settings: WorkspaceSettings, *, turn: int) -> dict[str, Any]: ...
```

Small signature corrections are allowed during the serial contract block only.
After that block passes, the API is frozen for the parallel workers. Record any
necessary correction in the progress file before Wave 1 starts.

### State fields

`WorkspaceState` must retain at least:

- `draft: str`;
- `pins: dict[str, WorkspacePin]` in insertion order;
- `revision: int`;
- `finish_requested: bool`;
- `review_completed: bool`;
- `latest_results: list[str]`.

`start_workspace_turn` resets only turn-local finish, review, and latest-result
state. It keeps the draft, pins, and revision for broadcast follow-ups.

### Pin fields

Each `WorkspacePin` must retain:

- `pin_id`;
- `source_id`;
- `start` and exclusive `end` offsets;
- exact immutable text;
- source name, origin, final URL, and source SHA-256 when available;
- model-written label and reason, plainly marked as model-written metadata.

`source_id = "__history__"` refers to the append-only formatted conversation.
Promote the existing private history formatter in `memory.py` to one shared
`history_text(run_state)` helper so lexical reads and workspace pins use the same
offset space.

Pin IDs must be deterministic from the source identity, offsets, and exact-text
hash. Duplicate pins are idempotent. The host rejects unknown sources, negative
offsets, empty/out-of-range slices, overlong slices, and total-limit overflow.
It never evicts another pin to guess precedence.

Unpin requires an existing `pin_id`. A missing ID produces a traced, nonfatal
error.

### Model output

Normal workspace calls expose:

```json
{
  "draft": "full current chat response",
  "memory_operations": [],
  "search_queries": [],
  "fetch_result_ids": [],
  "pin_operations": [],
  "finish": false
}
```

Pin operations are either:

```json
{"action":"pin","source_id":"source-1","start":100,"length":900,
 "label":"model label","reason":"model reason"}
```

or:

```json
{"action":"unpin","pin_id":"pin-0123456789abcdef"}
```

The review schema exposes only `draft` and `finish`. It must not expose Memory,
search, fetch, or pin operations.

If a normal or review call returns non-empty text that is not a JSON object,
treat the exact returned text as a draft update and record the parse problem.
This preserves usable provider output. An empty or malformed field must not erase
an existing draft.

### Prompt assembly

Every normal workspace call receives:

- the exact frozen `core.md` instructions;
- a short, code-owned explanation that the schema calls the persistent answer
  field `draft` instead of `answer`;
- the starting question and current user turn;
- the complete current draft;
- all current exact pins with provenance;
- the compact lexical source/history catalog;
- only the tool and pin results produced after the preceding workspace call.

Do not include `run_state.stage_notes` or the complete accumulated
`run_state.observations` list. Existing operations may continue writing the
lossless observations and trace. Workspace prompt assembly selects only the new
results captured for the last iteration.

The mechanics prompt may tell the model to pin exact support for material claims.
It must not name Regulation B rules, legal elements, required issues, or an
official-source-only policy.

The one final review receives the same core legal instructions, current user
turn, complete current draft, and all exact pins. It receives no catalog or tool
fields. It edits the same draft; it does not create a separate critique artifact
or hidden answer.

## 7. Runtime Lifecycle

`ExperimentHarness._run_staged` branches to a new narrow
`_run_workspace(...)` method when the frozen stages equal
`("builtin:workspace",)`.

The ordinary stage runner remains unchanged for every other configuration.
`build_stages` and `STAGE_REGISTRY` must not pretend workspace is an ordinary
prompt stage.

For each turn:

1. Reuse or create `WorkspaceState` in the Staged `RunState.metadata`.
2. Reset only turn-local workspace flags.
3. Prepare the lexical catalog.
4. Call the selected Staged model with the normal workspace schema.
5. Record the exact model call through `_ObservedModel` and `_record_model_call`.
6. Preserve any non-empty full draft update immediately.
7. Apply pin/unpin requests mechanically.
8. Execute valid Memory, fetch, and search requests through existing harness
   methods.
9. Capture only the newly produced results and errors for the next call.
10. Continue until the model requests finish, the workspace iteration limit is
    reached, cancellation is requested, or the emergency timeout occurs.
11. On the first valid finish request with a non-empty draft, run exactly one
    tool-free same-model review when enabled.
12. Publish the latest non-empty stored draft through the existing answer and
    history path.
13. If no draft exists, call the existing same-model best-effort Answer fallback
    and mark the path plainly.

`max_no_progress_iterations` remains applicable. A call with no draft change,
no accepted pin change, no new Memory/search/fetch result, and no finish request
is no progress. Stop after the configured consecutive limit and publish the
latest draft.

A finish request with no draft is rejected as nonfatal no-progress work.

Cancellation and timeout rules:

- If a draft exists, publish it without another model call.
- If no draft exists, use the existing best-effort Answer fallback.
- Never discard a draft because review or a tool failed.

Follow-ups keep the prior draft and pins. The current broadcast user message is
added to each isolated arm exactly as it is today. Raw never receives workspace
state or discoveries.

## 8. Trace, Artifacts, and Visible Condition

Add clear workspace events. Use these names unless repository evidence requires
one small correction:

- `workspace_started`;
- `workspace_step`;
- `workspace_draft_updated`;
- `workspace_pin_added`;
- `workspace_pin_removed`;
- `workspace_pin_rejected`;
- `workspace_finish_requested`;
- `workspace_review_started`;
- `workspace_review_finished` or `workspace_review_error`;
- `workspace_published`.

The existing `model_call` event remains authoritative for exact prompts, schema,
raw output, provider/model/effort, metrics, finish reason, and diagnostics.

Write `workspace-state-staged-turn-<N>.json` at the end of each Staged turn. It
must contain settings, revision, draft, exact pins with provenance, finish/review
state, publication reason, and errors. Do not write credentials or provider
secrets.

The normal `answer-staged-turn-<N>.md` artifact remains the displayed answer.

Freeze `[workspace]` settings into:

- `_frozen_condition` and the API response;
- `starting-snapshot.json`;
- `run_started`;
- Run History's readable `configuration.workspace` field and setup identity.

The browser must:

- show `Workspace` instead of the hardcoded `Analyze · Research · Answer` Staged
  subtitle for this condition;
- show the active workspace settings in the frozen run strip or exact condition;
- show stage notes as `not used` for workspace;
- compare individual workspace settings in Run History;
- keep the trace as the minimal diagnostics surface.

Do not build a workspace editor, pin manager, timeline, approval UI, or automatic
quality warning.

## 9. Exact File Scope

Expected application changes:

- `src/altbench/workspace.py` — new pure workspace state, schema, parse, prompt,
  and pin mechanics.
- `src/altbench/memory.py` — expose one shared append-only conversation formatter.
- `src/altbench/harness.py` — TOML settings and narrow workspace lifecycle.
- `src/altbench/api.py` — validation, frozen condition, snapshot, and artifact
  integration.
- `src/altbench/history.py` — readable frozen workspace settings.
- `web/src/App.tsx` — accurate flow labels and settings display.
- `web/src/types.ts` — typed frozen workspace condition.
- `tests/test_workspace.py` — focused pure-contract regressions.
- `tests/test_workspace_flow.py` — full fake-model lifecycle and degradation
  regressions.
- `tests/test_run_provenance.py` — frozen workspace condition regression.
- `tests/test_run_history.py` — workspace setting projection/comparison regression.
- `README.md` — disabled candidate example and test status.

Coordinator-only planning/state files:

- `model-owned-workspace.handoff-plan.md`;
- `model-owned-workspace.handoff-progress.md`;
- `model-owned-workspace.handoff-prompt.md`;
- `current.md`;
- `contextmap.md`;
- `decisions.md` only after an accepted implementation milestone or durable
  correction.

Do not change:

- `config/harness.toml` bytes;
- any file in `prompts/`;
- `src/altbench/contracts.py` unless the serial contract block proves the
  workspace-only module cannot use an existing type;
- plugin manifests, protocols, or plugin code;
- `plugins/librarian/` or any Librarian handoff file;
- judge prompt, rubric, or candidate/judge isolation;
- provider adapters or selected candidate model routing.

## 10. Tests to Write First

### Pure workspace contract

Write failing tests before `workspace.py` behavior. They must cover:

- positive settings and plain invalid-field errors;
- normal schema fields versus the tool-free review schema;
- valid structured output and non-JSON usable-text preservation;
- invalid operations reported without losing a draft;
- exact source pin resolution and provenance;
- exact `__history__` pin offsets shared with lexical Memory;
- deterministic duplicate pins;
- unpin behavior;
- per-pin, total-character, and pin-count rejection;
- persistent draft revision;
- prompt contents and omission of old stage notes/observations;
- turn reset that preserves draft and pins.

### Runtime integration

Use scripted fake models. At minimum prove:

1. Raw calls once. Workspace reads source text, revises a draft, pins an exact
   slice, requests finish, receives one tool-free same-model review, publishes
   the reviewed stored draft, and writes exact events/artifacts.
2. A follow-up reuses the prior draft and pins but preserves Raw/Staged history
   isolation.
3. Cancellation, timeout, search failure, malformed output, and review failure
   preserve the latest non-empty draft.
4. No-draft failure uses the existing best-effort fallback and traces it so the
   run can be excluded from the causal study.
5. Ordinary Analyze -> Research -> Answer tests remain unchanged and pass.

### Provenance and UI

Prove:

- saved editor changes after run start do not mutate the frozen workspace
  condition;
- History projects and compares each workspace setting;
- historical runs without workspace data display unknown or absent data without
  failure;
- the production TypeScript build accepts the new condition shape;
- the run strip and arm subtitle are accurate.

## 11. Multi-Agent Execution Plan

Use the shared working tree. No worker creates a branch, worktree, commit, push,
or pull request. No worker spawns another agent.

Required routes:

- every implementation and correction worker:
  `gpt-5.6-terra`, reasoning effort `medium`;
- independent reviewer: `gpt-5.6-sol`, reasoning effort `high`;
- reviewer is read-only and must not edit any file.

Do not use OpenCode Zen. Do not silently substitute any model or effort. Stop and
report the unavailable route if one is not callable.

### Block 0 — serial contract and fail-first proof

Worker: `terra_workspace_core` (`gpt-5.6-terra`, Medium)

Exclusive write ownership for the full checkpoint:

- `src/altbench/workspace.py`;
- `src/altbench/memory.py`;
- `tests/test_workspace.py`.

This worker must:

1. write the focused tests first;
2. run them and record the expected failure;
3. implement the pure contract;
4. run focused tests to green;
5. report the frozen public API and evidence.

Do not start Wave 1 until this contract passes.

### Wave 1 — two parallel Terra Medium workers

Worker: `terra_workspace_runtime` (`gpt-5.6-terra`, Medium)

Exclusive writes:

- `src/altbench/harness.py`;
- `src/altbench/api.py`;
- `tests/test_workspace_flow.py`;
- `tests/test_research_selection.py` only if a narrow configuration regression
  belongs there;
- `tests/test_run_provenance.py`.

Worker: `terra_workspace_observability` (`gpt-5.6-terra`, Medium)

Exclusive writes:

- `src/altbench/history.py`;
- `web/src/App.tsx`;
- `web/src/types.ts`;
- `tests/test_run_history.py`;
- `README.md`.

Both workers must code against the accepted Block 0 API. They may read each
other's files but may not edit outside their lists. The coordinator resolves any
contract dispute before either worker changes ownership.

### Wave 2 — combined checks

The coordinator runs focused tests, full tests, build, compile, whitespace,
default-Harness hash, and changed-path checks. The coordinator does not repair
application code.

### Wave 3 — one combined Sol High review

Worker: `sol_workspace_reviewer` (`gpt-5.6-sol`, High)

The reviewer is read-only. It reviews the complete combined diff and evidence
against this plan. It must inspect architecture, state persistence, exact pin
provenance, prompt contents, graceful degradation, trace completeness, Raw
isolation, configuration truth, default-disabled status, and test strength.

Each finding must contain:

- severity (`critical`, `high`, `medium`, or `low`);
- exact file and line;
- concrete failure mode;
- required correction;
- original owner (`core`, `runtime`, or `observability`);
- missing test or verification evidence.

The reviewer must send findings to the coordinator and, when the collaboration
tool permits, directly to the named Terra owner. It must not edit a file.

### Wave 4 — correction and re-review

The coordinator sends each finding to the original Terra Medium owner. Each
owner changes only its existing file list and returns fail-then-pass proof.

Run Sol High re-review only for material corrections or when a critical/high
finding affected the contract. Low editorial findings do not require another
review turn.

## 12. Verification

### Automated

Run:

```sh
uv run pytest -q tests/test_workspace.py tests/test_workspace_flow.py
uv run pytest -q tests/test_run_provenance.py tests/test_run_history.py
uv run pytest -q
uv run python -m compileall -q src
npm --prefix web run build
git diff --check
```

Also prove:

```sh
shasum -a 256 config/harness.toml
git diff -- config/harness.toml
git status --short
```

The Harness hash must remain the value recorded above and its diff must be empty.

### Literal browser acceptance

Use the in-app browser and the current weak baseline:

`neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`

Use unsaved workspace TOML in the Harness editor. Do not save it to the checked-
in file. Use the Regulation B starter and the two starting CFPB sources. Do not
click **Evaluate** during technical acceptance.

Required observations:

- Raw and Staged both return non-empty answers.
- Raw makes one call and has no workspace event.
- Staged records normal workspace calls and no hidden model.
- At least one exact pin is added. If the initial turn makes no pin, send one
  ordinary broadcast follow-up asking both arms to re-check exact source support
  and revise. Do not add a host rule.
- A finish request and one tool-free review are recorded.
- The final Staged answer equals the stored published draft.
- `workspace-state-staged-turn-<N>.json` and the normal answer artifact exist.
- The run strip says Workspace and does not claim stage notes were carried.
- The browser console has no new error.
- The checked-in Harness hash is unchanged after the run.

One live candidate run is part of technical acceptance. Automated judging and
the six-run comparative study are not authorized by this implementation prompt.

## 13. Preregistered Follow-On Experiment

After the user separately authorizes candidate and judge calls:

1. Freeze the same question, exact source texts and hashes, prompt hashes,
   provider/model/effort, research transports, selection mode, and plugin set.
2. Use no retrieval/reranking/refinement plugins for the first comparison.
3. Control Staged flow: Analyze -> Research -> Answer with lexical Memory.
4. Candidate Staged flow: Workspace with the settings above.
5. Run three pairs in a predeclared alternating order. Do not run the six model
   requests concurrently; the prior five-way batch produced HTTP 429 failures.
6. Evaluate each completed run only after both displayed answers freeze.
7. Exclude only a wrong frozen condition, provider no-answer/rate-limit failure,
   missing workspace artifact, workspace fallback answer, or judge failure.
   Tool and research diagnostics do not exclude a run when the workspace path
   produces a final draft.
8. Report every score profile, Staged-minus-Raw delta, calls, tokens, latency,
   cost, iterations, revisions, pin count, pinned characters, errors, and
   exclusion reason.
9. Apply the promotion rule in Section 3 without changing it after seeing scores.
10. If promising, send one matched follow-up that adds a material fact found
    only in conversation. This tests whether the model can preserve an unknown
    future fact without a host-coded rule.

Do not claim statistical significance from three pairs.

## 14. Explicitly Parked Scope

- multiple named drafts;
- a claim graph, legal-rule IR, authority hierarchy, or deterministic checklist;
- automatic pin creation, ranking, eviction, or contradiction detection;
- embeddings, semantic retrieval, or reranking inside the first workspace test;
- automatic critique agents or a stronger reviewer model inside AltBench;
- a workspace editor or pin-management UI;
- arbitrary workflow graphs or a generalized agent runtime;
- remote services, database state, daemon, kernel, or Python execution tool;
- multi-user matters, permissions, deployment, or governance;
- refinement-plugin composition in the first comparison;
- default enablement or promotion based only on automated judging.

## 15. Completion Report

The one-shot execution must report:

- exact files changed and preserved;
- fail-first and final test evidence;
- the accepted Block 0 API;
- Terra worker assignments and corrections;
- every Sol High finding and its resolution;
- full verification outputs;
- literal browser run ID and exact observed events/artifacts;
- default-Harness hash before and after;
- whether any fallback path was used;
- remaining risks and the next one concrete action;
- a clear statement that the candidate remains experimental, disabled, and
  unpromoted.

Do not commit, push, deploy, or start the six-run judged study without separate
user direction.
