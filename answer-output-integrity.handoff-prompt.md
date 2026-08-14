# Paste-Ready Prompt — Repair Answer Output and Make Stage Notes Testable

You are one `gpt-5.6-sol` implementation agent running at `medium` effort in `/Users/bharris/Documents/ChatGPT/AltBench`. Implement `answer-output-integrity.handoff-plan.md` completely and sequentially. The user explicitly authorized this separate implementation by requesting this build prompt. Use the `focused-fix` and `senior-mindset` skills if available. Do not spawn subagents, create another task, or substitute a different model or effort level.

## Goal

Repair AltBench's experiment boundary and make intermediate notes a visible ablation:

1. Raw and Staged final Answer calls must expose exactly one candidate-response channel, `answer`; their schemas must not contain or require `notes`.
2. Analyze, Research, and prompt-plugin stages must retain their existing notes protocol.
3. Add one run-frozen Harness TOML boolean, `carry_stage_notes`, that controls whether intermediate notes enter later active context while always preserving those notes in the trace.
4. Preserve exact provider text on every successful `model_call`, including Raw, and retain OpenAI-compatible `finish_reason` and reported usage without retries or repair.
5. Show the frozen note-handoff condition in the existing run strip and prove both conditions in sequential browser runs.

Do not decide note quality in this task. The plan preregisters a later three-pair judged comparison after mechanics are accepted.

## Resume protocol

Read `answer-output-integrity.handoff-progress.md` first. Do not redo a step marked done. Begin at the first pending step.

After EACH successful step, immediately replace only that step's line with `- [x] ... — done; <concise evidence>`. On failure, append `— FAILED: <exact evidence>` and follow the blocker policy. Do not batch progress updates. If a completed step's verification now fails, stop and report rather than repeating or overwriting it.

## Required preflight

1. Read completely, in order:
   - `AGENTS.md`
   - `current.md`
   - `contextmap.md`
   - `answer-output-integrity.handoff-plan.md`
   - the latest relevant entries in `decisions.md`
2. Inspect `git status --short`. The worktree is expected to be heavily dirty with user-owned modified and untracked files. Preserve it exactly. Never reset, clean, stash, revert, or reformat unrelated work.
3. Read before editing:
   - `src/altbench/stages.py`: `_stage_schema`, `PromptStage.run`, `_request`;
   - `src/altbench/harness.py`: `HarnessConfig`, `parse_harness_toml`, `validate_harness_config`, `_ObservedModel`, `_run_staged`, `_best_effort_answer`, `_record_model_call`;
   - `src/altbench/providers.py`: `_RAW_TEXT_KEY`, `_as_text`, `_structured_once`, `PlayMakerModelClient.call`;
   - `src/altbench/api.py`: `_frozen_condition`, run snapshot creation, Harness construction;
   - `config/harness.toml`;
   - `web/src/types.ts` and the frozen run strip in `web/src/App.tsx`;
   - `tests/test_stage_protocol.py`, `tests/test_demo_flow.py`, `tests/test_research_selection.py`, and `tests/test_run_provenance.py`.
4. Run:

   ```sh
   uv run pytest -q tests/test_stage_protocol.py tests/test_demo_flow.py \
     tests/test_research_selection.py tests/test_run_provenance.py
   uv run pytest -q
   npm --prefix web run build
   ```

   At planning time, this focused subset passed with 31 tests, the full suite passed with 44 tests, and Vite built successfully. Record actual current counts; do not assume them.
5. Reproduce the historical defect without modifying the artifacts:

   ```sh
   for run_id in \
     0a1f11b725c24621b601771e4550c00d \
     b931ded9181b410a95a9b88268bb6f95 \
     1cd1399ced6c4d348c65712d74e3f5f9
   do
     printf '%s ' "$run_id"
     jq -r 'select(.type == "stage_output" and .arm == "staged" and .stage == "answer")
       | (.raw_output | fromjson)
       | [(.answer | length), ((.notes // []) | join("\n") | length)] | @tsv' \
       ".altbench/runs/$run_id/events.jsonl"
   done

   jq -r 'select(.type == "model_call" and .stage == "answer")
     | [.arm, .schema.required, (.schema.properties.notes != null), (.raw_output != null)] | @json' \
     .altbench/runs/b931ded9181b410a95a9b88268bb6f95/events.jsonl
   ```

   Expected character pairs are `5544 770`, `562 3334`, and `620 2254`. Existing Answer schemas require notes, and existing `model_call` events lack `raw_output`.
6. Before editing application code, update `current.md` to record the user's explicit authorization, this exact checkpoint, the bounded write scope below, and that implementation is in progress.

## Verified code context

Current `_stage_schema()` always creates and requires:

```python
properties = {
    "answer": {"type": "string"},
    "notes": {"type": "array", "items": {"type": "string"}},
}
required = ["answer", "notes"]
```

