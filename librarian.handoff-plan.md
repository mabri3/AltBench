# Librarian Bounded Checkpoint — Multi-Agent Implementation Plan

Status: **approved for one-shot execution** on `2026-08-14`

## Thesis

Prove that a small, local **Librarian** plugin can help AltBench find the correct
Regulation B and Fair Credit Reporting Act (FCRA) authority before the authority
enters a benchmark run. Librarian must return fast, source-backed search results
from a bounded catalog. It must remain a removable, disabled-by-default
experiment. It must never prevent AltBench from making a best-effort Answer.

This checkpoint tests legal-source discovery. It does not replace AltBench
Memory. After Librarian returns an official URL, the existing source loader adds
the document to the Staged arm. `full_context`, `lexical_tools`, and the optional
semantic retriever then decide what parts of those loaded documents reach later
model calls.

## Payoff Moment

A user asks one consumer-lending question that implicates both Regulation B and
the FCRA. The Staged trace shows a local `plugin:librarian` search, a fetched
official authority, and a non-empty final answer even if a later search or fetch
fails.

## Demo Script

1. Start AltBench with the checked-in Harness unchanged.
2. In the browser Harness editor, make an unsaved run-only change:

   ```toml
   [research]
   transports = ["plugin:librarian", "builtin:official_federal"]
   mode = "fallback"
   selection = "first_fetchable"

   [plugins.librarian]
   max_results = 5
   ```

3. Remove the starting sources so the Staged arm must discover authority.
4. Ask:

   > We use a consumer report in an automated prequalification flow. We may
   > decline the request or offer a smaller loan. What Regulation B and FCRA
   > notices may apply, what must they contain, and when must they be sent?

5. Start one run with the current weak-model baseline. Do not run candidate
   trials in parallel.
6. Observe `plugin:librarian` in the frozen plugin list and search trace.
7. Observe at least one successfully loaded official Regulation B or FCRA
   source, if its official site is available.
8. Observe non-empty Raw and Staged answers. A Librarian miss, plugin error, or
   source-fetch error remains a diagnostic and does not block Answer.
9. Confirm that `config/harness.toml` has not changed. The browser edit was only
   part of the frozen run.

## Fixed Boundary

### Librarian does

- Run as a repository-local command plugin in the existing
  `research_transport` slot.
- Search a small local catalog without a network call or model call.
- Map plain-language lending terms, citations, and issue phrases to likely
  Regulation B and FCRA authorities.
- Return bounded search hits with official URLs and short routing notes.
- Report `external_calls = 0` for its local query.
- Return an honest empty hit list for an unsupported question.

### Librarian does not

- Decide the legal answer.
- Treat generated routing notes as legal authority.
- Replace the source loader, Memory strategy, semantic retriever, or judge.
- Fetch or rewrite legal text during a candidate run.
- Run an LLM, embeddings, reranker, database server, or background process.
- Claim complete Regulation B or FCRA coverage.
- Change the default Harness, prompts, UI, host contracts, or provider behavior.

## Search-Layer Order

1. The Research model identifies an evidence gap and sends a search query.
2. Librarian searches its local authority and issue-card catalog.
3. AltBench fetches the selected official URL into the Staged source store.
4. The selected Memory strategy prepares later model context:
   - `full_context` sends all loaded source text.
   - `lexical_tools` exposes bounded list/search/read operations over loaded
     sources.
   - `plugin:semantic-retrieval`, if separately enabled, embeds and searches
     chunks from those already loaded sources.
5. Answer runs with whatever evidence is available.

The existing semantic plugin is therefore downstream from Librarian. It does not
search Librarian's legal catalog. It currently performs query-time embedding work
over loaded source chunks, so it remains disabled in this checkpoint.

## Frozen Catalog Contract

Use two canonical UTF-8 JSON Lines files:

- `plugins/librarian/data/authorities.jsonl`
- `plugins/librarian/data/issues.jsonl`

