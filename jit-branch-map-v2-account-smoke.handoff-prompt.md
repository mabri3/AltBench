# Role and goal

Work in `/Users/bharris/Documents/ChatGPT/AltBench`.

You are executing one bounded AltBench legal experiment. On the exact prior
`W1C-ACCOUNT` matter, generate one fresh JIT version 2 map, use it to revise
the exact stored source-free draft, and compare the new JIT final answer with
the exact stored clean-control, old-guide, and repaired-guide final answers in
one blind Sol Medium call. Do not regenerate any comparator.

You are authorized to create the named experiment and run exactly two
successful `chatgpt / gpt-5.6-luna / medium` calls—one map and one unchanged
revision using that map—and one successful `chatgpt / gpt-5.6-sol / medium`
four-way judgment, subject to the technical retry rules below.

# Resume protocol

Before starting, read:

`/Users/bharris/Documents/ChatGPT/AltBench/jit-branch-map-v2-account-smoke.handoff-progress.md`

Do not redo a step marked `done`. Start at the first pending step. If a done
step's verification now fails, stop and report. Do not reapply it.

After each step, run its verification. Then immediately update its progress
line to `- [x] Step N: <title> — done`. If verification fails, write
`— FAILED: <what happened>` on that line and follow the blocker policy. Do not
batch progress updates at the end.

# Required repository context

Read these files before edits:

- `AGENTS.md`
- `current.md`
- `contextmap.md`
- the JIT decision in `decisions.md`
- `.agents/skills/run-altbench-experiment/SKILL.md`
- `experiments/jit-branch-map-account-smoke-v1/results-v1.md`
- `experiments/jit-branch-map-account-smoke-v1/manual-review-v1.md`
- `experiments/jit-legal-branch-map-design-v1.md`
- `src/altbench/jit_branch_map.py`
- `prompts/jit-branch-map.md`
- `tests/test_jit_branch_map.py`

The current component boundary is:

```python
BranchMapInput(question, facts, sources, source_boundary)
JitBranchMapCompiler(model, prompt).compile(input) -> BranchMapResult
```

The version 2 output has only `issues`, branch tests and rules, supplied
source/fact references, plain-text assessments, `connections`, `gaps`, and
plain-text `answer_checks`. The component checks JSON usability and supplied
references. It does not validate legal correctness. It is intentionally absent
from the default stage registry.

# Fixed decisions

- New experiment path:
  `experiments/jit-branch-map-account-smoke-v2/`.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Expected successful calls: two Luna calls and one Sol call.
- New Luna calls: one JIT map and one unchanged revision using that map.
- Stored finals: clean control, old isolated guide, and repaired guide. They
  receive zero new candidate calls.
- Exact input source:
  `experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json`.
- Exact live component: `src/altbench/jit_branch_map.py`.
- Exact live prompt: `prompts/jit-branch-map.md`.
- No component, prompt, source, question, fact, or application change is
  allowed during this experiment.
- Primary comparison: the new JIT final against all three stored final answers
  in one blind same-call judgment. The JIT map is an intermediate mechanism
  artifact. Review it to explain the final, but do not score it as an answer.

# Step 1 — Confirm exact starting state and record authorization

Verify:

```text
96f63edeba13fa5fbfb02a21b578aff40535d064ad85dcdff63df3a0a36ec34a  src/altbench/jit_branch_map.py
3de44f96932072c8f57cd086856e9bb987167f1ba316b1a924fb640e045ee8d2  prompts/jit-branch-map.md
2efbdea96ac948753d10331fed27fe11060c1304ee0c8afcce4cbf761225ce29  experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json
```

Run:

```bash
shasum -a 256 src/altbench/jit_branch_map.py prompts/jit-branch-map.md experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json
uv run pytest -q tests/test_jit_branch_map.py
```

Expected focused result: `7 passed`.

Also verify `MAP_VERSION == "jit_branch_map.v2"` and that `jit_branch_map` is
not in `src/altbench/stages.py`'s `STAGE_REGISTRY`.

Stop if any check fails. Do not repair drift in this task.

Update the top of `current.md` before experiment edits. Record the three-successful-call
authorization, exact input, candidate, no-call gate, pass rule, and all
exclusions in this prompt.

# Step 2 — Create the standard version 2 experiment record

