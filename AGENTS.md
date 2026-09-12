# AltBench Repository Instructions

## Mission

- Build the smallest legal assistant that can perform real product-counsel work well enough to test with a lawyer.
- AltBench tests a different hypothesis from DeepBench: a small, deliberate scaffold may make even a weak model useful for legal work without a deterministic legal compiler or exhaustive correctness machinery.
- Optimize first for the configuration that produces the best legal answer
  across the weighted quality dimensions and required-item review. Measure
  engineering effort, runtime, model usage, user effort, and wall-clock
  learning time separately. Do not trade legal quality against those resource
  measures until a decision defines the resource metric, the quality metric,
  and the rule that relates them.
- Treat provider and model diversity as an experiment variable. Compare models through the same AltBench workflow and shared source context so provider-specific tools do not confound the baseline.
- Treat the harness as the primary experimental object. Hold model, effort,
  task, and evidence constant when measuring whether a harness mechanism
  improves legal work. Report resource differences separately.
- Require every harness mechanism to earn continued use through legal-quality
  evidence, but do not require an observed failure before building a bounded
  candidate. A candidate may address either an observed weakness or a named,
  high-likelihood known unknown. Keep it switchable and disabled by default,
  compare it against the same frozen baseline, and report its quality, call,
  token, latency, monetary cost, dependency, and maintenance delta separately.
  Prefer a prompt, configuration, context, or direct-tool experiment before
  adding a service or broad architectural layer; park or remove mechanisms
  that do not improve the target quality profile or serve a supported model-
  or matter-specific need.

## Rapid Experimentation

- Use `.agents/skills/run-altbench-experiment/` for each new AltBench
  experiment design, run, analysis, replication, or promotion review. Preserve
  the standard origin, protocol, source-coverage, freeze, run-log, analysis,
  manual-review, and results artifact roles. Do not rewrite older experiment
  folders only to match the current standard.

- Treat learning throughput as a primary product constraint. Continue testing the stable application while likely candidate components are developed and evaluated in parallel; do not force product testing and component discovery into a serial sequence.
- Use two evidence classes to start an experiment: an observed weakness or a named known unknown that is sufficiently likely, expensive, or slow to investigate later. Record the hypothesis, expected payoff, bounded implementation, verification method, and stopping or promotion rule before implementation.
- Build the smallest independently runnable probe that can answer the component's hypothesis. A speculative candidate may be ready for replay and integration without being production-complete, default-enabled, or represented in the main UI.
- Reuse frozen matters and a fast non-UI replay path so candidates and combinations can be compared without repeating the full browser workflow. Preserve the ordinary end-to-end browser demo as the integration proof.
- Make compatible components explicitly composable through typed capability slots and TOML. Permit any compatible subset, including all compatible candidates together; reject contradictory selections plainly rather than guessing precedence.
- Keep candidates in the same repository. After the first verified baseline, an approved checkpoint may add one narrow repo-local plugin host when it directly reduces time-to-test for multiple named parallel candidates. The host may discover versioned manifests only from the repository's fixed `plugins/` directory, rescan them at each new run, and activate compatible plugin IDs through TOML. Do not add remote installation, marketplace behavior, arbitrary filesystem discovery, arbitrary workflow graphs, or a generalized extension platform.
- Allow parallel development only behind stable contracts and disjoint ownership. Preserve a stable runnable baseline, keep candidates disabled by default, and integrate through an approved checkpoint rather than allowing background work to mutate active benchmark runs.
- Once the plugin host is verified, a plugin worker must own only its plugin directory and must not change the host, shared contracts, root manifests, or frontend. A plugin becomes available for experimental use as soon as its focused contract test passes, its dependency environment is prepared, and its manifest is marked ready; it need not wait for sibling plugins or final combined review.
- Quality selection is evidence-gated even when construction is not. First
  identify the observed quality leader from absolute aggregate score, the full
  dimension profile, required-item results, and consistency across the target
  matters and models. Keep that finding separate from later application-
  default decisions. Runtime, tokens, monetary cost, dependency, complexity,
  maintenance, and artifact-development effort remain reported facts; they do
  not discount or veto the quality leader unless a predeclared decision rule
  gives those measures valid weight.
