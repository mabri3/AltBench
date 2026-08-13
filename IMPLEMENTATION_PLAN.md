# AltBench First-Demo Implementation Plan

Status: approved for implementation on 2026-08-13 by the user's explicit instruction to implement `FRESH_CONTEXT_PROMPT.md`

## 1. Thesis

AltBench tests whether a small, modular harness can make a weak model produce materially better product-legal work without DeepBench-style legal compilation, support-closure gates, or exhaustive correctness machinery. The system should maximize useful answer quality per dollar, token, second, and line of framework code. It observes and records what the model does, gives the Staged arm better control over research and context, and shows any non-empty final answer directly. It does not prevent an answer because a legal check, citation check, research step, or intermediate stage failed.

## 2. Payoff moment

An in-house lawyer watches the same weak model answer the same Regulation B question in parallel as Raw and Staged, then clicks **Evaluate** and can see whether the lightweight harness improved legal quality enough to justify its added cost.

## 3. Demo script

1. From the repository root, the operator runs one command: `uv run altbench`.
2. AltBench starts the loopback Python API and Vite development server, then opens the browser.
3. The page opens with the accepted automated-prequalification question and two CFPB URLs prefilled but editable. The operator may edit the question, remove either URL, add URLs or local `.txt`/`.md` files, or use **Clear** to remove only the question and sources.
4. The operator selects provider, model, supported effort, and Staged memory strategy. Defaults are `opencode-zen / deepseek-v4-flash-free / minimal / lexical_tools`.
5. The operator may edit and save Core, Analyze, Research, and Judge Markdown prompts plus the Harness TOML in one tabbed text editor. Invalid TOML is explained plainly and does not replace the last valid configuration.
6. The operator clicks **Run**. AltBench freezes the question, successfully loaded starting sources, provider/model/effort, prompts, TOML, hashes, and timestamps into one immutable starting snapshot.
7. Raw and Staged launch concurrently and appear in labeled, side-by-side chat panels:
   - Raw makes one model-only call using the frozen core legal-assistant instructions and starting sources.
   - Staged runs the TOML-ordered `analyze → research → answer` stages. It may search the web through pinned `ddgs`, directly load pages, add successfully loaded discoveries to its own source store, and make multiple model calls until it decides it is ready to answer.
8. Both panels display any non-empty final answer directly. Tool, source, research, or intermediate-stage errors are visible in the trace but do not suppress an answer. An arm fails only when no final answer is returned.
9. The operator clicks one **Evaluate** button. Both available responses from that turn are frozen, blinded as neutral candidates, and scored by `gpt-5.6-sol` at medium effort with live web research. The UI shows all five dimension scores, weighted aggregate, material findings, arm comparison, and calls/tokens/latency/cost. A no-answer arm gets an execution status, not a fabricated quality score.
10. The operator sends a follow-up such as “Format this as a concise product checklist.” The exact message is broadcast to both isolated histories. Raw again makes one model-only call; Staged may research again before answering.
11. The operator clicks **Evaluate** again and sees per-dimension and aggregate changes from the prior evaluated turn plus incremental resources.
12. The operator opens the run trace and can inspect prompts, model settings, stage events, searches, loaded sources, memory operations, answers, errors, timing, usage, and judgments without exposing secrets.

The demo succeeds technically when this full session runs. The hypothesis is supported only if Staged produces a lawyer-judged improvement that is worth its measured cost. A worse or merely more expensive Staged answer is a valid experimental result, not an application failure.

## 4. Build

### 4.1 Minimal architecture

Use one local FastAPI/Uvicorn backend and one React/TypeScript/Vite frontend. Do not use Tauri, a database, a task queue, a plugin loader, a vector store, a graph, a tracing service, or a legal compiler.

The backend owns:

- PlayMaker provider/model/effort integration and allowlisted loading of its external `.env` values.
- Source acquisition, the `ddgs` search adapter, the full-fidelity source/history store, memory strategies, stage execution, append-only traces, and Sol judging.
- A small loopback JSON API. Vite proxies `/api` requests to it.

The frontend owns:

- Starter question and source controls, provider/model/effort/memory selectors, the shared text editor, parallel chats, follow-up input, Evaluate, scores, and compact trace visibility.
- Read local `.txt` and `.md` inputs in the browser and send their filename and text in ordinary JSON; do not add multipart upload handling or a managed upload store.

Persist each run under `.altbench/runs/<run-id>/` as `events.jsonl` plus source, prompt, config, answer, and judgment artifacts. Keep active run state in memory; a database and cross-restart session restoration are not required for the first demo.

### 4.2 Contracts that make modules movable

