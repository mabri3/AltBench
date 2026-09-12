# Build and Test a Swappable SQLite Retriever in AltBench

Work in:

`/Users/bharris/Documents/ChatGPT/AltBench`

Build one disabled-by-default repository-local SQLite FTS5 retriever that uses
AltBench's existing plugin contract. Then design, freeze, run, analyze, and
document `experiments/sqlite-law-level-retrieval-v1/`. Compare the current
lexical retriever, the SQLite plugin over all 13 frozen law sources, and the
same unchanged SQLite plugin over a supplied known-law source subset.

The user authorizes the new plugin, its focused tests, the experiment, and the
required control-plane updates. The user does not authorize application-host
changes, starter-Harness changes, external downloads, model calls, commits,
pushes, deployments, or default promotion.

## Resume protocol

Use `/Users/bharris/Documents/ChatGPT/AltBench/sqlite-law-level-retrieval-experiment.handoff-progress.md`.

- Before starting, read it and begin at the first pending step.
- Do not redo a step marked done.
- After each step, run its verification and immediately mark it done.
- On failure, record `FAILED: <reason>` and apply the blocker policy.
- If a done step no longer passes verification, stop instead of repeating it.

## Required reading

Read completely before edits:

- `AGENTS.md`
- `current.md`
- `contextmap.md`
- relevant retrieval, plugin, graph, Oracle, and SQLite entries in `decisions.md`
- `.agents/skills/run-altbench-experiment/SKILL.md`
- `.agents/skills/run-altbench-experiment/references/standards.md`
- `.agents/skills/run-altbench-experiment/references/root-cause-analysis.md`
- `experiments/experiment_methodolgies.md`
- `experiments/jit-luna-four-question-full-clean-context-v1/results-v1.md`
- `experiments/jit-luna-four-question-full-clean-context-v1/source-coverage-v1.md`
- `experiments/jit-luna-four-question-full-clean-context-v1/freeze-manifest-v1.json`
- `experiments/w1c-oracle-source-graph-v3/results-v1.md`
- `experiments/jit-rule-family-router-boundary-audit-v1/results-v1.md`
- `src/altbench/plugin_contracts.py`
- `src/altbench/plugins.py`
- `src/altbench/memory.py`
- `tests/test_plugin_host.py`
- `tests/test_memory_strategies.py`
- `plugins/semantic-retrieval/plugin.toml`
- `plugins/semantic-retrieval/src/plugin.py`
- `plugins/semantic-retrieval/tests/test_retrieval.py`

Capture `git status --short`. Preserve every unrelated change. Never rewrite a
historical experiment.

Also record the SHA-256 of `config/harness.toml` before edits. Recompute it in
Step 3 and at final verification. It must remain identical.

Verified facts:

- SQLite `3.51.0` and FTS5 work through Python's standard `sqlite3` module.
- `PluginCatalog` discovers only `plugins/*/plugin.toml`.
- A ready command plugin with `slot = "retriever"` can be selected as
  `plugin:<id>` through `resolve_plugins`.
- `retrieval_candidates` invokes the JSONL command and rejects unknown source
  IDs, bad offsets, or text that differs from `SourceRecord.text[start:end]`.
- `PluginMemoryStrategy` assembles accepted candidates without requiring a new
  memory strategy.
- The starter Harness currently uses `retrievers = ["builtin:lexical"]`.
- The new plugin is disabled when its ID is absent from that list.

## Step 1 — Preserve state and verify FTS5

Read all required files. Capture repository status. Run:

```bash
python3 - <<'PY'
import sqlite3
con = sqlite3.connect(':memory:')
con.execute("CREATE VIRTUAL TABLE probe USING fts5(body, source_id UNINDEXED)")
con.execute("INSERT INTO probe(body, source_id) VALUES (?, ?)", ('adverse action notice', 'S1'))
assert con.execute("SELECT source_id FROM probe WHERE probe MATCH 'adverse'").fetchone() == ('S1',)
print(sqlite3.sqlite_version, 'FTS5 PASS')
PY
```

Expected: `3.51.0 FTS5 PASS`. Stop if it fails. Mark Step 1 done.

## Step 2 — Build the plugin fail-first

Create exactly this new module:

```text
plugins/sqlite-law-retrieval/
  plugin.toml
  README.md
  src/plugin.py
  tests/test_plugin.py
```

