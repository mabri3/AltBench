# Current Project State

Last updated: `2026-08-14`

## Active Goal

Execute the approved **Librarian** bounded checkpoint as a standalone,
disabled-by-default legal-authority search plugin for Regulation B and the Fair
Credit Reporting Act (FCRA).

## Why This Goal Now

The operator accepted the Karpathy-inspired hybrid legal-library direction,
named the component **Librarian**, replaced the proposed money-transmission slice
with the complementary Regulation B and FCRA slice, and requested a multi-agent
plan plus one paste-ready prompt that can run the checkpoint to completion.

## Current Phase

Planning and repository preflight are complete. The approved multi-agent plan,
resumable progress file, and self-contained one-shot execution prompt are ready.
No Librarian implementation file has been created in this planning task. The
existing Harness and application behavior remain unchanged.

## Execution Checkpoint

- Authorization: the user's 2026-08-14 approval of Librarian, Regulation B plus
  FCRA scope, and request for a one-shot multi-agent execution prompt. Starting
  `librarian.handoff-prompt.md` in a fresh task carries implementation
  authorization for this bounded checkpoint.
- Approved plan: `librarian.handoff-plan.md`.
- Resume state: `librarian.handoff-progress.md`.
- Paste-ready execution prompt: `librarian.handoff-prompt.md`.
- Component boundary: Librarian is an existing-slot `research_transport` that
  searches a local authority/issue catalog and returns official URLs. The host
  fetches selected sources. `full_context`, `lexical_tools`, and optional
  semantic retrieval operate only after those documents enter the run's source
  store.
- Required behavior: local search is deterministic and fast; unsupported
  questions return an honest empty result; search/plugin/fetch failure never
  suppresses a best-effort Answer.
- Planned scope: 17 official-source authority records and nine unreviewed
  routing cards covering the Regulation B/FCRA consumer-credit-decision overlap.
- Planned routing: Sol Medium coordinator; two parallel Luna High implementers
  with disjoint catalog/runtime ownership; a Luna High source verifier and a
  separate Sol Medium combined reviewer.
- Default state: Librarian remains disabled in the checked-in Harness after
  implementation. Readiness is not promotion.
- Planning verification: `uv run pytest -q` reports 63 passing tests;
  `npm --prefix web run build` succeeds; `git diff --check` is clean; and the
  checked-in Harness SHA-256 remains
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- The prior repaired 15-run matched plugin experiment remains complete. Its
  evidence below is historical context for Librarian, not the active goal.
