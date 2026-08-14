# Answer Output Integrity and Stage-Note Ablation — Handoff Plan

Status: `approved for separate-task execution through answer-output-integrity.handoff-prompt.md`

Planning date: `2026-08-13`

Implementation authorization: The user explicitly requested a build plan and a paste-ready prompt for a separate Sol task. This planning task changes only handoff and control-plane documentation. The execution task must record that authorization in `current.md` before editing application code.

Target executor: one `gpt-5.6-sol` agent at `medium` effort. Do not parallelize this checkpoint.

## 1. Thesis

AltBench cannot measure the value of intermediate stage notes while the final Answer call has a second, hidden `notes` channel. Analyze and Research notes are a real Staged mechanism: they are traced and may be carried into later model calls. Final Answer notes have no consumer, are not displayed, and are not scored. The smallest valid experiment is therefore:

1. give every Raw and Staged Answer call exactly one candidate-output field, `answer`;
2. keep intermediate Analyze/Research notes intact;
3. make only the handoff of those intermediate notes a visible, run-frozen `carry_stage_notes = true|false` condition;
4. preserve the exact response and provider termination metadata for every call so future score changes can be diagnosed.

This checkpoint repairs experiment mechanics and makes the notes mechanism testable. It does not decide whether notes improve legal quality.

## 2. Payoff moment

The operator can run the same frozen matter twice and see `Stage notes: carried` versus `Stage notes: withheld` in the run condition. In both runs, Raw and Staged Answer schemas omit `notes`; Analyze and Research schemas still require it; exact model output is present in every successful `model_call`; and the OpenAI-compatible bridge records `finish_reason` plus any reported usage without adding a retry or rewrite.

## 3. Verified defect and current baseline

Three matched full-context runs used the same model, prompt/source/config hashes, and turn-zero setup:

| Run | Raw score | Staged score | Staged visible `answer` chars | Staged hidden final `notes` chars |
|---|---:|---:|---:|---:|
| `0a1f11b725c24621b601771e4550c00d` | 87.75 | 92.25 | 5,544 | 770 |
| `b931ded9181b410a95a9b88268bb6f95` | 41.75 | 31.3 | 562 | 3,334 |
| `1cd1399ced6c4d348c65712d74e3f5f9` | 91.9 | 46.1 | 620 | 2,254 |

In the two low Staged runs, the hidden final notes contain much of the legal content the judge reported missing from the visible answer. The frozen Answer schemas required `["answer", "notes"]` for both arms. Staged `stage_output` preserves its full response, but `model_call` events do not preserve exact output, so the same failure is plausible but not provable for Raw Repeat 1. The OpenAI-compatible one-attempt bridge also discards `finish_reason` and usage.

Planning preflight passed:

```text
uv run pytest -q tests/test_stage_protocol.py tests/test_demo_flow.py \
  tests/test_research_selection.py tests/test_run_provenance.py
31 passed

uv run pytest -q
44 passed

npm --prefix web run build
successful Vite production build
```

Historical runs are immutable evidence. Do not alter or rescore them.

## 4. Demo script

1. Inspect and preserve the dirty worktree, read the required control-plane files, and record the user's implementation authorization in `current.md`.
2. Reproduce from the historical traces that Answer required hidden notes, `model_call.raw_output` is absent, and the two low Staged responses placed more text in notes than in the answer.
3. Add fail-first regressions for the final answer-only schema and the intermediate-note handoff switch.
4. Implement the bounded protocol, trace, provider-metadata, frozen-condition, and UI changes below.
5. Run focused tests, the full Python suite, Python compilation, the frontend build, and whitespace validation.
6. Restart the app. Run the strict local-file-only full-context matter twice in sequence, once with `carry_stage_notes = true` and once with `false`. Do not run them concurrently.
7. Verify both runs produce Raw and Staged answers; Answer schemas omit notes; intermediate schemas retain notes; successful model calls preserve exact output; the two run conditions display and freeze different note-handoff settings; and OpenAI-compatible metrics include `finish_reason`.

No Judge score threshold is part of this checkpoint. The later notes-quality experiment is preregistered in section 9.

## 5. Build

### Step 1 — Preflight and fail-first evidence

Read, in order:

- `AGENTS.md`
- `current.md`
- `contextmap.md`
- this plan
- the relevant final-answer, trace, and capability decisions in `decisions.md`

Then inspect `git status --short` and the exact named symbols in the files below. The worktree is heavily dirty and belongs to the user; do not reset, clean, stash, revert, or reformat unrelated work.

Run the current baselines and reproduce the preserved defect:

