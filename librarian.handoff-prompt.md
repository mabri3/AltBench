# One-Shot Execution Prompt — Librarian Bounded Checkpoint

Paste everything below into a **fresh Codex task** for the AltBench project. Use
`gpt-5.6-sol` at medium effort for the coordinator. The task must have the
multi-agent tools available.

---

You are the coordinating Codex agent in:

`/Users/bharris/Documents/ChatGPT/AltBench`

The user explicitly authorizes this bounded implementation checkpoint by
starting this prompt. Run it to completion in one task. Use multiple agents as
specified below. Do not ask for routine implementation choices that this prompt
already resolves.

Use these skills:

- `senior-mindset`
- `demo-first`
- `practical-simplicity`
- `parallel-plan-executor`
- `progressive-context-shaping`

Read each selected `SKILL.md` completely before acting. Tell the user when a
skill changes or pauses the work.

## Goal

Build **Librarian**, a new standalone, repository-local
`research_transport` command plugin. It searches a bounded local catalog of
Regulation B and Fair Credit Reporting Act (FCRA) authorities. It returns fast,
official-source URLs and routing notes. The existing AltBench source loader then
fetches the exact authority. Existing Memory strategies decide what loaded text
reaches later model calls.

Librarian must remain disabled by default. It must not prevent a best-effort
Answer when it misses, fails, or returns an unusable URL.

## Resume protocol

Use:

`/Users/bharris/Documents/ChatGPT/AltBench/librarian.handoff-progress.md`

Before starting:

1. Read the progress file.
2. Do not redo a step marked `done`.
3. Begin at the first pending step.
4. If a completed step's verification now fails, stop and report. Do not
   reapply the edit automatically.

After each step:

1. Run its verification.
2. Immediately change only that step's progress line to:

   `- [x] Step N: <title> — done`

3. On failure, write:

   `— FAILED: <specific evidence>`

4. Apply the blocker policy below. Do not batch progress updates at the end.

## Required repository preflight

Read in this order:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. the relevant Memory, plugin-host, URL-first, graceful-degradation,
   retrieval-repair, and latest plugin-rerun entries in `decisions.md`
5. `librarian.handoff-plan.md`
6. `RAPID_EXPERIMENTATION_PLAN.md`
7. `src/altbench/plugin_contracts.py`
8. `src/altbench/plugins.py`
9. `src/altbench/search.py`
10. `src/altbench/sources.py`
11. the research and fallback sections of `src/altbench/harness.py`
12. `config/harness.toml`
13. `plugins/browser-search/plugin.toml`
14. `plugins/browser-search/src/plugin.py`
15. `plugins/browser-search/tests/test_browser_search.py`
16. `plugins/semantic-retrieval/plugin.toml`
17. `plugins/semantic-retrieval/src/plugin.py`
18. `plugins/semantic-retrieval/tests/test_retrieval.py`

Run:

```sh
git status --short --branch
git diff -- config/harness.toml
uv run pytest -q
npm --prefix web run build
```

The working tree is already dirty. Treat every change present at task start as
user-owned. Record the baseline status and exact SHA-256 of
`config/harness.toml`. Do not reset, checkout, clean, broadly format, or overwrite
existing work.

Before any plugin implementation edit, update `current.md` so it records:

- the Librarian active goal;
- this prompt as explicit implementation authorization;
- Regulation B plus FCRA as the bounded legal scope;
- Librarian as a disabled `research_transport` candidate;
- the exact payoff moment and exit checks;
- the captured baseline and next action.

`librarian.handoff-plan.md` is already approved. Do not request a second approval.

## Verified host context

Do not invent a new contract. The existing host already defines:

```python
# src/altbench/plugin_contracts.py
PluginSlot = Literal[
    "source_loader", "research_transport", "retriever", "reranker", "prompt_stage"
]
PLUGIN_PROTOCOL_VERSION = 1
HOST_CONTRACT_VERSION = "1"
```

The existing search adapter calls:

```python
# src/altbench/plugins.py
result = command.call("search", {"query": query})
calls = result.get("external_calls", 0)
hits = result.get("hits")
```

