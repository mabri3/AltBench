# Current Project State

Last updated: `2026-08-13`

## Active Goal

Preserve the verified AltBench demo while proposing a plugin-host-first experimentation lane in which independently completed components can be discovered by the running app and activated through TOML without rebuilding, restarting, or waiting for sibling components.

## Why This Goal Now

The approved vertical slice exists and lawyer testing can continue, but the prior plan still required central registry integration after component work. The user wants the pluggable host completed first, then disjoint parallel plugin workers whose completed output becomes usable immediately through configuration.

## Current Phase

First implementation checkpoint complete and verified on 2026-08-13. The user approved `RAPID_EXPERIMENTATION_PLAN.md` and authorized the initial baseline commit and push in this task. Implementation will occur in a different task. The current app is not yet pluggable; the approved next implementation action is the plugin-host wave.

## Immediate Backlog

- [x] Select the first workflow shape: a simulated product-person question becomes a lawyer-facing issue and resolution analysis.
- [x] Select the specific product scenario, Regulation B question, and two initial CFPB sources.
- [x] Allow bounded discovery of additional authority when the supplied sources expose a material legal gap.
- [x] Select the provider strategy: reuse PlayMaker's existing provider adapters behind one shared AltBench workflow.
- [x] Select the search boundary: official-source discovery and retrieval must be shared across providers rather than supplied by a provider-native search tool.
- [x] Require provider, model, and supported effort selection in the first demo, with every PlayMaker provider available for testing.
- [x] Select the first weak baseline: OpenCode Zen's `deepseek-v4-flash-free`, while retaining model selection for every run.
- [x] Select the default weak-baseline effort: `minimal`, while retaining effort selection for every run.
- [x] Confirm the first harness ablation: run a raw single call and the staged AltBench harness concurrently from the same starting snapshot.
- [x] Select the evaluators: ChatGPT `gpt-5.6-sol` at medium effort with live web research, plus the user's separate human legal evaluation.
- [x] Blind the automated judge to arm identity using randomized neutral candidate labels.
- [x] Reject automatic single-error failure in favor of a multidimensional evaluation profile.
- [x] Make legal accuracy the highest-weighted rubric dimension without making it a pass/fail gate.
- [x] Make material issue coverage the second-highest-weighted rubric dimension, distinct from legal accuracy.
- [x] Make practical usefulness and actionability the third-highest-weighted rubric dimension.
- [x] Make source support and traceability the fourth-highest-weighted rubric dimension.
- [x] Require a lossless append-only trace of every observable benchmark event and artifact needed for debugging, with secrets redacted.
- [x] Make communication quality the fifth and final legal-work quality dimension.
- [x] Make candidate behavior and judge criteria configurable through versioned prompt templates rather than hardcoded legal checks.
- [x] Use Markdown as the editable prompt-template format.
- [x] Include a built-in Markdown prompt editor in AltBench's first demo.
- [x] Set initial quality weights to 30% accuracy, 25% coverage, 20% actionability, 15% source support, and 10% communication.
- [x] Target in-house product counsel advising a U.S. consumer-lending product team.
- [x] Keep the first output chat-native and model-shaped; defer fixed work-product templates to later prompt configuration.
- [x] Render the first condition's candidate response directly, without a post-processing model call or format rewrite.
- [x] Allow user-directed follow-up messages in the same chat, including requests to reformat the prior answer.
- [x] Score the initial response and each evaluated follow-up separately, showing quality and resource deltas for each new response.
- [x] Run the Sol judge only when the user clicks Evaluate; never judge chat turns automatically.
- [x] Let the user select each run's starting evidence sources rather than hardcoding an official-source-only packet.
- [x] Support pasted URLs plus local `.txt` and `.md` files in the first source picker.
- [x] Select direct web search plus ordinary page fetching for first-pass research, with the current `ddgs` package as the initial search candidate and browser automation deferred to demonstrated failure.
- [x] Let the staged arm automatically add any successfully loaded discovered source to its own active context, with visible provenance and no approval pause.
- [x] Show the raw and staged conversations in parallel as two labeled chat panels with isolated histories.
- [x] Broadcast every follow-up message verbatim to both Raw and Staged, preserving separate arm histories.
- [x] Preserve each arm's original capabilities on follow-ups: Raw remains one model-only call; Staged may research and make multiple calls again.
- [x] Make one Evaluate action freeze and score both Raw and Staged responses from the same turn together.
- [x] Define arm failure only as producing no final answer; tool and research failures remain logged diagnostics when an answer is still returned.
- [x] Permit partial evaluation when only one arm returns a final answer: score that answer and record the other arm as no-answer without fabricating a quality score.
- [x] Prefill the Regulation B question and two CFPB URLs as an editable, removable starter with a Clear action for testing another question.
- [x] Limit Clear to the question and selected sources; preserve provider, model, effort, and prompt settings.
- [x] Select a terminal-started local web app opened in the browser; defer desktop packaging and deployment.
- [x] Select React, TypeScript, and Vite for the browser interface while excluding DeepBench's Tauri/native-app layer.
- [x] Use one `altbench` command to start the Python backend and Vite frontend and open the browser.
- [x] Make rearrangeable modular composition a primary architecture constraint, using narrow stage contracts and explicit ordering without a plugin framework.
- [x] Configure stage order in a simple file, edited through a Harness tab in the same lightweight editor used for Markdown prompts; do not build visual stage-order controls.
- [x] Use TOML for harness composition and settings, with an understandable prefilled example and plain-language validation; keep prompts in Markdown.
- [x] Answer five final planning questions sequentially, then produce the first implementation checkpoint plan for approval.
- [x] Use the same frozen core legal-assistant instructions for Raw and Staged final answers; isolate the harness difference to Staged's extra configured stages, research, and resulting context.
- [x] Use Analyze → Research → Answer as the initial Staged flow, with Memory/Context as a separate replaceable supporting module used by every stage.
- [x] Use external full-fidelity sources/history plus a compact index and narrow list/search/read operations as the first Memory strategy; omit automatic summaries, embeddings, and Python execution.
- [x] Make Memory/Context a TOML-selected experimental strategy behind a narrow swappable contract, with strategy behavior and resource use frozen and logged per run.
- [x] Ship `full_context` and `lexical_tools` as the two selectable first-demo Memory strategies. That baseline is now frozen; named semantic/vector, reranking, and graph candidates may proceed as disabled rapid experiments before a demonstrated miss.
- [x] Allow the staged arm multiple candidate-model and research/tool turns before its direct final response.
- [x] Let the staged arm decide for itself when research is sufficient; add a normal cap only after observed excessive duration, cost, or repetition.
- [x] Turn that task into a literal user-to-work-product demo script with a small multidimensional rubric.
- [x] Decide the minimum context sources the demo needs and whether direct bounded retrieval is sufficient.
- [x] Select the smallest runtime and interface that can run the script.
- [x] Write the dependency-safe implementation plan and a paste-ready prompt for a fresh implementation context.