```sh
uv run pytest -q tests/test_stage_protocol.py tests/test_demo_flow.py \
  tests/test_research_selection.py tests/test_run_provenance.py
uv run pytest -q
npm --prefix web run build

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

Expected character pairs: `5544 770`, `562 3334`, and `620 2254`. Existing Answer calls show required notes and no `model_call.raw_output`.

Before application edits, update `current.md` with authorization, scope, and in-progress status. Add the focused regressions and run them against the old code; capture the expected failures before implementing.

### Step 2 — Restore one final-answer channel

Files:

- `src/altbench/stages.py`
- `tests/test_stage_protocol.py`

In `src/altbench/stages.py`:

1. Add a keyword-only `notes_enabled: bool = True` argument to `_stage_schema()`.
2. Include and require `notes` only when `notes_enabled` is true. Preserve all independent memory/search/fetch capability rules and `additionalProperties: false`.
3. In `PromptStage.run()`, set `notes_enabled = self.name != "answer"` and pass it to `_stage_schema()`.
4. Parse notes only when enabled. For Answer, set `notes=()` and produce no note-parsing error even if a noncompliant provider returns a `notes` property. Preserve that exact provider text in `StageResult.raw_output`; do not merge notes into the answer, rewrite the answer, retry, or gate it.
5. Keep intermediate behavior unchanged: Analyze, Research, and prompt-plugin stages still expose, parse, trace, and carry notes according to the run condition added in Step 4.
6. Keep `answer` in intermediate schemas for this checkpoint. Removing it is a separate protocol experiment and is not needed to repair final-output routing.

Focused regressions must prove:

- a full-context/Raw Answer schema requires exactly `answer` and has no `notes` property;
- an Answer schema with lexical operations requires `answer` plus the existing capability fields, but still no `notes`;
- an intermediate schema still requires and constrains `notes`;
- hostile final output containing a short answer plus rich notes returns only the short final answer, has `StageResult.notes == ()`, preserves the exact JSON in `raw_output`, and does not silently merge or rewrite content;
- intermediate malformed-note diagnostics still work. Move any current Answer-based note-parsing test to an intermediate stage rather than weakening it.

Verification:

```sh
uv run pytest -q tests/test_stage_protocol.py
```

### Step 3 — Preserve exact call output and OpenAI-compatible termination metadata

Files:

- `src/altbench/harness.py`
- `src/altbench/providers.py`
- `tests/test_demo_flow.py`

In `src/altbench/harness.py`:

1. Add exact `result.text` to `_ObservedModel`'s successful last-call record.
2. Add that value as `raw_output` on every successful `model_call` event for both Raw and Staged.
3. Preserve existing `stage_output.raw_output`; duplication is intentional because `model_call` is the provider-call evidence shared by both arms.
4. Do not log credentials, headers, provider-internal reasoning, or anything not returned to AltBench.

In `src/altbench/providers.py`:

1. Add one private mapping key beside `_RAW_TEXT_KEY` for raw provider metrics.
2. In the `.openai_compatible` one-attempt path, parse the response body once and retain:
   - `choices[0].finish_reason` as `finish_reason` when present;
   - numeric `usage.prompt_tokens` as `input_tokens`;
   - numeric `usage.completion_tokens` as `output_tokens`;
   - numeric `usage.total_tokens` as `total_tokens`.
3. Teach `PlayMakerModelClient.call()` to read those metrics from the returned mapping before applying the existing latency default.
4. Keep the one-attempt, raw-text-preservation behavior. A `finish_reason == "length"` is evidence, not permission to retry, repair, or discard nonempty text.
5. Do not invent usage when the provider omits it and do not add temperature, seed, or token-limit controls in this checkpoint.

Regression coverage must instantiate `OpenAICompatibleProvider` with `httpx.MockTransport`, return nonempty content with `finish_reason: "length"` and usage, then prove:

- exactly one transport request occurred;
- exact text survived;
- normalized token metrics and `finish_reason` survived;
- no hidden recovery call occurred.

Extend an assembled API assertion so a successful Raw `model_call` event contains exact `raw_output` as well as existing metrics.

Verification:

```sh
uv run pytest -q tests/test_demo_flow.py
```

### Step 4 — Make intermediate note handoff an explicit experiment

Files:

- `src/altbench/harness.py`
- `src/altbench/api.py`
- `config/harness.toml`
- `web/src/types.ts`
- `web/src/App.tsx`
- `tests/test_research_selection.py`
- `tests/test_run_provenance.py`

Add one top-level Harness TOML boolean:

```toml
carry_stage_notes = true
```

Semantics:

- `true` preserves the current treatment: intermediate notes are traced and placed in `RunState.stage_notes`, so later calls receive `Latest stage notes`.
- `false` still asks intermediate stages to produce notes and still records them in `stage_output`, but does not place them in active state or later prompts.
- final Answer never exposes or carries notes in either condition.

Implementation requirements:

1. Add `carry_stage_notes: bool = True` as the final `HarnessConfig` field so existing positional construction is not disrupted.
2. Parse and strictly validate the top-level value as a boolean. Reject strings and integers with a plain-language TOML error.
3. Gate only the assignment of non-Answer stage notes into `RunState.stage_notes`. Do not suppress their trace record.
4. Freeze the value in `_frozen_condition`, `starting-snapshot.json`, and `run_started` evidence.
5. Include it in the API condition and display `Stage notes: carried|withheld` in the existing run-condition strip. Do not add a new settings screen; the Harness editor is already the approved experimental control.
6. Keep the checked-in default `true` so this checkpoint does not silently change the established Staged baseline.

Regression coverage must run the same deterministic Analyze/Research→Answer fixture with the flag true and false and prove:

- calls, scripts, sources, and stage schemas are otherwise identical;
- intermediate `stage_output.notes` remains present in both traces;
- the later Answer request contains the note only when handoff is true;
- final answers survive in both conditions;
- the API condition and immutable starting snapshot report the selected value even if the editor is changed after run start;
- invalid non-boolean values fail validation.

Verification:

```sh
uv run pytest -q tests/test_research_selection.py tests/test_run_provenance.py
```

### Step 5 — Integrated verification and state consistency

Run exactly:

```sh
uv run pytest -q tests/test_stage_protocol.py tests/test_demo_flow.py \
  tests/test_research_selection.py tests/test_run_provenance.py