- Do not require every candidate to remain permanently in the application. Parking or deleting an unsuccessful probe is a successful experimental outcome when its trace and conclusion are preserved.

## Current Product Boundary

- Start with one observable end-to-end legal workflow and one user.
- Design the first benchmark's work product for in-house product counsel advising a U.S. consumer-lending product team.
- Use chat as the first demo's primary interaction and output surface. Do not impose a fixed memo, section order, or organization-specific work-product template in code.
- Let the model produce the chat response under the active configurable prompt. Defer organization-specific output templating until lawyer feedback justifies it, then express it in prompt configuration.
- Show the first condition's candidate response directly, without a second model call or formatter rewriting it. Test refinement and format-rewrite passes later as separately identified ablations with their added cost recorded.
- After any response, allow the user to send ordinary follow-up chat messages such as requests to reformat, shorten, clarify, or expand. Treat each as a visible user-directed turn, not an automatic post-processing step, and log its complete input, context, output, and cost.
- In the first parallel comparison, broadcast each follow-up message verbatim to both Raw and Staged at the same time. Append it independently to each isolated history; do not add per-panel routing controls until an observed workflow requires them.
- Preserve each arm's treatment on follow-ups: Raw makes one model-only call from its existing isolated history and sources; Staged may make additional candidate-model and research/tool calls, load new sources, and decide when to answer.
- Preserve a quality score for the initial response and independently score each evaluated follow-up response. Display the per-dimension and weighted-score delta from the preceding evaluated response, plus the follow-up's incremental calls, latency, tokens, and cost.
- Never invoke the Sol judge automatically for a chat response. Evaluation begins only when the user clicks **Evaluate**, which freezes and scores the currently selected response.
- Treat **Evaluate** as one paired action for the current completed turn: freeze both Raw and Staged responses, blind their identities, judge both, and reveal their profiles and comparison together. Do not require separate per-panel evaluation clicks.
- An arm fails only when it produces no final answer. Tool, search, source-load, retry, or research-cancellation events remain visible diagnostics but do not make the arm fail if the model ultimately returns an answer. If only one arm produces a final answer, allow **Evaluate** to score it; never invent an answer or convert no-answer failure into a legal-quality score.
- Preserve usable model output over wrapper compliance. If a provider returns non-empty candidate text, persist and display it even when schema parsing, tool-call decoding, citation formatting, or another wrapper expectation fails. Record the failure; do not reclassify usable text as “no answer.”
- Degrade gracefully toward an answer. A failed Analyze, Research, search, fetch, Memory, or trace operation may reduce available context, but it must not prevent a best-effort Answer attempt. Only the absence of any non-empty final output is an arm-level failure.
- Keep provider, model, effort, and frozen prompt configuration stable within a benchmark conversation unless the user explicitly starts a new run.
- Prefer a conversational workflow that asks one material question at a time and supplies only the context needed for the current step.
- Treat clarification as optional assistance, not a completeness gate. Ask one question only when its answer could materially change the legal analysis or product recommendation; otherwise answer using clearly stated assumptions. Do not front-load a questionnaire or withhold an answer merely because additional facts would be helpful.
- Do not adopt DeepBench's deterministic legal compiler, legal-rule IR, exhaustive support-closure system, generalized workflow engine, multi-agent review system, provider marketplace, or production governance as AltBench's product architecture merely to enable experimentation. An explicitly approved checkpoint may build a bounded, independently measurable probe of a named known unknown, but it must remain removable and may not silently become the baseline. A thin provider selector for experiments is not a provider marketplace.
- A small retrieval index or source graph is a candidate implementation detail, not an assumed foundation. It may be prototyped after the first baseline as a named, disabled experiment without waiting for a lexical failure; adopt or default-enable it only after comparative evidence justifies it.
- Honest source attribution, visible uncertainty, and human review are safety requirements; simplicity does not authorize fabricated support or autonomous consequential legal action.

