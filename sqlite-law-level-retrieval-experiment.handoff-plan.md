# Swappable SQLite Retrieval Plugin Experiment — Handoff Plan

Date: `2026-08-24`

Status: ready for execution in a fresh capable Codex task

## Thesis

Build one repository-local SQLite FTS5 retriever that implements AltBench's
existing `retriever` plugin contract. Keep it disabled in the starter Harness.
Then test the same frozen plugin in two modes: all 13 law sources and a
question-specific subset of law sources. Compare both with AltBench's current
lexical retriever. This tests a swappable module, not an experiment-only search
script.

## Payoff moment

AltBench discovers `plugin:sqlite-law-retrieval`, a host-contract test retrieves
exact source slices through it, and the experiment report shows whether SQLite
or correct law-level source selection improves hidden authority recall.

## Demo script

1. Discover the new plugin through `PluginCatalog`.
2. Resolve it through the `retriever` slot without changing `config/harness.toml`.
3. Send a question and frozen `SourceRecord` values through
   `retrieval_candidates`.
4. Confirm that every candidate has an exact source ID, offset, and text slice.
5. Run four reviewed questions through current lexical retrieval, the SQLite
   plugin over the full corpus, and the same plugin over the known-law subset.
6. Report authority recall, precision, ordering, provenance, latency, and the
   next discriminating test.

## Build

### Step 1 — Read and preserve state

Read `AGENTS.md`, `current.md`, `contextmap.md`, relevant `decisions.md`
entries, the complete `run-altbench-experiment` skill and standards, the
canonical experiment methodology, the prior full-clean and graph results, and
the existing plugin contract and semantic-retrieval implementation.

Capture `git status --short`. Preserve every unrelated change. Verify Python
SQLite FTS5 with an in-memory table. Stop if FTS5 is unavailable.

### Step 2 — Build the swappable plugin fail-first

Create only:

```text
plugins/sqlite-law-retrieval/
  plugin.toml
  README.md
  src/plugin.py
  tests/test_plugin.py
```

Do not add a package dependency or plugin-local virtual environment. Make
`src/plugin.py` an executable Python 3 JSONL command with a shebang. The
manifest must be:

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

Start with `ready = false`. Set it to `true` only after the focused contract and
integration tests pass. The plugin remains disabled unless a Harness or frozen
experiment selects `plugin:sqlite-law-retrieval`.

The plugin must:

- accept only the existing `retrieve` operation;
- accept `payload.query` and `payload.sources` from the host;
- use only Python standard-library `sqlite3` and an in-memory database;
- rebuild the small index from the exact supplied sources for each invocation;
- create deterministic, non-overlapping exact-source chunks;
- use FTS5 `unicode61` and `bm25`;
- return at most `max_results` candidates in deterministic order;
- return only exact source IDs, offsets, text, and numeric scores required by
  the current retriever contract;
- report zero model tokens and zero model cost;
- return one valid JSON response line and honest error envelopes.

The plugin must not contain a law catalog, question IDs, route rules, private
qrels, legal answers, synonyms, embeddings, graph edges, or model calls. Law
selection stays upstream: the host gives the plugin either all sources or a
selected source subset. The plugin code is byte-identical in both conditions.

Chunking contract:

1. Split on runs of two or more newlines and retain exact offsets.
2. Drop only whitespace-only blocks.
3. Split a block longer than `max_chunk_chars` at an existing single-newline
   boundary when possible.
4. Otherwise use consecutive exact pieces no longer than the limit.
5. Do not overlap, merge, rewrite, summarize, or infer text.

Defaults and bounds:

- `max_results`: default 8, minimum 1, maximum 20.
- `max_chunk_chars`: default 1,800, minimum 200, maximum 4,000.

Query normalization:

- tokenize with `[A-Za-z0-9]+`;
- lowercase;
- discard tokens shorter than three characters;
- remove exactly `the`, `and`, `for`, `that`, `with`, `from`, `what`, `when`,
  `where`, `which`, `this`, `into`, `uses`, and `provide`;
- deduplicate in first-seen order;
- quote every remaining term and join with `OR`;
- an empty normalized query returns no candidates.

Tests must cover the JSON envelope, invalid settings and hostile inputs,
deterministic order, exact offsets, multi-source retrieval, result bounds,
empty input, malformed source records, and no private-file or network access.

### Step 3 — Prove AltBench can swap the plugin

Add a focused integration test inside the plugin's test directory. It must use
the real host path:

1. `PluginCatalog` discovers `sqlite-law-retrieval`.
2. `resolve_plugins` selects it in the `retriever` slot.
3. `retrieval_candidates` invokes its JSONL command.
4. Host provenance validation accepts its candidates.
5. `PluginMemoryStrategy.prepare` assembles at least one retrieved exact source
   slice when this plugin is the only selected retriever.
6. The same setup without the plugin reference does not activate it.

Run focused plugin tests with the repository environment. Set the manifest to
`ready = true` only after they pass. Do not edit application code or the saved
Harness. Show a valid optional Harness snippet only in the plugin README:

```toml
[memory]
retrievers = ["plugin:sqlite-law-retrieval"]

[plugins.sqlite-law-retrieval]
max_results = 10
max_chunk_chars = 1800
```

### Step 4 — Create and freeze the experiment

Initialize `experiments/sqlite-law-level-retrieval-v1/` with the standard
AltBench initializer. If that path exists, stop instead of overwriting it.

Use four exact public questions from
`experiments/jit-luna-four-question-full-clean-context-v1/freeze-manifest-v1.json`:

- `W1C-DENIAL`
- `W1C-COUNTEROFFER`
- `RB-02`
- `FCRA-AN-01`