Each hit must contain text `title` and `url`; `snippet` is optional text. The
host converts it to a `SearchHit`. The research loop can fetch the returned URL
through the existing `ActiveSourceLoader` and `DirectSourceLoader`.

The existing failure path is already correct:

- plugin failure becomes a search diagnostic;
- failed or empty discovery leaves existing sources available;
- stage and no-progress bounds stop optional work;
- Answer is still attempted;
- only no final answer is an arm-level failure.

Do not edit that path.

## Search-layer distinction

Keep these systems separate:

1. **Librarian discovery** runs first. It searches a local legal catalog and
   returns official URLs.
2. **Source loading** fetches one selected URL and stores exact text and
   provenance in the Staged arm.
3. **Memory retrieval** runs after loading:
   - `full_context` supplies all loaded text;
   - `lexical_tools` searches or reads loaded text;
   - `plugin:semantic-retrieval`, if separately enabled, embeds and ranks
     chunks from loaded text.

The semantic plugin does not search Librarian's catalog. Do not change it. It
currently performs material query-time embedding work, so keep it disabled in
this checkpoint.

## Hard boundaries

Do not:

- edit `src/altbench/`, root tests, provider adapters, prompts, judge behavior,
  frontend files, or existing plugins;
- edit or save `config/harness.toml` to enable Librarian;
- add a root dependency;
- add SQLite, QMD, embeddings, a vector database, a reranker, a model call, a
  network service, a daemon, or a background update process;
- make the plugin a `retriever`; it is a `research_transport` that discovers
  sources before Memory searches loaded documents;
- add hardcoded legal conclusions to Python code;
- quote legal text in routing summaries;
- call generated summaries legal authority;
- claim complete Regulation B or FCRA coverage;
- mutate or re-score historical run artifacts;
- weaken a failing test;
- run multiple real candidate trials at once;
- use OpenCode Zen;
- commit, push, deploy, or send external messages;
- let workers spawn agents;
- create worktrees, clones, temporary commits, or patch-transport steps.

## Plugin data contract

Create:

```text
plugins/librarian/
  .gitignore
  README.md
  plugin.toml
  pyproject.toml
  uv.lock
  data/
    SOURCES.md
    authorities.jsonl
    issues.jsonl
  src/
    librarian.py
    plugin.py
  tests/
    test_librarian.py
```

Each line in `authorities.jsonl` is one UTF-8 JSON object with exactly these
required fields:

```text
id
law
citation
title
authority_type
url
source_status
edition_or_status
checked_on
topics
aliases
summary
```

Each line in `issues.jsonl` has exactly:

```text
id
title
phrases
terms
authority_ids
routing_note
```

Requirements:

- IDs are unique.
- Every issue authority ID exists.
- URLs are credential-free HTTPS.
- `checked_on` is an ISO date.
- Summaries and routing notes say they are routing help and require reading the
  fetched source.
- Routing notes do not state that a legal conclusion is certain.
- Preserve the GovInfo edition found after redirect. Do not label it current
  unless the returned official page says it is current.

## Fixed authority set

Use exactly this first catalog unless live verification proves one URL is not an
official, fetchable representation of the named authority:

```text
ecoa-1691            | 15 U.S.C. § 1691
https://www.govinfo.gov/link/uscode/15/1691?link-type=html

ecoa-1691a           | 15 U.S.C. § 1691a
https://www.govinfo.gov/link/uscode/15/1691a?link-type=html

reg-b-1002-2         | 12 CFR 1002.2
https://www.consumerfinance.gov/rules-policy/regulations/1002/2/

reg-b-1002-4         | 12 CFR 1002.4
https://www.consumerfinance.gov/rules-policy/regulations/1002/4/

reg-b-1002-6         | 12 CFR 1002.6
https://www.consumerfinance.gov/rules-policy/regulations/1002/6/

reg-b-1002-9         | 12 CFR 1002.9
https://www.consumerfinance.gov/rules-policy/regulations/1002/9/

reg-b-1002-12        | 12 CFR 1002.12
https://www.consumerfinance.gov/rules-policy/regulations/1002/12/

reg-b-appendix-c     | Appendix C to 12 CFR part 1002
https://www.consumerfinance.gov/rules-policy/regulations/1002/c/

cfpb-circular-2022-03 | CFPB Circular 2022-03
https://www.consumerfinance.gov/compliance/circulars/circular-2022-03-adverse-action-notification-requirements-in-connection-with-credit-decisions-based-on-complex-algorithms/

fcra-1681a           | 15 U.S.C. § 1681a
https://www.govinfo.gov/link/uscode/15/1681a?link-type=html

fcra-1681b           | 15 U.S.C. § 1681b
https://www.govinfo.gov/link/uscode/15/1681b?link-type=html

fcra-1681m           | 15 U.S.C. § 1681m
https://www.govinfo.gov/link/uscode/15/1681m?link-type=html

reg-v-1022-71        | 12 CFR 1022.71
https://www.consumerfinance.gov/rules-policy/regulations/1022/71/

reg-v-1022-72        | 12 CFR 1022.72
https://www.consumerfinance.gov/rules-policy/regulations/1022/72/

reg-v-1022-73        | 12 CFR 1022.73
https://www.consumerfinance.gov/rules-policy/regulations/1022/73/

reg-v-1022-74        | 12 CFR 1022.74
https://www.consumerfinance.gov/rules-policy/regulations/1022/74/

reg-v-appendix-h     | Appendix H to 12 CFR part 1022
https://www.consumerfinance.gov/rules-policy/regulations/1022/h/
```

If one fixed URL fails live verification, retry once with a changed variable and
inspect the response. Use another official URL for the same authority only after
verifying that URL through `DirectSourceLoader`. Do not use an unofficial source
silently. Record any change in `data/SOURCES.md` and `decisions.md`.

## Fixed issue-card set

Create exactly these first nine routing cards:

1. Application, inquiry, prequalification, completed application, and adverse
   action status.
2. Decline or denial based in whole or in part on a consumer report.
3. Smaller-loan counteroffer, acceptance, rejection, and notice timing.
4. Specific principal reasons from automated, algorithmic, or machine-learning
   underwriting.
5. FCRA permissible purpose for obtaining or using a consumer report.
6. Risk-based pricing when credit is granted on materially less favorable terms.
7. Whether bank-transaction or other third-party data is a `consumer report`,
   without assuming that every outside data source triggers the FCRA.
8. Regulation B protected-basis and application-evaluation concerns.
9. Regulation B notice record retention and model forms.

Issue cards may map facts to likely authorities. They may not decide the final
legal answer. Mark them `unreviewed routing help` in their routing notes.

## Plugin protocol

Create this final manifest only after the readiness gate:

```toml
id = "librarian"
version = "0.1.0"
ready = true
kind = "command"
slot = "research_transport"
protocol_version = 1
host_contract = "1"
settings = ["max_results"]
env = []
entrypoint = [".venv/bin/python", "src/plugin.py"]
```

During integration, start with `ready = false`.

Request:

```json
{
  "protocol_version": 1,
  "id": "request-id",
  "operation": "search",
  "settings": {"max_results": 5},
  "payload": {"query": "credit report adverse action notice"}
}
```

Success:

```json
{
  "protocol_version": 1,
  "id": "request-id",
  "ok": true,
  "result": {
    "hits": [
      {
        "title": "15 U.S.C. § 1681m — Requirements on users of consumer reports",
        "url": "https://www.govinfo.gov/link/uscode/15/1681m?link-type=html",
        "snippet": "FCRA · statute · unreviewed routing help; verify the fetched source ..."
      }
    ],
    "external_calls": 0,
    "errors": []
  },
  "metrics": {"tokens": 0, "cost": 0}
}
```

Unsupported queries return `ok = true`, empty `hits`, `external_calls = 0`, and
a short honest `errors` entry. Malformed requests, unsupported operations,
invalid settings, missing data, duplicate IDs, and broken issue references
return `ok = false` with a bounded error. The entrypoint emits exactly one JSON
line and no stderr on an ordinary valid or invalid request.

`max_results` must be an integer from 1 through 10. Limit queries to 500
characters. Limit title to 300 characters, URL to 2048, snippet to 1000, and
errors to 500.