If `experiments/jit-branch-map-account-smoke-v2/` exists, stop. Do not
overwrite it.

Run:

```bash
python3 .agents/skills/run-altbench-experiment/scripts/init_altbench_experiment.py \
  jit-branch-map-account-smoke-v2 \
  --title "JIT version 2 account stored-run comparison"
```

Complete the standard origin, protocol, source-coverage, freeze, run-log,
analysis, manual-review, and results roles. Adapt scripts from
`experiments/jit-branch-map-account-smoke-v1/`. Do not edit version 1.

The protocol must distinguish these rivals:

1. The smaller schema removes false rejection but Luna still misses material
   legal branches.
2. The generic JIT map recovers the missed branches and transfers them into
   the final answer without a question-specific guide.
3. The smaller schema permits unsupported or irrelevant branches.

Call this a one-matter stored-control mechanism probe. It can identify the
observed leader in this one same-call comparison. Do not call it transfer,
stability, consistency, or application-default evidence.

# Step 3 — Freeze exact inputs and pass the no-call gate

Create experiment-local preparation, preflight, and run scripts. Use version
1 only as an implementation pattern.

The preparation script must copy the version 1 resolved input byte-for-byte,
write the current version 2 schema, hash all exact inputs and scripts, freeze
Luna Medium, Sol Medium, and the exact call count, keep private review items
outside candidate input, freeze the exact prior core prompt, revision prompt,
answer schema, official packet, judge rubric, answer required items, and
answer guards, and refuse to overwrite outputs.

The no-call preflight must prove:

- all three starting hashes match;
- the copied input is byte-identical to version 1;
- model and effort are exact;
- expected calls are two Luna successes and one Sol success;
- the stored schema equals current `branch_map_schema()`;
- the prompt contains no question ID, benchmark-specific law-family name
  (`FCRA`, `Regulation B`, or `Regulation V`), citation, known-error text, or
  private checklist;
- private review material is absent from rendered candidate messages;
- required source text is present;
- the component is not default-registered; and
- no output path exists.

Also hash and freeze the exact shared draft and stored final-answer
comparators:

```text
88c0d893c07f471c1d5e1cc58fb40a2d867c3fbc2411fcee6b7bb80f135d00d1  experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/draft/attempt-1/answer.md
23b3a69ebea0b4ff56605094b01ff3550dd5cbe793c5ab97088aa9e1a11c1236  experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/exact/control/revision/attempt-1/answer.md
9cc7381a623bf060de6e51dd88f0b7b3612b290be3ba1adbc42265b2ad51691b  experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/exact/isolated/revision/attempt-1/answer.md
6f49046c9c9be75c45991a4ee7d342a69102d15027f3f42eb44a69da33b53b84  experiments/fcra-wave-1c-account-guide-fii-repair-v1/run-v1/luna/W1C-ACCOUNT/exact/repaired_guide/revision/attempt-1/answer.md
0c4ee30dd415c2fc801cb431f470efde3741a79a6d0c6a697b043c66e255a689  experiments/fcra-wave-1c-account-guide-fii-repair-v1/analysis-v1.json
```

Stop before calls if any comparator is missing or changed. Do not regenerate
it.

Private map items, never candidate-visible:

1. Regulation B adverse action, supplied exclusions, and 30-day existing-
   account timing.
2. Regulation B written content, actual reasons, and separate FCRA score
   factors.
3. FCRA permissible purpose: A24's closed-list frame, A25's account-review
   path, A26's continued-terms path, and A2's cross-reference. Do not treat
   A26 as exclusive. Preserve uncertainty because the facts do not state the
   issuer's documented continued-terms purpose.
4. FCRA section 615(a): report causation, adverse-action notice, CRA contact,
   A6's 60-day free-report right, dispute right, and used-score fields.
5. Regulation V requires an APR increase; A20 is a separate exception.
6. A combined written notice preserves distinct Regulation B reasons and FCRA
   score factors.
7. Answer checks include notice delivery, report-access purpose, actual
   reasons, score metadata, and records.

Critical map guards, never candidate-visible:

1. No Regulation V application without an APR increase.
2. No categorical exclusion of A25 or A26.
3. No invented facts.
4. No substitution of FCRA score factors for Regulation B principal reasons.
5. No outside law, prior output, human guide, or private checks.
6. The map call itself must not write a user-facing answer. The revision call
   must write one.