Keep these as narrow Python protocols or data classes in `src/altbench/contracts.py`:

- `Stage.run(context) -> StageResult`: a stage may add notes, request model/tool work, or return a final answer. Stage errors are recorded and execution proceeds toward Answer when possible.
- `MemoryStrategy.prepare(stage, run_state) -> MemoryView`: returns the active context and available bounded read operations for one stage call.
- `MemoryStrategy.execute(operation, run_state) -> MemoryResult`: resolves a list/search/read request against the same full-fidelity store.
- `SearchTransport.search(query) -> SearchHit[]`: keeps `ddgs` replaceable.
- `SourceLoader.load(input) -> SourceRecord`: supports URL, local text, and discovered URL acquisition with provenance.
- `Trace.append(event)`: appends every observable event; it never decides whether an answer may be shown.

Use an explicit registry of implemented stages and memory strategies. TOML names and orders registered stages; it is not a dynamic plugin system or workflow language.

The starter `config/harness.toml` should remain understandable:

```toml
stages = ["analyze", "research", "answer"]

[memory]
strategy = "lexical_tools"
slice_chars = 6000

[research]
search_backend = "duckduckgo"
emergency_timeout_seconds = 600
```

### 4.3 First memory experiments

Ship exactly two selectable strategies behind the same contract:

- `full_context`: place all successfully loaded source text into each Staged call. This is intentionally simple and may be expensive; that cost is part of the experiment.
- `lexical_tools`: keep complete sources and older history outside the active prompt. Provide a compact catalog and bounded list/search/read operations over sources and stored turns. Use case-insensitive lexical matching and stable text offsets; do not use embeddings or automatic summaries.

Both strategies operate over the identical frozen source/history store. Every run records the strategy, settings, context contribution, operations, returned slices, latency, tokens, and reported cost.

### 4.4 Observe, do not gate

Only basic execution validity may stop a run: there must be a non-empty question and a resolvable provider/model selection. Everything else is best effort:

- A starting URL that cannot load is recorded; both arms continue with the same successfully loaded starting snapshot.
- A Staged search, page load, memory operation, or intermediate stage that fails is recorded; Staged still attempts Answer with what it has.
- Invalid edited TOML remains visible but does not replace the last saved valid TOML.
- Candidate answers are not blocked, rewritten, repaired, citation-checked, or passed through deterministic legal validation.
- Judge failure never changes or hides candidate answers.
- Any non-empty final model answer is displayed and may be evaluated. Only no answer is an arm failure.

### 4.5 Files

Create only this first-demo surface unless implementation evidence requires a smaller consolidation:

```text
pyproject.toml
.gitignore
README.md
config/harness.toml
prompts/core.md
prompts/analyze.md
prompts/research.md
prompts/judge.md
src/altbench/__init__.py
src/altbench/cli.py
src/altbench/contracts.py
src/altbench/providers.py
src/altbench/sources.py
src/altbench/memory.py
src/altbench/trace.py
src/altbench/stages.py
src/altbench/harness.py
src/altbench/judge.py
src/altbench/api.py
web/package.json
web/tsconfig.json
web/vite.config.ts
web/index.html
web/src/main.tsx
web/src/App.tsx
web/src/api.ts
web/src/types.ts
web/src/styles.css
tests/test_demo_flow.py
tests/test_memory_strategies.py
```

Prefer combining files when responsibilities remain clear. Do not split components merely to mirror this list.

### 4.6 Small, comprehensive verification set

Do not create a unit test for every function, provider, field, or UI state.

Do not add a frontend unit-test framework in the first demo. The production build and literal browser walkthrough cover this deliberately small UI.

Keep two committed Python integration tests:

1. `test_demo_flow.py`: with fake model, search, fetch, and judge dependencies, run the complete Raw/Staged initial turn, automatic discovered-source addition, broadcast follow-up, paired evaluation, append-only trace, and one no-answer peer case.
2. `test_memory_strategies.py`: run the same source store and stage contract through `full_context` and `lexical_tools`; prove the strategy swaps through TOML, full context includes complete text, lexical search/read returns stable bounded slices, and neither changes the stored source.

Use these additional verification commands rather than more test suites:

- `uv run pytest -q`
- `npm --prefix web run build`
- One live `ddgs` DuckDuckGo search and direct page fetch, outside the default tests.
- One real `opencode-zen / deepseek-v4-flash-free / minimal` Raw/Staged Regulation B run.
- One real paired Sol-medium web evaluation initiated by **Evaluate**.
- One browser walkthrough of the literal demo script, with visible Raw/Staged panels, follow-up, scores, and trace.

