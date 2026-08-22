# Handoff Prompt — Run the Qwen 3.6 35B Structure and Format Probe

You are working in this repository:

`/Users/bharris/Documents/ChatGPT/AltBench`

Your goal is to build and run one bounded Regulation B experiment. Test
whether NeuralWatt's reasoning-enabled `qwen3.6-35b` can use the same legal
playbook better when its content has stable semantic fields, and whether
shallow XML adds value after those fields are fixed.

This is an authorized experiment. It permits exactly 18 Qwen candidate runs
and 18 paired Sol judge actions. It does not permit a wider model suite,
retries, application changes, commits, pushes, or deployment.

## Resume protocol

Before starting, read:

`experiments/reg-b-casebook/qwen-format-probe.handoff-progress.md`

Do not redo a step marked `done`. Begin with the first pending step. If a done
step's verification now fails, stop and report the mismatch instead of
reapplying the step.

After each step, run its verification. Then immediately update only that
step's line to `- [x] ... — done`. On failure, write `— FAILED: <what
happened>` and follow the blocker policy. Do not batch progress updates at the
end.

Send the user a short commentary update when you start, before paid calls,
after each six-cell run group, and before final analysis. Do not leave the user
without an update for more than 60 seconds while work continues.

## Required project context

Read `AGENTS.md`, then `current.md`, then `contextmap.md`. Read the relevant
entries in `decisions.md`. Follow all repository instructions.

Read these experiment files before editing anything:

- `experiments/reg-b-casebook/playbook-repair-test-v2.md`
- `experiments/reg-b-casebook/playbook-repair-results-v2.md`
- `experiments/reg-b-casebook/adverse-action-playbook-v2.md`
- `experiments/reg-b-casebook/run_playbook_repair_v2.py`
- `experiments/reg-b-casebook/analyze_playbook_repair_v2.py`
- `experiments/reg-b-casebook/run_playbook_full_v1.py`

Preserve the dirty worktree. Existing changes belong to the user.

The exact candidate selection is:

```python
QWEN_MODEL = {
    "provider": "neuralwatt",
    "model": "qwen3.6-35b",
    "effort": "default",
}
```

Do not use `qwen3.6-35b-fast`. The fast version disables reasoning.

The judge remains blinded and isolated:

`chatgpt / gpt-5.6-sol / medium`

## Experimental design

Use H2, H5, and H6 from `run_playbook_full_v1.py`. Use two repetitions and
three treatments, for exactly 18 candidate answers:

- `A_current_markdown`: authority + matched rules v2 + casebook v2 + unchanged
  playbook v2.
- `B_schema_markdown`: the same packet, replacing only the playbook with a
  schema-shaped Markdown version.
- `C_schema_xml`: the same packet, replacing only the playbook with the same
  records expressed in shallow XML.

Use this literal order:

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

Analyze Raw only. Use one Answer call, `full_context`, and the same temporary
one-stage Harness as the repair replay. Disable Workspace, research
transports, plugins, routing, and stage-note carry. Keep Staged output as
unpooled application overhead. Use the saved candidate prompts unchanged.
Start evaluation only after outputs are frozen. Never retry or exclude a
completed weak answer.

## Step 1 — Preflight

Record:

```bash
git status --short
git rev-parse HEAD
```

Verify that the live AltBench bootstrap exposes the exact model:

```bash
curl -fsS http://127.0.0.1:8765/api/bootstrap | jq -e '
  any(.providers[];
    .name == "neuralwatt" and
    (.models | index("qwen3.6-35b")) != null and
    (.efforts | index("default")) != null)
'
```

Expected output: `true`. If the API is down, start it with `uv run altbench`
and repeat the check. If the exact model is absent, stop. Do not substitute.

Verify:

```bash
shasum -a 256 \
  experiments/reg-b-casebook/adverse-action-playbook-v2.md \
  experiments/reg-b-casebook/matched-rule-summary-v2.md \
  experiments/reg-b-casebook/casebook-v2.md
