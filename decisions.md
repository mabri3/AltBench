# Decisions and Milestones

Keep entries chronological and append-only. When a decision changes, add a new entry that names the superseded decision.

## Decisions

### 2026-08-12 — AltBench tests the minimalist path to real legal work

- Status: `accepted`
- Context: DeepBench pursues the same product goal through deterministic compilation, canonical legal structure, extensive validation, provenance closure, and staged review gates. The user wants to test whether substantially less machinery can deliver more value per unit of effort and resources.
- Decision: AltBench will target real product-legal work while minimizing engineering machinery, runtime/model usage, and user effort. The first build must be the smallest end-to-end proof, not a reduced copy of DeepBench's roadmap.
- Rationale: The alternative hypothesis is only meaningful if AltBench avoids inheriting the architecture whose necessity it is testing.
- Consequences: Every proposed component must be justified by the first demo or parked behind an evidence trigger. Feature-count parity with DeepBench is not a goal.
- Supersedes: none
- Evidence: User direction on 2026-08-12; `../../../Programs/DeepBench/BUILD_PLAN.md`.

### 2026-08-12 — No deterministic legal compiler in the first proof

- Status: `accepted`
- Context: DeepBench's compiler, legal IR, evaluator, support closure, and identity validation are its largest differentiating correctness investment and the source of its current W07 recovery work.
- Decision: AltBench's first proof will not compile authority into a deterministic rule system. It will test source-grounded model work with selective context and human review.
- Rationale: Including compilation would fail to test the user's alternative hypothesis and would front-load the cost AltBench is intended to avoid.
- Consequences: AltBench must disclose uncertainty and source support honestly. A compiler may be reconsidered only if preserved benchmark failures show that the lightweight approach cannot meet the selected task's acceptance bar.
- Supersedes: none
- Evidence: User direction; `../../../Programs/DeepBench/BUILD_PLAN.md` W02–W07; `../../../Programs/DeepBench/plans/W07-source-support-closure.handoff-progress.md`.

### 2026-08-12 — Discover the product through one sequential question at a time

- Status: `accepted`
- Context: The user explicitly requested one question at a time, with each next question based on the previous answer, and proposed the same pattern for AltBench's context management.
- Decision: Product discovery will proceed sequentially. The first question selects the one legal task/payoff; later questions will narrow the evaluator, sources, unacceptable errors, output, and interaction only as the previous answer requires.
- Rationale: This reduces cognitive load, avoids premature architecture, and directly exercises the proposed interaction hypothesis.
- Consequences: Do not present a large questionnaire or freeze architecture before the benchmark is concrete.
- Supersedes: none
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — RAG, graph structure, and agent loop remain unchosen

- Status: `accepted`
- Context: The user suggested simple graph structure or RAG as possibilities and questioned whether ReAct is the right loop.
- Decision: Treat retrieval, graphs, and loop design as implementation candidates, not requirements. Choose the simplest mechanism that runs the approved demo, and add another mechanism only after observed failure.
- Rationale: Selecting infrastructure before the task and context needs are known would recreate maximalism under different names.
- Consequences: The first plan may use direct source selection, bounded lexical search, a fixed staged call sequence, ReAct, or another small mechanism; the benchmark evidence decides.
- Supersedes: none
- Evidence: User direction; DeepBench's own scope discipline in `../../../Programs/DeepBench/BUILD_PLAN.md` §4.8 starts evidence retrieval with bounded scanning and parks GraphRAG.

### 2026-08-12 — First proof is lawyer-facing issue spotting and resolution

- Status: `accepted`
- Context: The first product payoff needed to be narrower than “do real product-legal work” before selecting architecture or sources.
- Decision: The demo begins with a simulated product person's question. AltBench processes it for legal issues and gives a lawyer a description of the issues plus practical ways to resolve them.
- Rationale: This is a recognizable product-counsel delegation loop and tests analysis quality without expanding into contract editing, final client communication, or autonomous action.
- Consequences: The primary evaluator is a lawyer. The benchmark must score material issue recall, accurate issue framing, and usefulness of resolution paths. The concrete scenario, sources, clarification behavior, and output format remain to be selected.
- Supersedes: none
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — First benchmark is automated prequalification under Regulation B

