# Context Map

Last verified: `2026-08-13`

## Selective Reading Guide

Start with `AGENTS.md`, then `current.md`, then this file. Read the relevant entries in `decisions.md` before changing the product hypothesis, retrying a failed approach, or activating deferred work. The first implementation checkpoint is complete. New work requires an approved checkpoint; a bounded candidate may begin from either preserved benchmark evidence or an explicitly named high-likelihood known unknown under the Rapid Experimentation rules.

## Repository Map

| Area | Authoritative paths | Purpose | Read when |
|---|---|---|---|
| Stable project rules | `AGENTS.md` | Mission, minimalist constraints, safety boundaries, and working rules. | Every session. |
| Live project state | `current.md` | Active goal, evidence, assumptions, open questions, backlog, and exit conditions. | Every session and after consequential changes. |
| Durable history | `decisions.md` | Accepted and superseded architectural/product choices. | Before revisiting scope or architecture. |
| Navigation | `contextmap.md` | Points to the smallest relevant context set. | Every session. |
| Approved implementation boundary | `IMPLEMENTATION_PLAN.md` | Demo thesis, payoff, literal script, exact build scope, two-test verification set, parallel ownership waves, and parked backlog. | Read completely before implementation; revise only with user approval or contradictory repository evidence. |
| Approved rapid plugin checkpoint | `RAPID_EXPERIMENTATION_PLAN.md` | Exact config-only guarantee, repo-local manifest host, prompt/command protocols, hot discovery, independently releasable parallel plugins, Git baseline, verification, and promotion rules. | Read completely before executing the plugin lane; implementation was approved on 2026-08-13. |
| Fresh-task handoff | `FRESH_CONTEXT_PROMPT.md` | Paste-ready prompt for executing the plan with Terra implementers and Sol reviewers. | Use to start implementation in a fresh Codex task after plan approval. |
| Shared application contracts | `src/altbench/contracts.py`, `web/src/types.ts` | Fixed Python and browser data boundaries for the approved vertical slice. | Before changing runtime, API, memory, stages, or UI integration. |
| Python and web manifests | `pyproject.toml`, `uv.lock`, `web/package.json`, `web/package-lock.json`, `web/tsconfig*.json`, `web/vite.config.ts` | Installable local runtime and build configuration; PlayMaker is reused as an editable local dependency. | Before changing dependencies, commands, or package layout. |
| Application source | `src/altbench/`, `web/src/` | Contains only the approved first-demo vertical slice. | During implementation and integration. |
| Tests and fixtures | `tests/` | Encodes the complete demo flow and memory-strategy swap. | During implementation and verification. |
| Sources and Memory | `src/altbench/sources.py`, `src/altbench/memory.py`, `tests/test_memory_strategies.py` | Direct public URL/local-text loading, provider-neutral DDGS discovery, immutable source store, and the two accepted context strategies. | Before changing source acquisition, retrieval, or memory behavior. |
| Candidate runtime and trace | `src/altbench/providers.py`, `src/altbench/stages.py`, `src/altbench/harness.py`, `src/altbench/trace.py` | PlayMaker boundary, movable stages, isolated concurrent arms/follow-ups, resource evidence, and append-only events. | Before changing candidate execution or failure semantics. |
| Local API, judge, and launcher | `src/altbench/api.py`, `src/altbench/judge.py`, `src/altbench/cli.py`, `tests/test_demo_flow.py` | Pollable loopback app, frozen run snapshots, paired blinded Sol evaluation, score/resource deltas, and one-command startup. | Before changing API shapes, evaluation isolation, or process coordination. |
| Browser interface | `web/src/App.tsx`, `web/src/api.ts`, `web/src/styles.css`, `web/src/main.tsx` | Starter matter, editor, parallel chats, paired evaluation, deltas, resources, and trace visibility. | Before changing operator workflow or API response shapes. |
| Editable experiment content | `prompts/*.md`, `config/harness.toml`, `README.md` | Shared core answer prompt, staged instructions, judge rubric, ordered harness defaults, and operator path. | Before changing legal behavior, scoring policy, stage order, or demo instructions. |
| Prompt and harness editor | `web/src/App.tsx`, `src/altbench/api.py`, `prompts/*.md`, `config/harness.toml` | Direct load/edit/save/run for Markdown prompts and validated TOML; values freeze per run. | Before changing experiment policy or configuration UX. |
| Starter benchmark | `src/altbench/api.py`, `web/src/App.tsx` | Editable Regulation B question and two CFPB URLs with matter-only Clear behavior. | Before changing the default task or source picker. |
| Local application | `src/altbench/cli.py`, `src/altbench/api.py`, `web/` | Loopback FastAPI/Vite app and one-command launcher. | Before changing ports, startup, or browser workflow. |
| Harness composition | `src/altbench/stages.py`, `src/altbench/harness.py`, `config/harness.toml` | Current narrow Analyze → Research → Answer registry and TOML order; the proposed plugin host will replace hardcoded-only discovery after approval. | Before changing stage contracts, order, or implementing the proposed host. |
| Memory/context boundary | `src/altbench/memory.py`, `src/altbench/harness.py` | Current selectable `full_context` and `lexical_tools` over the same full-fidelity store; proposed retriever/reranker slots remain unimplemented. | Before changing active-context policy or implementing plugin slots. |