## Active Assumptions

| Assumption | Basis | Confidence | Invalidating evidence |
|---|---|---:|---|
| A small scaffold can make even a weak model materially useful for product-legal work without a compiled rule representation. | User's clarified AltBench hypothesis. | medium | Weak models repeatedly miss material law or cannot produce usable resolution paths despite focused context and bounded research. |
| Sequential clarification will reduce context noise and user burden compared with collecting every fact up front. | User direction. | medium | The benchmark requires parallel fact comparison, or repeated questioning is slower or more confusing for the lawyer. |
| The first proof may need only bounded direct retrieval, not GraphRAG or a graph database. | DeepBench itself begins evidence retrieval with bounded scanning, and AltBench's intended corpus is not yet large. | medium | The benchmark cannot reliably recover connected authorities or the relevant source passages with direct search. |
| A small model-directed research/tool loop is sufficient for the staged arm. | The user requires research and multiple calls but continues to prioritize minimal resources. | medium | The staged arm cannot recover needed authority before the coarse emergency timeout, or its iterative calls add cost without useful quality gains. |
| The fairest first research path is user-selected starting evidence plus one shared, provider-neutral direct search/fetch transport when Staged identifies a material authority gap. | Model comparison is part of the thesis, so provider-native search would change more than the model. | medium | A provider-neutral discovery mechanism costs more than it contributes, or cannot recover the benchmark's known adjacent authority. |
| The staged model should choose its next research action and when it has enough evidence, with operator cancellation and only a coarse emergency timeout. | The user selected model-directed stopping and deferred a tuned normal cap until recorded runs justify one. | medium | A fixed call sequence proves equally effective, cheaper, and easier to inspect, or unconstrained runs repeatedly become excessive. |
| PlayMaker's provider boundary can be reused without its compiler, slot orchestration, model catalog, or consensus workflow. | Its adapters implement the small `ModelProvider.structured(messages, schema)` protocol. | high | Importing the package pulls in material runtime coupling or prevents independent provider selection. |
| Provider/model/effort selection can remain a thin operator control rather than become automatic routing. | The user requires these settings in the first demo; PlayMaker already exposes provider catalogs and effort choices. | high | The provider APIs require materially different workflows rather than small capability-aware adapter behavior. |
| Harness design, more than model choice alone, may determine whether a weak model can perform useful legal work. | User hypothesis; Prime Agent, RLM, Continual Harness, and PRO-LONG report substantial harness-dependent performance differences in other domains. | medium | Controlled AltBench runs show little or negative improvement from the staged harness after accounting for cost and variance. |
| A lossless append-only run record plus selectable `full_context` and bounded lexical context is a better first memory experiment than summaries, embeddings, or a graph. | PRO-LONG's programmatic-memory results and AltBench's need for cheap, inspectable comparisons. | medium | The first legal benchmark needs semantic retrieval over enough material that direct source handles and text search fail. |
| Automatic harness self-modification is unsafe and unnecessary for the first proof. | Prime Agent and Continual Harness target long autonomous runs and document capability floors, schema fragility, feedback blindness, and reward-hacking behavior. | high | Repeated human-reviewed benchmark failures identify a narrow, auditable refinement action that cannot be tested manually. |
| Concurrent ablation arms can reduce elapsed test time without weakening the comparison if their histories are isolated and their starting snapshot is identical. | User direction and standard controlled-experiment logic. | high | Provider-side contention or shared mutable state measurably changes one arm's result. |
| A web-enabled strong-model judge can provide a useful repeatable screen, but cannot replace the user's legal judgment. | User selected both automated and human evaluation. | high | Judge scores are unstable, arm-label sensitive, or materially disagree with the user's legal review. |
| Blinding and randomized candidate order reduce preference bias without requiring a judging framework. | User approval; the comparison has only two arms. | high | Repeated reverse-order trials show no meaningful order or label effects, making the mechanism unnecessary. |
| A score vector with explicit error findings will be more informative than a single pass/fail gate for early harness experiments. | User direction; AltBench is trying to learn which harness mechanisms help. | high | The rubric obscures a dangerous error or becomes too complicated for consistent human and automated scoring. |

