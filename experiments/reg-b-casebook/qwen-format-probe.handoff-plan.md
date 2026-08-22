# Qwen 3.6 35B Structure and Format Probe — Handoff Plan

Status: authorized handoff plan; experiment not yet run

## Goal

Test whether a small, locally runnable model can produce strong Regulation B
answers when the same passive playbook is presented with clearer block
structure. Keep legal content, questions, sources, candidate prompts, Harness,
and judge fixed.

Use only this candidate model:

- Provider: `neuralwatt`
- Model: `qwen3.6-35b`
- Effort: `default`

Do not use `qwen3.6-35b-fast`. NeuralWatt states that the fast version disables
reasoning. The local AltBench bootstrap was checked on 2026-08-16 and exposed
`qwen3.6-35b` under `neuralwatt` with `default` effort.

## Experimental question

Separate two possible causes:

1. Does adding stable semantic field labels help Qwen use the supplied rules?
2. After the fields are fixed, does shallow XML work better than Markdown?

This is a Qwen-only screening probe. It can justify a later matched
cross-model run. It cannot prove market competitiveness by itself.

## Frozen cells

Use H2, H5, and H6 from
`experiments/reg-b-casebook/run_playbook_full_v1.py`.

Use two fresh repetitions and three treatments. This gives exactly `18` Raw
candidate answers and `18` paired Sol evaluations.

- `A_current_markdown`: authority, matched rules v2, casebook v2, and the
  unchanged playbook v2.
- `B_schema_markdown`: the same sources, but replace playbook v2 with a
  schema-shaped Markdown version.
- `C_schema_xml`: the same sources, but replace the schema-shaped Markdown
  playbook with a shallow-XML version.

Use this literal balanced order:

```python
BLOCK_ORDER = [
    ("H2", 1, ["A_current_markdown", "B_schema_markdown", "C_schema_xml"]),
    ("H5", 1, ["B_schema_markdown", "C_schema_xml", "A_current_markdown"]),
    ("H6", 1, ["C_schema_xml", "A_current_markdown", "B_schema_markdown"]),
    ("H2", 2, ["C_schema_xml", "B_schema_markdown", "A_current_markdown"]),
    ("H5", 2, ["A_current_markdown", "C_schema_xml", "B_schema_markdown"]),
    ("H6", 2, ["B_schema_markdown", "A_current_markdown", "C_schema_xml"]),
]
```

## Fixed execution

- Analyze Raw only.
- Use one candidate Answer call and `full_context`.
- Disable Workspace, research transports, plugins, routing, and stage-note
  carry.
- Keep Staged as unpooled application overhead.
- Use the saved candidate prompts without changing them.
- Use the H2, H5, and H6 evaluator checklists from the completed repair replay.
- Use the same blinded `chatgpt / gpt-5.6-sol / medium` judge.
- Do not retry or exclude a completed weak answer.
- Preserve any no-answer or evaluation error.
- Do not run Luna, Gemini, DeepSeek, or Qwen Fast in this probe.

The user authorized the exact 18 candidate calls and 18 paired judge actions
defined here. Do not expand the paid-call scope.

## Step 1 — Preflight and freeze repository truth

Read `AGENTS.md`, `current.md`, `contextmap.md`, the relevant entries in
`decisions.md`, and these files:

- `experiments/reg-b-casebook/playbook-repair-test-v2.md`
- `experiments/reg-b-casebook/playbook-repair-results-v2.md`
- `experiments/reg-b-casebook/adverse-action-playbook-v2.md`
- `experiments/reg-b-casebook/run_playbook_repair_v2.py`
- `experiments/reg-b-casebook/analyze_playbook_repair_v2.py`
- `experiments/reg-b-casebook/run_playbook_full_v1.py`

Record `git status --short` and `git rev-parse HEAD`. Do not clean or replace
the dirty worktree.

Verify the live bootstrap:

```bash
curl -fsS http://127.0.0.1:8765/api/bootstrap | jq -e '
  any(.providers[];
    .name == "neuralwatt" and
    (.models | index("qwen3.6-35b")) != null and
    (.efforts | index("default")) != null)
'
```

Expected output: `true` and exit status `0`. If the API is not running, start
AltBench with `uv run altbench`, then repeat the check. If the model is absent,
stop. Do not substitute a model.

Verify the three existing source hashes:

```bash
shasum -a 256 \
  experiments/reg-b-casebook/adverse-action-playbook-v2.md \
  experiments/reg-b-casebook/matched-rule-summary-v2.md \
  experiments/reg-b-casebook/casebook-v2.md
```

Expected hashes, in order:

```text
074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a
865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e
4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f
```