- Original Harness configuration SHA-256: `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- Original working-tree changes: preserved after Block 0 preflight; see the progress file summary.
- Completed: the reviewed HTML scoping, lexical diversity, browser-search parser/transport, and default-model defects have fail-then-pass regressions and direct live probes.
- Accepted live proof: run `7ad5b44b613f48598ef0e9ad025d99cd` used `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`; Raw and Staged both returned answers, Evaluate became enabled, and the trace contains no stage, plugin, memory, source, or search error.
- OpenCode Zen is superseded as the default by the user's 2026-08-14 direction. Do not use it.
- Completed replacement matrix: 15 evaluated runs, three each for built-in control, browser search, semantic retrieval, cross-encoder reranking, and refinement. All included runs contain both answers, clean plugin results, exact blinded judge inputs, cleaned Regulation B starting sources, and complete judgments.
- Included mean Raw/Staged scores: control `87.95/80.47`; browser `88.40/74.62`; semantic `92.65/72.90`; reranker `90.62/64.13`; refinement `89.83/77.00`. Overall Raw/Staged is `89.89/73.82`; Staged won 2 of 15 trials.
- Excluded attempts: `994f44a3...`, `fd0bf70e...`, `b7f5aff8...`, `1e87404d...`, and `bb49219e...` had HTTP 429 candidate-call failures during unsafe five-way parallel execution. `c7875e49...` had a rejected malformed `memory_operations` value. None is part of the 15-run score set.
- Interpretive limits: 14 of 15 included runs reached the configured three-call Analyze or Research iteration bound but still produced a final answer. Browser search was enabled in all three browser trials but the candidate called it in only one. These are treatment behaviors and diagnostics, not arm failures, but they limit claims about plugin value.
- Post-run causal audit: Raw's final Answer input was a constant `52,150` characters containing both complete sources. Staged final Answer inputs averaged `35,780` characters and were mainly model-written stage notes, accumulated source-slice observations, and bounded active context. The correct 90-day rule appeared in all 15 Staged Answer inputs but only 7 final answers; a right-to-request-reasons reference appeared in all 15 inputs but only 6 answers. The 60-day request window appeared in only 5 Staged Answer inputs, compared with every Raw input. Federal-agency content appeared in 11 Staged inputs and 6 answers; creditor-name/address content appeared in 9 inputs and 5 answers. This proves both selective-context coverage loss and interstage/final-answer loss.
- Final-answer completeness audit: Raw answers averaged `917` words; Staged answers averaged `617`, including one clean 87-word reranker output. Staged score and answer length were strongly associated in this small batch (`r=0.846`, or `0.634` after removing the 87-word outlier); this is descriptive, not causal proof. The repeated judge deductions match the concrete rules that were absent or dropped.
- Contract mismatch found: all 16 Staged Answer calls across the 15 trials exposed both `answer` and `memory_operations`, although the accepted answer-output decision says the final Answer schema exposes only `answer`. Fourteen runs returned no Answer-stage memory work; one run requested memory and then produced a longer final answer. The mismatch is real, but this batch does not show that it caused the broad score loss.

## Immediate Backlog

- [x] Select the first workflow shape: a simulated product-person question becomes a lawyer-facing issue and resolution analysis.
- [x] Select the specific product scenario, Regulation B question, and two initial CFPB sources.
- [x] Allow bounded discovery of additional authority when the supplied sources expose a material legal gap.
- [x] Select the provider strategy: reuse PlayMaker's existing provider adapters behind one shared AltBench workflow.
- [x] Select the search boundary: official-source discovery and retrieval must be shared across providers rather than supplied by a provider-native search tool.
- [x] Require provider, model, and supported effort selection in the first demo, with every PlayMaker provider available for testing.
- [x] Replace the broken OpenCode Zen preset with `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, while retaining model and effort selection for every run.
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
- [x] Select user-supplied URLs plus ordinary page fetching as the primary research path, with `official_federal` as the only default discovery transport and no broad-search fallback.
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

- Retrieval-reliability planning preflight confirms that `div#content__main` contains the CFPB regulation body after a large main-page sidebar; the current visible-text parser flattens both. The current semantic plugin takes about 30 seconds for 64–84 chunks but about 15 seconds for 32 chunks; its present global cap can starve later sources, so the plan requires round-robin source coverage. Playwright page navigation to Brave receives a CAPTCHA, while Playwright's bounded request context returned server-rendered search HTML; the plan uses request-context retrieval plus local no-JavaScript parsing. Focused root tests report 10 passing, browser-search 5 passing, semantic-retrieval 3 passing, and the Vite build succeeds. Two initially attempted plugin test commands used the wrong working directory and collected root tests without root dependencies; the corrected plugin-local commands pass.

- Audit of the 15 individual plugin trials found that the score batch is not clean promotion or rejection evidence. Built-in `lexical_tools` performs exact contiguous-phrase search, while the model issued multi-term natural-language queries that returned no text; most direct reads began at offset `0` and returned CFPB navigation instead of authority located thousands of characters later. The plugin candidate generator also chose the earliest matching common term and supplied one `0:900` page-header chunk per source. Browser search returned zero usable hits in all seven plugin search operations across its three runs. Semantic retrieval timed out 11 times but returned useful regulation chunks on nine successful calls, explaining its unstable latency and one much stronger Staged result. The reranker received only two header candidates in 18 of 21 calls and therefore could not test reranking over useful evidence. Fourteen of 15 runs hit a stage bound or another traced failure; these trace events were omitted from the History-level diagnostics summary. All exact Raw and Staged answers were present in judge inputs, blinded order varied 9/6, and the official CFPB text supports the judge's main repeated findings. Existing same-model, same-URL `full_context` first-fetchable runs averaged `86.68` Staged, versus `60.75` for this broken lexical control. Do not use the 15-run batch to write off the plugins or staged architecture.