Each authority record has exactly these required fields:

```json
{
  "id": "reg-b-1002-9",
  "law": "Regulation B",
  "citation": "12 CFR 1002.9",
  "title": "Notifications",
  "authority_type": "regulation_and_official_interpretation",
  "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/",
  "source_status": "official_agency_electronic_copy",
  "edition_or_status": "current regulation page",
  "checked_on": "2026-08-14",
  "topics": ["adverse action", "notice timing", "specific reasons", "counteroffer"],
  "aliases": ["Regulation B adverse action notice", "1002.9", "section 1002.9"],
  "summary": "Routing note only; verify the fetched authority text."
}
```

Each issue record has exactly these required fields:

```json
{
  "id": "combined-adverse-action-notices",
  "title": "Combined Regulation B and FCRA adverse-action notices",
  "phrases": ["declined because of a credit report", "consumer report adverse action"],
  "terms": ["decline", "denial", "consumer report", "credit report", "notice"],
  "authority_ids": ["reg-b-1002-9", "fcra-1681m", "reg-b-appendix-c"],
  "routing_note": "Potential overlap only; read each authority before answering."
}
```

All IDs are unique. Every issue-card `authority_id` must resolve. URLs must use
credential-free HTTPS. Summaries and routing notes must not contain quotations or
state that a legal conclusion is certain.

### Fixed authority set

| ID | Citation or source | Fetch URL |
|---|---|---|
| `ecoa-1691` | 15 U.S.C. § 1691 | `https://www.govinfo.gov/link/uscode/15/1691?link-type=html` |
| `ecoa-1691a` | 15 U.S.C. § 1691a | `https://www.govinfo.gov/link/uscode/15/1691a?link-type=html` |
| `reg-b-1002-2` | 12 CFR 1002.2 | `https://www.consumerfinance.gov/rules-policy/regulations/1002/2/` |
| `reg-b-1002-4` | 12 CFR 1002.4 | `https://www.consumerfinance.gov/rules-policy/regulations/1002/4/` |
| `reg-b-1002-6` | 12 CFR 1002.6 | `https://www.consumerfinance.gov/rules-policy/regulations/1002/6/` |
| `reg-b-1002-9` | 12 CFR 1002.9 | `https://www.consumerfinance.gov/rules-policy/regulations/1002/9/` |
| `reg-b-1002-12` | 12 CFR 1002.12 | `https://www.consumerfinance.gov/rules-policy/regulations/1002/12/` |
| `reg-b-appendix-c` | Appendix C to 12 CFR part 1002 | `https://www.consumerfinance.gov/rules-policy/regulations/1002/c/` |
| `cfpb-circular-2022-03` | CFPB Circular 2022-03 | `https://www.consumerfinance.gov/compliance/circulars/circular-2022-03-adverse-action-notification-requirements-in-connection-with-credit-decisions-based-on-complex-algorithms/` |
| `fcra-1681a` | 15 U.S.C. § 1681a | `https://www.govinfo.gov/link/uscode/15/1681a?link-type=html` |
| `fcra-1681b` | 15 U.S.C. § 1681b | `https://www.govinfo.gov/link/uscode/15/1681b?link-type=html` |
| `fcra-1681m` | 15 U.S.C. § 1681m | `https://www.govinfo.gov/link/uscode/15/1681m?link-type=html` |
| `reg-v-1022-71` | 12 CFR 1022.71 | `https://www.consumerfinance.gov/rules-policy/regulations/1022/71/` |
| `reg-v-1022-72` | 12 CFR 1022.72 | `https://www.consumerfinance.gov/rules-policy/regulations/1022/72/` |
| `reg-v-1022-73` | 12 CFR 1022.73 | `https://www.consumerfinance.gov/rules-policy/regulations/1022/73/` |
| `reg-v-1022-74` | 12 CFR 1022.74 | `https://www.consumerfinance.gov/rules-policy/regulations/1022/74/` |
| `reg-v-appendix-h` | Appendix H to 12 CFR part 1022 | `https://www.consumerfinance.gov/rules-policy/regulations/1022/h/` |