## Deterministic search rules

Implement only a small in-memory ranker:

1. Load and validate both JSONL files once per fresh plugin process.
2. Normalize Unicode, case, whitespace, section symbols, `U.S.C.`, and `CFR`
   citation forms.
3. Tokenize words and numbers.
4. Ignore a small fixed set of ordinary question words. Do not ignore legal
   terms such as `credit`, `report`, `application`, `notice`, `adverse`, or
   `pricing`.
5. Give the largest score to an exact citation or authority alias phrase.
6. Give the next score to an exact issue phrase.
7. Give a smaller score to overlap with issue terms, authority topics, title,
   law, and citation.
8. Require either one exact phrase/citation or at least two meaningful
   overlapping query terms.
9. Add issue-card relevance to linked authorities. Preserve each issue card's
   `authority_ids` order as a tie-breaker contribution.
10. Deduplicate by authority ID.
11. Sort deterministically by descending score and then authority ID.
12. Return at most `max_results`.
13. Include matched issue-card IDs in the bounded hit snippet. Label them as
    routing help so the trace shows why an authority was suggested.
14. Never generate or rewrite data at query time.

Do not add a more complex index because it might be useful later.

## Required focused tests

The coordinator owns:

- `plugins/librarian/pyproject.toml`
- `plugins/librarian/.gitignore`
- `plugins/librarian/tests/test_librarian.py`
- `plugins/librarian/plugin.toml`
- `plugins/librarian/README.md`
- `plugins/librarian/uv.lock`
- all control-plane files

Before workers start, create the plugin-local project and tests. The tests must
cover:

```text
test_combined_adverse_action_routes_to_reg_b_and_fcra
test_counteroffer_routes_to_reg_b_definitions_and_notifications
test_permissible_purpose_routes_to_fcra_1681b
test_risk_based_pricing_routes_to_fcra_and_regulation_v
test_automated_specific_reasons_routes_to_reg_b_and_cfpb_guidance
test_bank_data_query_flags_classification_without_asserting_fcra_coverage
test_exact_citations_are_ranked_first
test_results_are_bounded_deduplicated_and_deterministic
test_unknown_query_returns_honest_empty_result_without_external_calls
test_invalid_request_and_setting_return_bounded_protocol_errors
test_catalog_rejects_duplicate_ids_and_broken_issue_references
test_entrypoint_emits_exactly_one_json_line
```

The tests must use local fixture copies or injectable data paths. They must not
use the network. They must prove every returned URL and snippet comes from a
validated catalog record. They must not assert a legal conclusion.

Freeze these minimum ranking outcomes:

- A consumer-report decline query includes `fcra-1681m` and `reg-b-1002-9`
  within the result bound.
- A smaller-loan counteroffer query includes `reg-b-1002-2` and
  `reg-b-1002-9`. It does not rank the risk-based-pricing card unless the query
  says credit was granted on worse consumer-report-based terms.
- A permissible-purpose query ranks `fcra-1681b` first.
- A risk-based-pricing query includes `fcra-1681m`, `reg-v-1022-72`, and
  `reg-v-1022-73`.
- An automated-specific-reasons query includes `reg-b-1002-9` and
  `cfpb-circular-2022-03`.
- A bank-data query identifies the classification issue and `fcra-1681a` but
  does not state that the FCRA applies.
- An exact citation query ranks the cited authority first.

Run before implementation:

```sh
uv run --project plugins/librarian pytest -q
```

Observe failure because `src/librarian.py`, `src/plugin.py`, and data do not yet
exist. Failure must be caused by missing implementation/data, not a broken test
environment. Record the exact failure. Do not dispatch implementation before
this fail-first check.

## Agent policy

Use one shared working tree. Global active-agent limit is three, excluding the
coordinator.

Required routing:

```yaml
coordinator:
  provider: codex
  model: gpt-5.6-sol
  effort: medium

implementers:
  provider: codex
  model: gpt-5.6-terra
  effort: high
  max_concurrent: 2

source_verifier:
  provider: codex
  model: gpt-5.6-terra
  effort: high
  max_concurrent: 1

combined_reviewer:
  provider: codex
  model: gpt-5.6-sol
  effort: high
  max_concurrent: 1

review_policy: one combined read-only review wave
optimize_for: speed
```