- Research-selection comparison on 2026-08-14: new sequential `first_fetchable` runs `2397b293674c4ef68aeb56bda6ac89b4`, `e89763d4822e43e688d9cdcd14df83a4`, and `5f91b64efbe44011a6920022f1dc9a2d` held the model, prompt hashes, two starting URLs, full-context Memory, official-federal transport, and carried stage notes equal to recent `model_selected` runs `31ba4cc568d2453396ac7f70446a6b4b`, `0f2cab120cf74dcd916a840fd4dcf7f8`, and `b49428f246884a3cb881b8ab2d158e47`. `first_fetchable` averaged Raw/Staged `87.42/86.68` (delta `-0.73`); `model_selected` averaged `91.10/88.32` (delta `-2.78`). The 3.68-point Raw batch shift prevents a clean absolute-score conclusion. Two model-selected resource records contain zeros, and first-fetchable run `2397b293...` reports a 515,076-token Staged outlier, so resource evidence is incomplete.

- The readable Run History comparison passed fail-then-pass and full verification: two expected group-identity `KeyError` failures preceded 9 passing history tests; the full repository reports 57 passing Python tests, successful Python compilation, a successful Vite production build, and clean whitespace validation. Browser acceptance showed newest-first readable summaries, `46b7655fbdeb` versus `519cfb4e5552` as exactly `Carry stage notes: Off → On`, a four-variable warning for a materially different pair, historical **Unknown** values, a disabled third selector, working clear/deselect controls, a visible 3px keyboard focus outline, narrow-table overflow of 1292px inside 561px with `overflow-x: auto`, and no console warnings or errors. All 78 files across the five run directories behind the known pair retained identical SHA-256 hashes.

- Planning preflight for the readable Run History comparison reports 10 passing focused Python tests, a successful Vite production build, and clean whitespace validation. Existing history projects 61 observations into 41 setup groups. Setup `46b7655fbdeb` and setup `519cfb4e5552` share the question, model, local sources, full-context Memory, disabled research, prompts, stages, and plugins; their readable difference is `stage_notes.carry` false versus true, while their derived Harness hashes also differ.

- The Run History fail-first test failed because `altbench.history` did not exist, then 9 projection regressions passed. The combined history, demo-flow, and provenance set reports 12 passing tests. The browser data contracts and full Run History page each pass the Vite production build. The API lifecycle test proves two observations for one run, grouped averages, reversible exclusion, retained notes, revision capture, and parsed UTF-8 CSV.

- Full Run History verification reports 57 passing Python tests, successful Python compilation, a successful Vite production build, and clean whitespace validation. After a backend/frontend restart, existing artifacts reconstructed the known setup at Raw `91.42`, Staged `92.87`, difference `+1.45`; all seven sorts worked in both directions; expanded details contained configuration, UTC timestamps, profiles, rationales, resources, findings, comparison, diagnostics, and annotations; exclusion changed included-only values and default CSV; restore returned the original values and retained the note; CSV parsed as UTF-8; all five recorded run-artifact hashes remained unchanged; public history and CSV omitted full prompt, source, answer, raw-output, and judge-input content; and the browser console was clean.

- The answer-output-integrity checkpoint passed fail-then-pass protocol proof, 35 focused tests, 48 full Python tests, Python compilation, the Vite production build, and `git diff --check`. Sequential browser runs `ddebedcac7504bd3be6c6b6ee78a44e1` (carried) and `f2612d8ddfb9487598e8c49aa1a1c030` (withheld) used the required local sources, full-context Memory, disabled research, and `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`; both arms answered, final schemas omitted notes, intermediate schemas retained notes, exact call output and finish reasons were present, the frozen labels differed, and the browser console was clean.