`PromptStage.run()` always parses `notes`, including for `self.name == "answer"`. `StageResult.final_answer` receives only `payload["answer"]`; notes are not displayed or judged. Intermediate notes are assigned into `RunState.stage_notes` by the Staged harness and inserted into later requests as `Latest stage notes`.

`_ObservedModel` currently records messages, schema, metrics, and diagnostics but not `result.text`. `_record_model_call()` therefore cannot preserve Raw output.

The `.openai_compatible` branch of `_structured_once()` already makes one direct `_post()` call and preserves message content under `_RAW_TEXT_KEY`, but discards `choices[0].finish_reason` and top-level `usage`. Do not restore PlayMaker's recovery loop.

`HarnessConfig` contains stages plus memory/research/source/plugin settings. Its parser already freezes the submitted Harness text per run. The existing UI run strip displays provider/model/effort, Memory, and research selection. Extend those narrow seams; do not build a new configuration system.

## Step 1 — Fail-first regressions and authorization

Complete the preflight and authorization record. Then add focused tests before production changes:

1. In `tests/test_stage_protocol.py`, add expectations that an Answer schema omits notes while an intermediate schema keeps notes. Add hostile final JSON with a short `answer` and rich `notes`; assert no merge/rewrite, empty `StageResult.notes`, and exact `raw_output` preservation. Move existing note-parsing diagnostics to an intermediate stage where necessary.
2. In `tests/test_research_selection.py`, add a deterministic carried-versus-withheld fixture expectation before the config switch exists.
3. In `tests/test_demo_flow.py`, add the expected exact Raw `model_call.raw_output` and OpenAI-compatible finish/usage assertions before production support exists.
4. In `tests/test_run_provenance.py`, add the expected frozen `carry_stage_notes` condition before production support exists.

Run the narrow new tests against old production code and capture their failures. The failures must be caused by missing requested behavior, not malformed fixtures. Mark Step 1 done only after the evidence is recorded.

## Step 2 — Final Answer has only `answer`

Allowed files:

- `src/altbench/stages.py`
- `tests/test_stage_protocol.py`

Implement the smallest stage-protocol correction:

```python
def _stage_schema(
    *,
    notes_enabled: bool = True,
    memory_operations_enabled: bool = True,
    search_enabled: bool = True,
    fetch_selection_enabled: bool = True,
) -> dict[str, Any]:
```

Requirements:

1. Begin with `answer` only. Add the current constrained `notes` property and required-field entry only when `notes_enabled` is true.
2. Preserve the current relative ordering and behavior of search, memory, fetch, and `additionalProperties: false`.
3. In `PromptStage.run()` derive exactly:

   ```python
   notes_enabled = self.name != "answer"
   ```

   Pass it to `_stage_schema()`.
4. Parse notes only when enabled. When disabled, use `notes, note_errors = (), ()` even if hostile output contains a forbidden notes field.
5. Preserve the provider response exactly in `StageResult.raw_output`. Return only nonempty `answer` as `final_answer`.
6. Do not concatenate, summarize, copy, or promote hidden notes into the visible answer. Do not add a retry, formatter, repair call, completeness gate, or diagnostic that blocks the answer.
7. Keep intermediate stages unchanged: notes remain required, parsed, traceable, and eligible for handoff.
8. Keep `answer` in intermediate schemas for this checkpoint.

Required tests:

- full-context/Raw Answer schema: required exactly `['answer']`, no notes property;
- lexical-capable Answer: `answer` plus existing memory fields, no notes property;
- intermediate schema: notes still required and constrained;
- hostile final output: short answer survives unchanged, rich notes ignored as active state, exact JSON retained in `raw_output`;
- malformed intermediate notes still produce the existing visible errors.

Verify and mark Step 2 done:

```sh
uv run pytest -q tests/test_stage_protocol.py
```

## Step 3 — Exact call output, finish reason, and reported usage

Allowed files:

- `src/altbench/harness.py`
- `src/altbench/providers.py`
- `tests/test_demo_flow.py`

In `src/altbench/harness.py`:

1. On a successful `_ObservedModel.call()`, store exact `result.text` in the thread-local last-call mapping under `raw_output`.
2. In `_record_model_call()`, write `raw_output` to the `model_call` event for both arms.
3. Leave exception records without invented output. Preserve all current metrics, diagnostics, resource accumulation, and staged `stage_output` records.

In `src/altbench/providers.py`:

1. Add a private `_RAW_METRICS_KEY` beside `_RAW_TEXT_KEY`.
2. In the `.openai_compatible` one-attempt branch:
   - parse `data = response.json()` once;
   - extract the first choice and exact content as today;
   - add string `finish_reason` when returned;
   - from a mapping-valued `usage`, copy only numeric `prompt_tokens`, `completion_tokens`, and `total_tokens`, normalized to `input_tokens`, `output_tokens`, and `total_tokens`;
   - return both raw text and raw metrics through the private mapping keys.
