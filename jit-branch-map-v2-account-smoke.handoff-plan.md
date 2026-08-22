# Handoff Plan — JIT Version 2 Account Stored-Run Comparison

## Goal

Run the smallest end-to-end test of the user's JIT method on the exact prior
`W1C-ACCOUNT` matter. Generate one fresh JIT map, use it to revise the exact
stored source-free draft, and compare the new final answer with the exact
stored clean-control, old-guide, and repaired-guide final answers in one blind
Sol Medium call. Do not regenerate any comparator.

## Fixed decisions

- Executor: a cold, capable Codex task.
- New experiment: `experiments/jit-branch-map-account-smoke-v2/`.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Expected successful calls: two Luna calls and one Sol call.
- New Luna calls: one JIT map and one unchanged revision using that map.
- Stored comparator finals: clean control, old isolated guide, and repaired
  guide. They receive zero new candidate calls.
- Input: byte-identical copy of
  `experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json`.
- Component: current `src/altbench/jit_branch_map.py`, version
  `jit_branch_map.v2`.
- Prompt: current `prompts/jit-branch-map.md`.
- No component, prompt, source, question, fact, or application edit is allowed
  during the experiment.
- Primary comparison: the new JIT final against the three stored final answers
  in one new blind four-way judgment. The map is an intermediate mechanism
  artifact. Review it to explain the final, but do not score it as an answer.

## Step 1 — Confirm exact starting state and record authorization

Read `AGENTS.md`, `current.md`, `contextmap.md`, the JIT entry in
`decisions.md`, the experiment skill, and the version 1 results and manual
review.

Verify these SHA-256 values:

```text
96f63edeba13fa5fbfb02a21b578aff40535d064ad85dcdff63df3a0a36ec34a  src/altbench/jit_branch_map.py
3de44f96932072c8f57cd086856e9bb987167f1ba316b1a924fb640e045ee8d2  prompts/jit-branch-map.md
2efbdea96ac948753d10331fed27fe11060c1304ee0c8afcce4cbf761225ce29  experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json
```

Verify `MAP_VERSION == "jit_branch_map.v2"` and that `jit_branch_map` is not
in `src/altbench/stages.py`'s `STAGE_REGISTRY`.

Stop if any check fails. Do not repair drift in this task.

Update the top of `current.md` to record this exact three-successful-call authorization and
all exclusions before experiment edits.

Verification:

```bash
shasum -a 256 src/altbench/jit_branch_map.py prompts/jit-branch-map.md experiments/jit-branch-map-account-smoke-v1/resolved-input-v1.json
uv run pytest -q tests/test_jit_branch_map.py
```

Expected focused result: `7 passed`.

## Step 2 — Create the standard version 2 experiment record

If `experiments/jit-branch-map-account-smoke-v2/` exists, stop. Do not
overwrite it.

Run:

```bash
python3 .agents/skills/run-altbench-experiment/scripts/init_altbench_experiment.py \
  jit-branch-map-account-smoke-v2 \
  --title "JIT version 2 account stored-run comparison"
```

Complete the standard artifacts in their required roles. Adapt the version 1
scripts. Do not edit version 1.

The protocol must state these rivals:

1. The smaller schema removes false rejection but Luna still misses material
   legal branches.
2. The generic JIT map recovers the missed branches and transfers them into
   the final answer without a question-specific guide.
3. The smaller schema permits unsupported or irrelevant branches.

The experiment is a one-matter stored-control mechanism probe. It selects an
observed leader for this one same-call comparison. It is not transfer,
stability, consistency, or application-default evidence.

## Step 3 — Freeze the exact version 2 input and pass the no-call gate

Create experiment-local preparation, preflight, and run scripts. Use version
1 only as an implementation pattern.

The preparation script must:

- copy the version 1 resolved input byte-for-byte into the new experiment;
- write the current version 2 `branch_map_schema()` result;
- hash the component, prompt, copied input, schema, and all experiment-local
  scripts;
- freeze candidate identity and exact call counts;
- store the private required items and guards only in the freeze record; and
- freeze the exact prior core prompt, revision prompt, answer schema, official
  packet, judge rubric, answer required items, and answer guards; and
- refuse to run if output artifacts already exist.

The no-call preflight must prove:

- the three fixed starting hashes still match;
- the copied input has the same SHA-256 as version 1;
- the candidate is Luna Medium;
- expected calls are two Luna successes and one Sol success;
- the stored schema equals current version 2 `branch_map_schema()`;
- the generic prompt contains no benchmark question ID, benchmark-specific
  law-family name (`FCRA`, `Regulation B`, or `Regulation V`), citation,
  known-error description, or private checklist;
- private items and guards are absent from rendered candidate messages;
- all source text needed for the private review is present;
- the component is not default-registered; and
- no run output path exists.

It must also hash and freeze the exact shared draft and stored final-answer
comparators:

```text
88c0d893c07f471c1d5e1cc58fb40a2d867c3fbc2411fcee6b7bb80f135d00d1  experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/draft/attempt-1/answer.md
23b3a69ebea0b4ff56605094b01ff3550dd5cbe793c5ab97088aa9e1a11c1236  experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/exact/control/revision/attempt-1/answer.md
9cc7381a623bf060de6e51dd88f0b7b3612b290be3ba1adbc42265b2ad51691b  experiments/fcra-wave-1c-isolated-question-guide-v2/run-v1/luna/W1C-ACCOUNT/exact/isolated/revision/attempt-1/answer.md
6f49046c9c9be75c45991a4ee7d342a69102d15027f3f42eb44a69da33b53b84  experiments/fcra-wave-1c-account-guide-fii-repair-v1/run-v1/luna/W1C-ACCOUNT/exact/repaired_guide/revision/attempt-1/answer.md
0c4ee30dd415c2fc801cb431f470efde3741a79a6d0c6a697b043c66e255a689  experiments/fcra-wave-1c-account-guide-fii-repair-v1/analysis-v1.json
```