## Technical Baseline

- The first implementation is a local web app started from the terminal and opened in the user's browser. Use a small FastAPI/Uvicorn JSON backend bound only to loopback; defer native desktop packaging, deployment, hosting, and remote-user infrastructure. The model boundary will reuse PlayMaker's existing `ModelProvider.structured(messages, schema)` contract and provider adapters rather than recreate them.
- Use React, TypeScript, and Vite for the local browser interface, following DeepBench's proven web stack without adopting its Tauri/native layer. Keep the frontend limited to the approved demo rather than copying DeepBench's application structure wholesale.
- Treat rearrangeable composition as a primary architecture constraint. Candidate stages must be small units with narrow input/output contracts so a stage can be added, removed, replaced, or reordered without changing provider adapters, chat transport, run logging, or evaluation. The first demo uses explicit ordered configuration over ordinary functions. A later approved rapid-experimentation checkpoint may add the narrow repo-local manifest discovery described above; do not generalize it into arbitrary branching or a workflow engine.
- Distinguish ordered flow stages from replaceable supporting modules. The first Staged flow is Analyze → Research → Answer. Memory/Context is a supporting module used to assemble input for each stage; it is not part of the ordered flow and must remain separate from Research and from the lossless append-only trace.
- Implement the first Memory/Context strategy as “small desk, complete filing cabinet”: keep full-fidelity sources and history externally accessible, give Staged a compact source index plus narrow list/search/read operations, and bring only model-requested slices into active context. Do not add automatic summarization, embeddings, a vector database, or model-generated Python execution.
- Treat the Memory/Context strategy as a primary experimental seam rather than hardcoding one retrieval policy. Select it in TOML behind one narrow contract over the same full-fidelity store; freeze and log its identity, settings, operations, returned slices, tokens, latency, and cost so memory approaches can be swapped without changing flow stages or providers.
- Ship exactly two first-demo Memory strategies: `full_context`, which sends all successfully loaded source text to each Staged call, and `lexical_tools`, which keeps complete material external and exposes bounded list/search/read operations. After that baseline is frozen, semantic/vector, reranking, graph, or other Memory candidates may be prepared in the rapid-experimentation lane as disabled, independently measurable alternatives or compatible pipeline components; promotion does not require waiting for a recorded lexical miss, but does require comparative evidence.
- Keep stage ordering in a simple text configuration file rather than building first-demo drag-and-drop or stage-order controls. Edit that file through the same lightweight built-in text-editor component used for Markdown prompts, exposed as a separate Harness tab with format-appropriate validation.
- Use TOML for the harness configuration and keep candidate/judge prompts in Markdown. The Harness tab must ship with a small valid starter file and show validation errors in plain language; the operator is not expected to know TOML before using AltBench.
- Provide one `altbench` development command that starts the loopback Python backend and Vite frontend and opens the browser. Keep the underlying processes independently runnable for testing and debugging.
- The first demo must let the operator explicitly choose an available provider, model, and supported reasoning-effort level. Use `default` when a provider/model exposes no effort control; never silently pretend an effort setting was applied.
- The default candidate is `chatgpt / gpt-5.6-luna / medium`, but each
  selector remains operator-controlled. Use `antigravity /
  gemini-3.7-flash-medium / medium` as the preferred second candidate only
  when an experiment expressly includes a model-comparison lane. DeepSeek is
  not the default. Do not use OpenCode Zen unless the user explicitly restores
  it after its credential is repaired.