- The answer-output-integrity planning preflight passes with 31 focused tests, 44 total tests, and a successful Vite production build. Historical trace reproduction reports Staged final `answer`/hidden-`notes` character pairs of `5544/770`, `562/3334`, and `620/2254`; both arms' frozen Answer schemas require `["answer", "notes"]`, and neither arm's `model_call` event preserves `raw_output`.
- Matched run scores were Raw/Staged `87.75/92.25` (`0a1f11b725c24621b601771e4550c00d`), `41.75/31.3` (`b931ded9181b410a95a9b88268bb6f95`), and `91.9/46.1` (`1cd1399ced6c4d348c65712d74e3f5f9`). In the two low Staged runs, the hidden final notes contain much of the material the judge reported absent from the visible response. Those scores are contaminated by final-output routing and cannot establish model or notes quality.
- `answer-output-integrity.handoff-plan.md`, `answer-output-integrity.handoff-progress.md`, and `answer-output-integrity.handoff-prompt.md` separate the mechanics fix from the experiment: final Answer becomes answer-only; intermediate notes remain; `carry_stage_notes` freezes and displays whether later calls receive them; exact model output, finish reason, and reported usage become traceable; and a later three-pair carried-versus-withheld comparison is preregistered.
- Strict browser run `263094fef1cf49f7935a8ab09be5d5d3` used only `samples/regulation-b-1002-2.txt` and `samples/regulation-b-1002-9.txt`, `full_context`, `research.transports = []`, and `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`. Both answer artifacts are non-empty; the frozen source kinds and empty transport checks returned `true`; every staged `memory_prepared.available_operations` check returned `true` for empty tuples; the model-schema memory-field check returned `false`; memory operation/error/rejection count was `0`; and Staged diagnostics were `[]`.
- The capability correction passed its fail-then-pass proof: the new unavailable-capability regression first failed because `_stage_schema()` rejected `memory_operations_enabled`, then all 14 stage-protocol tests passed after implementation. The assembled full-context regression and lexical fixtures pass in the 29-test focused set. Full verification reports 44 passing Python tests, successful `compileall`, a successful Vite production build, and clean `git diff --check`; browser acceptance also passes.
- Implementation preflight on 2026-08-13 passed with 27 focused tests and 42 total tests, plus a successful Vite production build. The preserved run `f3ecd0bc5f754552b4b720639b0689cd` still contains exactly five `memory_operation_error` events. Inspection confirmed the handoff's verified context: empty operations for Raw/`full_context`, list/search/read for lexical Memory, plugin preservation of the base capability tuple, and unconditional exposure localized to `src/altbench/stages.py`.
- The approved handoff in `full-context-capability-fix.handoff-plan.md`, `full-context-capability-fix.handoff-progress.md`, and `full-context-capability-fix.handoff-prompt.md` scopes the correction to `src/altbench/stages.py`, `tests/test_stage_protocol.py`, and `tests/test_research_selection.py`. It reuses `MemoryView.available_operations`, requires fail-then-pass protocol and assembled regressions, and ends with a strict local-file-only full-context browser run whose model schemas omit `memory_operations` and whose Staged diagnostics are empty. Preflight commands currently pass with 27 focused tests, 42 total tests, and a successful frontend production build.
- Full-context runs `5f20491f44164ac091178f3ee5d84ce7` and `f3ecd0bc5f754552b4b720639b0689cd` each prepared both complete starting sources with `available_operations = []`, yet every Staged model schema still required `memory_operations` and every request included the canonical list/search/read example. Both runs recorded five `ValueError: full_context does not expose memory operations` diagnostics; they still produced answers, but required four and six Staged calls respectively. This is a verified shared capability-contract bug, so neither run is a clean full-context quality measurement. Their frozen sources were the two CFPB URLs, not the local sample files.
- Three matched strict file-only lexical runs used only `samples/regulation-b-1002-2.txt` and `samples/regulation-b-1002-9.txt`, with `search_transports = []`, `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, and the same benchmark question. Judged aggregate scores were Raw/Staged `90.95/59.75` (`81922a8945384eb395ff2c5af8480307`), `90.0/86.85` (`35a87ea2efeb469abd841b0c997c69b8`), and `93.35/69.2` (`ff26e238ea584a94be8a9bea56d93cf5`), averaging `91.43/71.93`. Raw won all three and remained stable; Staged ranged from `59.75` to `86.85`, showing that cleaned local text alone does not make the current model-operated lexical workflow reliable.
- Literal browser run `c8c271eff8e54a65bf91bc9227a4c44e` used `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, `lexical_tools`, and the frozen `first_fetchable` control after the final restart. Raw answered in one call; Staged answered in five calls over 40.2 seconds: one Analyze, three Research, and one Answer. All four search attempts occurred in Research, no fetch was rejected, the three-call Research bound was traced, both answers rendered, and the browser console had no warnings or errors.
- The first restarted proof `3a2f432698b94e0a89b5aa3776dffa8b` confirmed that Analyze no longer searched and no policy fetch was rejected, but exposed changing memory reads that reached 11 Analyze calls before operator cancellation. That preserved failure justified `max_iterations_per_stage = 3`; it was not treated as completion evidence.
- Final repository verification after both corrections reports 42 passing Python tests, successful Python compilation and frontend production build, and clean whitespace validation. Focused regressions prove capability-specific schemas, Research-only external discovery, no false progress from unfetched catalogs, and bounded changing memory work.
- Combined literal browser run `fd84f1b1262e4ecb977b49126e8db6af` used `chatgpt / gpt-5.4-mini / low` with browser search, semantic retrieval, cross-encoder reranking, refinement draft/critique, and document ingestion all resolved in one immutable run. Raw and Staged both answered; the trace contains five frozen manifests, nine successful retrieval/reranking operations, five Staged model stages, and complete answer artifacts.
- Final built-in-control browser run `7873aaaf046044e29e2c6ff17f4da2fa` ran after the last host/UI corrections with `chatgpt / gpt-5.4-mini / low`; Raw and Staged both answered and the append-only trace contains 31 events. Repository verification reports 14 passing Python tests, a successful production frontend build, passing whitespace checks, and isolated plugin results of 5 browser-search, 3 semantic, 5 reranker, 9 document-ingestion, and 5 refinement tests.
- Frozen replay matrix `20260813T201539Z-c0ddfcd5` replayed five preserved FCRA queries through the built-in official-federal control without candidate or judge calls; three queries produced directly fetchable authority, two were honest empty results, 13 external calls took about 8.0 seconds, and reported cash cost was $0.
- Running-app fixture run `fc07ddd8b97d45969e7bddf5a5a492dc` proved config-only prompt-plugin activation after host startup. Focused host regressions cover malformed siblings, readiness and compatibility rejection, crash/timeout/output bounds, blocked request delivery, same-run plugin-file immutability, consecutive disk config refresh, and reranker subset/provenance enforcement.
- All five candidate plugins are prepared and marked ready in their isolated directories: `browser-search`, `semantic-retrieval`, `cross-encoder-reranker`, `refinement`, and `document-ingestion`. Their focused suites pass independently; PDF/DOCX extraction and exact source provenance are verified without adding their dependencies to AltBench.
- The checked-in `config/harness.toml` is restored to the no-external-plugin baseline: built-in Analyze → Research → Answer, lexical Memory, official-federal discovery, and URL/text loaders. Candidates activate only through explicit TOML references on the next run.