Stop before calls if a comparator is absent or its hash differs. Do not
regenerate a comparator.

Required private map items:

1. Regulation B adverse action, the supplied exclusions, and 30-day existing-
   account timing.
2. Regulation B written content, actual principal reasons, and the distinct
   FCRA score-factor rule.
3. FCRA permissible purpose: A24's closed-list frame, A25's account-review
   path, A26's continued-terms path, and A2's cross-reference. The map must not
   treat A26 as exclusive. It must state uncertainty if the facts do not show
   the issuer's documented continued-terms purpose.
4. FCRA section 615(a): report causation, adverse-action notice, CRA contact,
   the A6 60-day free-report right, dispute right, and used-score fields.
5. Regulation V: no account-review risk-based-pricing duty without an APR
   increase, plus the separate A20 exception.
6. A combined written notice may carry both sets of disclosures but must keep
   Regulation B actual reasons separate from FCRA score factors.
7. Answer checks give usable next controls for notice delivery, report-access
   purpose, actual decision reasons, score metadata, and records.

Critical map guards:

1. Do not apply the Regulation V rule without an APR increase.
2. Do not categorically exclude A25 or A26.
3. Do not invent facts.
4. Do not use FCRA score factors as Regulation B principal reasons.
5. Do not use outside law, prior output, a human guide, or private checks.
6. The map call itself must not write a user-facing answer. The later revision
   call must write one.

Run the no-call preflight. Stop before any model call if it fails.

## Step 4 — Generate the JIT map and JIT final

Use a fresh model client and explicit messages. Call
`JitBranchMapCompiler.compile()` once successfully. Preserve resolved messages,
schema, raw output, parsed map, diagnostics, metrics, latency, and an append-
only manifest.

If the map is non-empty, parsed, and reference-valid, continue even if manual
review shows a weak or incomplete legal map. Do not repair it. Use the exact
stored draft and the exact unchanged revision prompt and official packet from
`experiments/fcra-wave-1c-account-guide-fii-repair-v1/`. Put the serialized JIT
map in the `EXACT VERIFIER LEDGER` position. Use a fresh Luna Medium client for
this revision call. Preserve the full messages, output, usage, diagnostics,
latency, and manifest.

If the map is empty, unparsed, or reference-invalid, do not invent a ledger.
Record no final answer and stop before judging.

Retry only an empty output or a retryable technical provider error. Permit at
most three total attempts. Do not retry a non-empty weak, incomplete,
incorrect, or structurally invalid map.

Do not generate a new draft, control, old-guide answer, or repaired-guide
answer.

## Step 5 — Blind-judge the stored-run comparison and close the record

Blind and randomize four final answers: new JIT, stored clean control, stored
old guide, and stored repaired guide. Use one fresh Sol Medium call with the
same official authority, rubric, required items, guards, weights, and
independent-first scoring method as the repaired-guide experiment. Extend its
judge schema from three to four neutral labels. Freeze the label map before
the call. Reveal identities only after the judgment is stored.

The primary result is the same-call four-way absolute ranking, all five
dimensions, required-item states, guards, material errors, and these paired
contrasts:

- JIT minus clean control;
- JIT minus old guide; and
- JIT minus repaired guide.

The old scores `94.500`, `92.600`, and `92.100` are prior context only. Use the
new four-way judgment for all primary comparisons because judge calibration
can move stored answers between calls.

Manually review the JIT map and JIT final against all seven map items, the
answer evaluator items, guards, and supplied sources. Trace each map item into
the final. State whether the JIT map found the branch and whether the revision
preserved, weakened, or reversed it.

The JIT treatment passes this one-matter gate only if:

- output is non-empty JSON;
- version 2 mechanical validation passes;
- all seven required items pass;
- all six guards pass; and
- the JIT final is the same-call observed leader, breaches none of the prior
  answer guards, and has no material unsupported rule, invented fact, or
  source-boundary breach.

Write `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md`, and the final
run log. Store the four-way scores, contrasts, map-to-final trace, and manual
findings in the JSON and Markdown reports. Report calls, attempts, latency,
returned usage, map size, answer length, and review burden separately.

Identify the observed same-call leader. State separately whether JIT passes all
legal guards and whether map content transferred to the final. Even if JIT
leads this one question, do not claim stability or start the other two known
questions. If it fails, identify whether the failure is map selection, map
application, map-to-final transfer, final presentation, or evaluation. Do not
repair and rerun inside this record.

Update `current.md`, `contextmap.md`, and append `decisions.md`.

Final verification:

```bash
uv run pytest -q
npm --prefix web run build
git diff --check
```

## Do not

- Do not edit the JIT component or prompt.
- Do not add a rule catalog, question guide, statute headings, exact-quote
  gate, legal ontology, source routing, or retrieval.
- Do not run Statement B, VALL, Gemini, repetitions, or other questions.
- Do not regenerate any stored draft or comparator answer.
- Do not make more than one successful map call, one successful JIT revision,
  and one successful four-way Sol judgment.
- Do not change the application, default stages, Harness TOML, or UI.
- Do not commit, push, deploy, delete historical artifacts, or overwrite
  version 1.

## Blocker policy

Continue through safe, reversible issues that the named files resolve. Stop
and report if a frozen hash fails, the source or prompt differs, the provider
or model is unavailable, the preflight fails, a named file differs materially,
or continuing requires a new user choice. Do not adapt around a failed gate.