- Do not add hidden intelligence. Every candidate reasoning call uses the provider, model, and effort selected for that run unless a different helper is explicitly configured as a visible ablation. Never silently route to, fall back to, ensemble with, or call a stronger model; log every model call. The judge remains isolated and may not assist either candidate.
- Controlled ablation arms may run concurrently, but each must receive the same immutable starting snapshot and use an isolated history. Record any evidence a harness arm discovers after the start as part of that arm's behavior.
- Give Raw and Staged the same frozen core legal-assistant instructions for the answer they show the user. Raw invokes that core prompt once; Staged may run additional configured stage prompts and research before invoking the same core answer instructions with its independently accumulated context.
- Present the raw and staged arms simultaneously as two labeled chat panels in the first demo. Keep their messages, tool activity, discoveries, and follow-up histories isolated even though they begin from the same frozen snapshot.
- The staged arm may use multiple candidate-model and research/tool turns before its final response and initially decides for itself when it has enough evidence. Log the full loop; retain operator cancellation and a coarse emergency timeout, but do not impose or tune a normal call budget until observed runs show a need.
- Automated evaluation runs only after candidate outputs are frozen. The judge may research independently, but its prompt, web results, rubric, and conclusions must not enter either candidate history. Keep automated judging separate from the user's human legal evaluation.
- Evaluation must never mutate the experiment. Judge findings and traces may not automatically rewrite answers, alter prompts or TOML, change Memory behavior, trigger repair calls, or enter candidate history. Any refinement is an explicit user turn or a separately configured and measured new run.
- Blind the automated judge to arm identity: randomize candidate order, use neutral labels, strip provider/harness metadata, score each candidate before comparison, and reveal the mapping only after the judgment is frozen.
- Evaluate legal work across multiple named dimensions. Do not convert any single mistake into an automatic overall failure; record material errors explicitly and reflect them in the relevant dimension scores.
- Use these initial aggregate quality weights while always displaying the full dimension profile and supporting findings: legal accuracy 30%; material issue coverage 25%; practical usefulness/actionability 20%; source support/traceability 15%; communication quality 10%.
- Score coverage separately from accuracy: accuracy asks whether stated legal propositions are correct; coverage asks whether the answer surfaced every material issue needed for the lawyer's review.
- Score practical usefulness/actionability by whether the answer translates analysis into concrete product, notice, and lawyer follow-up steps rather than stopping at abstract legal conclusions.
- Score source support/traceability by whether cited authority supports the associated claims and lets a lawyer verify them efficiently.
- Score communication quality by clarity, prioritization, concision, and calibrated expression of uncertainty.
- Keep runtime efficiency outside the legal-quality aggregate. Report calls, tokens, latency, and cost alongside the quality profile and aggregate.
- Keep legal reasoning policy prompt-driven and configurable. Prompts—not hardcoded legal checks—should state how the candidate spots issues, researches, uses sources, communicates uncertainty, structures work product, and how the judge applies the rubric.
- Keep infrastructure separate from legal policy. Provider, search, fetch/eCFR, source, and Memory modules supply capabilities, content, and provenance; they do not decide what law applies, whether research is sufficient, whether an answer is correct, or whether an answer may be shown. Legal behavior belongs in configurable prompts, and evaluation belongs to the judge and lawyer.
- Keep only execution mechanics in code: prompt loading and interpolation, stage sequencing, tool and budget boundaries, logging, isolation, and schema validation. Version or hash prompt templates and log the exact resolved prompt used by every call.
- Preserve every observable benchmark event in an append-only local trace, including inputs, assembled prompts, provider/model/effort settings, retrieval queries and results, tool calls, model outputs, timing, reported usage and cost, errors, randomization, and judgments. Reference large artifacts from the trace rather than requiring a monitoring service.
- Never log credentials, authorization headers, or other secrets. Redact sensitive configuration before persistence, and do not claim to record provider-internal reasoning that the provider does not expose.
- Prefer one host process, filesystem persistence, framework defaults, and direct function boundaries. Repo-local command plugins may run as child processes because process isolation is what lets independently completed plugins carry separate locked dependencies and become available without rebuilding or restarting the host. Keep their protocol local, bounded, versioned, cancellable, and fully traced; do not turn child processes into network services.
- Normally add an abstraction only after a second concrete implementation or use case makes the seam real. For an approved parallel-experiment checkpoint, a minimal typed composition seam may be created first when at least two named candidates will use it immediately and doing so reduces integration duplication; keep ownership explicit and omit dynamic discovery or unused extension points.
- Treat config-only activation precisely: after the plugin host is running and a plugin directory has been delivered, tested, dependency-prepared, and marked ready, enabling or disabling that plugin for the next run requires only a Harness TOML change. The host must rescan configuration and ready manifests at every new run. Adding the host itself still requires one application update and restart; adding a plugin may require its own dependency preparation but must not require recompiling, rebuilding, or restarting the main application.
- Main configuration may reference only discovered plugin IDs and settings; it may not contain shell commands or arbitrary paths. Validate plugin kind, protocol version, compatibility, settings, readiness, and capability slot before starting a run. Pass no credentials to a plugin unless an approved manifest declares the minimum required allowlisted names, and never log their values.
- Keep legal-source acquisition provider-neutral. Load only allowlisted credentials from PlayMaker's external `.env`; never copy, log, or commit secret values into AltBench.
- Start live research with a direct search client and ordinary HTTP page retrieval. Keep the search client behind one small replaceable contract, and add Playwright/browser automation only after a required search or page demonstrably cannot be handled directly.
- When the staged arm successfully loads a discovered source, add it to that arm's active context without an approval pause. Keep the operation deterministic enough to replay: require a recorded final URL, retrieval outcome, and non-empty text, and preserve the source's provenance and use in the trace.
- Let the user select the starting evidence sources for each run. Freeze the selected list and retrieved contents into the shared starting snapshot for both ablation arms; label any later staged-arm discoveries separately.
- Do not hardcode an official-source-only evidence policy. Preserve source identity and provenance so the model and judge can distinguish primary authority, secondary material, and model inference.
- Accept pasted web URLs and local UTF-8 plain-text or Markdown files (`.txt`, `.md`) as first-demo source inputs. After the first baseline, PDF, Word, OCR, or other document-input candidates may be built proactively as bounded, disabled experiments for likely legal workflows; add them to the supported/default product surface only after extraction and provenance behavior are verified and their value is reviewed.
- Open the first demo with the Regulation B benchmark question and two CFPB URLs prefilled as an editable starter. Allow editing the question, removing either source, adding other supported sources, and clearing the starter inputs; do not hardcode the benchmark into run execution.
- **Clear** resets only the question and selected sources. Preserve provider, model, effort, and candidate/judge prompt settings so starting a new matter does not silently change the experimental configuration.