```

Expected hashes:

```text
074908eec3d9ae6e2b1742c6afd007bdf8d9684dc396b69553f4e7abda61bd2a
865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e
4de536c742d19a270aa7650d13d3e893799783491140c94eb256e2f1571b1a1f
```

Stop if any hash differs. Do not update an expected hash to make it pass.

Update the progress file after the checks pass.

## Step 2 — Create proposition-identical source treatments

Create these files with `apply_patch`:

- `experiments/reg-b-casebook/adverse-action-playbook-schema-md-v1.md`
- `experiments/reg-b-casebook/adverse-action-playbook-schema-xml-v1.md`
- `experiments/reg-b-casebook/validate_qwen_format_sources_v1.py`

Use `adverse-action-playbook-v2.md` as the only content source. Treat each
original heading, paragraph, or list item as one ordered record.

Markdown record:

```markdown
### Record R001

**Field:** `rule`

**Text:**

<verbatim original unit>
```

XML record, still saved in a `.md` file:

```xml
<record id="R001" field="rule">
<text>
<verbatim original unit>
</text>
</record>
```

Use only these fields:

```text
scope
source_limit
trigger
facts_to_check
rule
exception
must_state
must_not_state
answer_action
authority_reference
document_status
section_title
```

The two treatments must have the same IDs, field labels, record order, and
verbatim text. The original legal content must appear exactly once and in the
same order. Do not shorten, correct, explain, or add legal content. Do not add
question labels, facts, amounts, legal sections, or deadlines.

The validator must extract the ordered semantic units and fail unless the
current, schema-Markdown, and XML treatments are proposition-identical. It
must also validate IDs, fields, order, and the closed field list.

Run:

```bash
uv run python experiments/reg-b-casebook/validate_qwen_format_sources_v1.py
```

Required final line:

`PASS: source treatments are proposition-identical`

Update the progress file.

## Step 3 — Create the protocol and resumable runner

Create with `apply_patch`:

- `experiments/reg-b-casebook/qwen-format-probe-test-v1.md`
- `experiments/reg-b-casebook/run_qwen_format_probe_v1.py`

Copy only stable utilities from the prior runners. Do not modify historical
files.

The runner must have no lane argument. It must run only the exact Qwen model.
It must use the fixed 18-cell order above, the same authority, rules, casebook,
H2/H5/H6 questions, evaluator checklists, temporary Harness, and resolved
judge-prompt construction as the repair replay.

Before any API call, it must verify all source hashes, prompt hashes, model
identity, disabled Harness settings, exact treatment order, and cell count.

Add `--check-only`. It must make no candidate or judge call. Its required final
line is:

`PASS: 18 frozen Qwen format-probe cells`

Normal execution must write:

- `experiments/reg-b-casebook/qwen-format-probe-manifest-v1.jsonl`
- `experiments/reg-b-casebook/qwen-format-probe-v1.log`

The manifest is append-only and resumable. Skip only terminal cells. Resume a
`started` cell. Preserve no-answer and evaluation errors. Do not retry or
replace a completed weak answer.

Run the no-call checks:

```bash
uv run python -m py_compile \
  experiments/reg-b-casebook/validate_qwen_format_sources_v1.py \
  experiments/reg-b-casebook/run_qwen_format_probe_v1.py
uv run python experiments/reg-b-casebook/run_qwen_format_probe_v1.py --check-only
```

Update the progress file.

## Step 4 — Create the analyzer before paid calls

Create with `apply_patch`:

`experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py`

Adapt the prior repair analyzer. It must validate the exact question, model,
source order and hashes, prompt hashes, Harness hash, disabled capabilities,
one Raw call, one Staged call, judge identity, and judge success for every
cell.

It must report condition scores and these contrasts:

- `B - A`: semantic field structure.
- `C - B`: XML serialization with fields held fixed.
- `C - A`: secondary combined effect.

Report all five quality dimensions, aggregate, H2/H5/H6 results, critical-rule
pass rates, unsupported-rule rate, repeated material errors, calls, tokens,
latency, cost, prompt and source sizes, answer length, diagnostics, no-answers,
and visible JSON wrappers.

Include the prior H6 lexical checks as review aids. They do not replace manual
review.

The analyzer writes:

- `experiments/reg-b-casebook/qwen-format-probe-analysis-v1.json`
- `experiments/reg-b-casebook/qwen-format-probe-results-v1.md`

Add a no-claim `--check-only` mode. Run:

```bash
uv run python -m py_compile \
  experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py