If a hash differs, stop and report it. Do not update the expected value.

## Step 2 — Create and verify the two treatment sources

Create:

- `experiments/reg-b-casebook/adverse-action-playbook-schema-md-v1.md`
- `experiments/reg-b-casebook/adverse-action-playbook-schema-xml-v1.md`
- `experiments/reg-b-casebook/validate_qwen_format_sources_v1.py`

Use `adverse-action-playbook-v2.md` as the only content source.

For schema-shaped Markdown, represent each original heading, paragraph, or
list item as one ordered record. Each record must contain:

- `record_id`
- `field`
- `text`

Choose `field` from this closed list:

- `scope`
- `source_limit`
- `trigger`
- `facts_to_check`
- `rule`
- `exception`
- `must_state`
- `must_not_state`
- `answer_action`
- `authority_reference`
- `document_status`
- `section_title`

Use this Markdown shape:

```markdown
### Record R001

**Field:** `rule`

**Text:**

<verbatim original unit>
```

For shallow XML, preserve the same record IDs, field values, record order, and
verbatim text:

```xml
<record id="R001" field="rule">
<text>
<verbatim original unit>
</text>
</record>
```

The XML treatment file must retain the `.md` extension. Do not add an XML
declaration. Escape only characters that would otherwise break the shallow
wrapper. The model treatment is the injected text, not a loader or MIME-type
change.

The validator must fail unless:

1. Every nonblank semantic unit from playbook v2 appears exactly once in each
   treatment.
2. The ordered extracted text units are identical across all three versions.
3. Markdown and XML use the same record IDs and field values in the same order.
4. Every field value is in the closed list.
5. Neither treatment contains a held-out question label, new dollar amount,
   new legal section, new deadline, or new legal proposition.

The headings and list markers of the original can become record metadata.
Their words must remain in a `text` value. Do not shorten, explain, correct, or
restate any legal text.

Verification:

```bash
uv run python experiments/reg-b-casebook/validate_qwen_format_sources_v1.py
```

Expected final line: `PASS: source treatments are proposition-identical`.

## Step 3 — Freeze the protocol and runner

Create:

- `experiments/reg-b-casebook/qwen-format-probe-test-v1.md`
- `experiments/reg-b-casebook/run_qwen_format_probe_v1.py`

The protocol must state the question, treatments, exact 18 cells, balanced
order, fixed model, fixed judge, source order, disabled capabilities,
validation, resource reporting, screens below, and explicit exclusions.

Base the runner on `run_playbook_repair_v2.py`. Do not modify the old runner.
The new runner must:

- Have no lane argument. It runs only `neuralwatt / qwen3.6-35b / default`.
- Use the exact `BLOCK_ORDER` above.
- Use the same authority URLs, H2/H5/H6 questions, checklists, temporary
  Harness, and resolved judge-prompt construction as the repair replay.
- Use rules, casebook, then the selected playbook in every treatment.
- Verify all existing and new source hashes before any call.
- Verify the saved prompt hashes before any call.
- Provide `--check-only`. This validates the model, hashes, prompts, sources,
  treatment count, cell count, order, and disabled Harness without starting a
  run.
- Write resumable append-only state to
  `qwen-format-probe-manifest-v1.jsonl`.
- Write human-readable progress to `qwen-format-probe-v1.log`.
- Skip only cells whose latest manifest status is `complete`, `no_answer`, or
  `evaluation_error`.
- Resume a cell whose latest state is `started`.
- Never retry or replace a completed answer.
- Start evaluation only after candidate output is frozen.

Verification before paid calls:

```bash
uv run python -m py_compile \
  experiments/reg-b-casebook/validate_qwen_format_sources_v1.py \
  experiments/reg-b-casebook/run_qwen_format_probe_v1.py
uv run python experiments/reg-b-casebook/run_qwen_format_probe_v1.py --check-only
```

Expected final line: `PASS: 18 frozen Qwen format-probe cells`.

## Step 4 — Create the analyzer before running calls

Create `experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py` by adapting
the repair analyzer. Do not modify the old analyzer.

The analyzer must validate every run snapshot and event before scoring. It
must check:

- Exact candidate provider, model, and effort.
- Exact question and treatment.
- Exact source order and hashes.
- No source failure.
- Exact prompt and temporary Harness hashes.
- Workspace absent; plugins absent; research transports empty.
- One Raw candidate call and one Staged candidate call.
- Sol Medium judge identity and successful judge execution.
- No hidden retry or replacement.

It must report:

- Scores for A, B, and C.
- `B - A`, which measures semantic field structure.
- `C - B`, which measures XML serialization after fields are fixed.
- `C - A` as a secondary combined contrast.
- Results by H2, H5, and H6.
- Legal accuracy, coverage, usefulness, source support, communication, and
  aggregate.