3. In `PlayMakerModelClient.call()`, when the returned value is a mapping with mapping-valued raw metrics, start from those. Otherwise retain the existing `getattr(value, "metrics", {})` path. Then apply the existing latency default.
4. Keep one transport attempt. Preserve nonempty text even when `finish_reason == "length"`. Do not call provider recovery, repair malformed JSON, or fabricate usage.

In `tests/test_demo_flow.py`, instantiate `playmaker.providers.openai_compatible.OpenAICompatibleProvider` directly with `httpx.MockTransport`. Return a fixture response containing:

```json
{
  "choices": [{
    "message": {"content": "Useful truncated answer."},
    "finish_reason": "length"
  }],
  "usage": {"prompt_tokens": 11, "completion_tokens": 7, "total_tokens": 18}
}
```

Assert exact text, one request only, `finish_reason == "length"`, and normalized `11/7/18` metrics. Extend the assembled API flow so a successful Raw `model_call` event contains the exact fixture JSON text under `raw_output`.

Verify and mark Step 3 done:

```sh
uv run pytest -q tests/test_demo_flow.py
```

## Step 4 — Run-frozen intermediate-note handoff switch

Allowed files:

- `src/altbench/harness.py`
- `src/altbench/api.py`
- `config/harness.toml`
- `web/src/types.ts`
- `web/src/App.tsx`
- `tests/test_research_selection.py`
- `tests/test_run_provenance.py`

Add to the top-level starter TOML, before table declarations:

```toml
carry_stage_notes = true
```

Implementation contract:

1. Append `carry_stage_notes: bool = True` to `HarnessConfig`. Do not reorder existing fields.
2. In `parse_harness_toml()`, read the top-level value and reject anything whose type is not exactly boolean with a plain-language message naming `carry_stage_notes`.
3. Pass it into `HarnessConfig` by keyword after the existing arguments. Preserve old TOML behavior as true by default.
4. In ordinary Staged stage execution, always trace `stage_result.notes`. Assign notes into `arm.state.stage_notes[stage.name]` only when:

   ```python
   self.config.carry_stage_notes and stage.name != "answer"
   ```

   The final Answer path must never carry notes. Apply the same rule to the timeout Answer path by removing or preventing its Answer-note assignment.
5. Do not delete or hide historical intermediate notes from `stage_output`; false means withheld from active context, not unobserved.
6. Add the value to:
   - the `run_started` event as `stage_notes: {"carry": ...}`;
   - `_frozen_condition` as `carry_stage_notes`;
   - `starting-snapshot.json` as `stage_notes: {"carry": ...}`;
   - the API condition type;
   - the current UI run strip as `Stage notes: carried` or `Stage notes: withheld`.
7. Do not add a new settings panel. The existing Harness editor is the control.

Regression requirements:

1. Run the same deterministic intermediate→Answer script under true and false.
2. In both, the intermediate model emits the same nonempty note and `stage_output.notes` preserves it.
3. Under true, the later Answer request contains `Latest stage notes` and the note text; under false, neither appears.
4. Both produce the expected final answer and make the same number of calls.
5. Intermediate schemas still include notes and both final Answer schemas omit them.
6. A non-boolean TOML value is rejected.
7. The API run condition and `starting-snapshot.json` freeze the selected setting even if the Harness editor changes after the run starts.
8. Update existing expected condition dictionaries rather than weakening equality assertions.

Verify and mark Step 4 done:

```sh
uv run pytest -q tests/test_research_selection.py tests/test_run_provenance.py
```

## Step 5 — Integrated verification and repository state

Run exactly:

```sh
uv run pytest -q tests/test_stage_protocol.py tests/test_demo_flow.py \
  tests/test_research_selection.py tests/test_run_provenance.py
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Every command must exit zero. Do not weaken tests or edit unrelated files to make checks pass.

Then:

- update `current.md` with actual changed files, fail-then-pass evidence, and `browser acceptance pending`;
- append a durable milestone to `decisions.md` without deleting historical decisions;
- update `contextmap.md` only if its new checkpoint row needs status/detail correction;
- reread the complete diff in every allowed production file for accidental scope expansion;
- mark Step 5 done with exact counts.

## Step 6 — Sequential browser acceptance

Restart the AltBench backend so the browser uses the edited code. Use the in-app browser-control skill if available.

Run A and wait for it to finish before starting Run B. Both use:

- the existing Regulation B benchmark question;
- only `/Users/bharris/Documents/ChatGPT/AltBench/samples/regulation-b-1002-2.txt` and `/Users/bharris/Documents/ChatGPT/AltBench/samples/regulation-b-1002-9.txt`;
- no URL sources;
- `memory.strategy = "full_context"`;
- `[research].transports = []`;
- built-in Analyze → Research → Answer;
- `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.