## Engineering Standards

- Use the local Graphify index for repository orientation. At the start of a
  task, check `graphify-out/graph.json` and use Graphify's structural view to
  understand the relevant files, modules, and relationships before reading
  or changing code. If the index is missing, create it with
  `graphify extract . --code-only --no-cluster`.
- After each material repository action, refresh the local Graphify index with
  `GRAPHIFY_FORCE=1 graphify extract . --code-only --no-cluster`. If the action
  changes the repository structure, inspect the refreshed graph before
  continuing. Keep Graphify output local and ignored; do not treat the graph
  as legal evidence or as a substitute for reading the source files. The
  force rebuild is intentional here because this repository contains many
  non-source experiment artifacts that make Graphify's incremental `update`
  path retain an oversized graph.
- Keep changes scoped to the active goal in `current.md`.
- Build vertical slices from the user-visible payoff backward.
- Use simple data contracts at boundaries that already exist. A minimal new contract is allowed for a named set of approved parallel candidates when existing boundaries cannot express their composition cleanly; do not create broad speculative ports, schemas, or extension APIs.
- Store prompt templates as plain, version-controlled Markdown that can be edited directly. Do not add a prompt-management service or database.
- Include a built-in Markdown editor in the first demo for the candidate-stage and judge prompts. Keep it to direct load, edit, save, and run behavior; do not add publishing, collaboration, approval, or prompt-registry workflows.
- When a run starts, freeze the current Markdown templates and their resolved prompts into that run's immutable snapshot. Subsequent edits apply only to subsequent runs.
- Preserve source text and user-provided facts faithfully. Label model inference and uncertainty plainly.
- Keep the lossless diagnostic trace separate from the selectively assembled context sent to a model call.
- Add proportionate tests for behavior that exists, including bounded experimental behavior. A candidate's focused fixture and test are part of the experiment, not a reason to build a generalized test platform for deferred capabilities.
- Keep the first committed automated suite to two comprehensive Python integration tests—one complete demo-flow test and one Memory-strategy swap test—plus the frontend production build. Add narrower tests only for concrete regressions or genuinely distinct new contracts.
- Keep generated, dependency, cache, and build artifacts out of repository context files.