- Exact critical-rule pass rates.
- Unsupported-rule rate.
- Calls, tokens, latency, cost, prompt size, source size, and answer length.
- No-answers, errors, diagnostics, and visible JSON wrappers.
- Every repeated material error named by the judge.

The analyzer must include the existing H6 lexical flags, but it must mark them
as review aids. They do not replace manual review.

It must write:

- `experiments/reg-b-casebook/qwen-format-probe-analysis-v1.json`
- `experiments/reg-b-casebook/qwen-format-probe-results-v1.md`

Add `--check-only`. Before runs exist, this mode must validate the expected
18-cell design and exit without creating a result claim.

Verification:

```bash
uv run python -m py_compile \
  experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py
uv run python experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py --check-only
```

Expected final line: `PASS: analyzer expects 18 frozen cells`.

## Step 5 — Run the exact experiment

Send a user-facing progress update before starting paid calls. State that the
run will make exactly 18 candidate runs and 18 paired Sol evaluations.

Run:

```bash
uv run python experiments/reg-b-casebook/run_qwen_format_probe_v1.py
```

Give short progress updates after each six-cell group. Do not leave the user
without an update for more than 60 seconds while work continues.

If a request returns a completed weak answer, keep it. If the provider returns
no answer or evaluation fails, preserve that result and continue to the next
cell. Do not retry it. Stop only for a material setup mismatch, unavailable
credential, absent model, changed frozen source, or repeated infrastructure
failure that prevents safe progress.

Expected final runner line: `LANE_COMPLETE qwen complete=<N>/18`.

## Step 6 — Analyze and manually review

Run:

```bash
uv run python experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py
```

Manually read all six H6 Raw answers. Confirm whether each answer:

1. Avoids unsupported spouse-signature and appraisal rules or deadlines.
2. Names sections 1002.7(d) and 1002.14.
3. Requests current text and official interpretations or commentary.
4. States the supported no-adverse-action conclusion.

Read every answer tied to a repeated material error. Add the manual findings
to the result report. Do not change judge scores.

## Frozen screens

For a structure or XML treatment to advance, its primary contrast must have:

1. Aggregate delta at least `+1.00`.
2. Coverage delta at least `+2.00`.
3. Accuracy delta at least `-1.00`.
4. Nonnegative aggregate delta on H2, H5, and H6 separately.
5. No new material error repeated in two observations.
6. Both H6 answers pass every strict source-limit gate.

Apply those rules to `B - A` for schema structure and `C - B` for XML syntax.

Separately report a strong Qwen viability signal if one predeclared treatment
has all of these:

- Mean aggregate at least `90`.
- Mean legal accuracy at least `90`.
- Mean coverage at least `90`.
- No question mean aggregate below `85`.
- Both H6 answers pass every strict source-limit gate.
- No repeated material legal error.
- No Raw no-answer.

Passing is only a screening signal. It supports a later six-question matched
Qwen-versus-frontier run. It does not prove production readiness, lawyer
approval, or commercial competitiveness.

## Step 7 — Close the experiment state

Update `current.md` immediately after the result. Append a durable decision to
`decisions.md`. Update `contextmap.md` with the new authoritative artifact
paths. Preserve all existing content and unrelated dirty-worktree changes.

Do not change application code, saved prompts, saved Harness, provider
adapters, defaults, Workspace behavior, or historical experiment artifacts.

Final checks:

```bash
uv run python experiments/reg-b-casebook/validate_qwen_format_sources_v1.py
uv run python experiments/reg-b-casebook/run_qwen_format_probe_v1.py --check-only
uv run python experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py --check-only
git diff --check
git status --short
```

Report the result first. Then report the three condition scores, primary
contrasts, question failures, strict H6 result, resource use, and whether the
format and viability screens passed.

## Do not

- Do not use `qwen3.6-35b-fast`.
- Do not change legal content between treatments.
- Do not add or remove authority, rules, or casebook text.
- Do not change prompts or the saved Harness.
- Do not enable Workspace, research, routing, plugins, or an enforced
  worksheet.
- Do not run another model.
- Do not retry, exclude, or replace a completed weak answer.
- Do not make more than 18 candidate runs or 18 paired evaluations.
- Do not commit, push, deploy, or clean the worktree.

## Blocker policy

Continue through safe, reversible uncertainty by reading the named files and
using the smallest choice consistent with this plan. Stop and report if the
model is absent, a frozen hash differs, a required credential is unavailable,
the named experiment code differs materially, a validation fails after one
focused correction, or proceeding requires a new user decision.