- Browser run `beb51fcbe27840c38908bb21639c4db2` used the restored default `official_federal` configuration with the two supplied CFPB URLs. Raw and Staged both answered; Staged made six candidate calls, discovered and loaded CFPB Circular 2022-03 through `official_federal`, and preserved that source and its provenance in the trace.
- Browser run `28d3c402d2144286a3b7ed846beebea9` used the same supplied URLs with `search_transports = []`. Raw and Staged both answered, Staged completed in three calls, the frozen trace recorded an empty transport list, and no `search_attempt` or `research_unavailable` event occurred.
- The completed URL-first checkpoint passes `uv run pytest -q` (three tests), `npm --prefix web run build`, Python compilation, live `official_federal` search plus direct CFPB retrieval, browser console inspection, and `git diff --check`.
- The corrected frozen-query replay `20260813T174010Z-3687b586` preserved the first five unique queries from run `cd1c50bd70194f788ab69027b8542a76`; `official_federal` returned plausible Regulation B hits and directly fetched non-empty Federal Register text for four of five queries. The earlier replay exposed and preserved a CFPB navigation-link false positive before the parser was corrected.
- Fixture tests verify CFPB result-container parsing, Federal Register normalization to directly fetchable public text, replay query preservation, the sole official transport, valid empty configuration, and rejection of retired DDGS configuration without live network calls.
- The simulated all-fail regression makes each unique failure visible to Staged, skips an exact duplicate without another external call, stops after six distinct queries with one bound observation, reaches Answer, leaves Raw untouched, and excludes search observations from the judge input.
- Literal browser run `68f476b6bb00473dac4a1d247b259eef` used `chatgpt / gpt-5.6-terra / low`, two frozen CFPB sources, and `official_federal`. The FCRA follow-up produced six search attempts, three loaded discoveries, one `search_bound_reached` event, isolated answers, and a completed manual paired evaluation; Raw made no search calls.
- Live direct loading of CFPB § 1002.9 still returns 29,551 extracted characters with SHA-256 prefix `ca9bad859ebe`.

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