GovInfo link-service URLs currently resolve to the official published U.S. Code
edition. The record must state the edition found after the redirect. It must not
call that edition current if the returned page does not say so.

### Fixed issue-card set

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

## Plugin Protocol

Manifest:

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

The plugin accepts only operation `search`:

```json
{
  "protocol_version": 1,
  "id": "request-id",
  "operation": "search",
  "settings": {"max_results": 5},
  "payload": {"query": "credit report adverse action notice"}
}
```

Success result:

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
        "snippet": "FCRA · statute · routing note only ..."
      }
    ],
    "external_calls": 0,
    "errors": []
  },
  "metrics": {"tokens": 0, "cost": 0}
}
```

Unsupported queries return the same successful envelope with empty `hits`,
`external_calls = 0`, and a short honest `errors` entry. Malformed envelopes,
unsupported operations, invalid settings, missing data, duplicate IDs, and broken
issue references return `ok = false` with a bounded error. The process always
emits exactly one JSON line.

## Deterministic Ranking

Implement a small in-memory ranker. Do not add SQLite, embeddings, QMD, or a new
dependency in this checkpoint.

1. Normalize Unicode, case, whitespace, `§`, `U.S.C.`, and `CFR` forms.
2. Tokenize words and numbers. Ignore a short hardcoded set of ordinary question
   words, but do not ignore legal terms such as `credit`, `report`, `application`,
   `notice`, `adverse`, or `pricing`.
3. Give the largest weight to an exact citation or alias phrase.
4. Give the next weight to an exact issue phrase.
5. Give a smaller weight to overlap with issue terms, authority topics, title,
   law, and citation. Require either one exact phrase/citation or at least two
   meaningful overlapping terms.
6. Add the issue-card score to its linked authorities while preserving the
   issue card's authority order as a tie-breaker.
7. Deduplicate by authority ID, sort deterministically by score then ID, and
   return at most `max_results` from 1 through 10.
8. Include the matched issue-card IDs in the bounded hit snippet so the trace
   shows why the authority was suggested. Label them as routing help.
9. Do not generate or rewrite summaries at query time.

The tests, not prose, freeze the required ranking outcomes.

## Execution Policy

Optimization: `speed`

- Coordinator: Codex `gpt-5.6-sol`, medium effort.
- Implementer pool: two Codex `gpt-5.6-terra`, high-effort workers.
- Read-only source verifier: one Codex `gpt-5.6-terra`, high effort.
- Combined reviewer: one Codex `gpt-5.6-sol`, high effort.
- Allowed implementation-agent models are only `gpt-5.6-terra` and
  `gpt-5.6-sol`, each at medium or high effort. Do not use Luna or any other
  worker model. Stop and report if the required routing is unavailable.
- Global active-agent limit: three, excluding the coordinator.
- Review policy: one combined read-only review wave after integration.
- Shared repository only. No worktrees, clones, commits, pushes, deployments, or
  nested agents.

## Normalized Chunks

```yaml
- id: coordinator-contract
  outcome: fail-first plugin contract and frozen ownership are ready
  depends_on: []
  write:
    - plugins/librarian/pyproject.toml
    - plugins/librarian/tests/test_librarian.py
    - plugins/librarian/.gitignore
    - librarian.handoff-progress.md
  read:
    - AGENTS.md
    - current.md
    - contextmap.md
    - decisions.md
    - src/altbench/plugin_contracts.py
    - src/altbench/plugins.py
    - plugins/browser-search/
  risk: normal
  implementer: coordinator
  reviewer: combined-review
  check: uv run --project plugins/librarian pytest -q fails because the implementation/data are absent
  provides: frozen tests and file contract