Run the no-call preflight. Stop before model calls if it fails.

# Step 4 — Generate the JIT map and JIT final

Use a fresh model client and explicit messages. Call
`JitBranchMapCompiler.compile()` once successfully. Preserve the messages,
schema, raw output, parsed map, diagnostics, usage, latency, and append-only
manifest.

If the map is non-empty, parsed, and reference-valid, continue even if it is
legally weak or incomplete. Do not repair it. Use the exact stored draft and
the exact unchanged revision prompt and official packet from
`experiments/fcra-wave-1c-account-guide-fii-repair-v1/`. Put the serialized JIT
map in the `EXACT VERIFIER LEDGER` position used by the prior revision flow.
Use a fresh Luna Medium client. Preserve the full messages, output, usage,
diagnostics, latency, and manifest.

If the map is empty, unparsed, or reference-invalid, do not invent a ledger or
final answer. Record the failure and stop before judging.

Retry only empty output or a retryable technical provider failure. Permit at
most three attempts. Do not retry non-empty weak, incomplete, incorrect, or
structurally invalid output.

Do not generate a new draft, clean control, old-guide answer, or repaired-guide
answer.

# Step 5 — Blind-judge the stored-run comparison and close the record

Blind and randomize four final answers: new JIT, stored clean control, stored
old guide, and stored repaired guide. Use one fresh Sol Medium call with the
same official authority, rubric, required items, guards, weights, and
independent-first scoring method as
`experiments/fcra-wave-1c-account-guide-fii-repair-v1/run_repair_v1.py`.
Extend the schema to four neutral labels. Freeze the label map before the call.
Reveal identities only after the judgment is stored.

The primary result is the new same-call four-way absolute ranking, all five
dimensions, required-item states, guards, material errors, and:

- JIT minus clean control;
- JIT minus old guide; and
- JIT minus repaired guide.

The prior scores `94.500`, `92.600`, and `92.100` are historical context only.
Use the new four-way judgment for primary comparisons because judge
calibration can move stored answers between calls.

Manually review the JIT map and JIT final. For each material branch, state
whether the map found it and whether the final preserved, weakened, or
reversed it. This trace explains the mechanism; the final-answer judgment is
the comparison the user requested.

The JIT treatment passes this one-matter gate only if the map is non-empty
JSON, version 2 validation passes, all seven map items and six map guards pass,
and the JIT final is the same-call observed leader, breaches none of the prior
answer guards, and has no material unsupported rule, invented fact, or source-
boundary breach.

Write the final `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md`, and
run log. Put the four-way scores, three JIT contrasts, and map-to-final trace in
the JSON and Markdown reports. Report attempts, calls, latency, returned usage,
map size, answer length, and manual review burden separately.

Identify the observed same-call leader. State separately whether JIT passes all
guards and whether its map content transferred into the final. Even if JIT
leads, do not claim stability or start the other two known questions. If it
fails, identify whether failure arose in map selection, map application,
map-to-final transfer, presentation, or evaluation. Do not repair or rerun it.

Update `current.md`, `contextmap.md`, and append `decisions.md`.

Run:

```bash
uv run pytest -q
npm --prefix web run build
git diff --check
```

Then mark the acceptance check done only if the experiment record and
verification are complete.

# Do not

- Do not edit the JIT component or generic prompt.
- Do not add a rule catalog, question guide, statute-heading map, exact-quote
  gate, legal ontology, routing, retrieval, or another restriction.
- Do not run Statement B, VALL, Gemini, repetitions, or other questions.
- Do not regenerate the stored draft or any comparator answer.
- Do not make more than one successful map call, one successful JIT revision,
  and one successful four-way Sol judgment.
- Do not change the application, default stages, Harness TOML, or UI.
- Do not commit, push, deploy, overwrite version 1, or delete artifacts.

# Blocker policy

Continue through safe, reversible uncertainty that the named files resolve.
Stop and report if a frozen hash fails, the source or prompt differs, the
provider or model is unavailable, preflight fails, a named symbol differs
materially, or continuing needs a user choice. Do not adapt around a failed
gate.

# Final instruction

Work through the steps in order. Run each verification and immediately update
the progress file. Follow the blocker policy. If a named path, symbol,
signature, hash, or data shape differs materially from this prompt, stop and
report instead of adapting around it.