## Verified Evidence

- Baseline publication checks on 2026-08-13 passed immediately before the authorized initial commit: `uv run pytest -q` reported 2 passing tests, `npm --prefix web run build` completed successfully, and repository whitespace checks passed.
- AltBench was an empty Git repository with no commits or project files before these state files were added — `git status --short --branch` on 2026-08-12.
- DeepBench's master plan spans W00 through W10 and currently blocks W08 on a failed W07 legal/source review — `../../../Programs/DeepBench/BUILD_PLAN.md`.
- DeepBench currently contains 87 Python source files, 59 Python test files, 29 desktop source files, and 53 plan files; its Python source is 12,189 lines and its Python tests are 9,903 lines — scoped `rg --files` and `wc -l` on 2026-08-12.
- DeepBench's current W07 failure arose after source, native, performance, package, and model-schema checks passed: selected rules and evidence candidates omitted required hierarchy context — `../../../Programs/DeepBench/plans/W07-source-support-closure.handoff-progress.md`.
- DeepBench's general chat context selector is only 21 lines, but its authority-question context policy is 919 lines and its question workflow is 1,188 lines — `../../../Programs/DeepBench/src/deepbench/agent/context/assembly.py`, `../../../Programs/DeepBench/src/deepbench/agent/context/question.py`, and `../../../Programs/DeepBench/src/deepbench/agent/question/workflow.py`.
- The user selected the first AltBench workflow: accept a simulated product-person question, identify its legal issues, and give a lawyer a description of those issues and how to resolve them — user direction on 2026-08-12.
- The benchmark question is an automated consumer-loan prequalification flow using credit-report and bank-transaction data, asking what notices, specific reasons, and timing Regulation B requires after a decline or smaller-loan offer — user direction on 2026-08-12.
- The two supplied CFPB pages are marked as the current regulation and include official interpretations alongside the rule text — [§ 1002.9](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/) and [§ 1002.2](https://www.consumerfinance.gov/rules-policy/regulations/1002/2/), verified 2026-08-12.
- The supplied authority directly covers the benchmark's central distinctions: when prequalification becomes an application, when a smaller amount is adverse action versus an accepted counteroffer, 30-day and 90-day timing, notice contents, and the requirement that reasons accurately reflect factors actually considered — the two supplied CFPB pages.
- § 1002.9's official interpretation separately flags FCRA disclosures when credit-report data influences the decision, so useful issue spotting should identify FCRA as adjacent authority without pretending the supplied Regulation B sources resolve it — [§ 1002.9](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/).
- DeepBench's URL acquisition slice is 285 production lines across its HTTP acquirer and records and uses only the Python standard library; its browser search transport and focused research adapter total about 403 production lines plus Playwright and browser packaging — `../../../Programs/DeepBench/src/deepbench/research/acquisition/` and `../../../Programs/DeepBench/src/deepbench/research/search/`.
- The user chose bounded discovery of adjacent authority such as FCRA as part of the first proof — user direction on 2026-08-12.
- The user clarified that cost is part of the resource budget and that AltBench must test multiple providers, including OpenAI but not depend on it, with the central experiment asking what minimum scaffold makes the weakest model useful — user direction on 2026-08-12.
- PlayMaker exposes a provider-neutral `ModelProvider.structured(messages, schema)` protocol and adapters for Anthropic, Google, OpenAI-compatible services, ChatGPT/Codex, OpenCode, and Antigravity — `../../../Programs/PlayMaker/playmaker/providers/` inspected 2026-08-12.
- PlayMaker's provider and model-selection area is about 3,000 production lines, while the actual reusable seam is the 134-line provider contract plus the selected adapter; its full official-source package is another 3,483 lines — scoped `wc -l` on 2026-08-12.
- PlayMaker's official-source public API includes direct official URL retrieval and citation-addressed eCFR retrieval. Its router is coupled to typed compiler grounding gaps, so AltBench should not import that routing policy for the first proof — `../../../Programs/PlayMaker/playmaker/sources/` inspected 2026-08-12.
- PlayMaker's external `.env` contains credentials for the available model providers and selected official-source services. Only variable names were inspected; values were not displayed or copied — `.env.example` and a names-only inspection on 2026-08-12.
- PlayMaker's current provider list includes Anthropic, Antigravity, ChatGPT/Codex, DeepSeek direct, Google, NeuralWatt, OpenAI-compatible, OpenCode Go, and OpenCode Zen entry points — `uv run playmaker models`, verified 2026-08-12.
- OpenCode Go and OpenCode Zen both currently advertise `deepseek-v4-flash`; Zen additionally advertises `deepseek-v4-flash-free` — live read-only model-catalog queries on 2026-08-12.
- PlayMaker currently passes reasoning effort through ChatGPT/Codex, Antigravity, OpenCode Go, OpenCode Zen, and the legacy OpenCode CLI. Its Anthropic, Google, NeuralWatt, DeepSeek-direct, and generic OpenAI-compatible adapters do not currently expose an effort parameter — provider implementations and `model_selection.py`, inspected 2026-08-12.
- The user selected OpenCode Zen's `deepseek-v4-flash-free` as the first weak-model baseline and reaffirmed that the model must remain operator-selectable — user direction on 2026-08-12.
- The user selected `minimal` as the default reasoning effort for the weak baseline and identified harness quality as the central experimental hypothesis — user direction on 2026-08-12.
- Prime Agent externalizes context into a persistent REPL, records append-only session history, supports programmatic sub-calls, and can refine prompts, agents, skills, and memory from trajectories. Its reported evaluations concern long-horizon coding, games, and reasoning rather than legal work — [Prime Agent](https://www.primeintellect.ai/blog/prime-agent), reviewed 2026-08-12.
- Prime Agent's current open-source implementation treats context as programmatically accessible state in a persistent IPython kernel while keeping provider execution, transcript writes, and authoritative lifecycle operations in the host. Its parent context stays focused and child work receives selected context; its full system also includes daemons, kernels, subagents, compaction, schedules, and self-refining prompt/memory/skill/subagent state that AltBench does not need for the first legal demo — [Prime Agent repository](https://github.com/PrimeIntellect-ai/prime-agent), [RLM programming model](https://github.com/PrimeIntellect-ai/prime-agent/blob/main/packages/coding-agent/docs/rlm.md), and [architecture](https://github.com/PrimeIntellect-ai/prime-agent/blob/main/packages/coding-agent/docs/architecture.md), inspected 2026-08-12.
- Prime Intellect's RLM design keeps large input data outside the prompt and lets the model inspect, search, transform, or delegate selected slices; PRO-LONG similarly distinguishes accessible external memory from accessed active context and attributes much of its gain to a complete structured log plus regex/code search rather than richer authored-memory machinery — [Prime Intellect RLM](https://www.primeintellect.ai/blog/rlm) and [PRO-LONG](https://arxiv.org/abs/2607.20064), reviewed 2026-08-12.
- The RLM paper reports that treating a long prompt as an external object and programmatically selecting or recursively processing slices can outperform direct long-context and compaction baselines, but also warns about exploding sub-call cost, underexplored guardrails, and model-specific prompt behavior — [Recursive Language Models](https://arxiv.org/abs/2512.24601), reviewed 2026-08-12.
- PRO-LONG's minimal programmatic-memory design appends every observation, action, and outcome to a complete log and retrieves with ordinary programmatic tools. Its ablations attribute most gain to log access, regex search, and Python rather than agent-authored notes — [PRO-LONG](https://arxiv.org/abs/2607.20064), reviewed 2026-08-12.
- Continual Harness reports that online harness refinement gains depend on model capability: its strongest tested model improved, Flash was high-variance, and Flash-Lite fell below the capability floor. It also documents schema mismatch, feedback blindness, long repeated loops, and regressions from newly authored sub-agents — [Continual Harness](https://arxiv.org/abs/2605.09998), reviewed 2026-08-12.
- The user approved the raw-versus-staged harness ablation and approved running the arms concurrently or in parallel — user direction on 2026-08-12.
- The user selected ChatGPT `gpt-5.6-sol` at medium reasoning effort with web access as the automated evaluator and will perform a separate personal evaluation — user direction on 2026-08-12.
- The installed Codex model catalog lists `gpt-5.6-sol` and supports `medium` reasoning effort. The Codex CLI supports live web search through the global `--search` flag — current local `codex debug models`, `codex --help`, and the current Codex manual, verified 2026-08-12.
- PlayMaker's existing `ChatGPTCodexProvider` is intentionally unsuitable for the web-enabled judge without modification because its structured-call configuration sets `web_search` to `disabled` and instructs the model not to use tools — `../../../Programs/PlayMaker/playmaker/providers/chatgpt_codex.py`, inspected 2026-08-12.
- The user approved blinding the Sol judge to raw-versus-staged arm identity — user direction on 2026-08-12.
- The user rejected automatic failure for a material legal or deadline error and directed that outputs be rated across multiple features — user direction on 2026-08-12.
- The user selected legal accuracy as the highest-weighted rubric dimension while retaining multidimensional scoring — user direction on 2026-08-12.
- The user selected material issue coverage as the second-highest-weighted rubric dimension — user direction on 2026-08-12.
- The user selected practical usefulness and actionability as the third-highest-weighted rubric dimension — user direction on 2026-08-12.
- The user selected source support and traceability as a separate fourth rubric dimension and directed AltBench to log everything needed to debug and understand harness behavior — user direction on 2026-08-12.
- The user selected communication quality as the fifth and final quality dimension and directed that the legal behavior and evaluation criteria be carried by configurable LLM prompts — user direction on 2026-08-12.
- The user selected Markdown edited in an editor as the prompt-configuration format; whether that editor is embedded in AltBench remains open — user direction on 2026-08-12.
- The user selected a built-in AltBench editor for the Markdown prompt templates — user direction on 2026-08-12.
- The user approved initial quality weights of 30% legal accuracy, 25% material issue coverage, 20% practical usefulness/actionability, 15% source support/traceability, and 10% communication quality — user direction on 2026-08-12.
- The user selected in-house product counsel advising a U.S. consumer-lending product team as the first benchmark's target lawyer persona — user direction on 2026-08-12.
- The user rejected a fixed first-demo brief format in favor of a chat-native response shaped by the selected model and configurable prompt; organization-specific templates are deferred — user direction on 2026-08-12.
- The user selected direct candidate output for the initial condition and wants second-model-call or format-rewrite behavior tested later as an explicit experiment — user direction on 2026-08-12.
- The user requires the chat interface to support manual follow-up requests such as “can you format this?” — user direction on 2026-08-12.
- The user requires the staged harness to research and make multiple calls as needed before producing its answer — user direction on 2026-08-12.
- The user selected model-directed stopping for the first staged run and deferred tuning a normal call or resource cap until actual runs take too long — user direction on 2026-08-12.
- The user requires follow-up responses to show how each quality dimension improved or declined, such as +5 or -5, relative to the prior answer — user direction on 2026-08-12.
- The user selected an explicit Evaluate action rather than automatic Sol judging after each response — user direction on 2026-08-12.
- The user requires control over which sources are selected for a run — user direction on 2026-08-12.
- The user selected simple URLs and local text files as the first-demo source inputs — user direction on 2026-08-12.
- DeepBench's DuckDuckGo transport launches an isolated Chromium browser, constrains network requests, and parses result-page HTML; its focused adapter then performs separate bounded acquisition and verification — `../../../Programs/DeepBench/src/deepbench/research/search/playwright_duckduckgo.py` and `adapter.py`, inspected 2026-08-12.
- The maintained `duckduckgo_search` package has been renamed `ddgs`. The current base package exposes direct `DDGS().text(...)` search, allows an explicit `duckduckgo` backend, and separately exposes URL extraction; it is a third-party metasearch library rather than an official DuckDuckGo API — [PyPI: duckduckgo-search](https://pypi.org/project/duckduckgo-search/), [PyPI: ddgs](https://pypi.org/project/ddgs/), and [deedy5/ddgs](https://github.com/deedy5/ddgs), verified 2026-08-12.

## DeepBench Review Summary

- Keep: conversation as the primary surface; persistent matter facts and turns; useful recommendations rather than issue lists; source-backed output; explicit uncertainty; one end-to-end runnable proof; human control over consequential actions.
- Test rather than inherit: a lightweight model/tool loop; one-question-at-a-time clarification; direct retrieval over a small curated source set; small replaceable modules created only when used.
- Exclude from the first AltBench proof: deterministic legal compilation/evaluation, canonical legal graphs, typed conclusion algebra, exhaustive support closure, immutable identity reconstruction, automatic provider routing, complex approval ledgers, broad provider conformance suites, multi-agent review gates, native desktop packaging, and a ten-wave roadmap. A run-time provider choice is required to conduct the experiment.
- Central contrast: DeepBench tries to make correctness an engineered invariant before display; AltBench will test whether bounded context, source transparency, explicit uncertainty, and lawyer review are enough to make the work useful.

## Recent Changes

- Recorded the user's approval of `RAPID_EXPERIMENTATION_PLAN.md` and authorization to create and push the initial verified baseline. The user will execute the approved implementation in a different task.
- Revised `RAPID_EXPERIMENTATION_PLAN.md` and `AGENTS.md` around a precise config-only activation guarantee: after one plugin-host update/restart, the running app rescans fixed local manifests and TOML at each new run; prepared ready plugins need no host rebuild, restart, frontend change, or central registry edit. The plan now completes the host before dispatching parallel plugin workers and makes each verified plugin immediately usable.
- Revised `AGENTS.md` at the user's direction to make rapid parallel experimentation, known-unknown probes, compatible component composition, frozen replay, and evidence-gated promotion stable repository rules. Superseded the prior requirement that semantic retrieval, document ingestion, and every other candidate wait for a demonstrated failure or immediate workflow need.
- Added the proposed `RAPID_EXPERIMENTATION_PLAN.md`: one stable app plus a frozen-run replay lane, typed compatible component slots, five disabled-by-default candidate components, dependency-safe execution waves, and explicit promotion rules. No application implementation or Git publication has begun.
- Recorded the user's explicit 2026-08-13 implementation authorization in this file and changed `IMPLEMENTATION_PLAN.md` from proposed to approved before application edits.
- Completed Wave 0 contract freeze: created the Python/Vite manifests, dependency locks, package skeleton, shared Python contracts, and fixed frontend API types; `uv sync --extra dev` and `npm install` completed successfully.
- Wave 1 is accepted: the React production build and Sources/Memory focused test pass; URL loading enforces public-address redirects and UTF-8; lexical results propagate to later stages; per-call resources are traced; and live Raw/Staged runs use independent concurrent provider clients. Wave 2 API/launcher/judge and prompts/config/docs are in progress.
- Wave 2 is integrated. Coordinator review corrected same-stage tool-result re-entry before Answer, run-frozen Judge prompts, Codex `--search` command ordering, provider-catalog coverage, and launcher/API port consistency. The two comprehensive Python tests, Python compilation, frontend production build, and whitespace validation now pass; combined Sol-high reviews are next.
- Live source verification loaded CFPB Regulation B § 1002.9 directly (29,551 extracted characters, SHA-256 prefix `ca9bad859ebe`). Two distinct explicit-DDGS queries returned no results; the repeated environment blocker is recorded below and in `decisions.md` without adding a browser fallback outside approved scope.
- Created the Progressive Context Shaping control plane: `AGENTS.md`, `current.md`, `contextmap.md`, and `decisions.md`.
- Inspected DeepBench's repository, master build plan, architecture reference, W01 plan, current W07 recovery plan/checkpoint, agent runner, and context policies without modifying DeepBench.
- Narrowed the first AltBench proof to lawyer-facing issue spotting and practical resolution from a simulated product-person question.
- Fixed the first benchmark question and its two initial official CFPB sources.
- Inspected the current CFPB pages and DeepBench's actual acquisition/search implementations. No source files or DeepBench code were copied.
- Rejected provider-hosted search as the common baseline because it would confound model comparisons.
- Inspected PlayMaker's provider and official-source public APIs without modifying PlayMaker or exposing secret values.
- Chose direct reuse of PlayMaker's provider contract/adapters and a shared provider-neutral legal-source boundary; the first weak model remains to be selected.
- Added provider, model, and capability-aware effort selection to the first-demo boundary. DeepSeek V4 Flash through OpenCode Zen is the tentative weak baseline.
- Fixed the default weak-model benchmark to `opencode-zen / deepseek-v4-flash-free` without hardcoding the demo to that model.
- Fixed `minimal` as the baseline effort while keeping effort selectable.
- Reviewed Prime Agent and its principal RLM, Continual Harness, and PRO-LONG references. Reframed the first proof around controlled harness ablation, lossless run history, and selective active context; parked recursive sub-agents and self-modifying harness state.
- Confirmed the first two-arm comparison: raw single call versus staged AltBench, launched concurrently with isolated histories from one immutable input snapshot.
- Selected a two-layer evaluation: an isolated web-enabled `gpt-5.6-sol / medium` judge after outputs are frozen, followed by the user's independent human review. The judge requires a narrow Codex invocation rather than PlayMaker's no-tools structured adapter.
- Fixed the blind-judging protocol: randomize frozen outputs as `Candidate A/B`, remove run metadata, score independently before comparison, and reveal the mapping afterward.
- Replaced the proposed knockout rule with a multidimensional score profile. Material errors remain explicit findings and reduce relevant scores but do not mechanically erase performance on other dimensions.
- Fixed legal accuracy as the largest contributor to any aggregate rating; dimension-level results remain primary.
- Fixed material issue coverage as the second-largest contributor and separated omission of a material issue from inaccuracy in an issue the answer actually discusses.
- Fixed practical usefulness and actionability as the third-largest contributor, focused on concrete product, notice, and lawyer follow-up steps.
- Fixed source support and traceability as the fourth-largest contributor.
- Promoted the candidate run history into a required lossless, append-only diagnostic trace of all observable harness events, with secret redaction and selective model context kept separate.
- Fixed communication quality as the fifth and final legal-work quality dimension.
- Assigned legal reasoning policy, response expectations, and the judge rubric to configurable, versioned prompt templates; code remains responsible for execution mechanics and logs each resolved prompt.
- Fixed Markdown as the human-editable prompt-template format and included a minimal built-in editor. Each run freezes the current prompt templates and resolved prompts before execution.
- Fixed the initial five-dimension weights at 30/25/20/15/10. Efficiency metrics remain separate from legal-work quality.
- Fixed the target user as in-house U.S. consumer-lending product counsel.
- Removed the proposed fixed Markdown brief. The first output is the model's chat response; later formatting conventions belong in prompts, not code.
- Fixed direct, unrewritten candidate output as the initial condition and parked second-pass refinement or rewriting as a later ablation.
- Added ordinary user-directed follow-up turns to the first chat surface; they remain distinct from automatic refinement and are logged completely.
- Allowed multiple pre-answer candidate-model and research/tool turns in the staged arm; its stopping and budget rule remains to be chosen.
- Selected model-directed stopping for the initial staged run, with complete resource logging and only operator cancel/coarse emergency timeout as safeguards. A normal cap is evidence-triggered.
- Added a response score timeline: the initial answer establishes the baseline, and each evaluated follow-up shows per-dimension, aggregate, and incremental resource deltas from the preceding evaluated answer.
- Made Sol evaluation user-triggered: clicking Evaluate freezes and scores the selected response; ordinary chat turns do not incur judge cost.
- Replaced the proposed official-source-only boundary with a user-selected starting source list, frozen identically for both arms; staged-arm discoveries remain separately labeled.
- Fixed first-demo source inputs to pasted URLs and local UTF-8 `.txt`/`.md` files. The first checkpoint remains unchanged; bounded PDF, Word, or OCR candidates may now be prepared proactively in an approved rapid-experimentation checkpoint.
- Selected a direct-first research transport: spike the base `ddgs` client with its explicit DuckDuckGo backend and fetch result pages directly. Keep its version/backend visible in the trace and defer Playwright to a demonstrated failure.
- Removed operator approval from staged-arm source discovery. A loaded source enters that arm's context automatically once retrieval records a final URL, outcome, and non-empty text, keeping the run automatable and replayable.
- Fixed the first comparison surface as parallel Raw and Staged chat panels, making both results visible at once while preserving arm isolation.
- Fixed follow-up routing as one simultaneous broadcast to both panels, preserving paired comparison without adding a panel selector.
- Preserved the ablation on follow-ups: Raw answers directly from its existing history and sources, while Staged may perform another research loop and load more evidence before answering.
- Made evaluation a paired action: one click freezes both responses for the current turn, runs the blinded judge, and reveals both profiles and their comparison together.
- Defined the only arm-level failure as no final answer. Search, fetch, tool, retry, and research-cancellation events remain diagnostic details if an answer is ultimately returned; a completed peer remains independently scoreable.
- Made the selected benchmark a repeatable starter rather than a hardcoded task: its question and two URLs open prefilled, can be edited or individually removed, and can be cleared to test another question and evidence set.
- Scoped Clear to matter inputs only: it empties the question and sources without changing provider, model, effort, or prompt configuration.
- Selected a loopback-only local browser app as the first delivery shape, avoiding DeepBench's native desktop packaging and any deployment work.
- Selected DeepBench's React/TypeScript/Vite web stack for AltBench's browser UI, but not its Tauri shell, packaging, or broader desktop architecture.
- Selected a one-command local development launch while preserving separately runnable frontend and backend processes for automated tests and debugging.
- Elevated modularity from a general preference to an architectural invariant: stages must be addable, removable, replaceable, and reorderable without coupling them to the fixed DeepBench-style flow. The first mechanism is explicit composition of ordinary functions, not a plugin or workflow engine.
- Chose a simple stage-order configuration file instead of UI workflow controls, while reusing the built-in prompt editor component through a separate Harness tab.
- Selected TOML for the Harness tab while keeping candidate and judge prompts in Markdown. The starter config and error messages must make TOML usable without prior syntax knowledge.
- Fixed the prompt-control boundary for the ablation: both displayed answers use the same core legal-assistant instructions, while only Staged receives extra configured stage calls and research.
- Separated flow from context policy: Analyze, Research, and Answer are ordered stages; Memory/Context is a supporting module that prepares each call and remains distinct from research and the lossless trace.
- Revisited Prime Agent's current code and documentation to refine the first Memory choice. The candidate adaptation is external full-fidelity source/trace data plus a small source index and narrow list/search/read operations—not Prime Agent's persistent Python kernel, subagent tree, daemon, or self-modifying harness.
- Accepted the Prime Agent-inspired “small desk, complete filing cabinet” Memory design: Staged chooses which source slices enter its active prompt through narrow retrieval operations, while complete material remains outside the prompt and in the trace/artifact store.
- Promoted memory/document-store design into a primary harness experiment. Strategies must operate over the same full-fidelity inputs and be replaceable without changing model providers or the Analyze → Research → Answer stages.
- Selected `full_context` and `lexical_tools` as the first two Memory strategies so the first demo can compare maximum supplied context with model-directed bounded retrieval over the same store.
- Wrote `IMPLEMENTATION_PLAN.md` with the literal demo, exact scope and exclusions, minimal contracts, two comprehensive tests, dependency-safe Terra/Sol implementation waves, combined Sol review, and direct behavioral verification.
- Wrote `FRESH_CONTEXT_PROMPT.md` as a paste-ready implementation handoff that preserves the minimalist, observe-not-gate product rule.
- Added the approved answer-preservation, graceful-degradation, policy-free infrastructure, no-hidden-intelligence, measurable-mechanism, non-mutating-evaluation, and clarification-economy guardrails to `AGENTS.md`; removed two stale planning-state statements from that stable instruction file.
- Strengthened the Progressive Context Shaping control plane in `AGENTS.md`: every fresh or resumed task must reconcile repository truth, require and record checkpoint approval before application edits, keep the four state files canonical and synchronized during work, and leave a concrete disk-resumable next action.

## Blockers

- No completion blocker. Live direct CFPB fetching works. Explicit DuckDuckGo searches returned `DDGSException: No results found` under both `ddgs==9.6.1` and the user-suggested current `ddgs==9.14.4`; runs visibly degrade toward Answer. Do not repeat the same transport probe without a changed condition. The default OpenCode Zen credential returned HTTP 401 during the literal demo; the subsequent visibly selected `chatgpt / gpt-5.6-terra / low` run succeeded without hidden fallback.

## Open Questions

- None. The rapid plugin plan is approved; its implementation belongs to the user's separate task after this task publishes the baseline.

## Parked Experiments

- Critique/refinement and PDF/Word ingestion have moved from this parked list into the proposed rapid-experimentation checkpoint; they remain disabled and unimplemented until that checkpoint is approved.
- Add organization-specific output templates only after lawyer feedback identifies a recurring presentation need; keep those templates in editable prompt Markdown.
- Add and tune a normal call, cost, or duration cap only if recorded staged runs become excessively slow, costly, or repetitive; preserve operator cancel and a coarse emergency timeout from the start.
- OCR and image-based parsing remain parked until an actual selected source cannot be extracted as ordinary PDF or Word text.

## Exit Conditions

- [x] One user, one legal task, and one observable payoff are named.
- [x] A literal end-to-end demo script and small lawyer-scored rubric are proposed.
- [x] Required-now, lightweight-now, deferred, and unnecessary scope are separated.
- [x] The first implementation checkpoint names exact files and a direct behavioral verification.
- [x] State files reflect the proposed hypothesis and next action.
- [x] The user approves the implementation plan.
- [x] The literal Regulation B browser demo, paired evaluation, follow-up deltas, Clear behavior, and append-only trace are verified.
- [x] A plugin-host-first rapid-experimentation checkpoint is proposed with literal hot-discovery, immediate config activation, independently releasable parallel plugins, and explicit exclusions.
- [x] The user approves the proposed checkpoint, initial baseline commit/push, and parallel execution.
- [ ] Frozen replay, compatible multi-component configuration, first candidates, full checks, and the literal combined browser run are verified.

## Next Resume Action

In a separate task, begin `RAPID_EXPERIMENTATION_PLAN.md` at Wave 1 after confirming the pushed `main` baseline: implement and literally verify hot discovery before dispatching component workers. Do not begin component plugins before the host contract passes.