Reuse the exact 13 `full_clean_sources` paths and hashes from that manifest.
Assign historical source IDs `FULL01` through `FULL13` in manifest order.
Record law membership only in the experiment source manifest:

- `FULL01`–`FULL04`: `reg_b`
- `FULL05`–`FULL08`: `fcra`
- `FULL09`–`FULL13`: `reg_v`

Use exactly three arms:

- `L0-current-lexical-global`: existing `_lexical_candidates`, all sources,
  `max_results=10`.
- `S0-sqlite-plugin-global`: the frozen plugin through the real host contract,
  all sources, `max_results=10`, `max_chunk_chars=1800`.
- `S1-sqlite-plugin-known-law`: the same frozen plugin and settings through the
  same host contract, but the runner supplies only the source subset selected
  by this map:

```json
{
  "RB-02": ["reg_b"],
  "FCRA-AN-01": ["fcra"],
  "W1C-DENIAL": ["reg_b", "fcra"],
  "W1C-COUNTEROFFER": ["reg_b", "fcra", "reg_v"]
}
```

S1 is an Oracle law-selection ceiling. It is not a router.

Build `private/qrels-v1.json` only after the plugin implementation, chunks,
questions, and sources are fixed. Map reviewed authority units to exact frozen
source spans and the deterministic plugin chunks. Use the W1C Oracle packets,
the reviewed RB-02/FCRA-AN-01 packets, and the full-clean source coverage. Do
not make a helper-model call. Stop as failed setup if any required authority is
missing or ambiguous.

Keep each qrel as the smallest exact operative source span that expresses one
authority unit. Split a longer excerpt only at an existing paragraph or
subparagraph boundary. For scoring, an authority unit is retrieved when the
union of returned candidate intervals from the same source covers at least 80%
of that qrel span. A returned candidate is relevant for precision when its
intersection with at least one qrel is at least the smaller of 200 characters
or 50% of that qrel's length. Freeze these rules before retrieval.

The plugin and retrieval runner must not read qrels, required items, guards,
Oracle packets, prior answers, or results. Only the analyzer may read qrels
after raw retrieval outputs are frozen.

Primary endpoint: mean binary required-authority-unit recall within the first
8,000 returned source characters. Secondary endpoints: recall and precision at
1/3/5/10, MRR, unrelated-chunk rate, relevant-source diversity, exact
provenance, returned characters, plugin process latency, and indexed chunk
count.

Primary contrast: `S0-L0`. Law-selection ceiling contrast: `S1-S0`.

Preflight must hash plugin files, manifest, exact sources, questions, route
map, qrels, scripts, tests, schedule, and outputs paths. It must prove 12 result
sets, no candidate-model calls, no network calls, no starter-Harness edit, and
the same plugin hash in S0 and S1.

### Step 5 — Execute, analyze, and report

Run all 12 deterministic question-arm cells once. Invoke S0 and S1 only through
`PluginCatalog` → `resolve_plugins` → `retrieval_candidates`. Preserve host
trace events and raw candidates before analysis. Never call the plugin's
`retrieve` function directly for the scored cells.

Report absolute retrieval metrics first, then every question, then `S0-L0` and
`S1-S0`. Manually audit qrels, false positives, false negatives, and chunk
boundary effects.

Interpretation:

- S0 above L0: the SQLite plugin improves retrieval without law filtering.
- S1 above S0: correct law-level source selection removes material noise; test
  a real multi-label router next.
- S1 and S0 equal and strong: do not add a router for this corpus yet.
- Both SQLite arms weak: test chunking versus lexical ranking before adding
  graph or semantic machinery.
- All arms complete: retrieval is not the current bottleneck; test downstream
  legal application or answer transfer.

Do not promote or enable the plugin by default. Update `current.md`,
`contextmap.md`, and `decisions.md` only as the experiment method requires.

## Verification

```bash
uv run pytest -q plugins/sqlite-law-retrieval/tests
uv run pytest -q tests/test_plugin_host.py tests/test_memory_strategies.py
uv run pytest -q experiments/sqlite-law-level-retrieval-v1/test_sqlite_retrieval_v1.py
python3 experiments/sqlite-law-level-retrieval-v1/run_retrieval_v1.py --check
python3 experiments/sqlite-law-level-retrieval-v1/analyze_retrieval_v1.py --check
git diff --check
```

No browser check is required because the starter Harness and UI remain
unchanged. Report every command and result.

## Guardrails

- Do not edit `src/altbench/`, `config/harness.toml`, prompts, skills, or old
  experiments.
- Do not install a dependency or create a plugin virtual environment.
- Do not add persistent database lifecycle, migrations, caching, daemons, or a
  database service. Use one in-memory SQLite database per plugin invocation.
- Do not hardcode laws, routes, question IDs, or legal policy inside the plugin.
- Do not add a semantic retriever, reranker, graph, query rewriting, synonyms,
  embeddings, or model calls.
- Do not expose evaluator material to the plugin or runner.
- Do not commit, push, deploy, or change the application default.
- Preserve every unrelated working-tree change.

## Blocker policy

Stop and preserve a failed setup if FTS5 is unavailable, a source hash changes,
an authority unit cannot be mapped exactly, the plugin cannot pass the real
host contract without application changes, the experiment path exists, or a
focused test still fails after diagnosis. Do not silently edit the host or
broaden the experiment.

## Parked backlog

- Learned law router: only after S1 materially exceeds S0.
- Alternative chunking: only after manual review shows boundary misses.
- Semantic or cross-encoder retrieval: only after filtered SQLite stays weak.
- Exact cross-reference expansion: only after a documented citation-reachable
  miss.
- GraphRAG or external systems: only after smaller local candidates fail.
- Answer replay: only after useful authority recall and perfect provenance.