uv run pytest -q
uv run python -m compileall -q src tests
npm --prefix web run build
git diff --check
```

Then update:

- `answer-output-integrity.handoff-progress.md` after every completed step;
- `current.md` with actual changed files, fail-then-pass evidence, and browser-acceptance status;
- `decisions.md` with a durable implementation milestone after automated verification;
- `contextmap.md` only if the authoritative path row needs status/detail correction.

### Step 6 — Sequential browser acceptance

Restart the backend so the browser uses the edited Python. Run this frozen matter twice, sequentially:

- existing Regulation B benchmark question;
- only `samples/regulation-b-1002-2.txt` and `samples/regulation-b-1002-9.txt`;
- no URLs;
- `memory.strategy = "full_context"`;
- `[research].transports = []`;
- built-in Analyze → Research → Answer;
- `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default` unless unavailable, in which case stop and report rather than silently substituting;
- first run `carry_stage_notes = true`;
- second run `carry_stage_notes = false`.

Do not Evaluate; this is a mechanics proof. For each run, verify:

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

Also inspect the browser run strip for `Stage notes: carried` and `Stage notes: withheld`, and confirm there are no console errors. If the live provider omits `finish_reason` contrary to the verified OpenAI-compatible response shape, preserve that evidence and stop acceptance; do not fabricate it.

## 6. Guardrails

- Preserve every user-owned modified and untracked file. Never reset, clean, stash, revert, or overwrite unrelated work.
- Do not modify historical run artifacts or judgments.
- Do not merge final notes into answers, automatically rewrite answers, call a formatter, retry on `length`, add a completeness gate, or use a stronger helper model.
- Do not change legal prompts, source selection, Memory behavior, research selection, stage order, call limits, Clear behavior, provider/model defaults, judge behavior, or quality weights.
- Do not add dependencies, services, migrations, databases, or a generalized experiment framework.
- Do not change temperature, seed, maximum tokens, or other sampling controls here; those are a separate provider-variance experiment.
- Do not commit, push, deploy, create a branch/worktree, or communicate externally.

## 7. Explicit exclusions

- The final Answer schema correction is not a notes-quality ablation; it removes an invalid hidden output channel from every condition.
- `carry_stage_notes` tests the causal value of putting intermediate notes into later context while keeping note generation and trace visibility constant. It does not test whether generating notes at all is worth its output tokens.
- A later generation-on/off experiment may be proposed only if the handoff comparison leaves a material known unknown.
- Clear remains matter-only by design and is not changed; fresh run IDs and isolated `RunState` instances already provide run reset.
- Historical three-run averages remain contaminated by final-output routing and must not be used as model-quality evidence.

## 8. Stopping rule for this implementation

The checkpoint is complete only when automated checks pass and both sequential browser conditions satisfy the acceptance checks. Stop rather than broaden if the verified code has materially changed, a prohibited file is required, the named provider credential is unavailable, or one focused failure remains after one evidence-based correction attempt.

## 9. Preregistered post-implementation notes experiment

After this checkpoint is accepted, run three matched sequential pairs under the same frozen question, local sources, prompts, model, effort, full-context Memory, and disabled research. Alternate order across pairs (`carried→withheld`, `withheld→carried`, `carried→withheld`) to reduce time-order bias. Evaluate every completed run with the same blinded Sol judge and preserve separate human review.

Report:

- Raw and Staged per-run dimension profiles and aggregates;
- within-pair Staged deltas for carried minus withheld;
- condition means and ranges;
- calls, input/output tokens when reported, latency, cost, finish reasons, and material errors;
- Raw variance as the control sentinel.

Retain note handoff as the default only if human review prefers it in at least two of three pairs, the mean judge delta is positive, and it introduces no additional material legal error. If quality is tied or worse, prefer withheld because it uses less later-context capacity. If Raw also moves materially or the signals conflict, call the result inconclusive rather than attributing it to notes.