The only allowed implementation-agent models are `gpt-5.6-terra` and
`gpt-5.6-sol`, each at medium or high effort. Do not use Luna or any other
worker model. Do not silently substitute a model or effort. If a required
assignment is not available, stop and report.

Before dispatch, report the chunks, dependency waves, exact write ownership,
routing, global cap, review policy, and focused checks.

## Step 1 — Preflight, authorization, and baseline

Complete the required reads and baseline commands. Reconcile this prompt with
repository truth. Update `current.md` before application edits. If a named host
contract or signature differs materially, stop and report instead of adapting
around it.

Verification:

- baseline status is captured;
- pre-existing changes are listed and preserved;
- Harness SHA-256 is captured;
- current control files agree about the approved checkpoint.

Update Step 1 in the progress file.

## Step 2 — Fail-first contract

The coordinator creates only:

```text
plugins/librarian/.gitignore
plugins/librarian/pyproject.toml
plugins/librarian/tests/test_librarian.py
```

Use Python `>=3.12`, no runtime dependencies, and plugin-local
`pytest==8.4.1` in the dev dependency group. Ignore `.venv`, caches, and compiled
files. Create the complete focused contract tests listed above.

Run the fail-first command and confirm the expected implementation/data failure.
Do not weaken the tests.

Update Step 2.

## Step 3 — Parallel implementation wave

After fail-first evidence exists, dispatch these two workers at the same time.
Use `fork_context = false`. Give each a self-contained prompt with this goal,
contract, read paths, exact write scope, checks, and required report fields.

### Worker A — `terra-legal`

Outcome: canonical Regulation B/FCRA catalog and nine issue cards.

Write only:

```text
plugins/librarian/data/authorities.jsonl
plugins/librarian/data/issues.jsonl
plugins/librarian/data/SOURCES.md
```

Read:

```text
AGENTS.md
librarian.handoff-plan.md
plugins/librarian/tests/test_librarian.py
```

Requirements:

- use exactly the fixed authority and issue sets;
- verify official identity, citation, URL, and edition/status;
- keep descriptions as routing help;
- do not edit runtime, tests, manifest, lock, README, root files, config, prompts,
  UI, or control files;
- do not spawn agents;
- do not commit or push.

Focused check: run a read-only Python command that parses every JSONL line,
checks required fields and unique IDs, resolves issue references, and checks
credential-free HTTPS URLs. It need not call the network.

Return:

- summary;
- files changed;
- checks actually run and output;
- authority URLs not live-verified;
- uncertainty and risks.

### Worker B — `terra-runtime`

Outcome: deterministic zero-network search and JSONL protocol.

Write only:

```text
plugins/librarian/src/librarian.py
plugins/librarian/src/plugin.py
```

Read:

```text
AGENTS.md
librarian.handoff-plan.md
plugins/librarian/tests/test_librarian.py
src/altbench/plugins.py
plugins/browser-search/src/plugin.py
```

Requirements:

- implement the exact data, ranking, limit, and protocol contracts;
- allow injectable data paths for tests;
- use only the Python standard library;
- make no network, model, subprocess, or source-fetch call in search logic;
- return only catalog data;
- do not edit data, tests, manifest, lock, README, root files, config, prompts,
  UI, or control files;
- do not spawn agents;
- do not commit or push.

Focused check:

```sh
uv run python -m compileall -q plugins/librarian/src
```

Return:

- summary;
- files changed;
- checks actually run and output;
- uncertainty and risks.

While workers run, the coordinator must not duplicate either task. The
coordinator may prepare the integration checklist and inspect untouched host
behavior.

At the wave boundary:

1. Compare changed paths with the baseline and worker ownership.
2. Do not attribute unexpected edits by guesswork.
3. Inspect both diffs.
4. Reject out-of-scope changes.
5. Run the coordinator's focused test command.

Update Step 3 only after accepted outputs and passing focused tests.

## Step 4 — Coordinator integration

The coordinator creates:

```text
plugins/librarian/plugin.toml
plugins/librarian/README.md
plugins/librarian/uv.lock
```