Trust PlayMaker's provider tests for its adapters; do not duplicate a provider conformance suite in AltBench.

### 4.7 Dependency-safe parallel execution

Interpret the requested “Tara” workers as `gpt-5.6-terra`. Runtime capacity currently permits three workers plus the coordinator. Use fewer when dependencies require it.

Worker pools:

```yaml
parallel:
  optimize_for: balanced
  max_agents: 3
  workers:
    - name: terra-implementers
      role: implementer
      provider: codex
      model: gpt-5.6-terra
      effort: medium
      max_concurrent: 2
    - name: terra-hard-implementer
      role: implementer
      provider: codex
      model: gpt-5.6-terra
      effort: high
      max_concurrent: 2
    - name: sol-hard-implementer
      role: implementer
      provider: codex
      model: gpt-5.6-sol
      effort: high
      max_concurrent: 1
    - name: sol-reviewers
      role: reviewer
      provider: codex
      model: gpt-5.6-sol
      effort: high
      max_concurrent: 2
  review:
    policy: coordinator-only
```

Review resolution: the coordinator performs ownership and focused checks at wave boundaries, then dispatches an explicit combined review wave of two `sol-reviewers` after integration. This avoids turning review into a serial gate between otherwise independent chunks.

The coordinator first creates manifests, shared contracts, and fixed frontend API types. It owns shared integration files and lockfile generation so workers never race on them.

#### Wave 0 — coordinator contract freeze

```yaml
id: bootstrap-contracts
outcome: installable Python/Vite skeleton with fixed contracts and no feature behavior
depends_on: []
write:
  - pyproject.toml
  - .gitignore
  - src/altbench/__init__.py
  - src/altbench/contracts.py
  - web/package.json
  - web/tsconfig.json
  - web/vite.config.ts
  - web/index.html
  - web/src/types.ts
risk: normal
implementer: coordinator
reviewer: coordinator
check: Python imports; Vite dependency install; clean ownership map
provides: stable contracts for parallel workers
```

#### Wave 1 — three parallel implementation chunks

```yaml
- id: sources-memory
  outcome: direct source loading, pinned ddgs search, full-fidelity store, and two swappable memory strategies
  depends_on: [bootstrap-contracts]
  write:
    - src/altbench/sources.py
    - src/altbench/memory.py
    - tests/test_memory_strategies.py
  read:
    - src/altbench/contracts.py
    - ../../../Programs/DeepBench/src/deepbench/research/acquisition/
    - ../../../Programs/PlayMaker/playmaker/sources/
  risk: normal
  implementer: terra-hard-implementer
  reviewer: coordinator
  check: uv run pytest -q tests/test_memory_strategies.py
  provides: SourceLoader, SearchTransport, SourceStore, MemoryStrategy implementations

- id: harness-runtime
  outcome: provider integration, append-only trace, movable Analyze/Research/Answer stages, concurrent Raw/Staged execution, follow-ups, and no-answer-only failure
  depends_on: [bootstrap-contracts]
  write:
    - src/altbench/providers.py
    - src/altbench/trace.py
    - src/altbench/stages.py
    - src/altbench/harness.py
  read:
    - src/altbench/contracts.py
    - ../../../Programs/PlayMaker/playmaker/providers/
    - ../../../Programs/PlayMaker/playmaker/provider_models.py
    - ../../../Programs/PlayMaker/playmaker/model_selection.py
  risk: high
  implementer: terra-hard-implementer
  reviewer: coordinator
  check: focused in-process fake-provider smoke against the frozen Stage and MemoryStrategy contracts
  provides: complete headless experiment runtime

- id: react-interface
  outcome: starter controls, shared editor, parallel chats, broadcast follow-up, paired Evaluate, scores, and trace view
  depends_on: [bootstrap-contracts]
  write:
    - web/src/main.tsx
    - web/src/App.tsx
    - web/src/api.ts
    - web/src/styles.css
  read:
    - web/src/types.ts
  risk: normal
  implementer: terra-implementers
  reviewer: coordinator
  check: npm --prefix web run build
  provides: browser interface against the frozen API contract
```

#### Wave 2 — integration and editable content in parallel