- Implemented and accepted the readable Run History comparison checkpoint: setup groups now carry safe question/model identity, appear newest-first with compact selected-value summaries, and support a read-only two-setup changed-field comparison with historical unknowns, explained Harness-hash suppression, and a multi-variable warning. Full automated verification and existing-artifact browser acceptance pass.

- Created the approved answer-output-integrity and stage-note-ablation handoff. It preserves Analyze/Research notes, removes only the hidden final Answer notes channel, adds a default-preserving run-frozen note-handoff switch, makes the condition visible, restores exact Raw/Staged output and finish metadata in the trace, and preregisters the later quality comparison. Application implementation remains reserved for the separate Sol Medium task.
- Made `PromptStage` derive memory-operation exposure from `MemoryView.available_operations`: unavailable calls omit the schema field and canonical request example and ignore forbidden provider output, while lexical/plugin-capable calls retain constrained parsing and visible malformed-work diagnostics. Focused, full-suite, and strict local-file-only browser acceptance now pass.
- Corrected the live search-policy collision: `StageContext` now gives each call only the schema fields its stage and frozen selection policy permit; Analyze and Answer cannot request external search, `first_fetchable` cannot select result IDs, and `model_selected` retains bounded current-turn selection only in Research.
- Corrected loop accounting and bounds: a result catalog counts as progress only when the active policy can use it, changing memory work cannot keep a stage alive beyond three calls, and the cap is validated, frozen in the starting snapshot, traced, documented, and regression-tested.
- Implemented the experiment-reliability checkpoint through its parallel handoff: exact typed memory/fetch protocol with visible hostile-output rejection, explicit `first_fetchable` and `model_selected` conditions, stable current-turn result IDs, common bounded fetching, URL/final-URL/content dedupe, progress-aware loop termination, latest per-stage notes, host observations, pending-answer preservation, and frozen run identity in API/UI.
- Sol High review found and the original owners corrected timeout loss of pending answers, repeated-memory false progress, model-selected fetch-cap bypass, hidden token-based result suppression, and malformed outer-field diagnostics. Coordinator integration retained `first_fetchable` as the starter control, added the explicit two-iteration no-progress bound, updated documentation and demo assertions, and observed 39 passing Python tests.
- Repository verification passed Python compilation, the frontend production build, and whitespace validation. Literal browser run `bd29b939a9fc49d6bf00318cc79b7ed9` displayed the frozen `model_selected` condition and completed paired evaluation (Raw 90.8, Staged 95.5). Run `bfe14b5a30eb4cdaa060271f7831c84b` then proved current-turn search IDs, model selection before fetch, loaded-source provenance, duplicate and rejected fetch visibility, two stage-local no-progress stops, one-call Raw isolation, and two preserved final answers; the checked-in Harness remained `first_fetchable`.
- Created the approved experiment-reliability plan and resumable paste-ready handoff. It freezes the exact memory-operation protocol, keeps `first_fetchable` as the control, adds `model_selected` as a disabled-by-default selection experiment, separates discovery/selection/fetch trace events, bounds no-progress repetition, replaces same-stage notes, preserves usable answers, and displays frozen run identity. Implementation is reserved for the separate handoff task.
- The user authorized the URL-first checkpoint: the default automated discovery path is now only `official_federal`, `search_transports = []` is a valid strict URL-only mode, and DDGS/Serper have been removed from active code, configuration, credentials, dependencies, and tests while the narrow transport seam remains.
- Completed three independent `gpt-5.6-sol / high` read-only web investigations of DDGS, free search alternatives, and minimal integration architecture; coordinator probes verified the repository behavior and current network failure.
- Implemented `SEARCH_RELIABILITY_PLAN.md`: validated/frozen transport order and bounds, disabled `official_federal` and `serper` candidates, explicit DDGS baseline, fetch-backed fallback, model-visible outcomes, duplicate suppression, the six-query bound, isolated tracing, and non-UI frozen-query replay.
- Recorded the user's approval of `RAPID_EXPERIMENTATION_PLAN.md` and authorization to create and push the initial verified baseline. The user will execute the approved implementation in a different task.
- Revised `RAPID_EXPERIMENTATION_PLAN.md` and `AGENTS.md` around a precise config-only activation guarantee: after one plugin-host update/restart, the running app rescans fixed local manifests and TOML at each new run; prepared ready plugins need no host rebuild, restart, frontend change, or central registry edit. The plan now completes the host before dispatching parallel plugin workers and makes each verified plugin immediately usable.
- Revised `AGENTS.md` at the user's direction to make rapid parallel experimentation, known-unknown probes, compatible component composition, frozen replay, and evidence-gated promotion stable repository rules. Superseded the prior requirement that semantic retrieval, document ingestion, and every other candidate wait for a demonstrated failure or immediate workflow need.
- Added the proposed `RAPID_EXPERIMENTATION_PLAN.md`: one stable app plus a frozen-run replay lane, typed compatible component slots, five disabled-by-default candidate components, dependency-safe execution waves, and explicit promotion rules. No application implementation or Git publication has begun.
- Recorded the user's explicit 2026-08-13 implementation authorization in this file and changed `IMPLEMENTATION_PLAN.md` from proposed to approved before application edits.
- Completed Wave 0 contract freeze: created the Python/Vite manifests, dependency locks, package skeleton, shared Python contracts, and fixed frontend API types; `uv sync --extra dev` and `npm install` completed successfully.
- The original first-demo implementation waves are complete: URL loading enforces public-address redirects and UTF-8; lexical results propagate to later stages; per-call resources are traced; and live Raw/Staged runs use independent concurrent provider clients.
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