Create `plugin.toml` with the fixed manifest and `ready = false`.

The README must include:

- bounded scope;
- official-source and unreviewed-routing-note limitations;
- the exact plugin request and response;
- the distinction between Librarian discovery and downstream lexical/semantic
  Memory;
- environment preparation;
- focused test command;
- direct JSONL example;
- this run-only Harness example:

  ```toml
  [research]
  transports = ["plugin:librarian", "builtin:official_federal"]
  mode = "fallback"
  selection = "first_fetchable"

  [plugins.librarian]
  max_results = 5
  ```

- a statement that the checked-in default remains unchanged.

Run:

```sh
uv lock --project plugins/librarian
uv sync --project plugins/librarian
uv run --project plugins/librarian pytest -q
```

Run a direct host probe through the real classes:

```text
PluginCatalog
CommandPlugin
PluginSearchTransport
```

The probe must confirm that a combined adverse-action query returns bounded
`SearchHit` values, `external_calls = 0`, and official URLs without changing
host code.

Run 20 in-process searches and 10 fresh-process searches. Record median and p95.
Targets on the current machine:

- in-process median below 50 ms;
- fresh-process p95 below 500 ms.

A target miss is an honest experiment result. Diagnose it before adding
complexity. Do not add an index or dependency without a new decision.

After the focused tests, environment preparation, direct host probe, and
protocol checks pass, change only `ready = false` to `ready = true`.

Run `PluginCatalog(...).discover()` again and confirm Librarian is ready and
compatible. Confirm `config/harness.toml` has its original SHA-256 and contains
no Librarian reference.

Update Step 4.

## Step 5 — Parallel source verification and combined review

Dispatch these read-only agents at the same time. They must not edit files or
spawn agents.

### Terra source verifier

Read every authority record. Load every URL through the real
`DirectSourceLoader`. Report for each:

- authority ID;
- requested URL;
- final URL;
- success or exact error;
- non-empty text size;
- visible edition/date/status signal;
- whether the content matches the named authority.

Retry a failure only once and only with a changed diagnostic variable. Do not
modify data.

### Sol combined reviewer

Review the full accepted Librarian diff and evidence. Check:

- plugin slot and protocol compatibility;
- search precision on the five required legal query classes;
- honest recall limits;
- deterministic ranking and bounds;
- no fabricated or generated authority;
- source and routing-note provenance;
- hostile input handling;
- graceful empty/failure behavior;
- zero query-time network/model/dependency work;
- disabled default;
- preservation of user changes;
- missing tests and scope creep.

Return only concrete findings with severity, file, line, reason, and reproduction
where practical. State clearly if there is no material finding.

The coordinator must inspect both reports. Do not present an agent claim as
verified without checking it.

Update Step 5.

## Step 6 — Corrections

If there is a material catalog finding, return it to `terra-legal` with the same
data-only write scope. If there is a material runtime finding, return it to
`terra-runtime` with the same source-only write scope. The coordinator owns tests,
manifest, README, lock, and control files.

Re-run the focused tests after each correction. Re-review only a high-risk
finding or material design change. Do not start a redesign.

If no material correction is needed, record that evidence and mark Step 6 done.

## Step 7 — Full automated verification

The coordinator runs directly:

```sh
uv run --project plugins/librarian pytest -q
uv run pytest -q
uv run python -m compileall -q src plugins/librarian/src
npm --prefix web run build
git diff --check
```

Also run the direct host probe and latency measurement one final time.

Inspect `git diff --name-only` against the starting baseline. Every changed path
must be pre-existing user work or one of:

```text
plugins/librarian/
librarian.handoff-plan.md
librarian.handoff-progress.md
librarian.handoff-prompt.md
current.md
contextmap.md
decisions.md
```

Investigate any other path. Do not delete or restore it blindly.

Update Step 7.

## Step 8 — Literal browser acceptance

Start AltBench with:

```sh
uv run altbench
```

Use the browser UI. Do not save the Harness edit. Make only an unsaved run-only
Harness change that inserts:

```toml
[research]
transports = ["plugin:librarian", "builtin:official_federal"]
mode = "fallback"
selection = "first_fetchable"
max_queries_per_turn = 6
max_results_per_transport = 5
max_fetches_per_query = 3
max_no_progress_iterations = 2
max_iterations_per_stage = 3
emergency_timeout_seconds = 600

[plugins.librarian]
max_results = 5
```

Keep the existing stages, Memory, source loaders, prompts, provider, model, and
effort. Use:

`neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`

Run one candidate trial at a time. Remove the starting sources and ask:

> We use a consumer report in an automated prequalification flow. We may
> decline the request or offer a smaller loan. What Regulation B and FCRA
> notices may apply, what must they contain, and when must they be sent?

If the first Staged turn does not call Librarian, send one ordinary broadcast
follow-up:

> Please use the available research search to find and cite the official FCRA
> adverse-action authority before answering.

Do not change prompts or force a hidden call.

Acceptance evidence:

- Raw and Staged answers are non-empty.
- `plugins.json` contains Librarian version `0.1.0` and file hashes.
- `plugin_operation` records `search`, bounded hits, and
  `external_calls = 0`.
- `search_attempt` identifies `plugin:librarian`.
- When the official site is available, `discovered_source_loaded` records an
  official requested URL, final URL, and SHA-256.
- The loaded authority reaches later Staged context under the current Memory
  strategy.
- A Librarian miss or fetch failure remains diagnostic and does not suppress
  Answer.
- Raw has no Librarian operation.
- The browser console has no error.
- `config/harness.toml` retains the exact starting SHA-256.

This run is technical acceptance only. Do not claim legal-quality improvement
from one run. Do not invoke Evaluate unless needed to confirm the normal UI
remains usable; evaluation is not a promotion gate for this checkpoint.

If NeuralWatt credentials fail, record the exact blocker. Do not switch
providers and do not use OpenCode Zen.

Update Step 8.

## Step 9 — Synchronize control files and audit scope

Update:

- `current.md` with completed work, exact verification, latency, browser run ID,
  limits, blockers, and one next action;
- `contextmap.md` with the authoritative Librarian paths and a note that it is a
  `research_transport` before source loading and Memory;
- `decisions.md` with an append-only Librarian milestone containing the
  hypothesis, bounded Reg B/FCRA scope, fail-then-pass evidence, source check,
  readiness, full checks, literal browser result, default-disabled status, and
  no-promotion conclusion.

Confirm all four control-plane files agree. Do not change `AGENTS.md` unless a
material stable rule is missing and the user separately approves that expansion.

Run:

```sh
git diff --check
git status --short
```

Update Step 9 and the final Acceptance line only when every required item is
complete or an allowed external limitation is reported precisely.

## Blocker policy

Continue through safe, reversible uncertainty using the smallest choice already
fixed by this prompt. Do not stop for warnings, an unrelated pre-existing dirty
tree, or a question answerable by reading the named files.

Stop and report when:

- a required skill or multi-agent tool is unavailable;
- the required worker model or effort is unavailable;
- repository truth materially conflicts with the verified host contract;
- proceeding requires edits outside the allowed paths;
- a focused verification still fails after one evidence-based correction;
- an official authority cannot be identified without a legal scope choice;
- a destructive action, commit, push, deployment, paid service, or external
  communication would be required;
- NeuralWatt access prevents the literal browser proof.

Do not mark the checkpoint complete merely because the code is written. Do not
mark it blocked until the repository's repeated-blocker rule is satisfied; if a
new external blocker occurs, report the incomplete acceptance state honestly.

## Final report

Lead with completion status. Then report:

- what Librarian now does;
- why it is separate from lexical and semantic Memory;
- worker routing actually used;
- files changed;
- fail-first and passing checks actually observed;
- URL verification results;
- median and p95 search latency;
- literal browser run ID and trace evidence;
- any failed or skipped acceptance item;
- explicit default-disabled and no-promotion status;
- the next evidence-gated step.

Do not commit or push.

Work through the steps in order. Run every verification yourself. Update
`librarian.handoff-progress.md` immediately after each step. If a named file,
symbol, signature, or protocol differs materially from this prompt, stop and
report instead of adapting around it.