- id: legal-catalog
  outcome: bounded Regulation B/FCRA authority records and issue cards pass structural checks
  depends_on: [coordinator-contract]
  write:
    - plugins/librarian/data/authorities.jsonl
    - plugins/librarian/data/issues.jsonl
    - plugins/librarian/data/SOURCES.md
  read:
    - librarian.handoff-plan.md
    - plugins/librarian/tests/test_librarian.py
  risk: normal
  implementer: terra-legal
  reviewer: combined-review
  check: root-Python JSONL schema/reference validation supplied by the coordinator
  provides: canonical routing data

- id: local-search-runtime
  outcome: bounded zero-network search protocol returns deterministic official-source hits
  depends_on: [coordinator-contract]
  write:
    - plugins/librarian/src/librarian.py
    - plugins/librarian/src/plugin.py
  read:
    - librarian.handoff-plan.md
    - plugins/librarian/tests/test_librarian.py
    - src/altbench/plugins.py
    - plugins/browser-search/src/plugin.py
  risk: normal
  implementer: terra-runtime
  reviewer: combined-review
  check: uv run python -m compileall -q plugins/librarian/src
  provides: query implementation and protocol entrypoint

- id: coordinator-integration
  outcome: prepared ready plugin is hot-discoverable and fully documented
  depends_on: [legal-catalog, local-search-runtime]
  write:
    - plugins/librarian/plugin.toml
    - plugins/librarian/README.md
    - plugins/librarian/uv.lock
    - librarian.handoff-progress.md
  read:
    - all plugin files
    - config/harness.toml
  risk: normal
  implementer: coordinator
  reviewer: combined-review
  check: focused plugin tests, direct host invocation, and fresh-process latency probe pass
  provides: integrated disabled-by-default candidate

- id: source-and-combined-review
  outcome: official URLs are fetchable and the combined implementation has no material finding
  depends_on: [coordinator-integration]
  write: []
  read:
    - plugins/librarian/
    - src/altbench/plugin_contracts.py
    - src/altbench/plugins.py
    - src/altbench/harness.py
    - src/altbench/sources.py
  risk: high
  implementer: terra-source-verifier
  reviewer: sol-combined-reviewer
  check: independent URL report plus concrete diff findings
  provides: accepted evidence or exact corrections

- id: final-acceptance
  outcome: full checks and literal browser demo pass while default configuration remains unchanged
  depends_on: [source-and-combined-review]
  write:
    - current.md
    - contextmap.md
    - decisions.md
    - librarian.handoff-progress.md
  read:
    - complete accepted diff
    - .altbench/runs/<acceptance-run>/
  risk: high
  implementer: coordinator
  reviewer: coordinator
  check: full suite, frontend build, whitespace check, direct probes, and literal browser script
  provides: completed bounded checkpoint