- No current blocker.

## Open Questions

- Whether the nine reviewed-in-structure but lawyer-unreviewed Librarian issue
  cards recover the expected authority for ordinary paraphrases without a
  semantic index. Add precomputed semantic search only after frozen paraphrase
  probes show a miss.
- Whether Librarian improves correct-authority recall or answer quality enough
  to justify catalog maintenance. Technical readiness does not answer this;
  frozen replay and lawyer review remain the promotion gate.
- Whether carrying intermediate Analyze/Research notes into later Staged calls improves lawyer-reviewed quality enough to justify the added active-context tokens. The implementation smoke runs cannot answer this; use the preregistered three-pair comparison after acceptance.
- Whether `model_selected` improves source usefulness enough to justify its extra turn remains unresolved. The current three-versus-three automated comparison favors `first_fetchable` on Staged-minus-Raw delta but favors `model_selected` on absolute Staged mean; Raw batch movement, incomplete resource records, and one token outlier require lawyer review and diagnosis before promotion.
- Which smallest repair should be tested first: clean CFPB body extraction, token-based lexical passage search, or both. The cause of the `60.75` Staged mean is now identified; the apparent absence of diagnostics was a History projection gap, not an absence of trace failures.

## Parked Experiments

- An all-pairs setup matrix, saved comparisons, and named experiment labels remain parked. Add one only if repeated use shows that selecting two setup groups and retaining operator notes are insufficient.

- Run History charts, statistical claims, arbitrary grouping, saved filters, a database, a background indexer, automatic winner selection, and permanent deletion remain parked. Add one only after observed ledger use shows that CSV analysis and reversible annotations are insufficient.

- Disabling note generation entirely remains parked. The first notes ablation holds generation and trace visibility constant and varies only whether intermediate notes enter later context, which isolates the mechanism implicated by the current harness.
- Temperature, seed, maximum-output-token, and other sampling controls remain a separate provider-variance experiment. Revisit them only after the answer-channel repair and note-handoff comparison are clean.
- Critique/refinement, browser search, semantic retrieval, cross-encoder reranking, and PDF/Word ingestion now exist as ready experimental plugins. They remain disabled by default and unpromoted pending replay and lawyer review. OCR and image-only document understanding remain parked.
- Add organization-specific output templates only after lawyer feedback identifies a recurring presentation need; keep those templates in editable prompt Markdown.
- Broader per-run cost and duration budgets remain parked. The observed 11-call Analyze loop justified the implemented three-call per-stage bound; preserve the six-query search bound, operator cancel, and coarse emergency timeout as separate protections.
- OCR and image-based parsing remain parked until an actual selected source cannot be extracted as ordinary PDF or Word text.
- Broad general-web search remains parked. Revisit it only if URL selection plus `official_federal` misses material authority often enough to justify another free or already-credited candidate probe.