- Status: `accepted`
- Context: The issue-spotting workflow needed one concrete product question and an initial authority set before its context and research behavior could be specified.
- Decision: Use this simulated product-person question: “We’re launching an automated prequalification flow that uses credit-report and bank-transaction data. If the system declines an applicant or offers a smaller loan than requested, what notices and specific reasons must we provide under Regulation B, and how quickly must we provide them?” The initial supplied authorities are CFPB Regulation B §§ 1002.9 and 1002.2, including the official interpretations displayed on those pages.
- Rationale: The scenario tests classification of a prequalification as an application, denial versus counteroffer, notice timing/content, accurate automated-decision reasons, and recognition of adjacent FCRA concerns.
- Consequences: The first demo must distinguish what the supplied Regulation B sources establish from adjacent issues requiring other authority. Whether it may search for that additional authority remains open.
- Supersedes: none
- Evidence: User direction on 2026-08-12; [CFPB § 1002.9](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/); [CFPB § 1002.2](https://www.consumerfinance.gov/rules-policy/regulations/1002/2/).

### 2026-08-12 — First proof includes bounded adjacent-authority discovery

- Status: `accepted`
- Context: The supplied Regulation B authority itself identifies FCRA as an adjacent notice regime, and the user wants AltBench to investigate such gaps rather than merely list them.
- Decision: After analyzing the supplied sources, AltBench may perform bounded search for material adjacent authority such as FCRA and incorporate clearly attributed results into the lawyer-facing analysis.
- Rationale: Recognizing and resolving material adjacency is part of useful product-counsel work. Omitting it would make the benchmark artificially closed-book.
- Consequences: The first implementation needs one search primitive, but not a general research subsystem. Provider-hosted search is preferred if the first proof may be provider-specific; otherwise a separate search mechanism must be selected.
- Supersedes: none
- Evidence: User direction on 2026-08-12; [CFPB § 1002.9](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/).

### 2026-08-12 — Multi-provider comparison is part of the AltBench thesis

- Status: `accepted`
- Context: Cost is part of the resource budget, and the user wants to learn what minimum surrounding system can make the world's weakest model useful for legal work. OpenAI should participate, but must not define the architecture or be the only model tested.
- Decision: Run weak and strong models through the same small AltBench workflow. Reuse PlayMaker's existing `ModelProvider.structured(messages, schema)` contract and selected provider adapters. Select the provider/model explicitly for each run; do not build automatic routing, consensus, or a provider marketplace. Legal-source discovery and retrieval will be shared outside the model provider so each model receives the same evidence.
- Rationale: Provider diversity is an experimental control, not speculative product plumbing. A provider-native search tool in the common path would confound whether output differences came from the model or from different research infrastructure.
- Consequences: The first implementation needs a thin provider selector and comparable run measurements such as model/provider, latency, token usage and reported cost where available. It may reference PlayMaker's external `.env` at runtime using an allowlist, but must never copy, print, or commit its values. Direct official-page and citation-addressed eCFR retrieval are candidates for selective reuse; PlayMaker's compiler-oriented grounding-gap router is not.
- Supersedes: The provider-hosted-search preference in “First proof includes bounded adjacent-authority discovery”; bounded discovery itself remains accepted.
- Evidence: User direction on 2026-08-12; `../../../Programs/PlayMaker/playmaker/providers/`; `../../../Programs/PlayMaker/playmaker/sources/`.

### 2026-08-12 — Provider, model, and effort are first-demo controls

- Status: `accepted`
- Context: The user wants every available provider accessible for experiments and considers provider, model, and reasoning effort essential dimensions of the first demonstration rather than later operational settings.
- Decision: The first demo will expose three explicit controls: provider, a current model from that provider, and an effort choice supported by that provider adapter. All PlayMaker providers will be available. Providers without an effort control will expose `default` only; AltBench will record the effective setting for each run.
- Rationale: These controls are necessary to compare usefulness and cost across models while holding the legal workflow and evidence constant. They are a manual experimental selector, not automatic multi-provider routing.
- Consequences: Reuse PlayMaker's model-catalog queries and reasoning-effort allowlist. The tentative weak baseline is DeepSeek V4 Flash through OpenCode Zen; the user still needs to choose between Zen's paid `deepseek-v4-flash` and `deepseek-v4-flash-free` catalog entries. Do not add ensemble, fallback, or routing behavior to the first demo.
- Supersedes: The earlier consequence to “start with one provider” in “Multi-provider comparison is part of the AltBench thesis”; explicit multi-provider selection is required now, while each individual run still uses one provider/model.
- Evidence: User direction on 2026-08-12; live `uv run playmaker models opencode-go` and `uv run playmaker models opencode-zen`; `../../../Programs/PlayMaker/playmaker/model_selection.py`.

### 2026-08-12 — First weak-model baseline is DeepSeek V4 Flash Free through OpenCode Zen

- Status: `accepted`
- Context: OpenCode Zen currently advertises both paid and free DeepSeek V4 Flash model IDs. The experiment needs a reproducible low-cost starting point without restricting later model comparisons.
- Decision: Default the first benchmark to provider `opencode-zen` and model `deepseek-v4-flash-free`. Provider and model remain selectable controls in the demo, so this is a baseline preset rather than a hardcoded dependency.
- Rationale: The free model most directly tests useful legal work at the lowest model cost while the common scaffold holds other variables constant.
- Consequences: The first run and demo fixture use this preset. Other provider/model combinations can be selected manually without changing the legal workflow. The default effort for the baseline remains to be chosen.
- Supersedes: The tentative baseline in “Provider, model, and effort are first-demo controls.”
- Evidence: User direction on 2026-08-12; live OpenCode Zen model catalog verified the model ID.

### 2026-08-12 — Baseline effort is minimal and harness contribution is the primary experiment

- Status: `accepted`
- Context: The user confirmed minimal reasoning effort for the free DeepSeek baseline and proposed that harness implementation may matter more than model strength. Prime Agent and its referenced research provide evidence that context access, memory, tools, and control flow can materially alter model performance, but mostly in long-horizon non-legal domains.
- Decision: Use `opencode-zen / deepseek-v4-flash-free / minimal` as the default preset. Evaluate harness mechanisms as controlled additions while holding model, effort, task, and evidence fixed. Preserve a lossless run record outside active context and assemble only the context needed for each call. Do not adopt automatic self-refinement, recursive sub-agents, a persistent REPL, or autonomous background execution in the first proof.
- Rationale: A controlled ablation can show whether AltBench's value comes from its harness rather than a stronger model. Lossless external history is cheap and inspectable; self-modification and recursive orchestration add cost and failure modes before the legal benchmark requires them.
- Consequences: The first demo should make the raw-model and harness-assisted outcomes comparable, including output, sources used, model/effort, calls, tokens, latency, and cost where reported. Harness changes remain human-authored and versioned. Add programmatic history search only when the run or source corpus is large enough to require it.
- Supersedes: The unresolved effort choice in “First weak-model baseline is DeepSeek V4 Flash Free through OpenCode Zen.”
- Evidence: User direction on 2026-08-12; [Prime Agent](https://www.primeintellect.ai/blog/prime-agent); [Recursive Language Models](https://arxiv.org/abs/2512.24601); [Continual Harness](https://arxiv.org/abs/2605.09998); [PRO-LONG](https://arxiv.org/abs/2607.20064).

### 2026-08-12 — First harness ablation runs raw and staged arms concurrently

- Status: `accepted`
- Context: The harness thesis needs a directly visible comparison, and the two independent model runs do not need to wait on one another.
- Decision: Launch two arms from one immutable benchmark snapshot using the same provider, model, effort, question, supplied sources, and initial budgets. The raw arm performs one model call without tools. The staged arm uses the approved AltBench workflow and may discover additional authority within its bounded research budget. Keep histories and outputs isolated, then compare them after both finish.
- Rationale: Concurrent execution reduces elapsed time without changing the experimental condition. Treating newly retrieved material as an observed harness action preserves the distinction between identical starting evidence and different harness behavior.
- Consequences: The implementation needs only a two-task concurrency primitive, not a scheduler or distributed runner. Each arm records its initial snapshot hash, calls, sources, output, elapsed time, tokens, and cost where available. Shared mutable session state is prohibited during the run.
- Supersedes: none
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Evaluation combines a web-enabled Sol judge with independent human review

- Status: `accepted`
- Context: The first comparison needs a repeatable evaluator that can independently verify current legal authority, but model grading alone is insufficient for judging whether work product is useful to a lawyer.
- Decision: After both candidate outputs are frozen, run an automated judge using ChatGPT/Codex `gpt-5.6-sol` at medium reasoning effort with live web search. Keep that judge's prompt, research trace, and result isolated from both candidate arms. The user will separately evaluate the work as the human product lawyer.
- Rationale: The automated judge supplies repeatable issue, authority, and comparison checks; the user's review supplies the actual product-value judgment. Separation prevents judge research from improving or contaminating a candidate answer.
- Consequences: Do not use PlayMaker's current structured ChatGPT/Codex adapter for this judge because it disables web and tools. Add one narrow judge-only Codex invocation using the installed CLI's model, effort, live-search, ephemeral-session, and read-only controls. Do not build a general judge-provider system. Whether the automated judge sees arm identities remains open.
- Supersedes: none
- Evidence: User direction on 2026-08-12; current Codex manual and CLI help; `../../../Programs/PlayMaker/playmaker/providers/chatgpt_codex.py`.

### 2026-08-12 — Automated judgment is blind to harness arm identity

- Status: `accepted`
- Context: A judge told which answer used AltBench could favor the designed system, and fixed output order could introduce an avoidable position effect.
- Decision: Freeze both outputs, randomly assign them neutral `Candidate A` and `Candidate B` labels, remove provider, model, run, tool, and harness-identifying metadata from the judge input, and require the Sol judge to assess each candidate independently before making a comparative judgment. Freeze the judgment before revealing the arm mapping.
- Rationale: This is the smallest credible protection against expectation and ordering bias in a two-arm comparison.
- Consequences: Preserve the randomization seed and hidden arm mapping in the run record, but do not expose either to the judge. The user may review labeled or unlabeled artifacts independently after the automated judgment is complete.
- Supersedes: The open blinding choice in “Evaluation combines a web-enabled Sol judge with independent human review.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Evaluation is multidimensional, without automatic single-error failure

- Status: `accepted`
- Context: An early proposal would have automatically failed any candidate containing a material error in governing law or a required deadline. The user wants a richer measurement of model and harness performance across multiple features.
- Decision: Score each frozen candidate across a small set of named dimensions and preserve a concise explanation for every score. Record material legal errors and deadline errors explicitly, and reduce the affected scores, but do not turn any one finding into an automatic overall failure.
- Rationale: AltBench is an experiment intended to identify where a harness helps or fails. A score profile preserves more diagnostic information than a binary gate and allows a useful but imperfect answer to be distinguished from one that fails broadly.
- Consequences: The Sol judge and human review should use the same dimension names where practical. The report may include an aggregate rating or preference only after showing the dimension-level results and material-error findings. The first rubric should stay small enough to score consistently; dimensions and weights remain to be selected sequentially.
- Supersedes: The proposed automatic-failure rule, which was never accepted.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Legal accuracy is the highest-weighted rubric dimension

- Status: `accepted`
- Context: The multidimensional rubric may produce an aggregate rating, which requires a priority among dimensions without collapsing back into a knockout rule.
- Decision: Legal accuracy contributes more weight than any other individual dimension to the aggregate rating. A material legal error lowers that dimension according to its severity and scope but does not automatically set the overall result to failure. Always present the dimension-level profile and findings before the aggregate.
- Rationale: Correct governing law, classifications, obligations, and deadlines are central to useful legal work, while the experiment still needs visibility into issue coverage, source use, practical guidance, communication, and cost.
- Consequences: Remaining dimensions must each have less individual weight than legal accuracy. Exact weights remain open until the small dimension set is complete.
- Supersedes: The open weighting choice in “Evaluation is multidimensional, without automatic single-error failure.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Material issue coverage is the second-highest-weighted rubric dimension

- Status: `accepted`
- Context: A legally accurate answer can still be unsafe or unhelpful if it addresses only part of the product scenario and misses a material classification, obligation, exception, or adjacent legal regime.
- Decision: Material issue coverage contributes the second-largest individual weight to the aggregate rating. Score it separately from legal accuracy: accuracy evaluates whether the legal propositions the answer states are correct, while coverage evaluates whether the answer identifies the material issues the lawyer needs to consider.
- Rationale: The distinction exposes narrowly correct but materially incomplete answers and avoids treating correctness and completeness as the same signal.
- Consequences: A material omission primarily lowers coverage; any resulting false or misleading statement may also lower accuracy, with the judge explaining both effects rather than silently double-counting them. Exact weights remain open until the small dimension set is complete.
- Supersedes: The open coverage-weight choice in “Legal accuracy is the highest-weighted rubric dimension.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Practical usefulness and actionability is the third-highest-weighted rubric dimension

- Status: `accepted`
- Context: AltBench's goal is not merely to recite or classify law; it must help a product lawyer resolve the product question and direct the next work.
- Decision: Practical usefulness and actionability contributes the third-largest individual weight to the aggregate rating. Assess whether the answer turns its legal analysis into concrete product, notice, and lawyer follow-up steps that respond to the facts presented.
- Rationale: An accurate and comprehensive issue list still falls short of real product-counsel work if the lawyer cannot readily tell what to change, prepare, verify, or investigate next.
- Consequences: Score actionability separately from accuracy and coverage. Advice that is concrete but legally wrong lowers accuracy as well; advice that is correct but too abstract to guide the work lowers actionability. Exact weights remain open until the small dimension set is complete.
- Supersedes: The open actionability-weight choice in “Material issue coverage is the second-highest-weighted rubric dimension.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Source support and traceability is the fourth-highest-weighted rubric dimension

- Status: `accepted`
- Context: A lawyer needs to verify that each material proposition is actually supported by the cited authority; accurate-looking citations alone do not establish that connection.
- Decision: Source support and traceability contributes the fourth-largest individual weight to the aggregate rating. Assess whether each material claim is linked to authority that genuinely supports it and whether the lawyer can efficiently inspect that support.
- Rationale: This separates substantive legal correctness from the evidentiary path used to validate the answer and makes unsupported or mismatched citations visible.
- Consequences: A false legal claim may lower both accuracy and source support for distinct stated reasons. Exact weights remain open until the small dimension set is complete.
- Supersedes: The open source-support choice in “Practical usefulness and actionability is the third-highest-weighted rubric dimension.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Every observable benchmark event is preserved for diagnosis

- Status: `accepted`
- Context: AltBench is testing which harness behavior improves weak-model legal work, so final answers and aggregate metrics alone are insufficient to explain success or failure.
- Decision: Preserve a lossless, append-only local trace of every observable benchmark event: starting inputs and hashes; assembled prompts and context; provider, model, and effective effort; retrieval queries, returned source material, and tool calls; raw model outputs; timestamps, latency, reported token usage and cost; errors and retries; candidate randomization; judge inputs, research, outputs, and arm reveal. Store or reference large artifacts without silently dropping them.
- Rationale: A complete trace makes runs reproducible and permits inspection of context selection, research, model behavior, cost, and evaluation without introducing DeepBench-style correctness machinery.
- Consequences: The first implementation uses a simple event stream such as JSONL plus artifact files, not a database, tracing server, dashboard, or analytics pipeline. Secrets and authorization data must be redacted before persistence. Provider-internal reasoning is recorded only if legitimately exposed; AltBench does not infer or claim access to hidden reasoning. The full trace remains outside active model context, which is assembled selectively for each call.
- Supersedes: The candidate status of append-only run history in “Baseline effort is minimal and harness contribution is the primary experiment.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Communication quality is the fifth and final legal-work quality dimension

- Status: `accepted`
- Context: Even accurate, comprehensive, actionable, and supported analysis can impose unnecessary lawyer effort if it is poorly prioritized, unclear, bloated, or falsely certain.
- Decision: Communication quality contributes the fifth-largest individual weight to the aggregate rating. Assess clarity, prioritization, concision, and calibrated expression of uncertainty. The first rubric stops at these five legal-work quality dimensions.
- Rationale: This captures the usability of the work product without adding overlapping style dimensions or expanding the first rubric indefinitely.
- Consequences: Runtime, calls, tokens, latency, and cost remain separate efficiency measurements rather than a sixth legal-quality dimension. Exact weights remain open.
- Supersedes: The open final-dimension choice in “Source support and traceability is the fourth-highest-weighted rubric dimension.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Legal behavior and evaluation policy are configurable prompts

- Status: `accepted`
- Context: The experiment is intended to learn what must be built around a weak model. Hardcoding legal issue rules, response checks, or rubric behavior would obscure whether gains came from the prompt-driven harness or from a second deterministic legal system.
- Decision: Put candidate issue-spotting, research, source-use, uncertainty, and work-product instructions in configurable prompt templates. Put the five-dimension rubric, weights, evidence requirements, and comparison procedure in a separate configurable judge prompt. Keep code limited to prompt loading/interpolation, sequencing, tool and budget boundaries, logging, isolation, and schema validation.
- Rationale: Prompt configuration makes harness hypotheses cheap to change and ablate across models while preserving a small, understandable runtime.
- Consequences: Version or hash every template and preserve the exact resolved prompt for each call in the append-only trace. Prompt changes define a new harness configuration and must be visible in run comparisons. Do not build a legal-rule checker, prompt database, deployment workflow, or management service for the first proof. Whether the first demo needs an editing UI remains open.
- Supersedes: none
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Prompt templates use editable Markdown

- Status: `accepted`
- Context: The prompt-driven harness needs a human-readable configuration format that makes experiments easy to inspect, change, diff, and reproduce.
- Decision: Store candidate-stage and judge prompt templates as Markdown and make them directly editable. Treat the Markdown contents as the authoritative prompt configuration.
- Rationale: Markdown is transparent, versionable, portable across editors, and requires no prompt-specific storage system.
- Consequences: Record the template hash and exact resolved prompt in every run. Do not introduce a prompt database or proprietary configuration format. Whether editing occurs inside AltBench's first interface or in an external editor remains open.
- Supersedes: The unresolved prompt-file format in “Legal behavior and evaluation policy are configurable prompts.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — The first demo includes a built-in Markdown prompt editor

- Status: `accepted`
- Context: Prompt configuration is a primary experimental control, and the operator should be able to inspect and change it without leaving AltBench.
- Decision: Include a built-in editor for the candidate-stage and judge Markdown prompts in the first demo. Limit its workflow to loading, editing, saving, and using the prompt for a run.
- Rationale: Direct prompt editing makes harness experimentation visible and accessible while retaining Markdown files as the simple source of truth.
- Consequences: At run start, freeze the current Markdown templates, hashes, and resolved prompts into the immutable run snapshot; later edits affect only later runs. Do not add prompt publishing, approval, collaboration, branching, registry, or deployment features unless actual use demonstrates a need.
- Supersedes: The open editor-placement choice in “Prompt templates use editable Markdown.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Initial legal-work quality weights are 30/25/20/15/10

- Status: `accepted`
- Context: The five quality dimensions and their order were accepted, but reproducible aggregate comparisons require initial numeric weights.
- Decision: Weight legal accuracy at 30%, material issue coverage at 25%, practical usefulness/actionability at 20%, source support/traceability at 15%, and communication quality at 10%.
- Rationale: The descending five-point pattern preserves the accepted priority order, sums cleanly to 100%, and is simple for a human or automated judge to understand.
- Consequences: Keep the complete dimension profile and findings primary; the weighted aggregate is a summary. Put the weights in the configurable judge Markdown and freeze them with each run. Report calls, tokens, latency, and cost separately rather than adding efficiency to legal quality.
- Supersedes: The unresolved exact weights in the five individual dimension decisions.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — The target user is in-house U.S. consumer-lending product counsel

- Status: `accepted`
- Context: Practical usefulness and communication quality cannot be judged consistently without naming the lawyer and product setting the answer is meant to serve.
- Decision: Design and evaluate the first benchmark's work product for in-house product counsel advising a U.S. consumer-lending product team.
- Rationale: This persona matches the automated-prequalification scenario and centers real product-counsel work: translating law into product decisions, notice behavior, and focused follow-up.
- Consequences: Candidate and judge prompts should use this target reader when assessing prioritization, actionability, terminology, and unresolved facts. Do not generalize the first demo to every legal practice or audience.
- Supersedes: none
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — First-demo output is chat-native and has no fixed work-product template

- Status: `accepted`
- Context: A proposed standardized Markdown brief would prematurely encode one presentation style even though different in-house teams may want different forms of legal work product.
- Decision: Present the model's output through a chat interface and allow its structure to be shaped by the active configurable prompt. Do not require a fixed memo, section order, or organization-specific output schema in the first demo.
- Rationale: The first experiment is about whether the harness improves legal reasoning and usefulness, not whether AltBench has found a universal legal-document format.
- Consequences: Defer reusable output templates until lawyer feedback demonstrates a need. When added, keep them in editable prompt configuration rather than code. The automated judge evaluates the chat response actually shown to the lawyer. Whether a post-processing model call or formatter is permitted remains open.
- Supersedes: The proposed single concise Markdown brief, which was never accepted.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Direct candidate output is the initial condition

- Status: `accepted`
- Context: A second model call could critique, refine, or rewrite the first answer, but would add an unmeasured harness mechanism and additional cost to the starting condition.
- Decision: Display the initial candidate's response directly in chat without a post-processing model call or formatter rewrite.
- Rationale: Direct output establishes the smallest observable baseline and makes the value of any later refinement pass measurable rather than implicit.
- Consequences: Park critique, refinement, and format-rewrite calls until a direct-output run is recorded. Then test each selected mechanism as an isolated ablation using the same frozen input and report its incremental quality, latency, tokens, and cost. This decision does not yet determine whether the staged arm may use model turns for research or tool interaction before producing its direct final answer.
- Supersedes: The open post-processing choice in “First-demo output is chat-native and has no fixed work-product template.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — The chat supports user-directed follow-up turns

- Status: `accepted`
- Context: Direct initial output should not prevent a lawyer from naturally asking the assistant to reformat, shorten, clarify, or extend the answer.
- Decision: After a model response, allow the user to send follow-up chat messages such as “can you format this?” and show the model's next response directly. Treat the follow-up as an explicit user turn within the same frozen provider, model, effort, prompt, and conversation context.
- Rationale: User-directed iteration is ordinary chat behavior and preserves lawyer control; it is materially different from an invisible automatic refinement pass.
- Consequences: Log every follow-up input, assembled context, tool activity, model output, latency, tokens, and cost. Automatic critique or rewriting remains a parked ablation. Whether the initial automated benchmark scores only the first response or includes a defined follow-up remains open.
- Supersedes: none
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — The staged arm may research through multiple pre-answer calls

- Status: `accepted`
- Context: A useful weak-model harness may need to identify authority gaps, search, inspect results, and reconsider the analysis before it can answer the lawyer's question.
- Decision: Permit the staged arm to make multiple candidate-model calls and research/tool calls before producing its final candidate response. Display that final response directly without a separate automatic rewriting pass.
- Rationale: Pre-answer research iteration is part of the harness capability being tested; prohibiting it would prevent the staged arm from gathering the authority it determines it needs.
- Consequences: Log every call, tool action, context packet, result, timing, usage, and cost. Keep the raw arm as one no-tools model call. The staged arm still requires an explicit stopping and budget rule to prevent unbounded resource use.
- Supersedes: The tentative fixed analyze → research-if-needed → answer sequence as a required first-loop shape; a bounded multi-turn research loop is now allowed.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — The staged model initially decides when research is sufficient

- Status: `accepted`
- Context: A fixed call count or tuned resource cap would encode a stopping policy before AltBench has observed how the staged harness behaves on its first legal benchmark.
- Decision: Let the staged model decide when it has enough evidence and should produce its final answer. Do not impose a normal fixed call count, cost ceiling, or tuned duration limit on the first experimental run.
- Rationale: The first run should expose the model's natural research behavior so later controls respond to evidence rather than speculation.
- Consequences: Record calls, elapsed time, repetition, tokens, and cost completely. Provide operator cancellation and a coarse emergency timeout for safety. Add and tune a normal cap only if observed runs are excessively slow, costly, or repetitive.
- Supersedes: The unresolved budget/stop rule in “The staged arm may research through multiple pre-answer calls.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Follow-up responses show quality and resource deltas

- Status: `accepted`
- Context: A conversational legal assistant may improve one aspect of an answer while weakening another, and the experiment should reveal whether a follow-up turn earns its added resource cost.
- Decision: Score the initial answer as the response baseline. Independently score each evaluated follow-up response on the same five dimensions, then display its per-dimension and weighted aggregate delta from the preceding evaluated response, such as `accuracy +5` or `communication -5`. Also display incremental calls, latency, tokens, and cost.
- Rationale: A score timeline exposes which user interventions improve the answer, which create regressions, and what each improvement costs.
- Consequences: Preserve every response and evaluation rather than replacing earlier scores. Compute deltas from frozen scores in code; do not ask the candidate model to self-report improvement. Whether the Sol judge runs after every follow-up automatically or only on user request remains open.
- Supersedes: The open follow-up scoring boundary in “The chat supports user-directed follow-up turns.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Automated evaluation runs only on an explicit Evaluate action

- Status: `accepted`
- Context: Running the web-enabled Sol judge after every conversational response would add latency and cost even when the lawyer is simply exploring or requesting a small change.
- Decision: Invoke the automated judge only when the user clicks **Evaluate** for a selected response. Freeze that response before judging it; do not automatically score new chat turns.
- Rationale: On-demand evaluation preserves the requested score timeline while keeping routine conversation lightweight and cost-visible.
- Consequences: An unevaluated response has no inferred score or delta. Once evaluated, preserve the frozen response, score, findings, judge trace, and delta from the preceding evaluated response. The user may evaluate the initial answer or any later follow-up.
- Supersedes: The open evaluation-trigger choice in “Follow-up responses show quality and resource deltas.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — The user selects each run's starting sources

- Status: `accepted`
- Context: Hardcoding an official-source-only packet would prevent the operator from testing different evidence sets and would confuse source-policy choices with harness performance.
- Decision: Provide a source picker that lets the user choose the starting sources for a run. Freeze the selected identities and retrieved contents into the immutable starting snapshot supplied to both raw and staged arms. Do not force an official-source-only selection.
- Rationale: Source choice is an experimental control and should remain visible, configurable, and comparable across runs.
- Consequences: Preserve provenance and label primary authority, secondary material, and model inference distinctly. Sources discovered later by the staged arm are logged as harness behavior and are not retroactively added to the raw arm. The exact day-one input methods remain open.
- Supersedes: The proposed primary-official-only first-pass boundary, which was never accepted.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — First-demo sources are URLs and local text files

- Status: `accepted`
- Context: The source picker needs enough flexibility to test online legal authority and user-held text without importing a document-processing subsystem.
- Decision: Accept pasted web URLs and local UTF-8 `.txt` and `.md` files as starting sources in the first demo.
- Rationale: These inputs cover the selected CFPB benchmark and simple local materials with minimal acquisition and parsing machinery.
- Consequences: Snapshot retrieved URL contents and local file contents with identities and hashes. Defer PDF, Word, OCR, and other binary or rich-document parsing until a benchmark or user workflow actually requires them.
- Supersedes: The open source-input-method choice in “The user selects each run's starting sources.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — First research transport is direct-first, with `ddgs` before Playwright

- Status: `accepted`
- Context: The staged arm needs bounded discovery of adjacent authority such as FCRA, but importing DeepBench's Chromium launch, request routing, HTML parser, and browser packaging would spend resources before the benchmark demonstrates that a browser is necessary. The user approved ordinary search and direct fetching and asked that the newer DuckDuckGo implementation be considered.
- Decision: For the first implementation checkpoint, spike the pinned base `ddgs` package through a tiny search contract, using its explicit `duckduckgo` backend, and retrieve selected result pages through ordinary direct HTTP acquisition. Record query, returned metadata, package version, selected backend, fetch result, and failure in the run trace. Add Playwright/browser automation only if a required search or page produces a logged failure that direct search/fetch cannot reasonably address.
- Rationale: The direct client eliminates a browser process and most browser-specific code while preserving provider-neutral search. A small contract contains the risk that `ddgs` is a third-party metasearch package rather than an official DuckDuckGo API and makes replacement cheap if its behavior changes.
- Consequences: Install only the base `ddgs` dependency for the spike; do not enable its API server, MCP server, DHT network, or other optional infrastructure. Search results remain untrusted discovery metadata until AltBench directly retrieves the selected page and preserves its provenance. DeepBench's Playwright adapter is a fallback reference, not code to lift wholesale. Whether newly discovered sources require operator approval before entering active context remains open.
- Supersedes: The open first-pass research transport choice in “First-demo sources are URLs and local text files.”
- Evidence: User direction on 2026-08-12; [renamed `duckduckgo_search` package](https://pypi.org/project/duckduckgo-search/); [current `ddgs` package](https://pypi.org/project/ddgs/); [current source repository](https://github.com/deedy5/ddgs); `../../../Programs/DeepBench/src/deepbench/research/search/playwright_duckduckgo.py` and `adapter.py`, inspected 2026-08-12.

### 2026-08-12 — Successfully loaded discoveries enter staged context automatically

- Status: `accepted`
- Context: Pausing for source-by-source operator approval would introduce a manual branch into every staged research run and make automated replay and comparison difficult. The user wants the model to research for itself and explicitly prefers automatic addition when a source can be loaded.
- Decision: When the staged arm discovers a source and direct retrieval completes with a recorded final URL, retrieval outcome, and non-empty text, add that source to the staged arm's active context automatically. Do not pause for approval. Preserve the search result, retrieval event, source content identity, provenance, and later model use in the append-only trace.
- Rationale: This makes research runs automatable and replayable while keeping source acquisition observable. The loading condition is a transport fact, not a deterministic claim that the source is legally authoritative or substantively useful; those judgments remain with the candidate prompt, judge, and lawyer.
- Consequences: The raw arm remains unchanged and never receives staged discoveries retroactively. Failed or empty retrievals are logged but do not enter context. Do not build an approval queue, source-review workflow, legal-authority classifier, or ingestion governance system for the first demo.
- Supersedes: The open approval behavior in “First research transport is direct-first, with `ddgs` before Playwright.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Raw and staged conversations are shown in parallel

- Status: `accepted`
- Context: The first experiment compares the same model with and without the staged harness, and the user wants to see both responses concurrently rather than navigating between hidden results.
- Decision: Render two labeled chat panels, Raw and Staged, side by side in the first demo. Launch both from the same immutable starting snapshot, but keep their conversation histories, research actions, discovered sources, responses, and logs isolated.
- Rationale: A parallel view makes the harness delta immediately observable to the lawyer and is the shortest UI path to the experiment's payoff moment.
- Consequences: Do not add dashboards, workspace layouts, saved-view management, or generalized comparison grids. The layout must make each arm's running, answered, or no-answer state visible; tool and cancellation details remain diagnostic events. Follow-up message routing remains open.
- Supersedes: The open response-presentation choice in “Successfully loaded discoveries enter staged context automatically.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Follow-up messages are broadcast to both arms

- Status: `accepted`
- Context: After viewing the parallel Raw and Staged answers, the user wants the same conversational intervention—such as a formatting or clarification request—to be tested against both conditions.
- Decision: Send each follow-up message verbatim and concurrently to both Raw and Staged. Append the message separately to each arm's isolated history and render both resulting responses in their existing panels.
- Rationale: Broadcasting holds the user intervention constant and preserves a clean paired comparison of how the two histories respond. It is also simpler than introducing per-panel targeting controls.
- Consequences: Log a shared follow-up identity plus each arm's independent input snapshot, calls, output, timing, usage, and cost. Do not synchronize model outputs, discovered evidence, or other arm state. Whether each arm retains its original tool capabilities during follow-ups remains open.
- Supersedes: The open follow-up routing choice in “Raw and staged conversations are shown in parallel.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Follow-ups preserve the Raw-versus-Staged treatment

- Status: `accepted`
- Context: Broadcasting the same follow-up to both arms is useful only if the experimental difference remains intact across the conversation.
- Decision: For every follow-up, Raw makes one model-only call using its own existing history and available sources. Staged may make additional candidate-model and research/tool calls, automatically load successfully retrieved sources into its own context, and decide when it has enough evidence to answer.
- Rationale: This tests whether the AltBench harness continues to add value during realistic conversational refinement rather than only on the initial answer.
- Consequences: A paired follow-up may have different completion times and resource costs. Keep both panels independently responsive and log each arm completely. Do not grant Raw tools or copy Staged discoveries into Raw.
- Supersedes: The open arm-capability choice in “Follow-up messages are broadcast to both arms.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — One Evaluate action scores the paired responses

- Status: `accepted`
- Context: Raw and Staged are presented as a paired experiment, so separate evaluation actions could score mismatched turns and add unnecessary operator work.
- Decision: A single **Evaluate** action freezes both Raw and Staged responses from the same conversational turn. Randomize and blind their identities, have the Sol judge score each response before comparing them, freeze the judgment, then reveal both score profiles, the arm mapping, comparison, and any timeline deltas together.
- Rationale: One paired action preserves turn alignment, reduces interaction cost, and makes the harness effect immediately visible.
- Consequences: Do not add per-panel Evaluate buttons in the first demo. Evaluation remains user-triggered and never runs automatically. Whether evaluation can proceed when only one arm completed remains open.
- Supersedes: The open evaluation-selection interaction in “Follow-ups preserve the Raw-versus-Staged treatment.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Only absence of a final answer is an arm failure

- Status: `accepted`
- Context: Search, retrieval, and tool calls may fail during useful research, but those events should not erase an answer the model still manages to produce. The user wants the benchmark's arm-level failure definition to be maximally simple.
- Decision: An arm fails only if it produces no final model answer. Search, fetch, tool, retry, and research-cancellation problems are logged as diagnostic events but do not mark the arm failed when a final answer exists. If only one arm returns an answer, keep **Evaluate** available for that answer and record the other arm as no-answer without assigning it a legal-quality score.
- Rationale: This keeps the success condition observable and easy to automate while separating answer quality from internal tool reliability.
- Consequences: Any non-empty final answer is evaluated on the five quality dimensions, even if its research process was degraded. The trace still exposes every operational problem for later cost and reliability analysis. Cross-arm quality comparison is unavailable when one arm has no answer; a later retry is a new recorded run or turn, not a silent replacement.
- Supersedes: The broader failed-or-cancelled execution rule initially recorded in this decision and the open partial-evaluation behavior in “One Evaluate action scores the paired responses.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — The benchmark is a prefilled but removable starter

- Status: `accepted`
- Context: The Regulation B question and two CFPB sources should make the first comparison repeatable and easy to automate, but AltBench must also accept different legal questions and evidence without code changes.
- Decision: Open the first demo with the accepted Regulation B question and two CFPB URLs prefilled. Keep the question fully editable, allow either source to be removed and other supported sources to be added, and provide a **Clear** action that removes the starter inputs so the operator can ask a different question.
- Rationale: A prefilled starter gives the demo a one-click proof path while editable and removable inputs preserve the harness's general experimental purpose.
- Consequences: Do not hardcode the benchmark into prompts, orchestration, evaluation, or source policy. Do not add a saved-benchmark library, template marketplace, import/export workflow, or benchmark manager until repeated manual setup demonstrates a need. The exact settings affected by Clear remain open.
- Supersedes: The open repeatable startup-state choice in “Only absence of a final answer is an arm failure.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Clear resets only question and sources

- Status: `accepted`
- Context: The operator needs to replace the starter benchmark without accidentally changing the provider or harness configuration being tested.
- Decision: **Clear** empties only the current question and selected source list. It preserves provider, model, effort, candidate-stage prompts, and judge prompt settings.
- Rationale: This makes a new legal question quick to start while keeping experimental controls stable and visible.
- Consequences: Individual sources remain independently removable. Do not add multiple reset modes, reset dialogs, saved-form states, or configuration profiles in the first demo.
- Supersedes: The open Clear scope in “The benchmark is a prefilled but removable starter.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — The first delivery is a terminal-started local web app

- Status: `accepted`
- Context: AltBench needs an interactive chat comparison, source inputs, prompt editing, and evaluation controls, but the experiment does not require installation, distribution, hosting, or remote access.
- Decision: Implement the first demo as a local web application started by a terminal command and opened in the user's browser. Bind to the loopback interface by default.
- Rationale: This provides the required interactive surface with one local process while avoiding DeepBench's React/Vite/Tauri packaging stack and deployment infrastructure.
- Consequences: Defer native desktop packaging, signing, installers, hosted deployment, authentication, multi-user access, and remote persistence until a successful local demo creates evidence for them. The exact Python/browser implementation remains open.
- Supersedes: The open local application shape in “Clear resets only question and sources.”
- Evidence: User direction on 2026-08-12; PlayMaker's `playmaker/web.py` proves a local Python loopback server and browser-launch pattern, inspected 2026-08-12; DeepBench's `apps/desktop/package.json` shows the heavier React/Vite/Tauri alternative, inspected 2026-08-12.

### 2026-08-12 — The browser interface uses React, TypeScript, and Vite without Tauri

- Status: `accepted`
- Context: A framework-free page would minimize dependencies, but the user prefers React and asked whether it matches DeepBench. DeepBench's current desktop frontend uses React 19, TypeScript, and Vite; Tauri is a separable native shell and packaging layer.
- Decision: Build AltBench's local browser interface with React, TypeScript, and Vite. Do not include Tauri or other native-app machinery in the first implementation.
- Rationale: This uses a familiar, proven interface stack and makes the parallel chat and prompt-editor interactions straightforward while still avoiding the expensive native delivery layer.
- Consequences: A Node development/build dependency is accepted. Keep Python responsible for providers, research, run traces, and evaluation; keep React responsible for presentation and user interaction. Do not copy DeepBench's frontend wholesale or introduce desktop IPC, Rust, installers, signing, or bundled Chromium.
- Supersedes: The open framework-free browser implementation proposed after “The first delivery is a terminal-started local web app.”
- Evidence: User direction on 2026-08-12; `../../../Programs/DeepBench/apps/desktop/package.json`, inspected 2026-08-12.

### 2026-08-12 — One command launches both local application processes

- Status: `accepted`
- Context: React/Vite and Python create two development processes, but the operator should not have to manage them separately for ordinary use.
- Decision: Provide one `altbench` command that starts the loopback Python backend and Vite frontend, waits until both are ready, and opens the browser. Keep each process independently runnable for focused tests and debugging.
- Rationale: This preserves a simple user experience without collapsing frontend and backend responsibilities or hiding them from automated tests.
- Consequences: The launcher is process coordination only, not a supervisor platform, deployment system, or native shell. It should report startup failures plainly and stop its child processes on exit.
- Supersedes: The open combined development launch shape in “The browser interface uses React, TypeScript, and Vite without Tauri.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Harness stages are rearrangeable without a plugin framework

- Status: `accepted`
- Context: DeepBench's components became too coupled to a fixed flow, making it costly to add, remove, or move experimental harness mechanisms. AltBench exists to test which small mechanisms help weak models, so composition itself must remain changeable.
- Decision: Define each candidate-stage chunk as a small unit with a narrow input/output contract. Compose the staged arm through an explicit ordered configuration so a stage can be added, removed, replaced, or reordered without modifying provider adapters, the chat surface, append-only trace, or evaluator.
- Rationale: Rearrangeable stages let AltBench run clean harness ablations and evolve the sequence cheaply. Ordinary functions and explicit composition provide that benefit without the cost of dynamic plugins or a generalized workflow engine.
- Consequences: Keep shared run state small and passed explicitly; stages may emit model requests, tool requests, context additions, or a final answer through the common contract. Do not let stages call UI code or provider-specific implementations directly. Dynamic discovery, third-party plugins, dependency graphs, visual workflow builders, and arbitrary branching DSLs are deferred until a concrete experiment cannot be expressed by the ordered configuration. Whether stage order is editable in the first UI remains open.
- Supersedes: Any implication that the accepted staged research loop must remain a hardwired sequence.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Stage order uses a file in the shared editor, not visual controls

- Status: `accepted`
- Context: The harness must be easy to rearrange, but a drag-and-drop workflow editor would add frontend and orchestration complexity before AltBench knows which stages matter. The user considers a simple config file sufficient and asked whether it can be edited in the existing Markdown editor.
- Decision: Store ordered stage composition and small per-stage settings in a plain text configuration file. Reuse the same built-in text-editor component as the candidate and judge Markdown prompts, exposing the configuration through a separate **Harness** tab with format-appropriate validation.
- Rationale: One editor component provides convenient in-app experimentation without conflating prompt prose with machine configuration or creating a visual workflow builder.
- Consequences: The candidate and judge files remain Markdown. The harness file's syntax remains to be selected. Freeze its contents and hash with every run. Do not add drag-and-drop stages, graphical connections, form-generated configuration, or plugin installation controls in the first demo.
- Supersedes: The open first-demo stage-order exposure in “Harness stages are rearrangeable without a plugin framework.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Harness configuration uses beginner-friendly TOML

- Status: `accepted`
- Context: The Harness tab needs a machine-readable format for ordered stages and small settings. The user accepted TOML but does not already know its syntax.
- Decision: Store harness composition in TOML while candidate and judge prompts remain Markdown. Ship a small valid starter TOML file in the editor and translate parsing or validation failures into plain-language messages that identify the setting to fix.
- Rationale: TOML is readable, has a standard parser in modern Python, and is sufficient for an ordered list plus small per-stage settings. A prefilled example removes the need for the operator to learn the format before running the demo.
- Consequences: Do not require hand-authoring a blank file, expose raw parser traces as the primary error, or add a form builder for the first demo. Freeze and hash the exact TOML contents and resolved stage order with every run.
- Supersedes: The open syntax choice in “Stage order uses a file in the shared editor, not visual controls.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Raw and Staged share the same core answer instructions

- Status: `accepted`
- Context: If Raw intentionally received a weaker legal-assistant prompt, a quality difference could be caused by prompt quality rather than context management, research, or staged execution.
- Decision: Freeze one core legal-assistant instruction set per run and use it for the user-visible answer in both arms. Raw makes one call with those instructions. Staged may first execute additional TOML-configured stage prompts and research, then uses the same core answer instructions with the context its harness accumulated.
- Rationale: This holds the core task and answer expectations constant while isolating the value and cost of the staged harness.
- Consequences: Stage-specific Analyze or Research instructions are allowed only in Staged and must be separately editable, frozen, hashed, and logged. Do not give Raw a deliberately impoverished prompt or silently alter the final-answer rubric between arms.
- Supersedes: The open raw-prompt choice in the five final planning questions.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Memory is a supporting module, not a flow stage

- Status: `accepted`
- Context: The user considers memory one of the modular chunks AltBench must support, but memory has a different responsibility from an ordered research or reasoning action.
- Decision: Use Analyze → Research → Answer as the initial ordered Staged flow. Implement Memory/Context as a separate replaceable supporting module that assembles the input for each stage call. Keep it independent from Research and from the append-only diagnostic trace.
- Rationale: Flow stages answer “what happens next,” while Memory answers “what should this call see.” Keeping those responsibilities separate permits context strategies to be swapped without rearranging the legal-work flow and permits stages to be reordered without rewriting memory.
- Consequences: The TOML file may configure both the ordered `stages` list and a separate `[memory]` section, but Memory does not appear inside the stage list. The first memory selection policy remains to be chosen. Full trace retention must never depend on what Memory selects for a call.
- Supersedes: The open Memory placement in final planning question 2.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — Memory uses a small active desk and complete external filing cabinet

- Status: `accepted`
- Context: Prime Agent and PRO-LONG show the value of keeping complete information externally accessible while limiting what occupies the active model context. Prime Agent's persistent Python kernel is too powerful and costly for AltBench's first legal experiment.
- Decision: Preserve complete source contents, conversation history, stage outputs, and trace artifacts outside the active prompt. Give Staged a compact source index and narrow operations to list sources, search their text, and read bounded slices. Let the model decide which slices to bring into its current context.
- Rationale: This keeps context small without lossy automatic summaries and gives the weak model direct control over what it reads, while retaining a simple, inspectable, provider-neutral mechanism.
- Consequences: Do not add a Python REPL, arbitrary code execution, embeddings, vector storage, automatic summarization, compaction, or authored long-term memories in the first implementation. Log every list/search/read request and returned slice. The initial text-search strategy remains to be selected.
- Supersedes: The open first Memory selection policy in “Memory is a supporting module, not a flow stage.”
- Evidence: User direction on 2026-08-12; [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent), [RLM programming model](https://github.com/PrimeIntellect-ai/prime-agent/blob/main/packages/coding-agent/docs/rlm.md), [Prime Intellect RLM](https://www.primeintellect.ai/blog/rlm), and [PRO-LONG](https://arxiv.org/abs/2607.20064), reviewed 2026-08-12.

### 2026-08-12 — Memory and document retrieval are primary swappable experiments

- Status: `accepted`
- Context: Beyond the model's logical ability, the user considers the choice of memory and document-store behavior one of AltBench's central research questions. Fixing exact matching as the permanent policy would prevent the harness from testing that hypothesis.
- Decision: Put Memory/Context behind one narrow strategy contract selected in the Harness TOML. Each strategy operates over the same full-fidelity stored sources and history and exposes or returns only the context behavior it implements. A strategy must be replaceable without modifying Analyze, Research, Answer, provider adapters, chat, trace persistence, or judging.
- Rationale: This isolates context-management effects from model and flow changes and permits direct quality-versus-resource comparisons among full-context, lexical, semantic, graph, or future approaches.
- Consequences: Freeze and log the strategy name, configuration, source-store snapshot, retrieval operations, returned slices, prompt contribution, tokens, latency, and cost per run. Do not build a universal storage platform or dynamic plugin loader; an explicit registry of implemented strategies is sufficient. The first two concrete strategies remain to be chosen in final planning question 5.
- Supersedes: The implication in “Memory uses a small active desk and complete external filing cabinet” that lexical list/search/read must be the only first implementation.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — First build compares full context with bounded lexical tools

- Status: `accepted`
- Context: The user wants Memory/document-store behavior to remain a first-class experiment and agreed that the initial build should make the simplest contrasting strategies directly selectable.
- Decision: Ship exactly two first-demo Memory strategies over the same immutable full-fidelity store. `full_context` supplies all successfully loaded source text to each Staged call. `lexical_tools` supplies a compact catalog and bounded case-insensitive list/search/read operations with stable text offsets.
- Rationale: This immediately compares “give the model everything” against “let the model pull only what it needs” without adding embeddings, a vector service, a graph, generated summaries, or arbitrary code execution.
- Consequences: Select the strategy in TOML and expose it in the UI. Freeze and log its settings, context contribution, operations, returned slices, and resource use. Add semantic/vector retrieval only after a recorded lexical miss; add a graph only after connected-authority retrieval fails repeatedly.
- Supersedes: The open strategy choice in “Memory and document retrieval are primary swappable experiments.”
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — AltBench observes model behavior instead of gating answers

- Status: `accepted`
- Context: The user clarified that AltBench exists to maximize the answer produced from supplied context, not to maximize framework checks or prevent imperfect output from being observed.
- Decision: Show every non-empty final model answer directly. Record source, search, memory, tool, stage, citation, and judge problems as diagnostics, but do not use them to block, suppress, repair, or rewrite the candidate answer. The only arm-level failure is absence of a final answer.
- Rationale: Early AltBench runs are experiments. Hiding imperfect outputs would erase the evidence needed to learn which small harness mechanisms actually help weak models.
- Consequences: Keep only minimum launch validity for a non-empty question and resolvable provider/model selection. Starting-source failures reduce the shared snapshot but do not stop the comparison; Staged attempts Answer after intermediate failures; judge failure never alters candidate visibility. Use two broad integration tests instead of a comprehensive gate matrix.
- Supersedes: Any implication that source or intermediate execution checks should become candidate-display gates.
- Evidence: User direction on 2026-08-12.

### 2026-08-12 — First implementation is planned as a minimal parallel vertical slice

- Status: `accepted`
- Context: The first five plan-shaping questions are complete. The user requested maximum safe parallelism with Terra medium/high implementers, Sol reviewers, Sol implementation for unusually hard integration, and deliberately limited testing.
- Decision: Use the dependency-safe waves in `IMPLEMENTATION_PLAN.md`: a coordinator-owned contract freeze; three disjoint Wave 1 chunks; two Wave 2 chunks; then two read-only Sol-high reviews over the integrated result. Limit committed automated coverage to two comprehensive Python integration tests plus the frontend build.
- Rationale: This gets to the literal lawyer-visible experiment quickly while preserving shared boundaries, avoiding write conflicts, and concentrating expensive review capability on the combined behavior that matters.
- Consequences: Interpret “Tara” as `gpt-5.6-terra`. Use at most three workers concurrently under the current runtime capacity. Do not add serial per-chunk review gates, broad unit matrices, worker commits, worktrees, deployment, or nested worker agents.
- Supersedes: None.
- Evidence: User direction on 2026-08-12 and the current agent runtime model/concurrency inventory.

### 2026-08-13 — Minimalism guardrails govern implementation behavior

- Status: `accepted`
- Context: The user reviewed seven durable principles distilled from the planning conversation and approved adding them to `AGENTS.md`.
- Decision: Preserve non-empty model output despite wrapper-format failures; continue best-effort toward Answer after intermediate failures; keep infrastructure free of legal-policy decisions; forbid hidden model substitution or stronger-model assistance; require new harness mechanisms to be switchable and measured against a frozen baseline; prevent judge-driven mutation; and use clarification only when one material answer could change the work.
- Rationale: These rules prevent subtle forms of DeepBench-style heaviness from reappearing as schema gates, fallback intelligence, policy-bearing transports, self-refinement, questionnaires, or unmeasured framework growth.
- Consequences: Parsing and validation remain diagnostic when usable text exists. Tools expose capability and provenance only. Candidate calls remain attributable to the selected model. New machinery must demonstrate incremental value and cost. Evaluation and clarification cannot block or silently change the candidate experiment.
- Supersedes: Any implication that schema compliance, intermediate-stage success, complete facts, or judge approval is required before displaying a non-empty model answer.
- Evidence: User approval on 2026-08-13.

### 2026-08-13 — Progressive Context Shaping is a mandatory execution control plane

- Status: `accepted`
- Context: The repository already had the four Progressive Context Shaping files, but removing transient planning statements from `AGENTS.md` made their implementation-stop function less explicit. The user wants the skill's infrastructure followed throughout the application build.
- Decision: Treat `AGENTS.md`, `current.md`, `contextmap.md`, and `decisions.md` as mandatory operating state. Every fresh or resumed task reconciles them with repository truth; implementation requires explicit checkpoint authorization recorded in `current.md` and the plan status; consequential work updates the appropriate canonical file immediately; and each session ends with a disk-resumable next action.
- Rationale: The control plane should preserve continuity and user control without relying on stale facts in stable instructions or on overloaded chat history.
- Consequences: Plan presence alone is not execution permission. A user's direct instruction to run an implementation prompt counts as authorization but must be recorded before application edits. Transient phase statements stay in `current.md`; stable workflow rules stay in `AGENTS.md`; path ownership stays in `contextmap.md`; accepted history remains append-only in `decisions.md`.
- Supersedes: The weaker seven-bullet “Progressive Context Routine” and the use of transient repository-state statements in `AGENTS.md` as an implicit implementation gate.
- Evidence: User direction on 2026-08-13 and the named Progressive Context Shaping skill.

### 2026-08-13 — Rapid experiments proceed beside the stable app and compose by compatible capability

- Status: `accepted direction; implementation plan proposed`
- Context: The user wants to continue testing AltBench without waiting hours or days for each observed weakness to trigger the next build. Likely components may need to be tried individually or together.
- Decision: Preserve a stable lawyer-testable AltBench lane while preparing small independently runnable candidate components against frozen matters. Components must be explicitly selectable and may run together when their responsibilities are compatible; mutually exclusive policies must remain explicit alternatives rather than being combined artificially.
- Rationale: This shortens feedback cycles without turning speculative components into production services or forcing unlike capabilities through one generic plugin contract.
- Consequences: The proposed implementation belongs in `RAPID_EXPERIMENTATION_PLAN.md`. A replay path is built before candidates; integration uses typed capability slots, explicit registries, TOML configuration, full trace/resource evidence, and human promotion decisions. Application edits, the initial commit/push, and parallel worker execution still require explicit approval.
- Evidence: User direction on 2026-08-13.

### 2026-08-13 — Learning speed permits bounded known-unknown experiments before observed failure

- Status: `accepted; superseding scope gates`
- Context: Serially waiting for lawyer testing to reveal each next need would leave likely components idle and slow the rate at which AltBench can test combinations. The user explicitly directed the repository to optimize rapid application experimentation and flexibility and to disregard the prior objections to proactive semantic retrieval, reranking, document ingestion, and a minimal shared composition seam.
- Decision: A candidate harness component may be built from either an observed weakness or a named high-likelihood known unknown. Keep candidates independently runnable, disabled by default, composable only through explicit typed capability slots, replayable against frozen matters, attributable in the trace, and removable. Construction is hypothesis-gated; promotion to supported or default remains comparative-evidence-gated.
- Rationale: Building bounded probes concurrently with application testing reduces wall-clock learning time while frozen baselines, explicit activation, and promotion gates prevent speculative work from silently becoming product architecture.
- Consequences: Semantic/vector retrieval, reranking, graph retrieval, PDF/Word/OCR ingestion, critique/refinement, and other named candidates may be prepared before a demonstrated miss or immediate input requirement when an approved checkpoint defines their hypothesis and stopping rule. A minimal shared composition seam may precede those named implementations when they will use it immediately. Services, dynamic plugins, generalized workflows, default activation, and permanent retention still require stronger evidence.
- Supersedes: The “add one only to address an observed answer weakness” rule; the recorded-lexical-miss condition in “First build compares full context with bounded lexical tools”; the actual-workflow-use condition in “First-demo sources are URLs and local text files”; and the strict second-existing-use prerequisite for every abstraction. The first-demo scope and its historical baseline remain unchanged.
- Evidence: User direction on 2026-08-13.

### 2026-08-13 — A hot-discovered local plugin host precedes parallel component work

- Status: `accepted direction; revised implementation plan proposed`
- Context: The existing app uses hardcoded `STAGE_REGISTRY` and `MEMORY_STRATEGIES`, caches the saved Harness content in memory, and starts Uvicorn without reload. The prior rapid plan also delayed shared registry and API integration until after all component workers, so a completed component could not be activated immediately. The user requires the opposite sequence: make the host pluggable first, then use each completed component through configuration without waiting for siblings.
- Decision: Build one narrow repo-local plugin host before dispatching component workers. Discover only ready manifests under `plugins/` and rescan manifests plus Harness TOML at each new run. Support host-owned prompt-stage plugins and bounded plugin-local child-process tools through versioned typed slots. After host installation, a delivered, tested, dependency-prepared plugin becomes experimentally usable through TOML without rebuilding or restarting AltBench or editing a central registry.
- Rationale: Freezing the host contract first removes the serial integration tail from every component and lets parallel development translate directly into parallel learning.
- Consequences: The host requires one initial application update and restart. Config-only activation does not install missing code or dependencies; each worker prepares its plugin-local locked environment and marks the manifest ready only after focused verification. Workers own disjoint plugin directories and may not edit the host or shared files. Individual verified plugins may be used before combined plan review, while each benchmark run still freezes one immutable plugin/config snapshot.
- Supersedes: The prior prohibition on all dynamic discovery in “Harness stages are rearrangeable without a plugin framework”; the explicit-registry-only consequence in “Memory and document retrieval are primary swappable experiments”; and the final central integration sequence in the first proposed `RAPID_EXPERIMENTATION_PLAN.md`. Remote discovery, remote installation, marketplaces, arbitrary commands in user config, and generalized workflow engines remain rejected.
- Evidence: Current registry, configuration-cache, and launcher code inspected on 2026-08-13; user direction on 2026-08-13.

### 2026-08-13 — Rapid plugin plan approved for separate-task execution

- Status: `approved`
- Context: The user reviewed the plugin-host-first plan and wants to implement it in a different task after establishing a stable published baseline.
- Decision: Approve `RAPID_EXPERIMENTATION_PLAN.md`, including the plugin-host wave and subsequent disjoint parallel plugin workers. Authorize this task to create and push the initial verified baseline to `https://github.com/mabri3/AltBench.git`; reserve application implementation for a separate task.
- Rationale: Publishing the complete approved control plane and verified first demo gives the implementation task one canonical starting point without mixing baseline publication and plugin-host changes.
- Consequences: This task stops after the baseline is pushed. The implementation task begins by verifying `main`, then performs the host wave and literal hot-discovery proof before launching component workers.
- Evidence: User direction on 2026-08-13.

### 2026-08-13 — URL-first evidence with optional free official discovery

- Status: `approved; implementation in progress`
- Context: Explicit DDGS and Benson's browser-driven DuckDuckGo path both failed on the current network. The operator can already supply and freeze URLs, and `official_federal` fetched usable material for four of five frozen queries without credentials or payment.
- Decision: Make user-selected URLs the primary evidence path, make `official_federal` the only default automated discovery transport, and accept an empty `search_transports` list for strictly URL-only runs. Remove DDGS and Serper from active code, configuration, credential loading, dependencies, and tests while retaining the narrow `SearchTransport` contract and official-source implementation.
- Rationale: This is the smallest reliable, free, provider-neutral research baseline. It avoids a broken scraper and finite or billing-enabled services without preventing a later measured broad-search experiment.
- Consequences: Staged may discover only CFPB and Federal Register material by default. URL-only runs receive an explicit no-discovery capability instruction and make no external search call. Broader discovery returns only after preserved benchmark evidence shows operator URLs plus official sources are insufficient.
- Supersedes: The DDGS-first/default choice in “First research transport is direct-first, with `ddgs` before Playwright,” and the disabled Serper candidate/promotion path in the search-reliability checkpoint. Historical failure and replay artifacts remain preserved.
- Evidence: User direction and authorization on 2026-08-13; frozen replay `20260813T174010Z-3687b586`; live Benson Playwright timeout on the same DuckDuckGo endpoint.

## Milestones

### 2026-08-13 — Milestone: Rapid plugin checkpoint implemented and verified

- Outcome: Added the fixed-root, per-run repo-local plugin host and delivered five ready isolated candidates: browser search, semantic retrieval, cross-encoder reranking, draft/critique refinement, and PDF/DOCX ingestion. The host supports only versioned typed slots, prompt files, and bounded local JSONL child processes; it rejects undeclared settings, incompatible slots, non-ready manifests, escaping paths, changed in-run files, oversized output, timeout, and provenance escalation.
- Verification: The repository suite reports 14 passing tests; isolated plugin suites report 5 browser-search, 3 semantic, 5 reranker, 9 document-ingestion, and 5 refinement tests; the frontend production build and whitespace checks pass. Running-app fixture activation/deactivation passes. Combined browser run `fd84f1b1262e4ecb977b49126e8db6af` freezes all five manifests and records successful semantic retrieval, reranking, refinement stages, model calls, sources, and both final answers. Final built-in-control browser run `7873aaaf046044e29e2c6ff17f4da2fa` also produces both answers after the last corrections. Frozen replay `20260813T201539Z-c0ddfcd5` produced fetchable authority for three of five preserved queries at zero reported cash cost.
- Promotion implication: Construction success does not promote any candidate. The checked-in TOML uses only built-ins; each plugin requires explicit per-run activation and a human-reviewed comparison of quality and resource/maintenance deltas before supported or default status.
- Corrections learned: Review found and tests now prevent whole-source truncation in no-plugin `full_context`, mutable plugin files within a run, blocked stdin escaping the timeout, reranker candidate/provenance escalation, loss of built-in lexical candidates, stale consecutive disk edits, and prompts that could suppress an enabled broader-search fallback.
- Next implication: Run one-candidate-at-a-time replay and lawyer review, then explicitly promote, park, or remove each probe. Do not expand this host into remote installation or a generalized workflow engine.

### 2026-08-13 — Milestone: Search reliability checkpoint implemented and verified

- Outcome: Implemented explicit frozen transport configuration, direct `official_federal` and experimental `serper` transports, the preserved DDGS baseline, fetch-backed first-useful fallback, model-visible outcomes, duplicate caching, a six-distinct-query turn bound, complete attempt tracing, and a no-model replay command. Both new candidates remain disabled by default.
- Verification: `uv run pytest -q` reports three passing tests; `npm --prefix web run build`, Python compilation, direct CFPB fetch, and whitespace checks pass. Corrected replay `20260813T174010Z-3687b586` fetched plausible Regulation B material for four of five frozen queries. Browser run `68f476b6bb00473dac4a1d247b259eef` completed the initial paired evaluation and an evaluated FCRA follow-up in which Staged made six official-federal attempts, loaded three sources, recorded one bound event, and answered while Raw and the pre-freeze judge remained isolated.
- Correction learned: The first live replay accepted the CFPB home-page navigation link because it was non-empty. Restricting CFPB extraction to actual `.search-result` containers and filtering obvious lexical noise made the replay threshold meaningful; the failed artifact remains preserved.
- Promotion implication: Construction passed, but lawyer review remains required. `official_federal` is not yet supported/default, Serper still needs an operator key and live quota/terms check, and DDGS needs changed-egress evidence rather than another identical retry.
- Affected areas: `SEARCH_RELIABILITY_PLAN.md`, `config/harness.toml`, `src/altbench/search.py`, `src/altbench/search_replay.py`, `src/altbench/harness.py`, `src/altbench/api.py`, source/contracts/provider support, focused fixtures/tests, and the four context-control files.
- Next implication: Review answer quality and replay usefulness before any promotion; otherwise leave candidates disabled or park them.

### 2026-08-13 — Milestone: Free search alternatives researched and checkpoint proposed

- Outcome: Three independent `gpt-5.6-sol / high` read-only web reviews and coordinator probes diagnosed the explicit-DDGS failure, compared current free search paths and terms, and produced `SEARCH_RELIABILITY_PLAN.md` without changing application code.
- Verification: The preserved run contains 68 `search_error` events across 34 research iterations; current DuckDuckGo HTTPS probes time out from this network; direct known-source fetch still works; the harness config's `search_backend` value is not used; and search failures are traced but not made model-visible.
- Decision implication: The smallest proposed correction uses the existing `SearchTransport` seam, adds disabled `official_federal` and `serper` candidates, makes transport order explicit and frozen, bounds repeated search after six unique queries, and replays five frozen queries before the literal browser proof. It does not require the plugin host or browser automation.
- Status: Proposed only. Application edits require explicit user approval of the search checkpoint.
- Affected areas: `SEARCH_RELIABILITY_PLAN.md`, `current.md`, `contextmap.md`, `decisions.md`.
- Next implication: Obtain approval or revision, then record authorization before implementation.

### 2026-08-12 — Milestone: First-demo plan and fresh-context handoff completed

- Outcome: Created `IMPLEMENTATION_PLAN.md` in thesis/payoff/demo/build/parked form and `FRESH_CONTEXT_PROMPT.md` for dependency-safe parallel execution after approval.
- Verification: The plan names the exact first-demo files, ownership waves, two-test verification surface, literal Regulation B browser script, direct live checks, and explicit exclusions; repository Markdown passes whitespace validation.
- Affected areas: `AGENTS.md`, `current.md`, `contextmap.md`, `decisions.md`, `IMPLEMENTATION_PLAN.md`, `FRESH_CONTEXT_PROMPT.md`.
- Next implication: Obtain user approval, then run the prepared prompt in a fresh task; no application code is created during planning.

### 2026-08-12 — Milestone: AltBench context control plane bootstrapped

- Outcome: Created the four repository state files and recorded a verified, selective comparison against DeepBench.
- Verification: Confirmed all four files exist, contain no template placeholders, and separate stable rules, live state, navigation, and history.
- Affected areas: `AGENTS.md`, `current.md`, `contextmap.md`, `decisions.md`.
- Next implication: Select the first real legal-work payoff before creating application code or a detailed build plan.

### 2026-08-13 — Milestone: First-demo implementation authorized and contracts frozen

- Outcome: The user explicitly authorized implementation by instructing this task to implement `FRESH_CONTEXT_PROMPT.md`; `IMPLEMENTATION_PLAN.md` now records approval, and Wave 0 created the installable Python/Vite skeleton plus fixed shared contracts.
- Verification: `uv sync --extra dev` and `npm install` completed successfully using Python 3.12 and the local PlayMaker dependency; ownership remains disjoint for the approved worker waves.
- Affected areas: `IMPLEMENTATION_PLAN.md`, `current.md`, `contextmap.md`, `decisions.md`, `pyproject.toml`, `uv.lock`, `.gitignore`, `src/altbench/__init__.py`, `src/altbench/contracts.py`, `web/package*.json`, `web/tsconfig*.json`, `web/vite.config.ts`, `web/index.html`, `web/src/types.ts`.
- Next implication: Dispatch Wave 1 sources/memory, harness runtime, and React interface implementers against the frozen contracts.

### 2026-08-13 — Milestone: First-demo implementation waves integrated

- Outcome: Completed the approved sources/Memory, candidate runtime, React interface, API/launcher/judge, and editable content chunks while preserving the Raw/Staged prompt, isolation, failure, evaluation, and trace invariants.
- Verification: `uv run pytest -q` reports two passing comprehensive tests; `npm --prefix web run build`, Python compilation, and whitespace validation pass. Coordinator review directly corrected model-directed tool-result re-entry, frozen Judge prompt use, provider enumeration, and Codex search invocation ordering.
- Affected areas: `src/altbench/`, `tests/`, `web/src/`, `prompts/`, `config/`, `README.md`, manifests and lockfiles.
- Next implication: Run the two required read-only Sol-high combined reviews, apply material corrections, then perform live DDGS/fetch and literal real-model browser verification.

### 2026-08-13 — Failed approach: explicit DuckDuckGo DDGS live search returned no results

- Status: `failed environment probe`
- Context: The approved verification requires one live search and direct fetch using pinned base `ddgs` with the explicit `duckduckgo` backend.
- Attempts: First queried `site:consumerfinance.gov Regulation B adverse action notice 1002.9`; then changed the query to the broader `CFPB Regulation B adverse action notice specific reasons timing`. Both calls raised `ddgs.exceptions.DDGSException: No results found` from `ddgs==9.6.1` on 2026-08-13.
- Evidence: Both probes used `DuckDuckGoSearchTransport`; a separate direct load of the known CFPB § 1002.9 URL succeeded with 29,551 extracted characters and SHA-256 prefix `ca9bad859ebe`.
- Consequence: Stop identical DDGS retries under the Progressive Context Shaping two-attempt rule. Preserve the diagnostic and degraded Answer path. A changed transport condition or browser fallback needs separate evidence or direction because browser automation remains parked in the approved checkpoint.

### 2026-08-13 — Milestone: First end-to-end AltBench checkpoint verified

- Outcome: Completed the approved implementation, two independent Sol-high reviews, material correction wave, full automated checks, live source acquisition, and literal browser workflow with real candidate and judge models.
- Verification: `uv run pytest -q` reports exactly two passing integration tests; `npm --prefix web run build` passes. Live CFPB § 1002.9 fetch returned 29,551 characters. The browser run used the visibly selected `chatgpt / gpt-5.6-terra / low` candidate after the default OpenCode credential honestly produced no-answer. Raw and Staged produced isolated answers, Answer-now stopped optional work at a safe point, paired blinded evaluation scored them 93.0 and 74.0, and an evaluated broadcast follow-up displayed score deltas of +3.0 and +0.2 plus incremental calls and latency.

- Material evidence: The judge correctly identified Staged's wrong counteroffer timing while preserving both candidate answers. A live judge schema failure was corrected by requiring both neutral candidate labels, with regression coverage added inside the existing demo-flow test. `ddgs==9.14.4` still returned no explicit DuckDuckGo results, while direct fetch remained successful and the Staged arm degraded to Answer.
- Affected areas: application source, web UI, prompts/config, two integration tests, README, lockfiles, and the four context-control files.
- Next implication: Obtain human lawyer feedback on the preserved run before adding browser search fallback, changing the default provider credential, or introducing another harness mechanism.

### 2026-08-13 — Milestone: URL-first and official-federal-only checkpoint verified

- Outcome: Made operator-supplied URLs the primary evidence path, retained `official_federal` as the sole free default discovery transport, made an empty transport list a supported strict URL-only mode, and removed DDGS and Serper from active code, configuration, credentials, dependencies, and tests.
- Verification: `uv run pytest -q` reports three passing tests; the frontend production build, Python compilation, live official-federal search/direct CFPB retrieval, browser console inspection, and whitespace checks pass. Browser run `beb51fcbe27840c38908bb21639c4db2` loaded CFPB Circular 2022-03 through `official_federal` and produced both answers. Browser run `28d3c402d2144286a3b7ed846beebea9` froze `search_transports = []`, produced both answers in the supplied-source-only path, and emitted no search or research-unavailable event.
- Affected areas: `README.md`, `SEARCH_RELIABILITY_PLAN.md`, `config/harness.toml`, candidate prompts, search/replay/source/provider/harness modules, dependency locks, comprehensive tests and fixtures, and the context-control files.
- Next implication: Use URL selection plus optional official discovery in ordinary runs; require observed, lawyer-relevant evidence gaps and a separately bounded experiment before adding broad general-web search again.

### 2026-08-13 — Fetchability is mechanical; relevance selection is an explicit experiment

- Status: `approved for separate-task implementation`
- Context: Lexical run `56ee741c652145a3a4004af5f5133a3e` silently discarded every memory request, repeatedly fetched one collateral Federal Register source, and scored Staged 49.9. Full-context run `afa613900d1847dea6a6e05a6306a06c` restored grounding but first-fetchable archived/collateral research contributed new errors. The user challenged a proposed infrastructure relevance gate and agreed that relevance itself should be tested.
- Decision: Infrastructure decides only whether a source can be mechanically retrieved with non-empty text and preserved provenance. Keep `first_fetchable` as the frozen control and add a switchable `model_selected` condition in which the selected candidate model sees bounded search-result metadata and explicitly chooses a run-frozen result ID to fetch. Judge and lawyer review determine post hoc whether the source was legally useful. Do not hardcode legal relevance, suppress sources through hidden policy, or use a stronger helper model.
- Rationale: Conflating fetch success with relevance hides the mechanism AltBench is supposed to measure. Separating discovery, selection, fetch, use, and evaluation makes relevance observable without moving legal judgment into infrastructure.
- Consequences: The same checkpoint must repair the exact structured memory-operation contract, expose malformed operations, deduplicate source acquisition, stop no-progress loops, replace repeated same-stage notes, preserve usable answers, and display frozen run identity. `model_selected` remains disabled by default until comparative lawyer-reviewed evidence justifies promotion.
- Evidence: Persisted runs `56ee741c652145a3a4004af5f5133a3e` and `afa613900d1847dea6a6e05a6306a06c`; `src/altbench/stages.py`, `src/altbench/harness.py`, `src/altbench/search.py`, and frozen run artifacts inspected on 2026-08-13; user agreement and planning request on 2026-08-13.

### 2026-08-13 — Experiment-reliability parallel handoff approved

- Status: `approved`
- Context: The user requested a build plan and paste-ready prompt optimized for speed, with parallel Sol Light implementers, one Sol High reviewer, and corrections returned to the original implementers.
- Decision: Execute `experiment-reliability.handoff-prompt.md` in a separate task using three disjoint `gpt-5.6-sol / low` chunks in one shared tree, followed by one combined read-only `gpt-5.6-sol / high` review and a parallel correction wave routed by file ownership. The coordinator alone owns shared integration files and final repository/browser verification.
- Rationale: The protocol, runtime, and provenance interface have disjoint write scopes once the contract in the plan is frozen. Parallel implementation reduces elapsed time while one high-effort combined review catches cross-component failures before integration.
- Consequences: This planning task creates only the plan, progress file, prompt, and control-plane updates. No application implementation, commit, push, deployment, or plugin promotion is authorized here. The handoff prompt carries explicit authorization for its separate implementation task.
- Evidence: `experiment-reliability.handoff-plan.md`, `experiment-reliability.handoff-progress.md`, and `experiment-reliability.handoff-prompt.md`; user direction on 2026-08-13.

### 2026-08-13 — Experiment-reliability implementation and correction waves accepted

- Status: `implemented and accepted`
- Decision: Preserve `first_fetchable` as the checked-in mechanical control and expose `model_selected` only as an explicit TOML-selected experiment over bounded current-turn result IDs. Malformed structured work is visible, identical memory results and duplicate source acquisition do not create progress, model-selected fetches honor the configured per-query cap, and two consecutive no-progress iterations advance toward Answer while preserving the latest usable candidate answer.
- Review corrections: The combined Sol High review identified timeout loss of a pending answer, repeated identical reads creating false progress, a fetch-cap bypass, an existing token-match result suppression rule that acted as hidden relevance policy, and silent malformed outer fields. The original protocol/runtime owners corrected all five within their frozen scopes; no cross-contract redesign was required.
- Evidence: Coordinator-focused checks passed with 13 protocol tests, 12 runtime/search tests, and 1 provenance test; the integrated Python suite reports 39 passed, and Python compilation, frontend production build, and whitespace validation passed. Evaluated browser run `bd29b939a9fc49d6bf00318cc79b7ed9` proved frozen condition display and paired scoring. Research run `bfe14b5a30eb4cdaa060271f7831c84b` proved search before model-selected fetch, full loaded-source provenance, duplicate/rejection events, two no-progress bounds, Raw isolation, and two final answers while the checked-in starter remained `first_fetchable`.

### 2026-08-13 — Search-policy collision and changing-work loop corrected

- Status: `implemented and verified`
- Context: Live `first_fetchable` run `0d98b97c163448209339e35f884d2da0` made 20 Staged calls over 156.7 seconds. A shared schema invited model-selected fetch IDs in every stage, the host rejected 12 requests under the mechanical control and mislabeled them stale, and Analyze consumed the search budget. The first correction run `3a2f432698b94e0a89b5aa3776dffa8b` removed search/fetch collisions but exposed 11 changing memory-work calls in Analyze before cancellation.
- Decision: External discovery and result selection are Research-only capabilities. Stage schemas omit unavailable fields; `first_fetchable` performs only automatic mechanical fetches, while `model_selected` alone exposes bounded result-ID selection. A catalog is progress only when the active policy can use it. Freeze and trace `max_iterations_per_stage = 3` so changing tool requests cannot evade duplicate/no-progress detection.
- Rationale: These are execution-mechanics guards, not legal relevance policy. They make the selected experimental condition operate as labeled while bounding weak-model churn without adding a hidden ranker, helper model, or generalized workflow engine.
- Verification: The repository reports 42 passing Python tests, successful Python compilation and frontend production build, and clean whitespace validation. Final live run `c8c271eff8e54a65bf91bc9227a4c44e` answered in five Staged calls over 40.2 seconds with search confined to Research, zero fetch rejections or diagnostics, a traced three-call Research bound, both answers visible, and no browser console warnings or errors.
- Next implication: Compare `first_fetchable` and `model_selected` through matched lawyer-reviewed repetitions. Do not infer relevance quality from this correctness proof or silently change the checked-in control.

### 2026-08-13 — Full-context capability mismatch parked without experimental promotion

- Status: `known bug; intentionally deferred`
- Context: Full-context runs `5f20491f44164ac091178f3ee5d84ce7` and `f3ecd0bc5f754552b4b720639b0689cd` supplied complete source text and advertised no memory operations, but the shared model schema and request still required and encouraged list/search/read work. Both runs produced answers while recording five rejected operations and making four and six Staged calls.
- Decision: Do not spend the current checkpoint correcting the full-context schema. Preserve the defect as known and parked so work may continue on other retrieval/plugin experiments.
- Qualification: The defect does not prevent answer delivery, but it changes calls, latency, diagnostics, stage iterations, and potentially answer content. Therefore affected full-context runs must not be treated as clean comparative evidence or included in memory-strategy averages until the capability contract is corrected and verified.
- Revisit trigger: Before relying on `full_context` as a benchmark condition, omit `memory_operations` from the schema and prompt whenever the prepared Memory view exposes none, retain the field for actual retrieval strategies, add regressions for both paths, and verify a zero-diagnostic strict local-file-only run.
- Evidence: Frozen run traces for `5f20491f44164ac091178f3ee5d84ce7` and `f3ecd0bc5f754552b4b720639b0689cd`; user direction on 2026-08-13.

### 2026-08-13 — Full-context capability correction handoff approved

- Status: `approved for separate Sol Medium execution`
- Context: After reviewing the verified impact of the parked bug, the user reversed the deferral and requested a build plan plus a paste-ready prompt for one Sol Medium agent.
- Decision: Execute `full-context-capability-fix.handoff-prompt.md` as one narrow sequential correction. Reuse `MemoryView.available_operations`; change only stage schema/parsing/request behavior plus focused protocol and assembled regressions; preserve lexical operations and every unrelated experiment boundary.
- Acceptance: Automated checks must pass, then one strict local-file-only `full_context` browser run with `research.transports = []` must produce both answers, empty Staged diagnostics, no memory operation events/errors/rejections, and model-call schemas without `memory_operations`.
- Consequences: This planning task changes no application code. The handoff prompt carries implementation authorization for the separate task. Full-context scores remain excluded until acceptance passes.
- Supersedes: The implementation deferral in “Full-context capability mismatch parked without experimental promotion”; that entry remains as historical evidence and still governs existing contaminated runs.
- Evidence: `full-context-capability-fix.handoff-plan.md`, `full-context-capability-fix.handoff-progress.md`, `full-context-capability-fix.handoff-prompt.md`; user direction on 2026-08-13.

### 2026-08-13 — Full-context capability boundary corrected

- Status: `implemented; browser acceptance pending`
- Decision: A stage exposes and parses `memory_operations` only when its prepared `MemoryView.available_operations` is non-empty. Raw and `full_context` calls omit the field and canonical operation example and ignore forbidden provider-returned memory work; lexical and plugin-backed capable calls retain the constrained operation protocol and visible malformed-work diagnostics.
- Rationale: The prepared Memory view is the existing authoritative capability signal. Enforcing it at the stage schema/parser/request boundary removes impossible work without changing harness loops, memory strategies, contracts, or trace semantics.
- Verification: The unavailable-capability regression failed first against the unconditional implementation, then 14 stage-protocol and 29 combined focused tests passed. Full automated verification reports 44 passing Python tests, successful Python compilation and frontend production build, and clean whitespace validation.
- Supersedes: The implementation deferral in “Full-context capability mismatch parked without experimental promotion.” Historical affected runs remain contaminated evidence; promotion or comparative use still awaits the strict browser acceptance run.

### 2026-08-13 — Milestone: Full-context capability correction accepted

- Outcome: Completed the narrow capability-aware stage correction without changing contracts, harness loops, Memory implementations, research policy, prompts, configuration files, or UI code. Raw and `full_context` calls now omit impossible memory work while capable lexical/plugin paths retain it.
- Verification: The repository reports 44 passing Python tests, successful Python compilation and frontend production build, and clean whitespace validation. Strict local-file-only browser run `263094fef1cf49f7935a8ab09be5d5d3` used `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, `full_context`, and no research transports; both answers are non-empty, all sources are local text, all staged prepared views advertise no operations, all model schemas omit `memory_operations`, no memory operation/error/rejection event exists, and Staged diagnostics are empty.
- Supersedes: The browser-acceptance-pending status in “Full-context capability boundary corrected.” Historical contaminated full-context runs remain excluded, but new runs under the corrected capability boundary may be used as comparative evidence.
- Next implication: Resume matched Raw-versus-Staged full-context repetitions and lawyer review before drawing quality or promotion conclusions.

### 2026-08-13 — Final Answer is single-channel; intermediate note handoff is an explicit ablation

- Status: `approved for separate Sol Medium implementation`
- Context: Three matched full-context runs produced Raw/Staged scores of `87.75/92.25`, `41.75/31.3`, and `91.9/46.1`. Both arms' final Answer schemas required hidden `notes` even though only `answer` was displayed and judged. Staged raw outputs show visible-answer/hidden-notes character pairs of `5544/770`, `562/3334`, and `620/2254`; the hidden notes in the low runs contain much of the omitted legal analysis. Raw exact output and OpenAI-compatible finish metadata were not preserved at the common `model_call` boundary.
- Decision: Every Raw and Staged final Answer schema will expose only `answer`. Analyze, Research, and prompt-plugin notes remain a valid Staged mechanism. Add a default-preserving, run-frozen `carry_stage_notes` boolean that varies only whether intermediate notes enter later active context while preserving note generation and trace visibility in both conditions. Preserve exact successful call output for both arms plus OpenAI-compatible `finish_reason` and reported usage.
- Rationale: Removing an unconsumed hidden final-output channel repairs measurement rather than choosing an experimental winner. Varying intermediate note handoff separately makes its causal contribution observable without changing prompts, note-generation work, sources, Memory, research policy, or model selection.
- Acceptance: Fail-first protocol and lifecycle regressions, full repository checks, and two sequential strict local-file-only browser runs must prove carried and withheld conditions, answer-only final schemas, retained intermediate note schemas, exact `model_call.raw_output`, provider termination evidence, visible frozen condition labels, and nonempty Raw/Staged answers.
- Consequences: Historical three-run averages are contaminated and cannot be treated as model-quality or notes-quality evidence. After implementation acceptance, run the preregistered three matched carried-versus-withheld pairs with alternating order, the same blinded judge, independent human review, resource deltas, and Raw variance as the control sentinel.
- Evidence: `answer-output-integrity.handoff-plan.md`, `answer-output-integrity.handoff-progress.md`, `answer-output-integrity.handoff-prompt.md`; historical runs `0a1f11b725c24621b601771e4550c00d`, `b931ded9181b410a95a9b88268bb6f95`, and `1cd1399ced6c4d348c65712d74e3f5f9`; user direction on 2026-08-13.

### 2026-08-14 — Milestone: Answer output integrity and stage-note ablation accepted

- Outcome: Raw and Staged final Answer calls expose only `answer`. Intermediate Analyze, Research, and prompt-plugin notes remain generated and traced. `carry_stage_notes` now controls only whether those notes enter later active context and is frozen in the run condition and snapshot.
- Evidence: The focused suite reports 35 passing tests and the full suite reports 48. Python compilation, the frontend production build, and whitespace validation pass. Browser runs `ddebedcac7504bd3be6c6b6ee78a44e1` and `f2612d8ddfb9487598e8c49aa1a1c030` produced both answers with carried and withheld labels, answer-only final schemas, retained intermediate note schemas, exact successful call output, finish reasons, local-only sources, disabled research, and no console errors.
- Consequence: The historical contaminated score averages remain excluded. The preregistered matched-pair quality experiment is now unblocked, but this mechanics checkpoint does not establish whether carrying notes improves legal quality.

### 2026-08-14 — Run History uses artifacts as the experimental source of truth

- Status: `planned for separate Sol Medium implementation`
- Context: Three matched replay runs required manual artifact lookup and average calculation. The operator wants durable configuration-to-score comparison, timestamps for later trend analysis, sortable and grouped views, commentary, CSV export, and a way to remove an observation from analysis without losing evidence.
- Decision: Project existing immutable run artifacts into one observation per `(run_id, turn)`. Group identical operator-controlled configurations with a deterministic Setup ID. Add basic sorting, UTC timestamps displayed locally, per-run judge and operator commentary, application revision, derived CSV, and reversible exclude/restore. Keep mutable annotations in `.altbench/run-history.json` outside run traces.
- Rationale: The artifacts already contain the necessary evidence. A derived page and export prevent a duplicate CSV ledger from drifting while giving the operator a usable experimental notebook. Reversible exclusion protects auditability better than deletion.
- Boundaries: No database, cache, background indexer, arbitrary grouping, saved filters, charts, statistical claims, automatic winner selection, permanent deletion, prompt changes, or candidate/judge behavior changes. Setup ID excludes timestamps and application revision so the same configured condition can be tracked across time; revision remains visible as separate evidence.
- Acceptance: Existing artifacts load after restart; the three known repeated trials group to Raw `91.42`, Staged `92.87`, and difference `+1.45`; sorting, exclude/restore, annotations, CSV, UTC/local timestamps, and artifact immutability pass automated and literal browser checks.
- Evidence: `run-history.handoff-plan.md`, `run-history.handoff-progress.md`, `run-history.handoff-prompt.md`; user direction on 2026-08-14.

### 2026-08-14 — Run History implementation complete pending literal acceptance

- Status: `implemented; full verification and browser acceptance pending`
- Outcome: Added an artifact-only history projection, one atomic annotation file, exact-configuration Setup IDs and included-only averages, application revision capture, validated history and CSV endpoints, and a two-view browser ledger with sorting, local timestamps, expanded evidence, notes, and reversible exclusion.
- Evidence: The fail-first import check behaved as required; 9 history regressions and 12 combined history/API/provenance tests pass; both browser implementation checkpoints pass the production build.
- Boundaries preserved: No historical artifact is edited, no private prompt/source/answer/judge-input text is exposed, and no database, chart, analytics engine, saved filter, permanent deletion, or candidate/judge behavior change was added.
- Next implication: Full repository checks and the existing-artifact browser script must pass before this milestone is accepted.

### 2026-08-14 — Milestone: Run History and experimental ledger accepted

- Outcome: Existing immutable run artifacts now reconstruct into sortable per-turn observations and exact-configuration groups after restart. Reversible annotations affect included-only averages and derived CSV without changing any run artifact.
- Verification: 57 Python tests, Python compilation, the Vite production build, and whitespace validation pass. Browser acceptance confirmed all seven two-way sorts, complete safe details, CSV download and UTF-8 parsing, exclusion-adjusted averages, restoration with retained note, unchanged hashes for `events.jsonl`, `starting-snapshot.json`, both answer files, and the judgment file, and no browser console warnings or errors.
- Experimental evidence: Setup `46b7655fbdeb` contains the three named evaluated repetitions plus one matching unevaluated observation. Numeric-score means are Raw `91.42`, Staged `92.87`, difference `+1.45`; the unevaluated observation remains visible and does not become a zero score.
- Safety: The public history API and CSV contain hashes, descriptors, scores, findings, and commentary but no full prompt text, source text, candidate answers, raw model output, judge input, or credentials.
- Supersedes: “Run History implementation complete pending literal acceptance.”

### 2026-08-14 — Plan readable two-setup comparison instead of hash-led comparison

- Status: `planned; implementation not started`
- Context: Run History correctly groups exact configurations, but 61 observations now project into 41 Setup IDs. The hash proves equality but does not tell the operator which selected value changed. Initial experiments are intended to vary no more than one independent variable.
- Decision: Add a read-only comparison for exactly two selected setup groups. Show compact readable condition summaries in grouped rows, list only differing frozen fields, treat missing historical fields as unknown, retain exact safe hashes in details, suppress the derived Harness hash when readable TOML selections explain it, and warn when more than one variable changed.
- Rationale: Pair selection scales with history size because the operator sees one bounded difference list instead of an all-pairs matrix. It also catches accidental multi-variable experiments without adding saved views, labels, analytics, or persistence.
- Acceptance: Existing setups `46b7655fbdeb` and `519cfb4e5552` report exactly one change, Carry stage notes Off versus On; a materially different pair reports all readable differences and a multi-variable warning; existing artifacts remain unchanged.
- Boundaries: No all-pairs matrix, comparison persistence, experiment-label system, new endpoint, new dependency, Setup ID change, CSV change, run mutation, causation claim, or automatic winner.
- Evidence: `run-history-comparison.handoff-plan.md`, `run-history-comparison.handoff-progress.md`, `run-history-comparison.handoff-prompt.md`; user direction on 2026-08-14; planning preflight with 10 focused Python tests and a successful Vite build.

### 2026-08-14 — Readable two-setup comparison implemented pending acceptance

- Status: `implemented; full verification and browser acceptance pending`
- Outcome: Setup groups now expose their safe question and model identity, sort newest-first in the browser, show compact selected-value summaries, and let the operator compare at most two groups through a changed-field-only panel. The panel preserves unknown historical values, suppresses the derived Harness hash when a readable field explains it, and warns when multiple variables changed.
- Evidence: The new group-identity assertions failed first with two expected `KeyError` results, then all 9 history tests passed. TypeScript and the Vite production build pass without a new dependency.
- Boundaries preserved: No Setup ID, CSV, API route, annotation, prompt, run artifact, candidate/judge behavior, dependency, or user-owned Harness setting changed.
- Next implication: Full repository verification and the existing-artifact browser script must pass before this milestone is accepted.

### 2026-08-14 — Milestone: Readable two-setup comparison accepted

- Outcome: Run History now explains exact setup groups through readable newest-first summaries and a bounded two-selection comparison. It lists only changed frozen fields, distinguishes missing historical values from known empty values, suppresses derived Harness-hash noise when a readable selection explains it, and warns when more than one variable changed.
- Verification: The full repository reports 57 passing Python tests, successful Python compilation, a successful Vite production build, and clean whitespace validation. Browser acceptance showed setup `46b7655fbdeb` versus `519cfb4e5552` as exactly one change, Carry stage notes Off versus On; a materially different pair showed four named changes and the clean-experiment warning; third-selection, clear, historical Unknown, keyboard focus, narrow overflow, exact audit details, and clean-console checks passed.
- Safety: The comparison stayed read-only. SHA-256 checks for all 78 files across the five run directories represented by the known pair were identical before and after acceptance. No annotation, CSV, Setup ID, API route, prompt, candidate/judge behavior, dependency, or Harness configuration changed.
- Supersedes: “Readable two-setup comparison implemented pending acceptance.”
### 2026-08-14 — Individual plugin trials complete; no plugin promoted

- Status: `experimental evidence recorded; promotion pending lawyer review`
- Context: The operator requested three isolated trials of every ready plugin except document ingestion. A fair comparison required three fresh built-in `lexical_tools` controls because no clean matching controls existed.
- Outcome: All 15 runs produced Raw and Staged answers and completed blinded evaluation with no plugin diagnostics. Built-in Raw/Staged averaged `91.67/60.75`. Browser search averaged `88.40/58.77`; semantic retrieval `89.23/67.82`; cross-encoder reranking `92.70/68.87`; refinement `90.58/67.97`.
- Resource evidence: Relative to the built-in Staged control, semantic retrieval added about `194.68` seconds mean latency; reranking added `18.46` seconds and `17,994` tokens; refinement added `1.67` calls, `5.00` seconds, and `22,717` tokens. Browser search reduced Staged quality by `1.98` points.
- Consequence: Do not promote a plugin from automated scores alone. Park browser search on current evidence. Keep semantic retrieval, reranking, and refinement disabled pending lawyer review and diagnosis of the shared `lexical_tools` quality gap. The checked-in/user-active Harness is restored to built-ins, `full_context`, carried stage notes, and `first_fetchable`.

### 2026-08-14 — Plugin score batch invalidated by shared retrieval and execution faults

- Status: `audit complete; correction not yet authorized`
- Context: A clean-eyes review inspected all 15 traces, exact answer artifacts, judge inputs, blinded mappings, findings, and the official CFPB regulation text after the plugin scores appeared implausibly low.
- Finding: The built-in lexical search requires an exact contiguous phrase, while model-generated multi-term queries returned empty results. Most reads started at offset zero and exposed CFPB navigation instead of the relevant authority. The built-in plugin candidate generator selected the earliest common-term match and usually supplied only one `0:900` header chunk per source. Browser search returned no usable hit. Semantic retrieval timed out 11 times. The reranker usually received only the two bad header candidates. Stage bounds or other traced failures affected 14 of 15 runs, but the History-level diagnostics field did not show them.
- Judge audit: Every judge input contains the exact saved Raw and Staged answers. Candidate order was Raw-first in nine runs and Staged-first in six. The official CFPB text confirms the main repeated judge findings about when prequalification becomes an application, the 30-day and 90-day notice rules, the right-to-request-reasons option, required notice content, and actual principal reasons.
- Decision: Treat the 15-run batch as invalid for plugin promotion, rejection, or a conclusion about the staged architecture. Keep all plugins disabled. Do not rerun the full matrix until a bounded correction to source-body extraction, lexical passage search, and diagnostic projection is approved and verified.
- Supersedes: The evidentiary conclusion in “Individual plugin trials complete; no plugin promoted.” Its run IDs, scores, and resource measurements remain historical facts, but they do not support parking or promoting a candidate.

### 2026-08-14 — Retrieval-reliability repair and matched rerun approved

- Status: `planned for separate parallel implementation`
- Context: After reviewing the audit reasoning, the user approved removal of site navigation from fetched regulation text, token-based lexical search, repaired built-in candidates, trace diagnostics in Run History, a deterministic retrieval probe as the first block, and matched replacement trials. The user corrected the requested worker routing from Luna to Terra High implementers with Sol Light or Medium support.
- Decision: Execute `retrieval-reliability-repair.handoff-prompt.md` with a Sol Medium coordinator, Terra High implementation workers, and one separate Sol Medium combined reviewer. The deterministic fail-first contract runs alone. Three disjoint root repairs then run in parallel, followed by two disjoint plugin repairs, live readiness gates, combined review, full checks, a literal browser smoke test, and three sequential evaluated trials for each of five non-document conditions.
- Required plugin correction: Browser search must stop using the currently blocked DuckDuckGo HTML page and pass a live CFPB-result gate. Semantic retrieval must sample sources fairly under an explicit 32-chunk bound and complete two live calls inside 25 seconds. These corrections are required because source and lexical repairs alone would leave the replacement experiment contaminated.
- Boundaries: No prompt, rubric, judge, provider, model, effort, legal policy, plugin protocol, source provenance schema, dependency, persistent plugin process, database, deployment, commit, push, or historical-artifact mutation. Restore the exact original Harness bytes after the experiment.
- Evidence: `retrieval-reliability-repair.handoff-plan.md`, `retrieval-reliability-repair.handoff-progress.md`, and `retrieval-reliability-repair.handoff-prompt.md`; focused preflight with 10 passing root tests, 5 passing browser-plugin tests, 3 passing semantic-plugin tests, successful Vite build, live CFPB DOM inspection, semantic timing probes, and browser transport probes.

### 2026-08-14 — Retrieval-reliability implementation review found live acceptance defects

- Status: `implementation not accepted; no repair applied in this review`
- Verification: The root suite reports 61 passing tests. The frontend build, Python compilation, whitespace check, and all four plugin suites pass. Live CFPB loading starts at the regulation text. Two semantic calls score 32 chunks, cover both sources, and finish in about 11 seconds. Historical browser and semantic failures appear in the visible Run History Diagnostics sections.
- Defects: The live benchmark-shaped lexical query returns five overlapping § 1002.9 search slices, and all eight built-in candidates also come from that small area; § 1002.2 prequalification authority is absent. A synthetic HTML probe proves that `<br>` can corrupt target-depth tracking and include a later non-chrome element outside `content__main`. The browser-search live query returns Brave HTTP 429, while the automated suite does not exercise the Brave response transport/parser through a fixture or mocked response as the approved plan required.
- External blocker: A literal browser run `7b6d4132278d4858aa96a682e7dc13b6` loaded both cleaned CFPB sources, but both arms returned no answer because `opencode-zen / deepseek-v4-flash-free` returned HTTP 401 `Invalid API key`.
- Consequence: Do not treat the repair as accepted and do not start the 15 matched replacement trials. First correct and verify retrieval diversity and HTML target scoping, add the missing deterministic Brave path test, pass the live browser-search gate, and restore valid credentials for the frozen provider condition.

### 2026-08-14 — Milestone: Supersede OpenCode Zen and accept retrieval repairs

- Status: `accepted; matched replacement trials remain separate`
- User direction: Do not use OpenCode Zen. Use DeepSeek V4 Flash through DeepSeek or NeuralWatt. The current default is `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`; selectors remain operator-controlled.
- Retrieval correction: Main-content depth now treats HTML void elements correctly. Bounded lexical selection represents every matching source, suppresses heavily overlapping windows, and prefers passages that add uncovered query terms. The live CFPB query now includes both source IDs plus prequalification, specific-reasons, and counteroffer material with exact offsets.
- Search correction: Brave's IP-wide HTTP 429 made it unsuitable on this machine. The browser-search plugin now performs one bounded Yahoo HTML request with no key, parses the response locally with JavaScript disabled, decodes Yahoo result redirects, and keeps the existing plugin protocol and honest error behavior. The required live query returned CFPB, eCFR, Cornell, and Federal Reserve results in under two seconds.
- Verification: New regressions failed before production changes and now pass. The full root suite reports 63 passing tests. Python compilation, whitespace validation, the frontend production build, and all four plugin suites pass. Live Yahoo search returns CFPB, eCFR, Cornell, and Federal Reserve results in under three seconds. Literal run `7ad5b44b613f48598ef0e9ad025d99cd` used the NeuralWatt default, froze cleaned CFPB sources, produced both Raw and Staged answers, enabled Evaluate, and recorded no stage, plugin, memory, source, or search error.

### 2026-08-14 — Repaired 15-run matched plugin rerun complete

- Status: `experiment complete; no plugin promoted`
- Scope: Three evaluated NeuralWatt DeepSeek V4 Flash trials each for built-in lexical control, browser search, semantic retrieval, cross-encoder reranking, and refinement. The question, cleaned Regulation B sources, prompt hashes, carried stage notes, `first_fetchable` research selection, provider, model, and effort were frozen across conditions.
- Scores: Mean Raw/Staged scores were control `87.95/80.47`, browser `88.40/74.62`, semantic `92.65/72.90`, reranker `90.62/64.13`, and refinement `89.83/77.00`. Overall Raw/Staged was `89.89/73.82`; Staged won 2 of 15 trials.
- Audit: All 15 included runs produced both answers, used cleaned starting sources, completed plugin calls without failure, preserved exact Raw and Staged answers in neutral-label judge inputs, and completed blinded judgments. Semantic requests used the 32-chunk cap and returned eight candidates. Reranker requests received and returned eight exact-offset candidates. Browser search was configured in all three browser trials but was invoked in only one.
- Exclusions: Five initial parallel attempts had NeuralWatt HTTP 429 candidate-call failures: `994f44a33f84452fa4d5f7c00cca7f9e`, `fd0bf70e6ab44f3aac8fb688b71341a4`, `b7f5aff8b6e44468b4ccdc054bee0e8a`, `1e87404deed34888943d86180a50b7b5`, and `bb49219e232f46f09a38d7bfe51329a3`. Replacement `c7875e49040947829ee116f05bf4f09a` was excluded because the final stage returned malformed `memory_operations`. These attempts were not evaluated or included.
- Parallelism finding: Five simultaneous AltBench runs were not safe for the provider because each run already executes Raw and Staged work concurrently. One candidate run at a time avoided further 429 failures; independent judge evaluations could run concurrently.
- Interpretation: The repaired plugins did not improve mean Staged quality over the control in this sample. Recurring answer defects were missing or wrong counteroffer timing, omitted mandatory notice fields, confusion between the 60-day request period and 30-day response period, and treating four reasons as a hard cap. The reranker mean was dominated by one clean but only 87-word Staged answer scored `36.35`; this was model-output variance, not a wrapper or judge defect.
- Limits: Fourteen included runs reached the configured three-call Analyze or Research iteration bound and still continued to a final Answer as designed. With only three trials per condition and high Staged variance, this evidence supports no promotion and a focused Answer-stage diagnosis, not a permanent rejection of any plugin.

### 2026-08-14 — Plugin rerun loss has two distinct context failures

- Status: `diagnostic evidence recorded; correction not yet planned`
- Verified input difference: Raw's final Answer always received the two complete Regulation B sources in a `52,150`-character prompt. Staged received a variable bounded reconstruction averaging `35,780` characters, composed mainly of model-written stage notes, accumulated selected slices, and plugin context. The plugins usually rearranged the same two sources rather than adding new authority; browser search added Appendix C in only one trial.
- Coverage loss: The 60-day request-for-reasons window reached only 5 of 15 Staged final Answer inputs, while it was present in all Raw inputs. Federal-agency content reached 11 Staged inputs and creditor-name/address content reached 9. The bounded slices sometimes ended in the middle of the controlling notice-content provision.
- Handoff loss: The correct 90-day counteroffer rule was present in all 15 Staged final inputs but appeared in only 7 final answers. A reference to the right-to-request-reasons path was present in all 15 inputs but appeared in only 6 answers. Correct no-fixed-number guidance was present in 10 inputs but survived in only 3 answers. This is direct evidence of final-stage/interstage fidelity loss, not a retrieval-only failure.
- Compression and variance: Raw answers averaged 917 words and Staged answers 617. The clean reranker outlier stopped normally after 87 words. Answer length and score were associated in this batch, but no length threshold or causation rule is adopted.
- Contract mismatch: Every Staged final Answer call exposed `memory_operations` beside `answer`, contrary to the accepted answer-only schema decision. Only one trial used this field and its second answer was longer, so the mismatch requires repair but does not explain the broad score pattern by itself.
- Consequence: Do not interpret this experiment as evidence that more relevant source material inherently harms quality. For this two-source benchmark, the full packet already fits in context. Selective retrieval adds little information upside and creates coverage, duplication, and compression risk. Separate a minimal final-answer fidelity repair from any later plugin rerun.

### 2026-08-14 — Librarian identity, boundary, and multi-agent checkpoint approved

- Status: `approved for one-shot execution in a fresh task`
- Context: The operator wants an automated, reusable legal-document search
  component that helps a model find the right authority quickly. The operator
  accepted the Karpathy-inspired hybrid direction, named the component
  **Librarian**, selected Regulation B and the FCRA as complementary first laws,
  required best-effort answers despite search failure, and requested a
  multi-agent plan plus one prompt that can run to completion.
- Decision: Build Librarian as a standalone, repository-local command plugin in
  the existing `research_transport` slot. It searches a small canonical local
  catalog of authority metadata and unreviewed issue-routing cards, then returns
  bounded official URLs. The existing host remains responsible for URL fetch,
  full text, final URL, timestamp, hash, trace, and graceful degradation.
- Search boundary: Librarian discovery happens before a document enters the
  Staged source store. `full_context` and `lexical_tools` operate after loading.
  The existing semantic-retrieval plugin is a separate downstream `retriever`
  over frozen loaded source chunks; it does not search Librarian's catalog and
  remains disabled in this checkpoint.
- Bounded scope: Regulation B/ECOA application status, adverse action,
  counteroffers, specific reasons, automated underwriting, notices, retention,
  and protected-basis evaluation; FCRA consumer-report classification,
  permissible purpose, adverse-action notice, and risk-based pricing through
  the named U.S. Code, Regulation V, CFPB interpretation/model-form, and CFPB
  guidance records in `librarian.handoff-plan.md`.
- Runtime decision: Use a deterministic standard-library in-memory ranker with
  citation, phrase, alias, and token overlap. No model, embeddings, SQLite, QMD,
  vector database, graph, server, daemon, or query-time network call is part of
  version `0.1.0`. Unsupported questions return honest empty results.
- Safety and experiment status: Librarian never decides the legal answer,
  routing notes are not authority, failures do not suppress Answer, the plugin
  remains disabled by default, and technical readiness does not constitute
  promotion.
- Execution: `librarian.handoff-plan.md` assigns a Sol Medium coordinator, two
  parallel Luna High implementers with disjoint legal-catalog and runtime write
  ownership, one Luna High read-only source verifier, and one separate Sol
  Medium combined reviewer. `librarian.handoff-progress.md` makes execution
  resumable, and `librarian.handoff-prompt.md` carries the complete approved
  one-shot instructions.
- Evidence: Current plugin host, search adapter, source loader, Memory boundary,
  semantic plugin, repaired retrieval results, and official CFPB/GovInfo URL
  probes reviewed on 2026-08-14. No Librarian application code was changed in
  this planning task.