## External Comparison Evidence

| Concept | Reference path | Selective-read hint |
|---|---|---|
| DeepBench thesis, waves, architecture, gates, and parked scope | `../../../Programs/DeepBench/BUILD_PLAN.md` | Read sections 1–3 for product intent; 4.1–4.5 for architecture; 4.7–5 for verification and scope. |
| DeepBench stable engineering rules | `../../../Programs/DeepBench/AGENTS.md` | Read when comparing process, safety, or modularity. Do not copy wholesale. |
| Early useful assistant scope | `../../../Programs/DeepBench/plans/W01-usable-agent-workbench.md` | Read when identifying the smallest reusable conversational behavior. |
| Current maximalist failure and recovery | `../../../Programs/DeepBench/plans/W07-source-support-closure.handoff-plan.md`, `../../../Programs/DeepBench/plans/W07-source-support-closure.handoff-progress.md` | Read when evaluating whether compilation/support machinery is earning its cost. |
| Simple general context selector | `../../../Programs/DeepBench/src/deepbench/agent/context/assembly.py` | Small candidate pattern: priorities plus a hard item limit. |
| Heavy authority context policy | `../../../Programs/DeepBench/src/deepbench/agent/context/question.py` | Contrast case; do not adopt without benchmark evidence. |
| Current serialized agent runner | `../../../Programs/DeepBench/src/deepbench/agent/runner/serialized.py` | Read when selecting the AltBench loop. Note that ordinary chat is direct model streaming while authority-aware work routes through a much larger fixed workflow. |
| Reusable secure URL acquisition candidate | `../../../Programs/DeepBench/src/deepbench/research/acquisition/http.py`, `../../../Programs/DeepBench/src/deepbench/research/acquisition/records.py` | Consider selectively porting only after the first proof requires live URL acquisition. |
| DeepBench browser-search fallback | `../../../Programs/DeepBench/src/deepbench/research/search/playwright_duckduckgo.py`, `../../../Programs/DeepBench/src/deepbench/research/search/adapter.py` | Contrast with the direct-first AltBench path. Revisit only if a required search or fetch demonstrably needs browser automation. |
| Direct metasearch candidate | [PyPI `ddgs`](https://pypi.org/project/ddgs/) and [source](https://github.com/deedy5/ddgs) | The renamed third-party package supports direct text search and an explicit `duckduckgo` backend. Use only the pinned base library in the first spike; defer its API, MCP, DHT, and other extras. |
| Reusable provider contract and adapters | `../../../Programs/PlayMaker/playmaker/providers/base.py`, `../../../Programs/PlayMaker/playmaker/providers/factory.py`, selected adapter module | Reuse the `ModelProvider.structured` seam and all existing provider adapters; do not inherit slot orchestration, consensus, or compiler roles. |
| Provider/model discovery and effort capabilities | `../../../Programs/PlayMaker/playmaker/provider_models.py`, `../../../Programs/PlayMaker/playmaker/model_selection.py` | Reuse model discovery and the per-provider effort allowlist for the first-demo selector. Treat unsupported effort as `default`, not as an error or fabricated control. |
| Reusable official-source primitives | `../../../Programs/PlayMaker/playmaker/sources/direct.py`, `../../../Programs/PlayMaker/playmaker/sources/ecfr.py`, `../../../Programs/PlayMaker/playmaker/sources/contracts.py` | Candidate shared retrieval layer. Reuse public primitives selectively; do not adopt the grounding-gap router as AltBench's workflow. |
| PlayMaker environment configuration | `../../../Programs/PlayMaker/.env` and `.env.example` | Load only allowlisted variables at runtime. Inspect names, never values; do not copy or commit the file. |
| PlayMaker local-web precedent | `../../../Programs/PlayMaker/playmaker/web.py`, `../../../Programs/PlayMaker/playmaker/webui.html` | Confirms a Python loopback server plus browser launch already works locally. Do not copy its large application-specific server or 4,000-line UI wholesale. |
| Provider-native hosted search | [OpenAI Responses API web search](https://developers.openai.com/api/docs/guides/tools-web-search) | May be tested later as a provider capability, but is not the shared baseline because other models would receive a different research tool. |
| Prime Agent harness thesis | [Prime Agent](https://www.primeintellect.ai/blog/prime-agent) | Read for context-as-data, append-only session history, harness-state refinement, run budgets, and reported failure modes. Do not treat its coding/game results as legal validation. |
| Prime Agent implementation | [repository](https://github.com/PrimeIntellect-ai/prime-agent), [RLM programming model](https://github.com/PrimeIntellect-ai/prime-agent/blob/main/packages/coding-agent/docs/rlm.md), [architecture](https://github.com/PrimeIntellect-ai/prime-agent/blob/main/packages/coding-agent/docs/architecture.md) | Borrow the separation of focused active context from externally accessible state and host-owned persistence/provider operations. Do not import its IPython kernel, daemon, subagents, schedules, compaction, or self-refinement for the first demo. |
| Externalized context | [Recursive Language Models](https://arxiv.org/abs/2512.24601) | Read §§2, 7, and negative results when considering context handles or recursive calls. The first demo should borrow externalized context, not the full REPL/recursion system. |
| Minimal lossless memory | [PRO-LONG](https://arxiv.org/abs/2607.20064) | Read programmatic-memory definition and ablations. Candidate AltBench analogue: append-only run JSONL plus direct text/source lookup. |
| Harness refinement and capability floors | [Continual Harness](https://arxiv.org/abs/2605.09998) | Read refinement loop, model comparisons, and failure analysis before considering self-modification. Automatic refinement is parked for the first proof. |

## First Benchmark Sources

| Source | Role | Notes |
|---|---|---|
| [CFPB Regulation B § 1002.9](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/) | Notifications, timing, contents, specific reasons, counteroffers, and official interpretations. | Current regulation page verified 2026-08-12. |
| [CFPB Regulation B § 1002.2](https://www.consumerfinance.gov/rules-policy/regulations/1002/2/) | Definitions of adverse action, applicant, application, completed application, and prequalification treatment. | Current regulation page verified 2026-08-12. |

## Candidate Contracts, Not Yet Accepted

| Contract | Minimum idea | Decision trigger |
|---|---|---|
| Matter state | User turns, accepted facts, source references, and current artifact. | Define after the first demo script. |
| Context request | Current task plus only the facts and source passages needed now. | Define when the benchmark exposes its first model call. |
| Tool result | Small typed result with source identity and excerpt where relevant. | Define only for tools in the first demo. |
| Work product | Direct, chat-native candidate response followed by user-directed conversational turns and score deltas | Target reader is in-house product counsel advising a U.S. consumer-lending product team. | Score the initial response and each evaluated follow-up independently. Show dimension, aggregate, and incremental resource deltas from the preceding evaluated answer. |

## Generated, Vendored, or Heavy Paths

- None in AltBench.
- In the DeepBench reference, avoid `node_modules/`, `dist/`, `build/`, `.venv*/`, `apps/desktop/src-tauri/target/`, and `graphify-out/` unless packaging or generated artifacts become directly relevant.

## External Systems

| System | Local integration point | Source of truth | Safety note |
|---|---|---|---|
| Model providers | All PlayMaker provider adapters; `opencode-zen / deepseek-v4-flash-free / minimal` is the first weak baseline | `../../../Programs/PlayMaker/playmaker/providers/`, `../../../Programs/PlayMaker/playmaker/provider_models.py` | Provider, model, and supported effort are selected explicitly per benchmark run; the baseline is a default, not a hardcoded restriction. Do not add automatic routing or expose credentials. |
| Run history/context | `src/altbench/trace.py`, `.altbench/runs/` | Append-only JSONL plus frozen/referenced artifacts; secrets and signed-query credentials are redacted. | Before changing observability or active-context assembly. |
| First harness ablation | `src/altbench/harness.py`, `src/altbench/api.py`, `web/src/App.tsx` | Concurrent isolated Raw/Staged turns from one immutable starting snapshot, including broadcast follow-ups. | Before changing experiment isolation, call semantics, or panel behavior. |
| Automated evaluator | Judge adapter not created; current Codex CLI is the intended integration | Installed `codex` plus current Codex manual; do not reuse PlayMaker's no-tools `ChatGPTCodexProvider` | One Evaluate click freezes both available answers from the same turn, randomizes them behind neutral labels, and runs `gpt-5.6-sol` at medium effort with live `--search`. Independently score returned answers, reveal the mapping only after judgment freezes, then compute comparisons and timeline deltas in code. An arm fails only when it returns no final answer; tool/research errors are diagnostics when an answer exists. Never score a no-answer arm as a legal-quality zero. |
| Human evaluator | User's independent review; no integration | User direction | Evaluate usefulness from the perspective of in-house product counsel advising a U.S. consumer-lending product team. Preserve the two candidate outputs and automated evaluation for separate review. |
| Evaluation rubric | `prompts/judge.md`, `src/altbench/judge.py`, `web/src/App.tsx` | Accepted five-dimension weights, blinded paired scoring, findings, profiles, and resource deltas. | Before changing evaluation policy or presentation. |
| Provider credentials | External PlayMaker `.env`, allowlisted at runtime | `../../../Programs/PlayMaker/.env` | Existing process environment wins; never copy, print, or commit secret values. |
| Legal sources/search | `src/altbench/sources.py`, `ddgs==9.14.4` | User-selected URLs/local text, safe direct fetch, and explicit-DuckDuckGo discovery for Staged. | Direct fetch is verified; DDGS no-results is recorded. Browser fallback and document loaders are proposed plugins pending checkpoint authorization. |

## Known Navigation Gaps

- The approved implementation waves, combined read-only reviews, corrections, automated checks, direct fetch, and literal real-model browser run are complete.
- Explicit DDGS search remains a recorded external-transport limitation. The narrow repo-local plugin host, browser fallback, semantic retrieval/reranking, critique/refinement, and PDF/Word ingestion are proposed in `RAPID_EXPERIMENTATION_PLAN.md` and remain unimplemented pending approval. Remote plugin installation, a marketplace, arbitrary workflow graphs, visual stage controls, a generalized workflow engine, normal staged-loop cap, Tauri/native packaging, deployment, saved benchmark library, OCR, and default promotion remain deferred.