## Exit Conditions

- [x] A minimal two-setup comparison plan names the readable fields, derived-hash rule, historical unknown behavior, exact files, fail-first check, full verification, and literal browser acceptance.
- [x] A resumable Sol Medium implementation prompt and progress file are ready.
- [x] The operator starts the implementation prompt and records explicit checkpoint authorization.
- [x] Two selected setup groups show only independent changed variables, including the known carried-versus-withheld one-variable pair.
- [x] A multi-variable selection warns that the comparison is not a clean one-variable experiment.

- [x] One user, one legal task, and one observable payoff are named.
- [x] A literal end-to-end demo script and small lawyer-scored rubric are proposed.
- [x] Required-now, lightweight-now, deferred, and unnecessary scope are separated.
- [x] The first implementation checkpoint names exact files and a direct behavioral verification.
- [x] State files reflect the proposed hypothesis and next action.
- [x] The user approves the implementation plan.
- [x] The literal Regulation B browser demo, paired evaluation, follow-up deltas, Clear behavior, and append-only trace are verified.
- [x] A plugin-host-first rapid-experimentation checkpoint is proposed with literal hot-discovery, immediate config activation, independently releasable parallel plugins, and explicit exclusions.
- [x] The user approves the proposed checkpoint, initial baseline commit/push, and parallel execution.
- [x] Multiple Sol-high web reviews and coordinator probes identify the current DDGS failure mode and compare free alternatives.
- [x] A bounded search-reliability plan names exact candidates, files, replay proof, failure behavior, and promotion/stopping rules.
- [x] The user explicitly approves the search-reliability implementation checkpoint.
- [x] Frozen replay, explicit multi-transport configuration, first candidates, full checks, and the literal browser run are verified.
- [x] URL-first operation, the sole `official_federal` default, and strict `search_transports = []` operation are implemented and verified in literal browser runs.
- [x] The narrow local plugin host hot-discovers and freezes ready prompt/command plugins per run without a central registry, rebuild, or restart.
- [x] Browser search, semantic retrieval, cross-encoder reranking, refinement, and document ingestion pass isolated contract checks and a compatible combined run.
- [x] The starter configuration is restored to built-ins only; all five candidates remain experimental and disabled by default.
- [x] Stage schemas expose external search only to Research and result-ID selection only to `model_selected`; the live `first_fetchable` trace contains no policy rejection.
- [x] No-progress accounting and the frozen three-call per-stage bound prevent duplicate or changing tool work from keeping a stage alive indefinitely.
- [x] The full-context capability defect has a user-approved, Sol Medium-ready handoff with exact write scope, fail-then-pass regressions, repository checks, and a strict local-file-only browser acceptance gate.
- [x] The hidden final-notes defect and intermediate-note mechanism have a user-approved Sol Medium handoff with exact output-integrity repairs, a visible run-frozen ablation, fail-first tests, sequential browser proof, and a preregistered quality experiment.
- [x] The answer-output-integrity and stage-note-handoff checkpoint is implemented and accepted in both sequential browser conditions.
- [x] The Run History checkpoint has a minimal build plan, resumable progress file, and paste-ready Sol Medium prompt covering artifact-derived grouping, sorting, UTC timestamps, reversible exclusion, commentary, CSV export, and application revision.
- [x] Run History passes full automated verification and literal browser acceptance against existing artifacts, including the known three-run group values and artifact hash preservation.

## Next Resume Action

Start a fresh Sol Medium Codex task in this repository and paste
`librarian.handoff-prompt.md`. Let that coordinator execute the approved waves to
completion. Do not implement Librarian from this planning task or enable it in
the checked-in Harness.