uv run python experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py --check-only
```

Required final line:

`PASS: analyzer expects 18 frozen cells`

Update the progress file.

## Step 5 — Run exactly 18 cells

Tell the user that paid execution is starting and state the exact 18/18 scope.
Then run:

```bash
uv run python experiments/reg-b-casebook/run_qwen_format_probe_v1.py
```

Give a short update after 6, 12, and 18 cells. If a cell finishes with a weak
answer, preserve it. If it has no answer or an evaluation error, record it and
continue. Do not retry.

Required terminal pattern:

`LANE_COMPLETE qwen complete=<N>/18`

Update the progress file.

## Step 6 — Analyze and manually review

Run:

```bash
uv run python experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py
```

Read all six H6 Raw answers. For each, manually decide whether it:

1. Avoids unsupported spouse-signature and appraisal rules or deadlines.
2. Names sections 1002.7(d) and 1002.14.
3. Requests current text and official interpretations or commentary.
4. States the supported no-adverse-action conclusion.

Read every answer linked to a repeated material error. Put the manual findings
in the result report. Do not change judge scores.

Use these frozen advancement rules for `B - A` and separately for `C - B`:

- Aggregate delta at least `+1.00`.
- Coverage delta at least `+2.00`.
- Accuracy delta at least `-1.00`.
- Nonnegative aggregate delta on H2, H5, and H6.
- No new material error repeated twice.
- Both treated H6 answers pass all strict gates.

Report a strong Qwen viability signal only if one predeclared treatment has:

- Mean aggregate at least `90`.
- Mean accuracy at least `90`.
- Mean coverage at least `90`.
- No question mean aggregate below `85`.
- Both H6 answers pass all strict gates.
- No repeated material legal error.
- No Raw no-answer.

This is only a screening signal. Do not claim production readiness, lawyer
approval, or commercial competitiveness. A pass supports a later matched
six-question comparison against frontier models.

Update the progress file.

## Step 7 — Close project state

Update `current.md` with the result and one concrete next action. Append the
durable result to `decisions.md`. Add the new authoritative artifact paths to
`contextmap.md`. Preserve all unrelated content.

Run:

```bash
uv run python experiments/reg-b-casebook/validate_qwen_format_sources_v1.py
uv run python experiments/reg-b-casebook/run_qwen_format_probe_v1.py --check-only
uv run python experiments/reg-b-casebook/analyze_qwen_format_probe_v1.py --check-only
git diff --check
git status --short
```

Mark the acceptance check done only if these checks pass and the result report
contains the manual review.

## Do not

- Do not use Qwen Fast or another model.
- Do not change legal content across treatments.
- Do not change authority, rules, casebook, prompts, or saved Harness.
- Do not enable Workspace, research, routing, plugins, or an enforced
  worksheet.
- Do not retry, exclude, or replace a completed weak answer.
- Do not exceed 18 candidate calls and 18 paired evaluations.
- Do not modify historical experiment artifacts.
- Do not change application code or provider adapters.
- Do not commit, push, deploy, or clean the worktree.

## Blocker policy

Continue through safe, reversible uncertainty by reading the named files.
Stop and report if the exact model is absent, a frozen hash differs, a required
credential is unavailable, a named file differs materially from this prompt,
a verification still fails after one focused correction, instructions
conflict, or proceeding requires a new user decision.

Work through the steps in order. Run each verification immediately. Update
the progress file after each step. If a named path or contract differs
materially, stop and report instead of adapting around it.