## Verification

- For the portable legal skill module, use the headless commands
  `uv run altbench reasoning test --mode fixture --suite workflow --json` and
  `uv run altbench reasoning test --mode fixture --suite full --json`.
  The full command runs repository pytest, the web build, and installed-wheel
  portability checks. Routine module tests need no browser or running server.
- Planning checkpoints are verified by a concrete demo script, explicit exclusions, and a named observation that would support or falsify the hypothesis.
- Implementation checkpoints must directly run the current end-to-end demo; compilation or unit tests alone are insufficient proof.
- Run `uv run pytest -q` and `npm --prefix web run build`, then verify the literal end-to-end browser demo; passing compilation or isolated tests alone is not completion.

## Permissions and Safety Boundaries

- Allowed without additional approval: read-only repository inspection and reversible project-local planning or implementation explicitly covered by the approved checkpoint.
- Ask before: deployments, external communications, paid or consequential service actions, destructive operations, migrations, commits, pushes, or material expansion of the product hypothesis.
- Never commit secrets, weaken tests to hide failures, overwrite unrelated user changes, fabricate legal authority, or present unverified model analysis as reviewed legal advice.

## Progressive Context Control Plane

- Treat `AGENTS.md`, `current.md`, `contextmap.md`, and `decisions.md` as required operating state, not optional documentation. Chat history and an implementation plan alone are never sufficient repository context.
- At the start of every new task or resumed context, read the applicable `AGENTS.md`, then `current.md`, then `contextmap.md`. Use `contextmap.md` to load only task-relevant files and consult the relevant entries in `decisions.md` before revisiting prior choices or failed approaches.
- Before planning or editing, reconcile the request with repository truth: inspect status and the smallest relevant set of manifests, entry points, tests, and architecture files; confirm that `current.md` still states the correct active goal, assumptions, blockers, next action, and measurable exit conditions.
- Do not begin an implementation checkpoint merely because a plan file exists. Require explicit user authorization to execute that checkpoint. If authorization was given in the current task, record it in `current.md` and update the plan status before application-code edits; otherwise stop after planning and ask for approval.
- If the control-plane files are missing, stale, or contradictory, realign them before implementation. Surface material contradictions rather than silently choosing, and stop for user direction when realignment would change the goal, scope, sequence, or approved checkpoint.
- Keep information canonical: stable repository-wide rules and verified commands belong in `AGENTS.md`; active phase, backlog, assumptions, evidence, blockers, and next action belong in `current.md`; authoritative paths and selective-reading guidance belong in `contextmap.md`; accepted decisions, supersessions, milestones, and failed approaches belong append-only in `decisions.md`.
- Update `current.md` immediately after consequential decisions, milestones, blockers, changed assumptions, or meaningful code changes. Update `contextmap.md` when authoritative paths, schemas, interfaces, or directory responsibilities change. Append to `decisions.md` when a durable choice is accepted or superseded, a milestone completes, or a failed approach should not be repeated.
- Before ending a work session, verify that the four files agree and that `current.md` gives a fresh task enough evidence and one concrete next action to resume without this chat history.
- If evidence weakens the active plan, record it in `current.md`, stop affected work, propose a revised `/plan`, and wait for planning direction.
- After two distinct failed correction attempts for the same environment, dependency, or compilation blocker, record both attempts and their evidence in `decisions.md`, mark the blocker and required input in `current.md`, and yield for user steering.
- Never put secrets, credentials, tokens, or sensitive personal data in the control-plane files.