Do not create a virtual environment or add a dependency. `src/plugin.py` must
start with `#!/usr/bin/env python3` and must be executable. It is a one-request
JSONL command like the existing semantic retriever.

Start with this manifest:

```toml
id = "sqlite-law-retrieval"
version = "0.1.0"
ready = false
kind = "command"
slot = "retriever"
protocol_version = 1
host_contract = "1"
settings = ["max_results", "max_chunk_chars"]
env = []
entrypoint = ["src/plugin.py"]
```

Set `ready = true` only after Step 3 passes. Ready means available for explicit
selection. It does not mean enabled by default or promoted.

### Plugin behavior

Accept only protocol version 1 and operation `retrieve`. Validate that settings
and payload are objects, `payload.query` is text, and `payload.sources` is a
list. Each source must have non-empty text `id` and text-valued `text`. Reject
invalid input with one honest `ok: false` JSON response line.

Settings:

- `max_results`: default 8; integer 1 through 20.
- `max_chunk_chars`: default 1,800; integer 200 through 4,000.

Chunk each supplied source independently:

1. Split on runs of at least two newline characters while retaining exact
   Python character offsets.
2. Remove only blocks whose text is all whitespace.
3. For a block longer than `max_chunk_chars`, split at an existing single
   newline when that gives a non-empty piece within the limit.
4. Otherwise use consecutive exact pieces no longer than the limit.
5. Do not overlap, merge, rewrite, normalize, summarize, or infer source text.
6. Preserve input source order and ascending offsets.

Normalize the query with `[A-Za-z0-9]+`, lowercase, remove tokens shorter than
three characters, remove exactly `the`, `and`, `for`, `that`, `with`, `from`,
`what`, `when`, `where`, `which`, `this`, `into`, `uses`, and `provide`, and
deduplicate in first-seen order. Quote the remaining terms and join them with
`OR`. An empty normalized query returns an empty candidate list.

For every request, create one SQLite `:memory:` database. Create one FTS5 table
using `unicode61`. Store source ID, source order, start, and end as unindexed
columns. Index the exact chunk text. Insert chunks in deterministic source and
offset order. Query with FTS5 `MATCH`, order by `bm25` ascending, then source
order and start ascending. Return at most `max_results` candidates. Convert the
rank to a numeric score while preserving this order.

Every candidate must contain only:

```json
{
  "source_id": "exact supplied ID",
  "start": 0,
  "end": 100,
  "text": "exact source.text[start:end]",
  "score": 0.0
}
```

The result object may also report `sqlite_version`, `chunks_indexed`,
`index_ms`, and `query_ms`. The response metrics must report `tokens: 0` and
`cost: 0`.

The plugin must be generic. It must not contain AltBench question IDs, law
names, route rules, legal outcomes, private paths, qrels, answer keys, synonym
lists, embeddings, graph edges, network access, or model calls. The upstream
caller controls law selection by choosing which `SourceRecord` objects it sends.

Write fail-first tests before completing implementation. Cover:

- valid and invalid JSONL envelopes;
- unsupported protocol and operation;
- invalid settings, missing keys, wrong types, and malformed sources;
- empty query and empty sources;
- deterministic repeated output;
- exact offsets and exact source slices;
- multiple chunks and multiple sources;
- maximum result and chunk bounds;
- a query with punctuation that cannot become raw FTS syntax;
- no file, network, model, or environment dependency.

Run:

```bash
chmod +x plugins/sqlite-law-retrieval/src/plugin.py
uv run pytest -q plugins/sqlite-law-retrieval/tests
```

Do not set `ready = true` yet. Mark Step 2 done after the focused tests pass.

## Step 3 — Prove it is swappable through AltBench

Add integration tests in `plugins/sqlite-law-retrieval/tests/test_plugin.py`.
Use the real host path, not a direct function call:

1. `PluginCatalog` discovers the manifest.
2. `resolve_plugins` selects `plugin:sqlite-law-retrieval` as the only plugin
   retriever with settings `max_results = 2` and `max_chunk_chars = 200`.
3. `retrieval_candidates` invokes the command and host provenance validation
   accepts the returned candidates.
4. `PluginMemoryStrategy.prepare` with this resolved command and no built-in
   lexical candidates includes an exact retrieved source slice.