```

## Waves

### Wave 0 — Coordinator preflight and fail-first contract

1. Read the required control files and capture `git status --short`.
2. Preserve every pre-existing change as user-owned.
3. Record this checkpoint's authorization and exact scope in `current.md` before
   application edits.
4. Create the plugin-local project metadata, ignore file, and complete focused
   tests. The tests must cover:
   - combined Regulation B/FCRA adverse-action routing;
   - counteroffer routing;
   - permissible-purpose routing;
   - risk-based-pricing routing;
   - automated-underwriting specific-reasons routing;
   - bank-data classification without a fabricated FCRA conclusion;
   - exact citation lookup;
   - deterministic bounds and deduplication;
   - unknown-query honest empty result;
   - malformed request and invalid setting;
   - duplicate authority IDs and broken issue references;
   - exactly one subprocess JSON line;
   - no external call, model call, or network import in the query path.
5. Run the focused test and observe a real failure because runtime/data do not
   yet exist. Record that expected fail-first evidence.

### Wave 1 — Two parallel Terra implementations

Dispatch `legal-catalog` and `local-search-runtime` together. Give each worker the
exact scope above. Workers may not edit the other worker's files, shared host
files, manifests, locks, tests, configuration, prompts, UI, or control files.
Workers may not spawn agents.

At the wave boundary, inspect `git diff --name-only` against the captured
baseline. Reject any path outside the two assigned write sets. Review both diffs
before integration.

### Wave 2 — Coordinator integration

1. Add `plugin.toml` with `ready = false` first.
2. Add the README with the search-layer distinction and exact run-only Harness
   example.
3. Generate the plugin-local lock and environment.
4. Run focused tests until all pass without weakening assertions.
5. Run a direct host invocation through `PluginCatalog`, `CommandPlugin`, and
   `PluginSearchTransport`.
6. Measure at least 20 in-process searches and 10 fresh-process searches. Record
   median and p95. The checkpoint target is in-process median below 50 ms and
   fresh-process p95 below 500 ms on the current machine. A missed target is an
   experiment finding, not permission to hide results.
7. Set `ready = true` only after the focused tests and direct host invocation
   pass.
8. Verify the checked-in Harness remains unchanged and does not reference
   Librarian.

### Wave 3 — Parallel read-only verification

Run the Terra source verifier and Sol combined reviewer at the same time.

The source verifier must load every catalog URL through AltBench's
`DirectSourceLoader`, report requested URL, final URL, status, non-empty text,
and any edition/date signal, and must not edit files.

The combined reviewer must inspect correctness, query precision/recall on the
fixed cases, protocol compatibility, graceful degradation, provenance honesty,
scope, tests, and accidental changes. It must give file-specific findings and
must not edit files.

### Wave 4 — Corrections

Return a material catalog finding to the catalog worker and a material runtime
finding to the runtime worker when they remain available. Keep their original
write scopes. The coordinator owns corrections to tests, manifest, README,
lockfile, and control files. Re-run focused checks after each correction. Use a
second dedicated review only for a high-risk finding or material design change.

### Wave 5 — Full and literal acceptance

Run:

```sh
uv run --project plugins/librarian pytest -q
uv run pytest -q
uv run python -m compileall -q src plugins/librarian/src
npm --prefix web run build
git diff --check
```

Then run the literal browser demo. Do not save the temporary Harness editor
change. Inspect the frozen run artifacts and prove:

- `plugins.json` contains `librarian` version `0.1.0` and file hashes.
- A `plugin_operation` records operation `search`, `external_calls = 0`, and
  bounded hits.
- A `search_attempt` names `plugin:librarian`.
- If the official site is available, at least one `discovered_source_loaded`
  event records requested URL, final URL, and SHA-256.
- Raw and Staged answer artifacts are non-empty.
- Any source or search failure is diagnostic and Answer still runs.
- `config/harness.toml` has the exact pre-run hash.
- No browser console error is present.

## Promotion Rule

Completion makes Librarian a ready experimental plugin. It does not make it the
default. Promotion requires frozen-query comparison and lawyer review showing
better correct-authority recall or answer quality with acceptable latency and
maintenance cost.

## Parked Backlog

- Precomputed semantic search inside Librarian: add only after frozen paraphrase
  queries miss expected authorities despite issue-card aliases.
- SQLite FTS or another index: add only when measured catalog size makes the
  in-memory ranker miss the latency target.
- Automatic source updates and schedules: add only after manual refresh creates
  repeated stale-source work.
- Historical as-of research: add after a real matter requires a prior-date legal
  answer. Preserve edition metadata now so this remains possible.
- Broader Regulation B/FCRA coverage, cases, enforcement actions, state law,
  and other fintech laws: add through separately reviewed catalog slices.
- A direct `legal_read` capability slot: add only if URL fetch and existing
  Memory cannot provide exact passages efficiently.
- QMD, GraphRAG, a vector database, remote service, marketplace, and new UI:
  not scheduled for this checkpoint.