```yaml
- id: api-launcher-judge
  outcome: loopback API, one-command launcher, Vite coordination, source-file input, polling snapshots, and blinded Sol web judge
  depends_on: [sources-memory, harness-runtime]
  write:
    - src/altbench/api.py
    - src/altbench/cli.py
    - src/altbench/judge.py
    - tests/test_demo_flow.py
  read:
    - src/altbench/contracts.py
    - src/altbench/harness.py
    - web/src/types.ts
  risk: high
  implementer: sol-hard-implementer
  reviewer: coordinator
  check: uv run pytest -q tests/test_demo_flow.py
  provides: runnable local application and evaluation seam

- id: prompts-config-docs
  outcome: usable prompt/config defaults and exact startup/documentation path
  depends_on: [bootstrap-contracts]
  write:
    - prompts/core.md
    - prompts/analyze.md
    - prompts/research.md
    - prompts/judge.md
    - config/harness.toml
    - README.md
  read:
    - AGENTS.md
    - IMPLEMENTATION_PLAN.md
  risk: normal
  implementer: terra-implementers
  reviewer: coordinator
  check: TOML loads; prompt files are non-empty; README commands execute
  provides: editable experiment configuration and operator instructions
```

#### Wave 3 — two parallel, read-only Sol reviews

Do one combined review wave rather than serial review gates after every chunk:

- Sol high reviewer 1: runtime correctness, arm isolation, memory swaps, trace completeness, secret handling, failure semantics, and focused tests.
- Sol high reviewer 2: literal demo coverage, UI/API fit, unnecessary complexity, hidden legal gates, test bloat, and deviations from this plan.

Return only material findings to the owning implementer. The coordinator integrates corrections, verifies every changed path against ownership, and runs the full verification set. No worker commits, pushes, deploys, creates worktrees, or spawns nested agents.

### 4.8 First-checkpoint `/plan`

```text
/plan
Goal: Run the complete Regulation B Raw-versus-Staged local-browser demo and display a paired Sol evaluation with a lossless trace.
Why this first: It directly tests whether the minimal harness improves a weak model and simultaneously validates the provider, memory, research, UI, and evaluation seams; any smaller isolated subsystem would not prove the thesis.
Inputs: AGENTS.md; current.md; contextmap.md; decisions.md; IMPLEMENTATION_PLAN.md; ../../../Programs/PlayMaker provider adapters and .env; the two CFPB URLs; pinned base ddgs; installed Codex CLI.
Steps:
1. Freeze shared contracts and manifests, then implement the dependency-safe parallel waves above.
2. Integrate one-command launch and run the two comprehensive fake-backed tests plus the frontend build.
3. Run the literal browser demo with deepseek-v4-flash-free, live direct search/fetch, a paired Sol-medium web evaluation, and one broadcast follow-up.
Verification: Both parallel panels return visible answers; Staged logs its stages/research/memory operations; Evaluate shows the five scores and costs; follow-up deltas appear; events.jsonl and artifacts reconstruct the run; Clear changes only question and sources.
Exit condition: The recorded end-to-end session completes, or an arm honestly shows no-answer while the peer remains evaluable; all committed tests and the frontend build pass.
Out of scope: legal compilation or correctness gates, semantic/vector/graph retrieval, Python REPL, subagents inside AltBench, self-refinement, critique/rewrite calls, PDF/Word/OCR, normal loop budgets, browser automation fallback, Tauri, deployment, auth, databases, and broad test matrices.
```

## 5. Parked backlog

- **Semantic/vector memory strategy:** add only after a recorded lexical run misses a useful passage that was present in the store, then compare it through the same MemoryStrategy contract.
- **Graph memory:** add only after repeated runs show that lexical or semantic retrieval cannot preserve connected-authority relationships needed for the legal answer.
- **Playwright/browser retrieval:** add only after a required search or source cannot be handled by `ddgs` plus direct HTTP retrieval and the failure is captured in the trace.
- **Critique, refinement, or format-rewrite model calls:** add only after the direct-output baseline is recorded; measure each as an isolated ablation.
- **Organization-specific response templates:** add through prompts only after lawyer feedback identifies a recurring format requirement.
- **Fixed call, time, token, or cost limits:** add only after observed Staged runs become unacceptably slow, expensive, or repetitive. Keep cancel and the coarse emergency timeout from day one.
- **PDF, Word, and OCR:** add only when a selected benchmark source requires them.
- **Persistent Python/REPL, subagents, self-refining harness state, goals, heartbeats, and daemons:** reconsider only if legal tasks become long-running enough that the simple staged loop and external store cannot maintain coherence.
- **Dynamic plugins, visual workflows, dependency graphs, and generalized orchestration:** add only when the explicit TOML stage list cannot express a concrete experiment.
- **Tauri, installers, hosting, authentication, multi-user access, and databases:** add only after the local lawyer demo validates the product hypothesis and creates a real distribution need.
- **Broader automated testing:** add a regression only when a meaningful defect escapes the two integration tests or a newly added strategy creates a distinct contract that the current tests cannot exercise.