5. A configuration with no SQLite plugin reference does not activate it.
6. Two invocations with identical inputs return the same ordered candidates.

After these tests pass, change only `ready = false` to `ready = true`. Rerun the
tests through discovery and resolution.

Add this optional example to the plugin README, but do not edit the actual
Harness:

```toml
[memory]
retrievers = ["plugin:sqlite-law-retrieval"]

[plugins.sqlite-law-retrieval]
max_results = 10
max_chunk_chars = 1800
```

Run:

```bash
uv run pytest -q plugins/sqlite-law-retrieval/tests
uv run pytest -q tests/test_plugin_host.py tests/test_memory_strategies.py
```

Confirm `config/harness.toml` is byte-unchanged. Mark Step 3 done.

## Step 4 — Create, preflight, and freeze the experiment

If `experiments/sqlite-law-level-retrieval-v1/` exists, stop. Do not overwrite
it. Otherwise run:

```bash
python3 .agents/skills/run-altbench-experiment/scripts/init_altbench_experiment.py \
  sqlite-law-level-retrieval-v1 \
  --title "Swappable SQLite law-level retrieval probe"
```

Complete the standard experiment artifacts in the required order.

Use these four exact public questions from
`experiments/jit-luna-four-question-full-clean-context-v1/freeze-manifest-v1.json`:

- `W1C-DENIAL`
- `W1C-COUNTEROFFER`
- `RB-02`
- `FCRA-AN-01`

Use the exact 13 `full_clean_sources` paths and hashes from that manifest.
Assign source IDs `FULL01` through `FULL13` in manifest order. In the
experiment source manifest only, map:

- `FULL01`–`FULL04` to `reg_b`.
- `FULL05`–`FULL08` to `fcra`.
- `FULL09`–`FULL13` to `reg_v`.

Use exactly three arms:

1. `L0-current-lexical-global`: call existing
   `src.altbench.memory._lexical_candidates` with all 13 `SourceRecord` values
   and `max_results=10`.
2. `S0-sqlite-plugin-global`: discover and resolve the frozen plugin, then call
   `retrieval_candidates` with all 13 sources and settings
   `max_results=10`, `max_chunk_chars=1800`.
3. `S1-sqlite-plugin-known-law`: use the same frozen manifest, file hashes,
   settings, query, and host call, but pass only the source subset selected by:

```json
{
  "RB-02": ["reg_b"],
  "FCRA-AN-01": ["fcra"],
  "W1C-DENIAL": ["reg_b", "fcra"],
  "W1C-COUNTEROFFER": ["reg_b", "fcra", "reg_v"]
}
```

S1 is a known-law Oracle ceiling. It does not test a router.

Build private qrels only after sources, questions, plugin chunking, and settings
are fixed. Use:

- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/` for W1C.
- `experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/` and its
  `source-coverage-v1.md` for RB-02 and FCRA-AN-01.
- `experiments/jit-luna-four-question-full-clean-context-v1/source-coverage-v1.md`
  as a cross-check.

Map each required authority unit to exact source spans and deterministic plugin
chunks. Do not make a provider or helper-model call. Stop as failed setup if a
required unit is absent or ambiguous. Neither the plugin nor the retrieval
runner may read qrels, required items, guards, Oracle packets, prior answers,
or results. Only the analyzer may read qrels after raw outputs are frozen.

Each qrel must be the smallest exact operative source span that expresses one
authority unit. Split a longer excerpt only at an existing paragraph or
subparagraph boundary. Freeze these scoring rules before retrieval:

- An authority unit is retrieved when the union of returned candidate
  intervals from the same source covers at least 80% of its qrel span.
- A candidate is relevant for precision when its intersection with at least
  one qrel is at least the smaller of 200 characters or 50% of that qrel's
  length.

Primary endpoint: mean binary required-authority-unit recall within the first
8,000 returned source characters. Secondary endpoints: recall and precision at
1, 3, 5, and 10; MRR; unrelated-chunk rate; relevant source diversity; exact
provenance; returned characters; total plugin latency; and chunks indexed.

Main contrast: `S0-L0`. Law-selection ceiling contrast: `S1-S0`.

Add experiment-local tests proving:

- exact source hashes and question copies;
- exact plugin hash and version;
- S0 and S1 use the same plugin/settings and differ only in source subset;
- the scored SQLite cells invoke `PluginCatalog`, `resolve_plugins`, and
  `retrieval_candidates` rather than importing the plugin implementation;
- all candidates pass exact source provenance;
- 4 questions × 3 arms = 12 result sets;
- the plugin and runner cannot access private evaluator paths;
- repeat queries are deterministic;
- no model or network call exists.

Freeze all execution-critical inputs only after no-call preflight passes. A
failed source, qrel, contract, or separation gate is `failed setup; no
hypothesis result`.

Run:

```bash
uv run pytest -q experiments/sqlite-law-level-retrieval-v1/test_sqlite_retrieval_v1.py
python3 experiments/sqlite-law-level-retrieval-v1/run_retrieval_v1.py --check
```

Mark Step 4 done only after the freeze status is `frozen; not run`.

## Step 5 — Execute, analyze, review, and report

Run each of the 12 deterministic cells once. Preserve raw outputs and host trace
events before analysis. Never call the plugin's internal `retrieve` function
for a scored cell. Never alter queries, sources, routes, chunks, settings, or
qrels after seeing results.

Only after raw results are frozen, calculate for every arm and question:

- required-authority recall under the first 8,000 returned text characters;
- recall and precision at 1, 3, 5, and 10;
- MRR;
- unrelated-chunk rate;
- distinct relevant source count;
- exact source-ID, offset, text, and hash integrity;
- returned characters;
- plugin process latency and indexed chunk count.

Report absolute rankings first, then each question, then `S0-L0` and `S1-S0`.
Manually audit qrels, false positives, false negatives, and chunk-boundary
effects. State that S1 is an Oracle ceiling, not a working router.

Interpret results as follows:

- S0 above L0: the SQLite plugin improved retrieval without law filtering.
- S1 above S0: law-level narrowing removed noise; test a real multi-label
  router next.
- S1 and S0 equal and strong: do not add routing for this corpus yet.
- Both SQLite arms weak: isolate chunking from ranking before graph or semantic
  work.
- All arms complete: retrieval is not the current bottleneck; test application
  or answer transfer.

Do not promote or default-enable the plugin. Update `current.md`,
`contextmap.md`, and `decisions.md` only as required by the experiment method.

Final verification:

```bash
uv run pytest -q plugins/sqlite-law-retrieval/tests
uv run pytest -q tests/test_plugin_host.py tests/test_memory_strategies.py
uv run pytest -q experiments/sqlite-law-level-retrieval-v1/test_sqlite_retrieval_v1.py
python3 experiments/sqlite-law-level-retrieval-v1/run_retrieval_v1.py --check
python3 experiments/sqlite-law-level-retrieval-v1/analyze_retrieval_v1.py --check
git diff --check
```

Report every command and result. Mark Step 5 and Acceptance done only after all
checks pass.

## Do not

- Do not edit `src/altbench/`, `config/harness.toml`, prompts, skills, or an
  existing experiment.
- Do not add dependencies or create a plugin virtual environment.
- Do not add persistent SQLite files, cache invalidation, migrations, daemons,
  or a database server. Use one in-memory database per invocation.
- Do not hardcode laws, routes, question IDs, or legal policy in the plugin.
- Do not use semantic retrieval, reranking, embeddings, graph construction,
  query rewriting, synonyms, network access, or model calls.
- Do not expose private evaluator content to the plugin or runner.
- Do not edit the starter Harness or enable the plugin by default.
- Do not commit, push, deploy, or delete material files.
- Preserve every unrelated working-tree change.

## Blocker policy

Stop and preserve a failed setup if FTS5 is unavailable, a source hash changes,
an authority unit cannot be mapped exactly, the plugin cannot pass the real
host contract without changing application code, the experiment path already
exists, or a focused test remains failed after diagnosis. Do not silently edit
the host or substitute another retrieval method.

## Parked work

- Learned multi-label law router: only if S1 materially exceeds S0.
- Different chunking: only after a documented boundary miss.
- Existing semantic retriever or cross-encoder: only if known-law SQLite is
  still weak.
- Exact cross-reference expansion: only after a citation-reachable miss.
- GraphRAG or external frameworks: only after smaller mechanisms fail.
- Answer replay: only after useful authority recall and perfect provenance.

Work through the steps in order. Run each verification. Update the progress
file immediately after each step. If any named path, contract, or signature
differs materially, stop and report instead of adapting around it.