Set Run A to `carry_stage_notes = true` and Run B to `false`. If the named provider/credential is unavailable, stop and report; do not substitute a model silently. Do not click Evaluate.

For each displayed run ID:

```sh
test -s .altbench/runs/<RUN_ID>/answer-raw-turn-0.md
test -s .altbench/runs/<RUN_ID>/answer-staged-turn-0.md
jq -e '.research.search_transports == []' .altbench/runs/<RUN_ID>/starting-snapshot.json
jq -e '.stage_notes.carry == <true-or-false>' .altbench/runs/<RUN_ID>/starting-snapshot.json
jq -e -s 'all(.[];
  if .type == "model_call" and .stage == "answer"
  then (.schema.properties | has("notes") | not)
  else true end)' .altbench/runs/<RUN_ID>/events.jsonl
jq -e -s 'all(.[];
  if .type == "model_call" and (.stage == "analyze" or .stage == "research")
  then (.schema.properties | has("notes"))
  else true end)' .altbench/runs/<RUN_ID>/events.jsonl
jq -e -s 'all(.[];
  if .type == "model_call" and ((.diagnostics // []) | length == 0)
  then ((.raw_output | type) == "string" and (.raw_output | length) > 0)
  else true end)' .altbench/runs/<RUN_ID>/events.jsonl
jq -e -s 'all(.[];
  if .type == "model_call" then ((.metrics.finish_reason | type) == "string")
  else true end)' .altbench/runs/<RUN_ID>/events.jsonl
```

In the UI, confirm the run strips say `Stage notes: carried` and `Stage notes: withheld`. Inspect the browser console for errors. Record both run IDs and all observed outputs in `current.md` and the Step 6 progress line. Run `git diff --check` again and ensure `current.md`, `contextmap.md`, and `decisions.md` agree.

Do not infer that notes help or hurt from these two smoke runs. The post-implementation three-pair experiment in the plan is the quality test.

## Allowed write scope

Application/config/UI:

- `src/altbench/stages.py`
- `src/altbench/harness.py`
- `src/altbench/providers.py`
- `src/altbench/api.py`
- `config/harness.toml`
- `web/src/types.ts`
- `web/src/App.tsx`

Tests:

- `tests/test_stage_protocol.py`
- `tests/test_demo_flow.py`
- `tests/test_research_selection.py`
- `tests/test_run_provenance.py`

State/progress:

- `current.md`
- `decisions.md`
- `contextmap.md` only if the checkpoint row needs correction
- `answer-output-integrity.handoff-progress.md`

If another production file is genuinely required, stop and report the mismatch instead of broadening scope.

## Do NOT

- Do not merge final notes into answers or display a concatenated answer.
- Do not add an automatic second model call, formatter, repair, completeness checker, legal validator, hidden fallback, or stronger helper model.
- Do not restore provider retries for malformed or length-limited output.
- Do not change prompts, retrieval, source loading, research selection, Memory policy, stage limits, Clear behavior, provider/model defaults, judge behavior, or rubric weights.
- Do not add sampling controls, temperature, seed, maximum-token settings, dependencies, services, database state, migrations, or a generalized experiment framework.
- Do not mutate historical traces or judgments.
- Do not reset, clean, stash, revert, overwrite, reformat unrelated files, commit, push, deploy, create a branch, or create a worktree.

## Hostile-output and assembled-lifecycle requirements

Before completion, prove both:

1. Hostile final output may include a short `answer` and a much longer forbidden `notes` array. AltBench returns the short answer exactly, leaves active notes empty, preserves the exact response in trace evidence, and performs no repair or merge.
2. An assembled run with intermediate notes emits the same notes in both handoff conditions; only the later active request differs. The immutable API condition, starting snapshot, run trace, browser strip, and answer artifacts all agree through creation, execution, and retrieval.

## Blocker policy

Continue through safe, reversible uncertainty using the smallest implementation consistent with this prompt. Do not stop for unrelated dirty files, warnings, or questions resolvable by reading the named code.

Stop and report when: required access or the NeuralWatt credential is unavailable; a named symbol or lifecycle differs materially from verified context; one focused verification still fails after one evidence-based correction attempt; progress requires a prohibited file or scope expansion; instructions conflict materially; or an irreversible/user decision is required. Never adapt around a material mismatch silently.

## Final instruction

Work in order from the first pending progress line. Update progress immediately after every successful step. Re-read all changed code before browser acceptance. In your final response, report changed files, fail-then-pass evidence, exact automated results, both browser run IDs, schema/output/finish-reason checks, UI condition visibility, any skipped item, and the fact that the quality ablation remains the preregistered next experiment rather than a conclusion from smoke tests.
