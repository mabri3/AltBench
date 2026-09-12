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

### 2026-08-14 — Librarian execution is restricted to Terra and Sol agents

- Status: `approved routing update`
- Context: The operator requested that Librarian implementation use only Terra
  medium/high or Sol medium/high agents.
- Decision: Use a Sol Medium coordinator, two parallel Terra High implementers,
  a Terra High read-only source verifier, and a Sol High combined reviewer. Do
  not use Luna or any other implementation-agent model. Stop instead of silently
  substituting a model or effort when the required route is unavailable.
- Scope: This restriction applies to agents that implement and review the
  Librarian checkpoint. It does not change the provider or model selected inside
  AltBench for the literal benchmark run.
- Supersedes: The Luna worker assignments and Sol Medium reviewer assignment in
  “Librarian identity, boundary, and multi-agent checkpoint approved.”

### 2026-08-15 — Milestone: Librarian version 0.1.0 is ready and browser-accepted

- Status: `experimental; ready; disabled by default; not promoted`
- Hypothesis: A small deterministic local catalog can route ordinary Regulation
  B and FCRA research questions to official authority fast enough to improve the
  Staged arm's source discovery without replacing source loading or Memory.
- Bounded implementation: Added the standalone `research_transport` command
  plugin under `plugins/librarian/` with 17 official-source authority records,
  nine unreviewed issue cards, a standard-library in-memory ranker, one-line
  JSON protocol, locked plugin-local environment, and no query-time network,
  model, embedding, database, service, or root dependency.
- Fail-then-pass evidence: The first focused run failed only because the
  `librarian` runtime did not exist. The implemented suite then passed 22 tests.
  Independent review found a wrong-first permissible-purpose result and two
  plain-language misses. Three new regressions failed, bounded catalog and
  issue-activation corrections were applied, and the final suite reports 24
  passing tests. Sol High re-review found no remaining material issue.
- Source verification: Terra High loaded all 17 fixed URLs through the real
  `DirectSourceLoader` without retry or mismatch and extracted 278,641
  characters. Five GovInfo links resolved to official United States Code, 2024
  Edition pages and are recorded as a published edition, not current. CFPB
  regulation pages showed their current-regulation status.
- Runtime evidence: The real `PluginCatalog` → `CommandPlugin` →
  `PluginSearchTransport` path returned bounded official hits with
  `external_calls = 0`. Final timing over 20 in-process and ten fresh-process
  searches was 0.767 ms in-process median, 1.177 ms in-process p95, 42.573 ms
  fresh-process median, and 44.374 ms fresh-process p95.
- Full verification: Librarian reports 24 passing tests; the root suite reports
  63; Python compilation, the Vite production build, and `git diff --check`
  pass. The starting Harness SHA-256 remains
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`
  and contains no Librarian reference.
- Literal acceptance: Browser run `a12e6a97b23d40c7a3780180325a716e`
  used `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, full-context
  Memory, no starting sources, and an unsaved Librarian-first fallback setting.
  The initial Staged turn did not search. The allowed follow-up produced one
  Librarian operation with five hits and zero external calls, loaded official
  15 U.S.C. § 1681m from GovInfo with requested URL, final URL, and SHA-256,
  carried it into later Research and Answer context, and returned non-empty Raw
  and Staged answers. Raw did not search, no stage error occurred, and the
  browser console was clean.
- Limits and consequence: This run proves technical integration only. It does
  not prove legal quality or complete Regulation B/FCRA coverage. Librarian
  remains disabled and unpromoted. The next gate is a frozen-query comparison
  plus lawyer review of correct-authority recall, answer quality, latency, and
  catalog-maintenance cost.

### 2026-08-15 — First evaluated Librarian run is promising but not causal

- Status: `single evaluated run; no promotion decision`
- Run: `16e004e31daa44d3abc839e46bfa5c1f` froze
  `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`, full-context Memory,
  no starting sources, and an unsaved Librarian-first fallback configuration.
- Retrieval evidence: Research made three Librarian searches. Each returned
  five official hits with zero external calls. The host loaded CFPB Regulation
  B sections 1002.9 and 1002.2 and GovInfo 15 U.S.C. 1681m. The run has no
  plugin, search, source, stage, setup, or evaluation error.
- Quality evidence: The blinded Sol judge scored Raw `68.85` and Staged `91.0`,
  a `+22.15` Staged difference. Staged scored `92/86/93/94/92` across legal
  accuracy, coverage, actionability, source support, and communication. The
  judge still found incomplete FCRA credit-score fields, overbroad treatment of
  every smaller-loan offer as FCRA adverse action, and omitted risk-based-
  pricing analysis.
- Efficiency evidence: Raw used one call, 5.811 seconds, and 1,506 tokens.
  Staged used four calls, 17.357 seconds, and 43,631 tokens. The provider did
  not report monetary cost. The checked-in Harness SHA-256 remains
  `c5129d5596bc98940745ce6007d175651dbbc557ccaa447e7d450bf3ec73115d`.
- Interpretation: The result shows that this enabled whole Staged condition can
  outperform Raw on one relevant matter. It does not isolate Librarian because
  Raw and Staged also differ in stage calls, prompts, research, and context.
  Promotion still requires a matched Librarian-off Staged control, repetition,
  and lawyer review.

### 2026-08-15 — Planning checkpoint: model-owned persistent workspace

- Status: `plan ready; implementation not yet authorized`
- Evidence: The repaired 15-run audit found both input coverage loss and
  final-answer fidelity loss. The 60-day rule reached only 5 of 15 Staged final
  inputs, while the 90-day rule reached all 15 final inputs but only 7 displayed
  answers. The right-to-request-reasons reference reached all 15 inputs but only
  6 answers. This makes another host-coded legal rule list the wrong first test.
- Planned candidate: A sole `builtin:workspace` Staged condition will let the
  selected model control Memory/search/fetch work, exact source or conversation
  pins, one persistent full draft, and finish. The host will preserve exact
  state, enforce mechanical bounds, run existing tools, trace every call and
  mutation, and publish the latest draft. At most one tool-free review will use
  the same selected model.
- Boundary: No legal compiler, claim graph, rule IR, authority hierarchy,
  automatic pinning/ranking, hidden helper model, generalized workflow engine,
  workspace editor, plugin-protocol change, or default enablement is included.
- Routing decision: Implementation and correction agents must use
  `gpt-5.6-terra` at Medium effort. The combined reviewer must use
  `gpt-5.6-sol` at High effort, remain read-only, and send findings to the
  original Terra owners. OpenCode Zen, Luna, and silent model/effort
  substitutions are excluded.
- Handoff: `model-owned-workspace.handoff-plan.md`,
  `model-owned-workspace.handoff-progress.md`, and
  `model-owned-workspace.handoff-prompt.md` define the exact contract, ownership,
  correction loop, verification, and preregistered follow-on study.
- Authorization consequence: Planning files and control-plane realignment are
  authorized. Application edits begin only when the user starts the one-shot
  prompt. That launch does not authorize commit, push, deployment, or the
  six-run judged study.

### 2026-08-15 — External review lowers the first Librarian answer to 87

- Status: `operator-supplied review recorded; frozen answer unchanged`
- Evidence: The supplied review graded the Staged answer `B+ / 87`, below the
  blinded judge's `91.0`, while agreeing that the Regulation B analysis is the
  answer's strongest part.
- Verified corrections: Regulation B requires notice `within` 90 days after an
  unaccepted or unused counteroffer; FCRA adverse action for a smaller-loan
  counteroffer requires the adverse-action definition and facts rather than a
  categorical trigger; section 1681m score disclosures apply to a numerical
  score used in taking the adverse action; and section 1681m(a) does not state
  the exact `at the time` clock claimed by the answer. ECOA principal reasons
  and FCRA score factors must remain distinct.
- Provenance limit: The file does not identify its author. Treat the score as an
  operator-supplied external review, not verified lawyer review.
- Experiment consequence: Preserve the original answer and judgment artifacts.
  Store the review in the Run History operator note. Do not rewrite prompts,
  answers, or Librarian from this one review. Use the findings when designing a
  later explicit answer-policy or follow-up experiment, after the matched
  Librarian-off control.

### 2026-08-15 — First matched control supports more Librarian trials

- Status: `promising matched pair; Librarian remains disabled and unpromoted`
- Control run: `e0393924d9624ed38bc0ce90812fdf9d` held the no-source
  question, provider, model, effort, prompt hashes, full-context Memory, stages,
  carried notes, first-fetchable selection, and research limits constant. The
  only treatment change was removing Librarian from the transport list and
  removing its settings.
- Quality result: Control scored Raw `62.25` and Staged `58.05`; Librarian run
  `16e004e31daa44d3abc839e46bfa5c1f` scored Raw `68.85` and Staged `91.0`.
  Librarian's absolute Staged advantage was `32.95` points. The within-run
  Staged-minus-Raw values were `+22.15` with Librarian and `-4.20` without it,
  a `+26.35` difference-in-differences. Librarian's Staged dimension advantages
  were `+36/+30/+29/+51/+12` for accuracy, coverage, actionability, source
  support, and communication.
- Retrieval result: Librarian routed three queries to exact governing text:
  CFPB Regulation B sections 1002.9 and 1002.2 and GovInfo 15 U.S.C. 1681m. It
  returned five hits per query with zero external calls. The built-in control
  made six external calls, returned one empty query, and loaded a tangential
  CFPB dispute circular plus a consumer prequalification explainer. This is a
  plausible mechanism for the control answer's missing 90-day counteroffer rule,
  missing notice elements, and weak authority support.
- Efficiency result: Librarian Staged used four calls, 17.357 seconds, and
  43,631 tokens. Control Staged used five calls, 30.994 seconds, and 26,382
  tokens. Librarian was one call and 13.637 seconds lower but 17,249 tokens
  higher. Provider monetary cost was unavailable.
- Limit and decision: Raw moved `6.60` points between runs and the model created
  different query wording, so one matched pair cannot establish a stable causal
  effect size. The result is strong enough to justify two more sequential pairs
  and matched lawyer review. It is not enough to promote Librarian.

### 2026-08-15 — Diagnosis: source discovery succeeded, but the harness amplified unsupported notes

- Status: `architecture finding recorded; no implementation authorized`
- Note-handoff evidence: Analyze asserted that FCRA notice must be provided `at
  the time` of adverse-action communication before any source was loaded.
  Research repeated that assertion, categorical smaller-offer treatment, and an
  unqualified score-disclosure rule after § 1681m entered context. With
  `carry_stage_notes = true`, Answer received those model-written notes before
  the full source text and repeated the defects. Intermediate notes are useful
  planning context, but the current free-text handoff has no provenance or
  correction boundary.
- Source-selection evidence: Librarian returned § 1681a as the fourth result for
  the FCRA query, but `first_fetchable` loaded only top-ranked § 1681m. The
  catalog has no § 1681g authority record, although § 1681m incorporates its
  score fields. This is a linked-authority completeness gap, not a failure to
  find the principal statute.
- Context evidence: Full-context Memory supplied 73,657 source characters and
  produced a 90,051-character final Answer message with 19,543 input tokens.
  Its contract intentionally sends all loaded text and ignores bounded-assembler
  settings. That explains the resource cost and creates an attention-risk
  hypothesis; it does not prove causation for the legal errors.
- Evaluation evidence: The blinded judge found nearly the same defects as the
  external review but still scored legal accuracy `92` and aggregate quality
  `91.0`. The judge prompt defines dimensions and weights but lacks score-range
  anchors for multiple implementation-significant legal errors.
- Smallest next probes: First use the existing `carry_stage_notes = false`
  ablation on the frozen Librarian condition. Separately test linked-authority
  selection or explicit cross-reference research, and test judge severity
  anchors against frozen outputs. Do not combine these mechanisms in one run,
  add a deterministic legal compiler, or change Librarian ranking based on this
  answer alone.

### 2026-08-15 — Recent Raw scores are not comparable with the historical source-fed baseline

- Status: `comparison-design defect found; execution and score integrity checks passed`
- Finding: The repaired 15-run historical batch used the older Regulation
  B-only starter question and supplied two complete CFPB sources to Raw. Its Raw
  final Answer input was roughly 52,150 characters, and its scores averaged
  `89.89` with a range of `80.55` to `94.50`. The two recent Librarian-condition
  runs used a harder Regulation B plus FCRA question and deliberately supplied
  no starting sources. Raw cannot research, so this removed the principal legal
  authority from its input; the Librarian run's Raw call had only 776 input
  characters and 403 input tokens.
- Integrity audit: The recent runs used the same NeuralWatt DeepSeek V4 Flash
  model, default effort, core-prompt hash, judge-prompt hash, and Raw answer
  schema as the historical runs. Both model calls ended normally with non-empty
  output. Each judge input contains the exact saved Raw and Staged answers in
  the recorded blind order. The mappings reveal Candidate A as Raw in both
  runs. Applying the configured 30/25/20/15/10 weights reproduces the stored
  Raw aggregates exactly: `68.85` and `62.25`.
- Decision: Do not interpret the low recent Raw scores as a Raw pipeline or
  score-ledger regression. They are valid scores for a different, no-source
  stress test. Do not compare their absolute level with the historical
  source-fed Raw baseline or use that baseline as a sentinel. The Librarian-on
  versus Librarian-off comparison remains a matched no-source pair, but one
  pair and a `6.60`-point Raw sampling swing do not establish a stable treatment
  effect. Any historical-comparability claim requires rerunning the same frozen
  matter and source snapshot.

### 2026-08-15 — The model-owned workspace is technically accepted but not promoted

- Status: `implementation and technical acceptance complete; quality study not authorized`
- Decision: Keep `builtin:workspace` as a sole-stage, disabled experimental
  condition. The model owns the persistent draft, exact pin requests, tool
  choices, and finish. The host owns immutable storage, exact offset resolution,
  bounds, existing tool execution, same-model routing, tracing, degradation,
  and publication. Code contains no legal checklist or automatic authority
  selection.
- Verification: Terra Medium owners implemented and corrected the pure core,
  runtime, and observability slices. Read-only Sol High found two high, four
  medium, and two low issues; the original owners corrected all eight, and Sol
  High re-review resolved them with no new critical/high defect. The repository
  reports 88 passing tests, successful Python compilation and Vite production
  build, clean whitespace, and an unchanged checked-in Harness SHA-256.
- Browser evidence: non-evaluated run
  `d4573fc2e84d4cf3aaf9aa28003882c1` used only the selected weak model. Raw
  remained a one-call arm per turn. Workspace persisted and published its draft,
  added two exact host-resolved pins after one allowed follow-up, finished, and
  used one tool-free review per turn. Saved state, answer artifact, and displayed
  Staged text matched. No fallback, cancellation, timeout, or console error
  occurred, and Evaluate was not clicked.
- Limitation: both model-selected pin ranges were exact `0:100` page-header
  slices rather than the substantive provisions discussed in the answer. This
  proves the host mechanics but not useful source selection. Do not interpret
  technical acceptance as a quality gain.
- Next gate: a separately authorized study must run three alternating matched
  control/workspace pairs and compare lawyer-reviewed quality, pin usefulness,
  pre-review versus reviewed drafts, calls, tokens, latency, cost, trace volume,
  and maintenance burden before any promotion or default change.

### 2026-08-15 — A workspace operating guide increased tool use but worsened quality

- Status: `prompt-only probe complete; do not repeat unchanged`
- Change: added workspace-only instructions for iterative drafting, bounded
  reads, targeted retrieval, transient results, exact pins, final-review
  context, and deliberate finish. Raw, the shared core prompt, legal policy,
  call bounds, and host mechanics were unchanged.
- Evidence: matched run `70f2d0f7913d457b8e9cddf9119cc11a` scored Raw
  `89.25` and Workspace `55.25`. Workspace was `34.00` points below its Raw
  sentinel and `21.20` points below the prior corrected Workspace run.
- Mechanism: the model requested three Memory operations, two searches, and two
  pins, but set finish in that same first call. The executed results therefore
  never entered another normal workspace call. Both guessed pin ranges were
  page-header text, and the tool-free review preserved the unsupported draft.
- Decision: do not treat additional prose alone as sufficient workspace
  instruction, and do not repeat this prompt unchanged. The run is evidence
  for a lifecycle ambiguity: the model can request new work and finish before
  seeing it. Any next variant requires separate user direction and must isolate
  that behavior without adding legal rules or hidden intelligence.

### 2026-08-15 — Finish deferral is correct, but the live model skipped evidence work

- Status: `lifecycle correction complete; candidate remains unpromoted`
- Decision: enforce one generic host invariant. A workspace call that requests
  valid Memory, search, or fetch work cannot finish in that same call. The host
  executes the work, records `workspace_finish_deferred`, and gives the results
  to a later normal workspace call. Accept finish only when no new tool work is
  pending. Do not add a legal rule, helper model, general retry loop, or pin
  validator as part of this correction.
- Prompt: require `finish = false` whenever tool request fields are non-empty;
  permit pins only from exact ranges shown in earlier results; prohibit guessed
  offsets; and reserve finish for a later call after revising from results.
- Verification: the lifecycle regression failed before the host change and
  passed after it. All 18 workspace tests, all 89 root tests, Python compilation,
  whitespace validation, and the Vite production build pass.
- Live evidence: paired run `5288d53daeb9423fb02001246d0687a5`
  scored Raw `86.15` and Workspace `45.45`, a `-40.70` difference. Workspace
  used two calls, 3,991 tokens, and 11.879 seconds; Raw used one call, 11,256
  tokens, and 9.691 seconds. There were no runtime or browser-console errors.
- Interpretation: the live model avoided the corrected lifecycle by requesting
  no Memory, search, fetch, or pin work and finishing on its first call. Review
  did not change the draft. The host fix is causally proven by the regression,
  but this live run shows that correct sequencing alone does not teach or compel
  the weak model to inspect available evidence. Do not promote the workspace.

### 2026-08-15 — Full-context Workspace produced the first positive matched result

- Status: `one promising run; compatibility accepted; promotion not decided`
- Boundary correction: Workspace previously rejected `full_context` at config
  validation even though the existing Memory and runtime contracts could supply
  it safely. Workspace now accepts the two built-in strategies,
  `lexical_tools` and `full_context`. The normal prompt labels full source text
  accurately and exposes no Memory operations in that condition. No new stage,
  model call, legal rule, retriever, or review behavior was added.
- Verification: the compatibility regression failed before the validator change
  and passed afterward. All 19 Workspace tests, all 90 root tests, Python
  compilation, whitespace validation, and the frontend production build pass.
- Live evidence: matched run `f8160a0cae354da7abd07f5a7f72e9aa`
  froze `full_context` and supplied both complete CFPB sources, 51,003
  characters, on each of two normal Workspace calls. The blinded judge scored
  Raw `91.50` and Workspace `95.10`, a `+3.60` difference. No run or browser
  console error occurred.
- Cost: Raw used one call, 11,718 tokens, and 10.754 seconds. Workspace used
  three calls, 31,207 tokens, and 20.319 seconds. Workspace therefore used
  `2.66x` the tokens and `1.89x` the latency; provider cost was not reported.
- Interpretation: this single run supports the hypothesis that the weak model
  benefits when source use does not depend on retrieval-tool skill. It does not
  show that the iterative draft or final review earned their added calls: the
  draft did not change on the second normal call or review. Keep the saved
  Harness lexical and do not promote Workspace from one favorable sample.
- Invalid evidence: setup run `d2b7df5c6c1b42469901525419d7bfc3`
  accidentally froze `lexical_tools`, was not evaluated, and is excluded from
  Run History with its reason preserved.

### 2026-08-15 — Three full-context trials favor automatic evidence delivery, not extra loops

- Status: `replication complete; promising mechanism; no promotion decision`
- Matched evidence: valid runs `f8160a0cae354da7abd07f5a7f72e9aa`,
  `bf1ca0877cc747c393d93bd4bd37443b`, and
  `07587e3ba69742b489d62abebb0a9a4a` share the same model, effort, question,
  prompt hashes, harness hash, Workspace settings, and two source hashes.
- Quality: Raw scored `91.50 / 92.95 / 87.45`, mean `90.63`. Workspace scored
  `95.10 / 91.05 / 93.85`, mean `93.33`. Differences were
  `+3.60 / -1.90 / +6.40`, mean `+2.70`; Workspace won two of three. Workspace
  score range was `4.05`.
- Resources: Workspace averaged `2.67` calls, 25,189 tokens, and 20.291 seconds.
  Raw averaged one call, 11,812 tokens, and 9.961 seconds. Workspace used
  `2.13x` Raw tokens and `2.04x` Raw latency. Provider cost was not reported.
- Workspace behavior: every normal call received both complete CFPB sources,
  51,003 characters. Runs used `2 / 1 / 2` normal calls plus one review each.
  In both two-call runs, the second normal call repeated the draft exactly. Two
  reviews made no change; the third changed only `EC OA` to `ECOA`. No run used
  Memory operations, search, fetch, discovered sources, pins, or finish
  deferral. No tool, runtime, or browser-console error occurred.
- Tool-use contrast: lexical run `b507795872ae457db66e02c6c1a6293f`
  successfully read two 6,000-character starting slices and revised the draft
  on the next call, but scored `76.45`. Run
  `70f2d0f7913d457b8e9cddf9119cc11a` requested three Memory operations, two
  searches, two fetches, and two guessed header pins, but its pre-fix lifecycle
  finished before a normal call could consume those results and scored `55.25`.
  Corrected lexical run `5288d53daeb9423fb02001246d0687a5` requested no tools,
  saw only the catalog, and scored `45.45`.
- Decision: the evidence favors removing retrieval-tool skill as a prerequisite
  for this weak model. It does not show that repeated full-context calls or the
  source-blind review earn their cost. Keep Workspace unpromoted and the saved
  Harness lexical. If authorized, the smallest next ablation is one normal
  full-context Workspace call with review disabled, not another prompt or tool
  mechanism.

### 2026-08-15 — One-call full context is much cheaper but not yet quality-stable

- Status: `single efficiency ablation complete; no promotion decision`
- Condition: run `f404adb3c0a9456db7e6f4ca7ed0caab` kept the matched matter,
  sources, model, effort, prompts, and full-context Memory condition while
  setting Workspace to one normal call and disabling final review.
- Quality: Raw scored `91.05`; Workspace scored `87.30`, a `-3.75` difference.
  Workspace omitted the specific 90-day deadline after an unaccepted or unused
  counteroffer and treated four reasons too much like a fixed maximum.
- Behavior: the sole Workspace call received both complete starting sources,
  51,003 characters, requested finish, and published its first draft. There was
  no review, Memory operation, search, fetch, pin, deferral, diagnostic, runtime
  error, or browser-console error.
- Efficiency: Workspace used one call, 12,127 tokens, and 5.364 seconds. Relative
  to the prior three-run full-context Workspace average, it reduced calls by
  62.5%, tokens by 51.9%, and latency by 73.6%. It was also 29.5% faster than
  Raw in this pair while using 5.5% more tokens.
- Interpretation: complete evidence delivery remains operationally successful,
  but this run shows that evidence presence does not guarantee material-issue
  coverage by the weak model. Do not infer that removing calls caused the score
  drop: prior extra normal calls repeated drafts exactly, two reviews made no
  change, and one review fixed only a spacing typo. One stochastic sample cannot
  distinguish call-policy effects from model variation.
- Decision: do not restore extra calls from this result alone, do not tighten the
  prompt yet, and do not promote Workspace. If separately authorized, the next
  clean comparison is two more one-call full-context repetitions so each call
  policy has three trials; review prompt changes only after that comparison or a
  repeated omission pattern.

### 2026-08-15 — Three one-call trials do not justify full-context loops or source-blind review

- Status: `three-trial efficiency comparison complete; human review pending`
- Added evidence: runs `c4f48dbb7a634d62965d21d957c30b2e` and
  `3ebf10d7365d415c96195b36355ad6b8` scored Raw/Workspace
  `90.40/93.75` and `88.50/90.40`. Together with run
  `f404adb3c0a9456db7e6f4ca7ed0caab`, one-call Workspace scored
  `87.30 / 93.75 / 90.40`, mean `90.48`; Raw mean was `89.98`, and the mean
  same-run difference was `+0.50`. Workspace won two of three pairs.
- Cost comparison: one-call Workspace averaged one call, 12,116 tokens, and
  7.747 seconds. Earlier full-context Workspace averaged 2.67 calls, 25,189
  tokens, and 20.291 seconds. The one-call condition reduced calls by 62.5%,
  tokens by 51.9%, and latency by 61.8%, while its automated-judge score was
  2.85 points lower and its paired difference was 2.20 points lower.
- Causal limit: the removed mechanisms cannot explain the earlier higher scores
  from their observed behavior. Two extra normal calls repeated the first draft
  exactly, two reviews made no change, and one review fixed only a spacing typo.
  Raw also scored 0.65 points lower in the one-call batch. Treat the remaining
  score gap as unresolved model and judge variation, not proven loop value.
- Behavior: all three one-call trials received the same two complete sources,
  51,003 characters, and used no tools or review. Two requested finish. The
  highest-scoring trial did not request finish and was published at the
  iteration bound, so finish was not a useful quality signal.
- Quality pattern: one-call Workspace preserved strong source support but had
  lower mean coverage and usefulness. The first trial omitted the 90-day
  counteroffer deadline; later trials covered it. FCRA credit-score and
  key-factor precision was a repeated weakness and also appeared in an earlier
  multi-call answer, so it is not a one-call-only failure.
- Decision: for the `full_context` experimental condition, prefer one normal
  call and no source-blind review over the current extra-loop policy. Do not
  generalize this setting to `lexical_tools`, where later calls must consume
  tool results. Do not promote or change the saved Harness until a lawyer
  reviews the six frozen answers. If prompt work is later authorized, test one
  narrow, general coverage-and-adjacent-law self-check rather than adding legal
  rules or restoring the ineffective review call.

### 2026-08-15 — Guided two-pass work helps sometimes and exposes unbounded discovered context

- Status: `three-trial experiment complete; implementation defect corrected;
  context hazard found; no promotion decision`
- Implementation finding: `workspace.max_iterations = 2` was only a ceiling.
  A first-call `finish = true` could stop the loop, and the model was not told
  what separate work to do on each pass. Add `workspace.min_iterations` with a
  default of one, validate it against the maximum, defer early finish, and give
  required passes explicit draft-versus-revision instructions. This remains a
  general execution mechanism and adds no legal rule.
- Verification: 23 focused Workspace/provenance tests and all 91 root tests
  pass. Python compilation, whitespace validation, the frontend production
  build, and literal Run History verification pass with no browser errors.
- Matched evidence: runs `47b123d8c4a04ddc8e1ada7cd2afc4e7`,
  `67d50390816d4b90b62cca960862088f`, and
  `87b96a9769ee47538e50d53df9198022` each froze full context, minimum and
  maximum iterations of two, and review disabled. Raw averaged `90.78`;
  Workspace averaged `93.57`; the mean paired difference was `+2.78`.
- Revision evidence: a direct blinded draft comparison found one useful second
  pass (`+1.75`), one exact repeat (`0`), and one substantively unchanged pass
  (`0`). Thus the correction makes revision possible but does not make extra
  model time reliably productive.
- Resource hazard: one first pass requested live searches. Full context then
  inserted a 3.4 MB discovered Federal Register document into the second call,
  expanding source context from 51,003 to 3,458,745 characters and total usage
  to 721,957 tokens. The model repeated its draft and search requests exactly.
  The three-run means of 259,451 tokens and 42.938 seconds are therefore
  outlier-distorted; medians were 29,225 tokens and 20.865 seconds.
- Decision: do not respond by adding more calls. The smallest next experiment,
  if authorized, keeps the guided two-pass condition but disables live research
  so only the two frozen starting sources are available. If full-context live
  research is retained, discovered material needs a separately tested size or
  slicing bound before further quality claims. Keep Workspace unpromoted and
  do not save the temporary trial condition over the lexical Harness.

### 2026-08-15 — Isolating research removes the context failure but not weak revision behavior

- Status: `three-trial isolation complete; context cause separated from revision
  behavior; no promotion decision`
- Condition: runs `a9eab71e264c4fd189424eda2f828206`,
  `be8a891839c647279fa4d2bfd39d2d41`, and
  `2837e9171e8a466a9683b5cf0f51b1bc` used the same matter, model, prompts,
  source hashes, full-context Memory, two required passes, and disabled review.
  `research.transports = []` was the isolation treatment.
- Quality: Raw scored `88.20 / 88.65 / 91.75`, mean `89.53`. Workspace scored
  `92.30 / 93.75 / 94.85`, mean `93.63`. Paired differences were
  `+4.10 / +5.10 / +3.10`, mean `+4.10`; Workspace won all three.
- Revision behavior: Trial 1 made a substantive correction to the counteroffer
  timing rule. A blinded first-versus-second-draft judge scored it
  `80.80 / 89.10`, a `+8.30` gain. Trial 2 only corrected a malformed heading.
  Trial 3 repeated the first draft byte-for-byte. Thus only one of three extra
  calls materially improved its own answer.
- Resources: Workspace averaged two calls, 26,293 tokens, and 15.667 seconds,
  versus Raw's one call, 11,718 tokens, and 9.083 seconds. Workspace used
  `2.24x` Raw tokens and `1.72x` Raw latency. Disabling research reduced mean
  Workspace tokens by 89.9% relative to the research-enabled guided batch and
  eliminated the large-source outlier.
- Causal conclusion: automatic inclusion of discovered full documents caused
  the prior context and resource failure. It did not cause the broader pattern
  of ineffective revision because useful revision frequency stayed at one of
  three. The pass-specific prompt can help, but more model time is not reliably
  converted into better work by this weak model.
- History caveat: Trial 1's temporary TOML contained harmless blank lines that
  changed its literal Harness hash. Parsed settings and source hashes match all
  three runs, but Run History displays Trial 1 under setup `e02a186ccee5` and
  Trials 2-3 under `1d6ca6faa188`. Preserve this as an observability fact; do
  not discard the valid trial or change grouping semantics in this checkpoint.
- Decision: keep research disabled for any future unbounded full-context
  revision probe, or first add a separately tested discovered-source size/slice
  rule. Do not add more passes. Before promotion, ask whether one material
  correction in three passes justifies the extra call and `2.24x` Raw token use,
  and have a lawyer review the frozen work product.
### 2026-08-15 — Comprehensive reliability repair handoff authorized

- Status: `planning complete; implementation authorized through one-shot prompt`
- Decision: Repair every reproduced defect that can lose usable output, hide a
  material failure, misstate an experiment record, or waste bounded resources.
  Do not change legal prompts, model routing, the saved Harness, historical run
  artifacts, or the product hypothesis as part of this repair.
- Agent route: use exactly three `gpt-5.6-terra` Medium implementation owners
  with stable disjoint file ownership and one `gpt-5.6-sol` Medium reviewer.
  Sol is read-only. It must send actionable findings to the original Terra
  owner, and that owner must make the correction. No worker may spawn agents,
  and no model or effort substitution is allowed.
- Preservation gate: record the dirty worktree, saved-Harness hash, and affected
  historical-artifact hashes before production edits. Never reset, overwrite,
  commit, or broadly format user-owned work.
- Scope: fail-first repairs cover usable-output degradation, one-arm judging,
  successful-only evaluation baselines, source/plugin/search visibility,
  exact lexical ranges, fetch accounting, follow-up terminal failures,
  PromptStore consistency, bounded polling, stable snapshot publication,
  plugin process/hash safety, truthful document availability, and accurate
  Workspace/Run History condition display.
- Rejected findings: do not implement uppercase-HTTPS handling, answer-only UI
  rendering, Clear Matter run removal, global rejection of empty capability
  lists, Setup-ID changes, multiple-main concatenation, or output-file polling
  changes without a failing current-code reproduction.
- Parked: Windows support, document-upload activation, default-Harness and inert
  stage-note cleanup, Setup-ID hardening, multiple-main extraction, and a
  discovered-source bound remain behind their stated evidence or approval
  triggers.
- Artifacts: `comprehensive-reliability-repair.handoff-plan.md`,
  `comprehensive-reliability-repair.handoff-progress.md`, and
  `comprehensive-reliability-repair.handoff-prompt.md` are the authoritative
  build, resume, and fresh-task launch artifacts.
- Planning verification: `91` root tests pass; Python compilation, the Vite
  production build, and `git diff --check` succeed; the planning-time Harness
  SHA-256 is
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
### 2026-08-15 — Gated Workspace plus Librarian trial fails; prompt test exposes a missing experiment seam

- Status: `experiment 1 completed; experiment 2 stopped by gate; experiment 3 blocked by its approved boundary`
- Treatment: Three sequential paired runs used the frozen Regulation B starter,
  two CFPB starting sources, NeuralWatt DeepSeek V4 Flash default effort,
  full-context Memory, exactly two Workspace calls, no final review, and
  Librarian as the only research transport with five results.
- Quality result: Raw scores were `87.30`, `84.95`, and `90.85`; Workspace
  scores were `85.05`, `78.50`, and `82.75`. The mean paired delta was `-5.60`,
  compared with `+4.10` for the completed no-research Workspace control. The
  resulting difference-in-differences was `-9.70`.
- Behavior result: Workspace called Librarian in only one trial. It made three
  relevant searches and loaded `60,434` characters from CFPB Circular 2022-03,
  15 U.S.C. 1681a, and 15 U.S.C. 1681m. It did not correct central errors and
  treated the withdrawn circular as current. The two other trials did no
  research; one repeated the draft exactly and the other made mainly formatting
  changes.
- Efficiency result: Workspace averaged `31,609` tokens and `16.368` seconds,
  about `20.2%` more tokens and `4.5%` more latency than the no-research
  Workspace control. No run crossed the stop threshold.
- Gate decision: Do not run the Librarian-versus-built-in-search comparison.
  Experiment 1 did not show a plausible quality benefit. Do not promote either
  candidate from this evidence.
- Architecture finding: The approved source-use test requires a temporary
  instruction that applies only to Workspace's second pass. Workspace settings
  expose no instruction field. The editable core prompt is shared with Raw, so
  using it would confound the paired experiment. Adding the missing narrow seam
  is an application-code change and requires separate authorization.

### 2026-08-15 — Workspace-only pass instructions unblock the source-use experiment

- Status: `implemented and browser accepted; empty by default; experiment not yet run`
- Authorization: The user's `fix it` request approved the smallest application
  change needed to remove the blocked Experiment 3 boundary.
- Decision: Add `workspace.first_pass_instruction` and
  `workspace.second_pass_instruction` as validated strings. Default both to an
  empty string. Send each only to its matching normal Staged Workspace call.
  Do not send either to Raw or the tool-free review.
- Experiment integrity: Effective values freeze through the existing Workspace
  condition and starting snapshot. Because Run History setup identity already
  includes the full Workspace condition, changing either instruction creates a
  separate setup without a new history subsystem.
- Fail-then-pass evidence: Four focused parsing, routing, isolation, and setup
  tests failed before implementation and passed after it. The surrounding
  Workspace, provenance, and history suites report `44 passed`.
- Full verification: `95` Python tests pass; Python compilation, the Vite
  production build, and `git diff --check` succeed.
- Browser proof: Run `d4c10fcbe42c47df84ad0827cd7ae2f2` completed as setup
  `cca13e0d5cf1`. Raw made one call and received neither instruction. Workspace
  made two calls; the first trace message contains only the first instruction,
  and the second contains only the second. Run History displays both exact
  values, and the browser console has no warnings or errors.
- Preservation: The browser treatment was not saved. The working-tree Harness
  remains SHA-256
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
  No historical artifact was rewritten, and neither Workspace nor Librarian is
  promoted by this technical repair.

### 2026-08-15 — Repaired Workspace instructions restore tool adoption and mean quality but expose stale Librarian metadata

- Status: `three evaluated reruns complete; behavior improved; no promotion`
- Treatment: Three sequential runs held the failed Workspace plus Librarian
  setup fixed and added two Workspace-only instructions. Pass one required
  Librarian research for material issues. Pass two required authority-to-draft
  reconciliation, correction of conflicts, and stale-status checking.
- Quality: Raw scored `88.20 / 92.20 / 76.75`, mean `85.72`. Workspace scored
  `93.15 / 88.25 / 90.55`, mean `90.65`. The paired deltas were
  `+4.95 / -3.95 / +13.80`, mean `+4.93`. Against the prior instruction-free
  Librarian condition, Workspace improved `8.55` points and the paired delta
  improved `10.53` points; Raw moved `-1.98`, so model variation remains.
- Dimension change: Repaired Workspace means were `88.00 / 95.00 / 93.33 /
  88.67 / 85.33` for accuracy, coverage, usefulness, source support, and
  communication. Changes from the failed Workspace batch were `+14.00 / +7.00
  / +9.00 / +5.34 / 0.00`.
- Adoption: Librarian use rose from one of three trials to all three. The runs
  made `4 / 4 / 3` searches and loaded `4 / 4 / 3` documents. Exact trace
  inspection confirms pass-specific instruction routing and Raw isolation.
- Revision: One second pass repeated its draft exactly. One added current-seeming
  citations to withdrawn CFPB Circular 2022-03 and retained a counteroffer
  timing overstatement. One made a small revision while retaining a strong
  answer. Therefore the first-pass instruction reliably changed tool use, but
  the second-pass instruction did not reliably improve evidence reconciliation.
- Root evidence defect: Librarian's authority record labels Circular 2022-03 as
  official agency guidance and has no withdrawn status. The host-extracted CFPB
  page text also has no withdrawal marker. In the second trial, loading that
  record directly caused the revised draft to add the withdrawn circular as
  current confirmation. A prompt cannot infer absent status evidence reliably.
- Resources: Workspace averaged two calls, `48,664` tokens, and `20.899`
  seconds, `54.0%` more tokens and `27.7%` more latency than the failed
  Librarian batch. No run crossed `100,000` tokens.
- Decision: Do not add calls or broaden the Workspace prompt. Do not promote
  Workspace or Librarian. If separately authorized, the smallest next fix is to
  mark withdrawn Librarian authority explicitly and prevent it from appearing
  as current guidance, then replay this exact setup.
- Artifacts: runs `f79a3016bc4045cba8c4726c5cf8c45e`,
  `d4b477aefe564bb1b1ca98e7f5a4d796`, and
  `e054a87bcb5a4e2996109491e43ccddb`; setup `c5c17b9f7fb4`.

### 2026-08-15 — Reliability handoff premise corrected and execution resumed

- Status: `authorized; implementation in progress`
- Context: Step 1 found that `web/src/types.ts` already contains
  `WorkspaceCondition.min_iterations`, although the handoff required proving
  it was absent from types, condition text, and CSV. The condition display and
  CSV output still omit it.
- Decision: Preserve the existing TypeScript field. Change only this fail-first
  premise and implementation item to cover condition display and CSV output.
  Resume the same three Terra Medium owners and follow the authorized repair
  through the Sol Medium review, original-owner corrections, browser
  acceptance, artifact audit, and closeout.
- Evidence: current code at `web/src/types.ts:69`, existing fixtures in
  `tests/test_run_provenance.py` and `tests/test_run_history.py`, and the user's
  explicit instruction to the coordinator on 2026-08-15.

### 2026-08-15 — Comprehensive reliability repair accepted

- Status: `implemented, reviewed, browser accepted, and closed`
- Decision: Accept the bounded repair baseline. Do not change prompts, save a
  browser-only Harness treatment, promote a candidate, or resolve the saved
  default-Harness policy as part of this repair.
- Review: Three Terra Medium owners corrected only their assigned areas. The
  read-only Sol Medium reviewer returned every finding to the original owner.
  After seven first-review corrections and one cancellation-lock correction,
  Sol found no remaining critical, high, or correctness-affecting medium defect.
- Verification: `137` root tests and `10` document-ingestion tests pass. Python
  compilation, the Vite production build, and whitespace validation pass.
  Browser run `6c4b856fe17b4a31a7a3ee759ff0c35c` showed a failed starting
  source as a diagnostic while both arms answered, loaded 33 trace events only
  on demand, updated Run History, and produced no console warning or error.
- Preservation: The saved Harness SHA-256 remains
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
  All five protected historical run-directory manifest hashes equal their
  launch values.
- Ledger: Add reversible notes for the seven audited historical runs. Exclude
  only discarded exploratory run `333d4a6d326e4bdf960e707c287c5bfb`.
  Preserve `508294ff13e546adaad592950067d1e5` as `evaluation_error`; do not
  infer a missing judgment or rewrite historical artifacts.

### 2026-08-15 — Withdrawn Circular is historical-only in Librarian

- Status: `implemented and coordinator verified; experiment not rerun`
- Authorization and routing: The user assigned the bounded change to one
  `gpt-5.6-luna` High worker. Its write scope was only `plugins/librarian/`,
  with coordinator-only review and no commit, deployment, Harness, prompt,
  application, or historical-artifact change.
- Decision: Keep CFPB Circular 2022-03 as a historical catalog record with
  `source_status = "withdrawn_guidance"` and effective date `2025-05-12`.
  Exclude it from ordinary topical and issue-card discovery. Return it only
  when the query identifies the Circular, and include a clear withdrawal
  warning. This preserves provenance without offering stale guidance as
  current authority.
- Source evidence: CFPB's Withdrawn Guidance page lists Circular 2022-03 as
  withdrawn on May 12, 2025. The plugin source ledger also cites Federal
  Register notice 90 FR 20084. The original Circular page remains online but
  does not itself expose the withdrawal status in the fetched text.
- Fail-then-pass evidence: The new regression failed against the former
  `official_agency_guidance` record, then passed after the metadata and routing
  correction. Direct coordinator probes confirmed omission from a normal
  machine-learning adverse-action query and a dated `WITHDRAWN` warning for an
  exact `Circular 2022-03` query.
- Verification: `25` Librarian tests and `34` surrounding plugin-host and
  research-selection tests pass. Python compilation and whitespace validation
  pass. The saved Harness hash remains unchanged.
- Remaining boundary: A user-supplied Circular URL or another search transport
  can still load the historical page. This decision corrects Librarian
  discovery only. A repeat benchmark requires separate user direction.

### 2026-08-15 — Corrected Librarian rerun removes stale authority but exposes inert Workspace revision

- Status: `three evaluated reruns complete; no promotion`
- Fixed comparison: The post-correction setup kept the prior repaired model,
  effort, question, two starting sources, prompt hashes, Harness hash,
  `full_context`, two Workspace calls, pass instructions, Librarian transport,
  and judge. Run History identifies one grouped changed variable, `Plugins`,
  because Librarian's implementation and catalog file hashes changed.
- Quality: Raw scored `84.50 / 92.45 / 85.25`, mean `87.40`. Workspace scored
  `82.80 / 83.55 / 91.05`, mean `85.80`. Paired differences were `-1.70 /
  -8.90 / +5.80`, mean `-1.60`. Relative to pre-correction repaired setup
  `c5c17b9f7fb4`, Workspace moved `-4.85`, Raw moved `+1.68`, and the paired
  difference moved `-6.53`; do not attribute that batch movement solely to the
  catalog with only three stochastic trials.
- Source result: All trials made five Librarian searches and loaded `3 / 4 / 3`
  current authorities. Circular 2022-03 appeared in no search result, loaded
  source, or Workspace answer. The catalog correction therefore fixed the
  specific stale-authority failure.
- Revision result: In every run, pass two returned exactly the same draft bytes
  as pass one. The model saw newly loaded authority but made no revision and
  supplied no reason for making no change. The added second call therefore did
  not perform its stated reconciliation role in this batch.
- Answer variation: Workspace outputs still differed materially between runs,
  at `6,800 / 3,257 / 6,046` characters and `82.80 / 83.55 / 91.05` quality.
  Recurring weaknesses were an incorrect four-reason cap, incomplete FCRA
  notice content, omitted notice alternatives, and an overbroad
  incomplete-application instruction.
- Resources: Workspace averaged two calls, `41,654` tokens, and `17.424`
  seconds, with no diagnostics or token-stop breach.
- Decision: Keep the Circular correction. Do not treat it as a quality
  improvement or promote Workspace/Librarian. The next useful probe is not more
  calls; it is a bounded revision contract that exposes whether pass two
  changed the draft and, if not, requires a concise no-change reason.
- Artifacts: runs `b43869043ea84be48ed97d8bbf7bfa13`,
  `66422d40184b4b6094c3dcc22ab88b33`, and
  `9a6019c009cb40daa533309db8907f94`; setup `8fa721d43521`.

### 2026-08-15 — First casebook probe holds back the existing Regulation B starter question

- Status: `candidate authored; lawyer review and run authorization pending`
- Context: The user wants to test whether a weak model can reason by analogy
  from partner-style worked examples before testing a general decision
  playbook. Keeping the familiar starter question preserves close comparison
  with prior evaluations.
- Decision: Use six different but related worked examples as the candidate
  casebook. Keep the exact automated-prequalification starter question and its
  answer outside that file. Test the question first as a fresh baseline and then
  with only the casebook added as a local Markdown source.
- Rationale: This is the smallest no-code probe of case-based reasoning. The
  examples jointly expose the legal distinctions needed by the starter matter
  without reproducing its complete fact pattern or answer.
- Consequences: `experiments/reg-b-casebook/casebook-v1.md` is candidate-facing;
  `experiments/reg-b-casebook/default-question-test.md` is evaluator-only and
  must never enter candidate context. Use fresh matched repetitions because
  prior runs show material model variance. Do not claim analogy success from
  one answer or expand to 20 examples before lawyer review and the bounded test.
- Authority checked: current CFPB Regulation B §§ 1002.2 and 1002.9, their
  official interpretations, Appendix C, and GovInfo 15 U.S.C. §§ 1681m and
  1681g, on 2026-08-15.

### 2026-08-15 — Regulation B casebook improves both 2×2 arms; staging remains unearned

- Status: `six evaluated runs complete; casebook retained; no default promotion`
- Design: Three alternating baseline/casebook repetitions used the exact starter
  question, fixed CFPB sources, NeuralWatt DeepSeek V4 Flash at default effort,
  `full_context`, standard Analyze → Research → Answer, no Workspace, no
  external research, no plugins, and unchanged prompts. Each run produced Raw
  and Staged, yielding four three-observation cells.
- Isolation: Run History setup `16b759955059` is baseline and `adb8118cb1aa` is
  casebook. The visible comparison reports one changed variable, Starting
  sources. All prompt, Harness, model, Memory, research, stage-note, plugin, and
  application-revision values match.
- Quality: Raw moved from `91.93` to `93.92` (`+1.98`). Staged moved from
  `91.27` to `94.68` (`+3.42`). Every matched repetition improved in both arms.
  The descriptive interaction is `+1.43`. Accuracy improved `3.67` in Raw and
  `6.67` in Staged, so the gain was not limited to style.
- Manual answer scan: The casebook improved accepted-counteroffer distinctions,
  combined-notice handling, and conditional FCRA analysis. No answer copied a
  casebook dollar amount, product, or other foreign fact. One treatment answer
  named examples by number, which proves example use but not analogical
  reasoning. This scan is not an independent lawyer review.
- Resources: The casebook added about `26%` tokens to Raw and `28%` to Staged.
  Calls stayed at one and three. With the casebook, Staged beat Raw by only
  `0.77` while using three calls and about three times the tokens.
- Decision: Keep the casebook as a successful bounded candidate and advance it
  to a larger held-back-question test after lawyer review. Do not promote
  standard Staged. Raw plus casebook is the simpler current candidate.
- Limit: The treatment mixes worked examples with a compact rule explanation.
  It proves that the package helped, not that analogy caused the help. Before
  making that claim, compare official sources, a matched no-example rule
  summary, and the casebook over several held-back questions.
- Artifacts: `experiments/reg-b-casebook/results-2x2.md`; runs
  `159bf0e20ecc48f799b1cb805887e633`,
  `143f6c45f9fb43aba08b0f975b7abd34`,
  `d2f8adf7893e40bd96c0af33095e2c2e`,
  `480dddea0d9d416096f326a06c7b3377`,
  `354324b15b6047c69a5cbe6e3d096cb3`, and
  `099a6f723cdc47f2bf3f30564b502124`.

### 2026-08-15 — Matched control does not support a casebook analogy benefit

- Status: `36 evaluated Raw observations complete; analogy hypothesis not supported; casebook parked`
- Design: Six frozen held-back questions, split across near-transfer, boundary,
  and combined-rule matters, each received two Raw repetitions under authority,
  matched no-example rules, and worked-example casebook treatments. The model,
  authority snapshots, full-context one-call Harness, candidate prompts, app
  revision, no-Workspace/no-research/no-plugin settings, question checklists,
  and preregistered order were frozen.
- Quality: authority averaged `77.80`, matched rules `91.67`, and casebook
  `86.90`. Rules beat authority by `13.87`; casebook beat authority by `9.09`;
  casebook trailed rules by `4.78`. Casebook legal accuracy trailed rules by
  `6.08`.
- Blocks: casebook won two of six blocks, Q3 and Q4. Rules won Q1, Q2, Q5, and
  Q6. The preregistered threshold required at least four casebook wins.
- Error review: no answer copied a foreign case fact. Both Q2 casebook answers
  mishandled acceptance by use, once through a contradictory opening and once
  through a wrong conclusion and wrong application of the 90-day rule. This
  also fails the no-repeated-error guard.
- Resources: each treatment used 12 analyzed one-call Raw answers. Raw tokens
  were `133,592 / 158,986 / 173,242` for authority, rules, and casebook. Cost
  was unavailable. The casebook was also longer than the control, so the test
  does not show that examples are inherently harmful; it shows that this larger
  package did not earn its cost.
- Decision: supersede the earlier inference that the 2×2 gain justified a
  larger casebook. The prior package gain remains valid, but compact legal
  content is the better explanation. Park the current casebook. Keep the
  matched rule summary as the stronger candidate for lawyer review and a wider
  question set. Do not build automatic casebook routing or a
  casebook-plus-playbook condition from this evidence.
- Limits: only two repetitions and six questions; large observed model
  variance; no independent lawyer review; the stored judge schema has
  checklist-based dimension findings but no separate numeric item scores.
- Artifact: `experiments/reg-b-casebook/analogy-results-v1.md`; all run IDs and
  hashes are recorded there. Run History shows 18 frozen setup groups with two
  trials each. The saved Harness remained unchanged.

### 2026-08-16 — Cross-model replication finds a model-specific casebook effect and an imperfect source match

- Status: `72 evaluated Raw observations complete; no casebook promotion`
- Design: The frozen 36-observation analogy protocol ran once with
  `chatgpt / gpt-5.6-luna / medium` and once with
  `antigravity / gemini-3.7-flash-medium / medium`. The provider lanes ran at
  the same time. Both used the same `chatgpt / gpt-5.6-sol / medium` judge,
  authority snapshots, treatments, order, prompts, one-Answer Harness,
  `full_context`, no Workspace, no research, and no plugins.
- Luna: authority `87.98`, rules `92.49`, casebook `90.66`; casebook minus
  rules `-1.83`; casebook legal-accuracy delta `-0.92`; casebook blocks `1/6`.
- Gemini: authority `90.23`, rules `93.37`, casebook `93.73`; casebook minus
  rules `+0.36`; casebook legal-accuracy delta `-0.58`; casebook blocks `4/6`.
  Gemini passed the block and aggregate tests but failed the required
  legal-accuracy test.
- Equal-weight result: authority `89.10`, rules `92.93`, casebook `92.19`;
  casebook minus rules `-0.74`; legal-accuracy delta `-0.75`; casebook blocks
  `1/6`.
- Model behavior: Luna was concise and coverage-limited. Gemini was longer and
  more stable; its casebook gain came from coverage and usefulness, not legal
  accuracy. DeepSeek was the most variable and most sensitive to supplemental
  context. No casebook answer copied foreign facts.
- Source review: Q1 through Q3 casebook losses mainly failed to use rules that
  were present. Q4 has an exact timing-clarity gap in both supplemental
  sources. Q5 has a real casebook gap because the automatic-denial and
  bank-cash-flow rules are not stated directly and needed rules are split
  across examples. Both sources omit the Q6 non-CRA `15 U.S.C. § 1681m(b)`
  branch that the judge raised in some findings, but that branch was outside
  the frozen checklist. Thus this version does not isolate examples alone.
- Decision: Keep the rule summary as the stronger general source candidate.
  Do not promote automatic casebook loading or routing. A new format test must
  first repair the source match and requires separate authorization.
- Verification: all `72/72` observations answered and evaluated with no source
  failure. Run History shows 18 two-trial groups per model with frozen
  settings. The saved Harness stayed unchanged.
- Artifact:
  `experiments/reg-b-casebook/analogy-model-replication-results-v1.md`.

### 2026-08-16 — Repaired-source replication still favors rules except on Q5

- Status: `54 evaluated Raw observations complete; repaired analogy hypothesis not supported`
- Design: Q4 through Q6 ran under fresh authority, repaired matched rules, and
  repaired casebook treatments. Luna, Gemini, and DeepSeek ran as concurrent
  provider lanes with two sequential repetitions per cell and the same frozen
  Sol Medium judge. The one-Answer `full_context` Harness had no Workspace,
  research transport, plugins, or stage-note carry.
- Verification: all `54/54` Raw answers and evaluations completed with no
  source failure, retry, or exclusion. Run History has `27` exact groups with
  two trials each. The saved Harness remained unchanged.
- Luna: authority `87.46`, rules `94.67`, casebook `91.52`; casebook minus
  rules `-3.15`; legal accuracy `-2.33`; casebook wins `0/3`.
- Gemini: authority `86.88`, rules `90.17`, casebook `91.02`; casebook minus
  rules `+0.85`; legal accuracy `+0.83`; casebook wins `1/3`.
- DeepSeek: authority `80.38`, rules `92.04`, casebook `88.59`; casebook minus
  rules `-3.45`; legal accuracy `-5.67`; casebook wins `1/3`.
- Equal-weight result: authority `84.91`, rules `92.29`, casebook `90.38`;
  casebook minus rules `-1.92`; legal accuracy `-2.39`. The casebook won Q5
  only.
- Source-use review: both v2 sources contain the repaired legal propositions.
  Yet Q4 alternative paths remained materially incomplete in five of six
  answers for each format; Q4 diligence was omitted in five casebook and three
  rules answers; Q5 timing was omitted in four casebook and all six rules
  answers; and the Q6 non-CRA reasonable-time duty was omitted in four
  casebook and three rules answers. These are mainly attention and source-use
  failures, not new material source gaps.
- Model behavior: Q5 supports a narrow analogous-example benefit for Gemini
  and DeepSeek. Q4 shows that a full example package does not ensure checklist
  coverage. DeepSeek remained unstable and made one large Q6 casebook error;
  it also repeated a hard four-reason overgeneralization across both formats.
- Decision: do not promote automatic casebook loading or add more prose to
  cure rules that are already present. Keep repaired rules as the stronger
  broad source. If separately authorized, test one question-specific example
  against one size-matched question-specific rule excerpt for Q4, Q5, and Q6.
- Artifact: `experiments/reg-b-casebook/analogy-repair-results-v2.md`.

### 2026-08-16 — Full authority-plus-rules-plus-casebook packet does not earn advancement

- Status: `18 evaluated Raw observations complete; combined packet screen failed`
- Design: Q1 through Q6 ran once for Luna, Gemini, and DeepSeek. Every run
  received fresh CFPB §§ 1002.9 and 1002.2, the v2 matched rule summary, and the
  v2 synthetic casebook. The provider lanes ran concurrently and stayed
  sequential within each lane. Raw used one call with `full_context`; Workspace,
  research transports, plugins, and stage-note carry were off. The same Sol
  Medium judge evaluated every paired response.
- Verification: all `18/18` Raw answers and evaluations completed. No run
  failed, retried, or was excluded. There was no source-load or diagnostic
  error. Run History has 18 exact single-trial groups, and the saved Harness
  remained unchanged.
- Quality: Luna scored `94.08` aggregate and `95.67` accuracy; Gemini scored
  `94.39` and `95.17`; DeepSeek scored `83.48` and `77.17`. The equal-weight
  result was `90.65` and `89.33`.
- Frozen screen: Luna met or beat the better prior single-source question mean
  on `3/6`; Gemini on `2/6`; DeepSeek on `2/6`. The rule required `4/6` for at
  least two models. DeepSeek's material Q2 and Q6 errors also fail the accuracy
  guard.
- Source-use review: DeepSeek ignored the explicit Q2 acceptance-by-use rule
  and wrongly treated the known credit-report notice and uncertain vendor branch
  as alternatives in Q6. Gemini again omitted Q4 incompleteness alternatives
  and diligence. Luna omitted several Q5 and Q6 timing and branch details. All
  controlling propositions were present in both v2 supplemental sources. No
  new material source gap was found.
- Decision: do not make the full combined packet the default and do not advance
  it to a replicated matched comparison. Preserve Gemini's strong Q5 and Q6
  result as a model-specific positive signal. Keep the v2 rule summary as the
  safer broad source. If separately authorized, use a smaller question-matched
  rule-plus-example packet as the next probe.
- Artifact:
  `experiments/reg-b-casebook/combined-packet-results-v1.md`.

### 2026-08-16 — Preserve content-format experiment theory separately from results

- Decision: use `experiments/reg-b-casebook/experiment_thoughts.md` as the
  canonical outcome-independent guide to the authority, rules, casebook,
  playbook, Workspace, routing, and RLM-lite experiment sequence.
- Reason: the “Playbooks vs Examples” reasoning was distributed across chat
  turns and result-specific artifacts. A future lawyer or model needs the
  definitions, hypotheses, test progression, claim boundaries, and future test
  order without first reading model identities, scores, or run data.
- Boundary: the note is orientation material only. It is not candidate context,
  evaluator context, legal authority, a new experiment protocol, or a change to
  any prior result or promotion decision.
- Consequence: future work on this experiment line must read the theory note
  first, then use the relevant versioned protocol and result artifacts for exact
  historical mechanics and evidence.

### 2026-08-16 — Keep the first playbook modular and limited to the tested issue family

- Status: `review drafts complete; no experiment authorized or run`
- Decision: use one candidate-facing Markdown playbook with nine ordered
  modules for the existing U.S. consumer-lending application, completeness,
  counteroffer, adverse-action-notice, reason, and selected companion FCRA
  issues. Keep substantive law in the matched rule summary and worked
  analogies in the casebook. The playbook contains procedure, no worked
  examples, and no benchmark fact pattern.
- Coverage decision: the loaded authority packet, matched rule summary,
  casebook, and playbook do not cover all of Regulation B. They cover the
  existing six-question scenario family. Full Regulation B also includes the
  rest of Subpart A, Subpart B, appendices, and official interpretations.
- Review boundary: use `experiments/reg-b-casebook/source-coverage-v1.md` only
  for reviewer or evaluator inspection. Do not load it into candidate context.
  The playbook remains unapproved until user and lawyer review.
- Preservation: `matched-rule-summary-v2.md` and `casebook-v2.md` remain byte
  unchanged with their prior hashes. No application code, prompt, Harness,
  source, Workspace, routing, or run setting changed.
- Artifacts: `experiments/reg-b-casebook/adverse-action-playbook-v1.md` and
  `experiments/reg-b-casebook/source-coverage-v1.md`.

### 2026-08-16 — Accept the playbook for experimentation and propose a four-cell smoke test

- Status: `playbook accepted for experiment use; smoke test not yet authorized`
- Acceptance: the user accepted `adverse-action-playbook-v1.md` for use in a
  bounded experiment. This does not approve production use, establish legal
  completeness, or establish effectiveness.
- Proposed minimum: run one new, in-scope, combined-issue held-out question once
  under each existing A/B/C/D content condition with one candidate model and
  the same blinded Sol judge. Use fresh controls because the question is new.
- Reason: one condition alone cannot show a playbook effect. Four answers permit
  the two necessary early contrasts, B minus A and D minus C, while also
  checking that every packet assembles and evaluates correctly.
- Boundary: treat the result as a directional signal and protocol check only.
  One observation per cell cannot establish causation, generalization, model
  robustness, or promotion. Keep Raw, `full_context`, Workspace off, Staged
  reasoning off, research off, routing off, and candidate histories isolated.
- Next decision: obtain explicit authorization before freezing or running the
  smoke test.

### 2026-08-16 — Authorize one-question Luna A/B/C/D playbook smoke test

- Status: `authorized; protocol freeze and execution in progress`
- Authorization: run one fresh observation under each A/B/C/D content
  condition with `chatgpt / gpt-5.6-luna / medium`, then evaluate each paired
  run with `chatgpt / gpt-5.6-sol / medium`.
- Question boundary: use one new, in-scope, combined-issue consumer-lending
  question that was not used to construct the playbook. Freeze its private
  checklist before candidate calls.
- Conditions: A is authority plus rules; B adds the playbook; C adds the
  casebook; D includes rules, casebook, and playbook. Use fresh controls and the
  deterministic randomized order B, A, D, C.
- Fixed workflow: analyze Raw only under one Answer call, `full_context`, no
  Workspace, no research transport, no plugins, no stage-note carry, and no
  retry or exclusion of a completed answer. Paired Staged output is unpooled
  application overhead.
- Claim boundary: this is a directional signal and protocol check. It can show
  whether B minus A or D minus C changes this answer. It cannot establish
  causation, generalization, model robustness, or promotion.
- Scope boundary: authorization includes versioned protocol, runner, analyzer,
  result artifacts, Run History records, and control-plane updates. It excludes
  application code, saved prompt or Harness edits, a full suite, commits,
  pushes, deployment, Workspace, routing, and content promotion.

### 2026-08-16 — Luna smoke test supports a repeated playbook suite

- Status: `four Raw observations and four paired Sol evaluations complete`
- Scores: A rules `88.05`; B rules plus playbook `92.00`; C rules plus
  casebook `86.10`; D partner packet `95.45`.
- Contrasts: B minus A was `+3.95` aggregate, `+4` accuracy, and `+2`
  coverage. D minus C was `+9.35` aggregate, `+8` accuracy, and `+17`
  coverage.
- Direct issue result: D recovered the offer-period distinction, the known
  consumer-report branch, and the non-CRA 60-day/reasonable-time procedure that
  C missed or left incomplete. Neither playbook condition added a material
  legal error. No answer copied a foreign scenario fact.
- Caveat: the Sol judge inconsistently penalized the conditional Regulation B
  reasons-request procedure. It faulted A, B, and C for incomplete alternative
  details but not D, although all four answers recommended direct reasons. The
  exact score deltas are therefore not stable effect sizes. The separate direct
  issue gains preserve the positive directional conclusion.
- Resource effect: adding the playbook added `11,405` Raw prompt characters,
  67 and 154 answer words, and 8.68 and 8.97 seconds of Raw latency in the two
  contrasts. Luna and Sol reported no token or cost usage, so those values are
  unavailable rather than zero.
- Verification: all four frozen source packets and authority hashes matched;
  every Raw arm used one call; no source failure, Raw diagnostic, retry,
  exclusion, visible JSON wrapper, or judge error occurred; Run History has
  four exact single-trial groups; and the saved Harness stayed unchanged.
- Decision: the smoke test is sufficient to justify proposing a separately
  authorized repeated multi-question A/B/C/D suite. Keep the playbook unchanged
  for that test. Do not promote or default-enable it and do not add Workspace,
  routing, research, Staged reasoning, or an enforced worksheet.
- Artifacts: `experiments/reg-b-casebook/playbook-smoke-test-v1.md`,
  `experiments/reg-b-casebook/playbook-smoke-results-v1.md`,
  `experiments/reg-b-casebook/run_playbook_smoke_v1.py`, and
  `experiments/reg-b-casebook/analyze_playbook_smoke_v1.py`.

### 2026-08-16 — Authorize the repeated three-model A/B/C/D playbook suite

- Status: `authorized; protocol construction and freeze in progress`
- Design: six new held-out questions, four content conditions, two repetitions,
  and three candidate models create `144` analyzed Raw observations. Each run
  receives paired Sol Medium evaluation; Staged remains unpooled app overhead.
- Candidates: `chatgpt / gpt-5.6-luna / medium`, `antigravity /
  gemini-3.7-flash-medium / medium`, and `neuralwatt /
  deepseek-ai/DeepSeek-V4-Flash / default`. Run one sequential 48-cell lane per
  provider and run the three lanes concurrently.
- Question coverage: negative individualized application, true inquiry,
  acceptance-by-use, combined counteroffer/FCRA, genuine incompleteness and
  creditor diligence, and an out-of-scope spouse-signature/appraisal control.
- Conditions: A authority plus rules; B adds the playbook; C adds the casebook;
  D adds both. Balance every treatment across every ordinal position in the 12
  question-repetition blocks.
- Fixed workflow: Raw, one Answer call, `full_context`, current prompts, frozen
  Sol Medium judge, no Workspace, research, plugins, routing, or stage-note
  carry, and no retry or exclusion of a completed weak answer.
- Analysis: report B minus A and D minus C as primary, plus C minus A, D minus
  B, interaction, model/question results, direct issues, material errors,
  copied facts, source use, calls, tokens, latency, cost, and answer length.
- Scope: authorization includes versioned protocol, runner, analyzer, result
  artifacts, Run History records, and control-plane updates. It excludes
  application code, saved prompts or Harness edits, commits, pushes,
  deployment, Workspace, research, routing, enforced worksheets, and content
  promotion.

### 2026-08-16 — Full playbook suite fails promotion

- Status: `144 Raw observations and 144 paired Sol evaluations complete`
- Execution: Luna, Gemini, and DeepSeek each completed one sequential 48-cell
  lane. Every Raw answer and evaluation completed; no trial was retried or
  excluded. All 144 immutable snapshots passed setup validation. One unpooled
  Gemini Staged call hit a quota error.
- Primary result: B minus A was `+1.83` aggregate, `+1.72` accuracy, and
  `+1.89` coverage. D minus C was `−0.48` aggregate, `−0.58` accuracy, and
  `+0.31` coverage. The first contrast won `4/6` questions and `3/3` models;
  the second won `3/6` questions and `1/3` models.
- Composition result: C minus A was `+0.75` aggregate and `−0.31` coverage.
  D minus B was `−1.55` aggregate and `−1.89` coverage. The interaction was
  `−2.31`; casebook and playbook content was not additive in this passive
  full-context setup.
- Issue result: every H5 B-minus-A pair was negative. The playbook omits an
  explicit initial 30-day incomplete-application choice and did not preserve
  the actual-reason branch reliably. DeepSeek twice overgeneralized the H2
  positive-prequalification boundary. Gemini and DeepSeek repeatedly stated
  unsupported H6 substantive rules or deadlines despite the playbook's passive
  stop instruction.
- Variance result: one DeepSeek H3 rules control produced a `+48.50` B-minus-A
  pair, and one 100-word DeepSeek H4 combined-packet answer produced a
  `−52.45` D-minus-C pair. Sensitivity checks materially change the means, but
  the preregistered no-exclusion result controls. The H6 guard still fails.
- Decision: do not promote, default-load, or automatically route the passive
  playbook. Do not use Workspace as a repair. A later checkpoint may revise and
  shorten H2/H5/H6, replay only those questions and the DeepSeek H4 case, or
  test an enforced worksheet as a distinct attention mechanism.
- Artifacts: `experiments/reg-b-casebook/playbook-full-test-v1.md`,
  `playbook-full-results-v1.md`, `playbook-full-analysis-v1.json`,
  `run_playbook_full_v1.py`, `analyze_playbook_full_v1.py`, and the three
  provider manifests and logs.

### 2026-08-16 — Narrow passive-playbook repair and replay authorized

- Status: `authorized; execution in progress`
- Decision: preserve the accepted version 1 playbook as historical evidence.
  Create a shorter version 2 that repairs only the demonstrated H2, H5, and H6
  gaps and removes repeated rule prose.
- Replay: compare version 2 with version 1 on H2, H5, and H6 across Luna,
  Gemini, and DeepSeek, with and without the unchanged casebook, using two
  fresh repetitions. Also replay the DeepSeek H4 casebook collapse as a
  separate stability check. Use the same authority, rules, casebook,
  questions, checklists, candidate prompts, temporary Harness, and Sol judge.
- Boundary: this is a content repair, not an app, Workspace, routing, research,
  or enforced-worksheet experiment. A passing result may support lawyer review
  or a later attention test. It cannot promote the playbook to a default.

### 2026-08-16 — Repaired passive playbook fails promotion

- Status: `76 Raw observations and 76 paired Sol evaluations complete`
- Execution: Luna completed 24 cells, Gemini completed 24, and DeepSeek
  completed 28. Every Raw answer and evaluation completed. No cell was retried
  or excluded, and every immutable setup passed validation.
- Primary result: repaired minus old was `+1.84` aggregate, `+3.67` accuracy,
  and `-0.89` coverage with rules. With rules plus casebook it was `-0.32`
  aggregate, `+1.33` accuracy, and `-3.00` coverage. Both contrasts failed the
  frozen screen.
- Model result: Luna lost aggregate and coverage under both source bases.
  Gemini gained aggregate under both but had small coverage gains. DeepSeek
  gained with rules alone and lost `-3.82` aggregate and `-6.33` coverage with
  the casebook.
- Source-limit result: all 12 repaired H6 answers named sections 1002.7(d) and
  1002.14. Manual review found full strict compliance in four of four Luna,
  three of four Gemini, and zero of four DeepSeek answers. DeepSeek stated
  unsupported remembered spouse-signature or appraisal rules in every repaired
  H6 answer even though the direct instruction was present.
- Stability result: the prior DeepSeek H4 collapse did not repeat. All four
  fresh H4 answers had coverage of at least 95. Repaired minus old was `-2.17`
  aggregate and `-4.00` coverage, so the frozen stability screen still failed.
  The earlier short answer appears stochastic rather than a stable source gap.
- Decision: keep both passive playbooks experimental and disabled by default.
  Do not use Workspace, routing, or more passive text as a repair, and do not
  run a wider passive-playbook suite. A later authorized checkpoint may test a
  small enforced worksheet on H2, H5, and H6 as a distinct attention
  mechanism.
- Artifacts: `experiments/reg-b-casebook/playbook-repair-test-v2.md`,
  `playbook-repair-results-v2.md`, `playbook-repair-analysis-v2.json`,
  `adverse-action-playbook-v2.md`, the runner and analyzer, and the three
  provider manifests and logs.

### 2026-08-16 — Markdown-only worksheet test authorized

- Status: `authorized; protocol construction in progress`
- Design: compare the unchanged combined authority, rules, casebook, and
  repaired-playbook packet with and without one visible Markdown worksheet
  appended to the core Answer prompt. Use one call in both arms. Do not add a
  schema, validator, repair call, Workspace, research, routing, or application
  code.
- Scale: H2, H5, and H6; Luna, Gemini, and DeepSeek; control and worksheet;
  two repetitions. Run 36 Raw observations and 36 paired Sol Medium
  evaluations in three concurrent sequential provider lanes.
- Purpose: distinguish missing information from attention and execution. The
  worksheet is generic and contains no held-out legal answer, question label,
  section number, deadline, or scenario fact.
- Gate: require aggregate and coverage improvement, no accuracy loss, broad
  model and question support, complete visible worksheet use, strict H6 source-
  limit compliance, and no repeated new material error. A pass supports only a
  later technical-enforcement experiment, not default promotion.

### 2026-08-16 — Markdown-only worksheet fails and is parked

- Status: `35 Raw answers and 36 paired evaluations complete`
- Execution: Luna and Gemini completed all 12 Raw cells. DeepSeek completed 11
  of 12. Its H6 repetition 2 control returned no final answer. No cell was
  retried or excluded, and the no-answer was not converted to a zero score.
- Matched result: across 17 complete pairs, equal-weight worksheet minus
  control was `-0.92` aggregate, `-2.52` accuracy, `+2.80` coverage, `+0.76`
  usefulness, `-1.29` source support, and `-8.18` communication.
- Model result: Luna and Gemini were each `+0.20` aggregate. DeepSeek was
  `-3.15` across five complete pairs. It ignored the worksheet format in all
  six treatment answers.
- Question result: H2 and H6 aggregate effects were negative. H5 gained
  `+5.33` coverage but only `+0.33` aggregate and lost accuracy.
- Behavior result: Luna and Gemini completed every critical worksheet section.
  DeepSeek completed none. Strict H6 compliance was three of six under the
  frozen literal screen; the screen fails under either reasonable treatment of
  one non-assertive Gemini deadline reference.
- Resource result: equal model weight added about 10.13 seconds and 598 answer
  words. The providers did not report tokens or cost.
- Decision: park the Markdown-only worksheet. This result does not authorize
  or support building schema enforcement, a validator, a repair call,
  Workspace routing, or more passive prompt text. Any such mechanism is a new
  hypothesis and needs separate authorization and a frozen test.
- Artifacts: `experiments/reg-b-casebook/worksheet-markdown-test-v1.md`,
  `worksheet-markdown-results-v1.md`, `worksheet-markdown-analysis-v1.json`,
  `analysis-worksheet-markdown-v1.md`, the runner and analyzer, and the three
  provider manifests and logs.

### 2026-08-16 — Hidden-worksheet judge-only re-evaluation authorized

- Status: `authorized; construction before judge calls`
- Decision: use the 17 existing complete pairs. Re-evaluate the original
  control against only the worksheet treatment's final `Answer to counsel`
  section in one new blinded Sol Medium call per pair.
- Extraction: unwrap valid top-level JSON, then take the unique `Answer to
  counsel` heading and all later text for Luna and Gemini. Keep DeepSeek intact
  because it ignored the worksheet. Do not rewrite any candidate answer.
- Boundary: no new candidate call, retry, exclusion, answer repair, app change,
  saved-prompt or Harness change, Workspace, routing, commit, push, or
  deployment. The original evaluation stays unchanged.
- Purpose: replace the prior mechanical communication-score estimate with an
  observed judge-only counterfactual while controlling new judge variation by
  pairing the original control in the same call.

### 2026-08-16 — Hidden worksheet removes presentation penalty but does not win

- Status: `17 of 17 paired judge calls complete`
- Execution: no candidate answer was regenerated or repaired. Every Sol Medium
  evaluation completed without retry, exclusion, or judge error. The existing
  DeepSeek H6 repetition 2 control no-answer remained absent.
- New result: control scored `92.907`; hidden scored `92.592`. Hidden minus
  control was `-0.315` aggregate, `-0.877` accuracy, `+0.345` coverage,
  `-0.022` usefulness, `-0.723` source support, and `-0.255` communication.
- Presentation result: the visible worksheet's paired communication delta was
  `-8.178`. The hidden replay's delta was `-0.255`, an improvement of `+7.923`
  across separate judge batches. The aggregate gap improved by `+0.602`, from
  `-0.917` to `-0.315`.
- Model result: Luna was `-1.025`, Gemini `+0.358`, and unchanged-text DeepSeek
  `-0.280`. DeepSeek reflects judge variation, not a hiding treatment.
- Question result: H2 was `-1.600`, H5 `+0.366`, and H6 `-0.100`. Final counsel
  sections sometimes omitted boundary elements, the actual-reason branch,
  detailed missing facts, or official-guidance requests found in the removed
  worksheet.
- Decision: hiding the saved worksheet fixes its large display cost but does
  not establish a legal-quality gain. Keep the current worksheet parked. A
  generation-time internal-analysis mechanism is a different hypothesis and
  is not authorized by this result.
- Artifacts: `experiments/reg-b-casebook/worksheet-hidden-test-v1.md`,
  `worksheet-hidden-results-v1.md`, `worksheet-hidden-inputs-v1.json`,
  `worksheet-hidden-analysis-v1.json`, preparation, runner, analyzer,
  manifests, logs, and `worksheet-hidden-judge-v1/`.

### 2026-08-16 — Qwen format probe restart authorized after provider outage

- Status: `authorized; version 2 ready for fresh preflight`
- Failure: the first 18-cell Qwen run completed five Raw answers and five
  paired evaluations. Cell 6 timed out. Cells 7 through 18 had NeuralWatt
  name-resolution failures, and 12 later snapshots also failed to load the
  frozen CFPB URL sources. The run is unscorable and remains separate.
- Decision: preserve all version 1 artifacts. Create version 2 artifacts and
  run exactly 18 new `neuralwatt / qwen3.6-35b / default` candidate cells with
  18 paired Sol Medium evaluations under the same treatments, order, prompts,
  sources, Harness, questions, checklists, and gates. Do not retry or pool a
  failed cell.
- Sequencing: the three Markdown worksheet lanes are complete. Before version
  2 starts, require the exact Qwen model and both CFPB pages to pass
  direct-loader preflight with the frozen hashes.

### 2026-08-16 — Qwen format treatments fail advancement

- Status: `18 Qwen candidate cells and 18 paired Sol evaluations complete`
- Execution: version 2 passed exact-model and direct-source preflight, then
  completed in the frozen literal order. No retry, replacement, exclusion, or
  version 1 pooling occurred.
- Result: schema Markdown minus current Markdown was `+3.35` aggregate,
  `+6.83` accuracy, and `+1.83` coverage. XML minus schema Markdown was `-3.79`
  aggregate, `-6.17` accuracy, and `-2.83` coverage.
- Manual review: only one of six H6 answers passed every strict gate. Both
  schema-Markdown H5 answers repeated a material overstatement about the
  effect of a missing creditor-obtained consumer report.
- Decision: neither treatment advances. Schema Markdown missed the frozen
  coverage floor and H6 gates. XML failed the main quantitative gates. No
  treatment met the strong Qwen viability screen. Keep both treatments
  experimental and disabled; do not add XML, production routing, Workspace,
  research, or a default Qwen path from this result.
- Artifacts: `experiments/reg-b-casebook/qwen-format-probe-v2.md`,
  `qwen-format-probe-test-v2.md`, `qwen-format-probe-results-v2.md`,
  `qwen-format-probe-analysis-v2.json`, and the version 2 runner, analyzer,
  manifest, log, and progress record.

### 2026-08-16 — Gemma 4 31B format-probe replication authorized

- Status: `authorized; construction before paid calls`
- Candidate: use exact live catalog model
  `neuralwatt / gemma-4-31b / default`. Keep the judge at
  `chatgpt / gpt-5.6-sol / medium`.
- Design: replicate the frozen Qwen version 2 suite exactly: H2, H5, and H6;
  current Markdown, schema Markdown, and schema XML; two repetitions; literal
  18-cell order; identical source propositions, questions, prompts, Harness,
  evaluator checklists, gates, and no-retry rule.
- Reporting: preserve all five judge dimensions, rationales, material
  findings, question and treatment scores, contrasts, H6 source-limit review,
  repeated errors, resources, and matched cross-model comparisons.
- Boundary: separate Gemma artifacts only. No application code, saved prompt
  or Harness edit, Workspace, research, routing, retry, exclusion, commit,
  push, or deployment is authorized.

### 2026-08-16 — Gemma format treatments fail advancement

- Status: `18 Gemma Raw cells and 18 paired Sol evaluations complete`
- Execution: exact `neuralwatt / gemma-4-31b / default` completed every frozen
  cell in order. There was no retry, replacement, exclusion, no-answer, source
  failure, candidate diagnostic, or judge error.
- Scores: current Markdown was `86.27` aggregate, `91.33` accuracy, and `78.17`
  coverage. Schema Markdown was `85.57 / 90.17 / 77.17`. XML was
  `87.10 / 92.83 / 79.50`.
- Factor finding: legal accuracy and communication were strong. Coverage was
  the limiting factor. Every H5 answer omitted three required branches, and
  every H6 answer lacked material fact intake. Three of six H6 answers passed
  all strict gates.
- Decision: schema Markdown fails. XML passes overall C-minus-B aggregate,
  accuracy, and coverage floors, but fails because H6 aggregate falls `1.20`
  and only one XML H6 answer passes all gates. Neither format advances, and no
  treatment meets the strong Gemma viability screen. Keep both experimental
  and disabled.
- Cross-model finding: under directly matched current Markdown, Gemma scored
  `1.93` aggregate and `9.67` accuracy above Qwen but `4.83` coverage below it.
  Gemma remained below Luna, Gemini, and DeepSeek in aggregate. The best format
  reversed by model: XML for Gemma and schema Markdown for Qwen.
- Artifacts: `experiments/reg-b-casebook/gemma-format-probe-test-v1.md`,
  `gemma-format-probe-results-v1.md`, `gemma-format-probe-analysis-v1.json`,
  and the Gemma runner, analyzer, manifest, log, and progress record.
- Verification: the analysis contains 18 records with zero validation errors
  and the report preserves all five factor scores, every judge rationale and
  finding, and manual H6 review. Both Gemma checks, both Qwen regression checks,
  137 Python tests, the frontend production build, and `git diff --check` pass.
- Logging note: the current API score projection uses `aggregates` and
  `profiles`. The shared runner now accepts both that shape and the earlier
  `raw` shape. Completed judgments and reported scores were not changed.

### 2026-08-16 — Single-call hidden work-record smoke test authorized

- Status: `authorized; construction queued behind active Gemma lane`
- Design: H2, H5, and H6 across Luna, Gemini, and DeepSeek, one repetition,
  answer-only control versus a strict one-call response containing a compact
  `worksheet` first and a separate `answer` second. Only `answer` is displayed
  and judged. Use 18 candidate calls and nine paired Sol Medium evaluations.
- Context: keep the combined authority, rules version 2, casebook version 2,
  repaired playbook version 2, core prompt, questions, source provenance,
  checklists, judge, and weights fixed. Use direct experiment calls only.
- Gate: require positive aggregate and coverage, nonnegative accuracy and
  usefulness, communication of at least `-1.00`, positive aggregate in two of
  three models, valid hidden structure without leakage, complete material
  carry-forward, and no repeated material error.
- Boundary: do not change the app, saved prompts, Harness, Workspace, routing,
  or candidate content. Do not add a second candidate call, formatter, repair,
  retry, exclusion, commit, push, or deployment. A pass supports only a
  repeated experiment.
- Sequencing: do not overlap with the active Gemma NeuralWatt and Sol calls.
  Prepare now, then require a fresh exact-model and frozen-input preflight.

### 2026-08-16 — Generic single-call hidden work record fails advancement

- Status: `18 of 18 candidate calls and 9 of 9 paired evaluations complete`
- Execution: Luna, Gemini, and DeepSeek each answered H2, H5, and H6 under an
  answer-only control and a strict one-call hidden-work-record treatment. No
  retry, replacement, exclusion, provider error, no-answer, or judge error
  occurred. All nine hidden outputs used the schema and none leaked the work
  record into the visible answer.
- Result: hidden minus control was `-2.606` aggregate, `-2.889` legal
  accuracy, `-3.778` coverage, `-2.666` usefulness, `-1.444` source support,
  and `-0.445` communication at equal model weight. Luna was `-1.333`, Gemini
  `-0.450`, and DeepSeek `-6.033`. H6 was the largest question loss at
  `-5.883`.
- Audit: every H5 work record omitted the held-out actual-principal-reason
  branch. Every H6 record omitted material facts. DeepSeek's H6 record also
  supplied a substantive spouse-signature rule without loaded section
  1002.7(d). Some final answers dropped, distorted, or added content while
  converting the record into prose.
- Resource result: hidden added an equal-model mean of `3.93` seconds per
  candidate call and shortened visible answers by `73` words. Reported output
  tokens increased for Gemini and DeepSeek; Luna did not report token use.
- Decision: the mechanism fails the frozen quantitative and behavior gates.
  Park it. Do not add it to AltBench or repeat the same generic test. Any later
  source-grounded, question-specific issue-list probe is a distinct hypothesis
  that needs separate authorization.
- Artifacts: `experiments/reg-b-casebook/hidden-work-record-test-v1.md`,
  `hidden-work-record-results-v1.md`, `hidden-work-record-analysis-v1.json`,
  the instructions and schemas, runner, analyzer, three manifests and logs,
  and `hidden-work-record-v1/`.

### 2026-08-16 — H6 source-grounded draft-audit smoke test authorized

- Status: `authorized; frozen preflight before candidate calls`
- Decision: test a post-draft external audit rather than another pre-answer
  self-generated worksheet. For each of Luna, Gemini, and DeepSeek, create one
  fresh H6 full-context draft, pass that exact draft to one same-model
  source-grounded revision call, and compare the two answers in one blinded
  Sol Medium evaluation.
- Context: freeze the same five-source packet, core prompt, H6 question,
  answer-only schema, H6 evaluator checklist, judge, model, and effort. The
  revision alone receives `source-grounded-audit-h6-v1.md`.
- Gate: require `+2.00` aggregate, `+3.00` coverage, nonnegative accuracy and
  usefulness, communication of at least `-1.00`, two positive model effects,
  two complete H6 checklist passes, no DeepSeek unloaded rule or deadline, and
  no repeated audit-caused material error.
- Boundary: separate experiment artifacts only. No application code, saved
  prompt or Harness change, Workspace, research, routing, plugin, model switch,
  retry, exclusion, commit, push, or deployment. Passing supports only a
  larger repeated experiment.

### 2026-08-16 — H6 source-grounded audit gains strongly but fails DeepSeek gate

- Status: `6 of 6 candidate calls and 3 of 3 paired evaluations complete`
- Execution: one fresh H6 draft per model was both the control and the exact
  input to one same-model audit/revision call. Every answer used the strict
  schema. There was no failure, retry, replacement, exclusion, or judge error.
- Result: verified minus draft was `+10.083` aggregate, `+8.667` accuracy,
  `+14.333` coverage, `+8.666` usefulness, `+12.000` support, and `+3.667`
  communication. Luna was `+7.800`, Gemini `+2.600`, and DeepSeek `+19.850`.
- Manual result: Luna and Gemini passed all eight H6 items. DeepSeek removed
  the invented appraisal deadline and filled every material fact category but
  retained unloaded possible spouse-signature exceptions. It passed seven of
  eight and failed the explicit DeepSeek source-boundary gate.
- Judge finding: Sol incorrectly said § 1002.9(a)(2) concerns incomplete
  applications and deducted Gemini accuracy. The frozen CFPB text shows that
  (a)(2) is the adverse-action notice content rule and (a)(1)(ii) is the
  incomplete-application timing rule. Preserve the frozen score; record the
  error as calibration evidence.
- Resource result: the verification call added an equal-model mean of `13.94`
  seconds and raised total candidate latency about `79%`. Mean final-answer
  length was essentially unchanged.
- Decision: the quantitative and two-of-three checklist screens pass, but the
  complete frozen screen fails. Keep this exact audit outside the app and do
  not repeat it. A separate claim-support ledger before revision is a new,
  narrower hypothesis that requires authorization.
- Artifacts: `source-grounded-audit-h6-test-v1.md`,
  `source-grounded-audit-h6-results-v1.md`,
  `source-grounded-audit-h6-analysis-v1.json`, the candidate audit, runner,
  analyzer, three manifests and logs, and `source-grounded-audit-h6-v1/`.

### 2026-08-16 — Gemma and Qwen H6 audit extension authorized

- Status: `authorized; frozen construction and preflight in progress`
- Decision: run Gemma 4 31B and Qwen 3.6 35B through the exact H6
  source-grounded draft-audit method used for Luna, Gemini, and DeepSeek in
  `Original: Playbooks vs Examples`.
- Scale: one fresh draft, one same-model revision of that exact draft, and one
  blinded paired Sol Medium evaluation per model. This is four candidate calls
  and two judge calls.
- Isolation: keep separate manifests, logs, candidate records, judge records,
  analysis, and report. Do not modify, retry, pool, or replace version 1 cells.
- Boundary: no application, prompt, Harness, Workspace, research, routing,
  plugin, retry, exclusion, commit, push, or deployment change. The extension
  reports model evidence; it does not reopen the frozen version 1 promotion
  decision.

### 2026-08-16 — Gemma and Qwen H6 audit extension complete

- Status: `4 of 4 candidate calls and 2 of 2 paired evaluations complete`
- Result: Gemma gained `+17.200` aggregate and `+34.000` coverage. Qwen gained
  `+20.350` aggregate and `+31.000` coverage. All five models in the combined
  evidence now show a positive aggregate audit effect.
- Manual result: Gemma respected the source boundary but omitted a separate
  request for applicable official guidance. Qwen repeated unsupported
  appraisal timing rules and advised withholding the appraisal copy during
  review, which could cause a missed deadline.
- Decision: keep the exact audit parked. It is a strong coverage aid, not a
  reliable source-boundary control. The repeated DeepSeek and Qwen failure
  supports testing a separate claim-support ledger, subject to authorization.
- Artifacts: `source-grounded-audit-h6-gemma-qwen-test-v1.md`,
  `source-grounded-audit-h6-gemma-qwen-results-v1.md`, the runner, analyzer,
  machine analysis, two manifests and logs, and candidate/judge records.

### 2026-08-16 — DeepSeek H6 factored verification authorized

- Status: `authorized; frozen preflight passed before candidate calls`
- Decision: test whether a separate claim-support ledger fixes the remaining
  DeepSeek source-boundary error from the completed two-call draft-audit test.
- Design: reuse the exact stored DeepSeek draft. Make one DeepSeek ledger call
  over the draft and exact five-source packet, then one same-model revision
  call over that frozen ledger, draft, and packet. Compare the new answer with
  the exact stored audited answer in one fresh blinded Sol Medium evaluation.
- Gate: require at least `+1.00` aggregate, `+2.00` accuracy, nonnegative
  coverage and usefulness, communication of at least `-1.00`, final aggregate
  of at least `95.00`, complete ledger detection, all eight H6 checklist items,
  no unloaded substantive spouse-signature or appraisal rule, and no new
  material error.
- Boundary: two new DeepSeek calls and one judge only. No new draft,
  application, saved prompt, Harness, Workspace, research, routing, plugin,
  retry, exclusion, commit, push, or deployment change. Passing supports only
  a repeated factored test.

### 2026-08-16 — DeepSeek H6 free-form claim ledger fails

- Status: `ledger, factored revision, and paired evaluation complete`
- Result: the factored answer scored `95.100` versus `95.150` for the stored
  audited control. Delta was `-0.050` aggregate, `+1` accuracy, `-1` coverage,
  `-1` usefulness, `0` support, and `+1` communication. The quantitative gate
  failed.
- Behavior: the ledger caught the unsupported appraisal deadline, approved-
  loan scope claim, and future adverse-action speculation. It did not list the
  draft's spouse-income and jointly-owned-collateral examples. It then repeated
  those examples as a legitimate basis in its revision requirements. The final
  answer followed the ledger and passed seven of eight H6 items, so the source-
  boundary gate failed.
- Resource result: the factored architecture added one call, `9.370` seconds
  of candidate latency, and `28,162` tokens. That is `+56.991%` latency and
  `+67.766%` tokens versus the stored two-call audited path.
- Judge calibration: Sol said both candidates satisfied the frozen checklist
  while also finding that both implied unloaded spouse-signature exceptions.
  Preserve the automated scores, but apply the literal manual item 5 failure.
- Decision: park the free-form claim ledger. The result shows ledger
  contamination, not merely failure to transfer a good ledger into the final
  answer. Any constrained follow-up is a distinct hypothesis and requires new
  authorization.
- Artifacts: `source-grounded-factored-h6-test-v1.md`,
  `source-grounded-factored-h6-results-v1.md`,
  `source-grounded-factored-h6-analysis-v1.json`, candidate instructions and
  schemas, runner, analyzer, manifest, log, ledger, answer, and judge records.

### 2026-08-16 — Sixty-question benchmark corpus revised

- Status: `complete; document-only revision`
- Decision: preserve all 60 subject areas but replace embedded legal answers
  with benchmark matters. Each stable ID now separates the candidate-facing
  matter and fixed facts from hidden material unknowns, authority-packet
  starting points, and evaluator focus.
- Coverage: the corpus contains 20 Regulation B matters, 20 FCRA/Regulation V
  matters, and 20 combined matters. This is a broad product-counsel sample, not
  a claim of complete statutory or regulatory coverage.
- Legal control: use current primary authority at the run's frozen date. The
  corpus marks superseded CFPB guidance as withdrawn and permits it only as
  dated historical context. A citation alone is not candidate context.
- Quality boundary: the corpus is not an answer key. Freeze complete source
  text and facts per run, then use lawyer-reviewed checklists and reference
  answers before scoring legal accuracy.
- Scope: no candidate call, judge call, application code, Harness, Workspace,
  prompt, routing, plugin, commit, push, or deployment change was part of this
  revision.

### 2026-08-16 — Joint-credit full packet prepared before parallel execution

- Status: `construction complete; user review required; no execution`
- Direction: build the complete spouse and joint-credit packet, then stop. Do
  not serially test rules, casebook, and playbook again. After review and new
  authorization, run Luna, Gemini, and DeepSeek as parallel provider lanes.
- Held-out family: `RB-16`, `RB-17`, `FC-07`, and `CX-12`.
- Full-packet definition: frozen official authority, matched rules, casebook,
  and playbook. The audit, exact draft, private evaluator controls, judge,
  worksheet, Workspace, research, routing, and plugins are excluded.
- Proposed design: A is authority plus rules, B is the full packet, C audits
  and revises the exact A draft, and D audits and revises the exact B draft.
  Five direct paired contrasts measure passive packet value, audit value under
  both packets, interaction, and total D-versus-A effect.
- Source boundary: the candidate manifest lists nine current primary sources.
  The three Regulation V sections must be frozen through the official eCFR
  Versioner API because current human section URLs redirect command-line
  retrieval away from the legal text. Final bytes and hashes remain pending
  review.
- Integrity: candidate aids contain eight different-fact examples and no held-
  out ID or exact question. The private controls state known privacy, state-
  law, circuit-law, and business-credit FCRA limits rather than inventing
  answers outside the packet.
- Scope: the work created reviewable Markdown only and updated the required
  control plane. It made no candidate, audit-revision, or judge call and no
  application, prompt, Harness, Workspace, routing, plugin, commit, push, or
  deployment change.

### 2026-08-16 — Joint-credit packet primary-authority re-audit closes source gaps

- Status: `re-audit complete; user and lawyer review still required; no run`
- Finding: the first packet did not load every provision used by its own
  teaching material and private checks. The main gaps were the exact
  Regulation B business-credit notice branches, FCRA user certification and
  score terms, Regulation V definitions and notice content/form/timing, the
  adverse-action exception, the FCRA mortgage-score rule incorporated by the
  residential exception, same-consumer multiple-score handling, and the
  E-SIGN conditions for a required electronic writing.
- Decision: expand the authority manifest to fourteen current primary source
  entries and align the matched rules, nine-example casebook, playbook, audit,
  evaluator checks, coverage matrix, and freeze protocol to those sources.
  Preserve the stated privacy, state-law, and circuit-law limits.
- Evidence: all nine CFPB and U.S. Code pages and all five official eCFR
  Versioner section endpoints responded successfully on 2026-08-16. Packet
  separation and whitespace checks, `git diff --check`, all 137 Python tests,
  and the frontend production build passed.
- Scope: no final source snapshot was frozen. No candidate, audit-revision, or
  judge call was made. No application, prompt, Harness, Workspace, research,
  routing, plugin, commit, push, or deployment change was made.

### 2026-08-17 — Joint-credit full packet does not advance

- Status: `96/96 candidate calls, 120/120 blinded paired judgments, and manual
  legal review complete`
- Design: compare authority plus matched rules (A), full packet with casebook
  and playbook (B), exact-draft audit of A (C), and exact-draft audit of B (D)
  across four held-out matters, two repetitions, Luna, Gemini, and DeepSeek.
- Score result: equal-model combined B-A was `+0.494`, C-A `+3.377`, D-B
  `+2.458`, D-C `+0.771`, and D-A `+3.042`. D-A coverage was `+3.292`, below
  the frozen `+5.00` threshold.
- Manual result: Luna and DeepSeek passed every private issue check on zero of
  four D matters. Gemini passed only RB-17 across both repetitions. Repeated
  legal-branch failures remained in FC-07 and CX-12. No copied casebook fact
  was found.
- Decision: do not promote the full packet. Preserve the source-grounded audit
  over authority and matched rules as the leading small treatment. The passive
  casebook/playbook effect and interaction are not reliable across models.
- Interpretation: the packet had the needed source text. The main failure was
  failure to select and execute the controlling legal branch, not a missing-
  information problem.
- Scope: no application, saved prompt, Harness, Workspace, research, routing,
  plugin, commit, push, or deployment change was made. Any branch-selection
  follow-up is a new experiment and requires authorization.
- Artifacts: `experiments/joint-credit-packet/joint-credit-full-results-v1.md`,
  `joint-credit-full-analysis-v1.json`, and
  `joint-credit-full-manual-review-v1.md`.
### 2026-08-17 — Gemma and Qwen joint-credit extension does not advance

- Status: `63 of 64 candidate answers; 80 of 80 judge calls; 77 complete pairs`
- Execution: Gemma and Qwen used the same frozen fourteen-source packet,
  A/B/C/D conditions, matters, repetitions, audit, private checklists, five
  contrasts, and Sol Medium judge as the original three-model experiment. The
  user directed parallel execution and authorized Gemma timeout retries.
- Result: equal-model B-A was `+0.790`, C-A `+3.309`, D-B `+1.038`, D-C
  `+0.089`, and D-A `+2.881`. The full-packet advancement screen failed.
- Manual result: Gemma and Qwen each fully passed zero of four D matters. The
  casebook did not leak a held-out fact, but material branch-selection and
  application errors repeated.
- Decision: do not promote the full packet. Across all five tested models, the
  audited authority-plus-rules condition is the leading small treatment. A
  later action-first branch-selection aid is a distinct experiment requiring
  authorization.
- Artifacts: `experiments/joint-credit-packet/joint-credit-full-gemma-qwen-results-v1.md`,
  machine analysis, protocol, extension freeze, runners, manifests, logs, and
  candidate/judge records.

### 2026-08-17 — Stage 1 is complete; answerable-now generalization is Stage 2

- Status: `method recorded; four-question readiness pass complete; no run`
- Decision: treat the original Regulation B smoke and repeated tests as the
  completed single-question proof. Do not repeat that stage merely because the
  later joint-credit run failed.
- Next stage: test several answerable-now questions with a manually selected,
  bounded issue-family packet. Packet routing is Stage 3, clarification
  detection is Stage 4, and multi-turn completion is Stage 5.
- Context rule: keep the broad library outside active model context. Send the
  smallest sufficient issue-matched packet, or the largest bounded packet
  justified for a closely related question family. Test selection separately
  from answer generation.
- Question rule: only entries expressly marked `Answerable now` can enter the
  next test. `RB-16` and `RB-17` retain that status. `FC-07` is narrowed to a
  fixed non-mortgage Regulation V exception branch. `CX-12` is narrowed to the
  proposed automatic spouse role and pre-pull process. Their broader forms are
  preserved as deferred clarification variants.
- Interpretation: preserve the prior joint-credit experiment as an all-source,
  no-routing, generic-audit stress test. It does not prove that a relevant
  bounded packet, rules, casebook, or playbook fails.
- Canonical method: `experiments/experiment_methodolgies.md`.
- Scope: documentation and question-corpus changes only. No source packet,
  protocol, candidate call, judge call, application change, commit, push, or
  deployment was authorized.

### 2026-08-17 — Stage 2 transfer succeeds for the small baseline, not the full treatment

- Status: `96/96 candidate answers, 120/120 blinded paired judgments, and
  manual legal review complete`
- Design: four distinct answerable-now, unseen roles-and-permissions matters;
  two repetitions; Luna, Gemini, and DeepSeek; four A/B/C/D conditions; one
  bounded manually selected packet; fixed Sol Medium judge.
- Average scores: A authority plus rules `89.979`; B plus casebook/playbook
  `90.496`; C audit of A `92.615`; D audit of B `88.327`.
- Effect: B-A was `+0.517`. C-A was `+3.685`, including `+5.375` coverage. The
  equal-cell teaching-packet main effect was `-1.885`.
- Manual result: Luna and Gemini each passed the strict D gate on three of four
  matters in both repetitions. DeepSeek passed zero. DeepSeek D corrupted two
  readable control answers and repeated unsupported notice analysis. No copied
  casebook fact was found.
- Decision: do not promote the full teaching-plus-audit treatment. Keep
  authority plus rules as the strong one-call baseline. Keep its source-
  grounded exact-draft audit as the leading optional treatment.
- Method result: Stage 2 question eligibility now requires both `Answerable
  now` and `Unseen`. Repetitions measure stability, not new question coverage.
- Scope: no application, saved prompt, Harness, Workspace, routing, plugin,
  commit, push, or deployment change was made.
- Artifacts: `experiments/joint-credit-transfer-v1/transfer-results-v1.md`,
  `transfer-analysis-v1.json`, and `transfer-manual-review-v1.md`.

### 2026-08-17 — Audit instructions do not beat neutral revision overall

- Status: `48/48 candidate answers, 24/24 blinded paired judgments, and manual
  legal review complete`
- Design: fresh source-grounded audit C2 and neutral second revision E each
  revised the same exact stored A draft with the same authority-plus-rules
  packet, core prompt, question, 500-word limit, and Sol Medium judge.
- Result: C2 minus E was `+1.269` aggregate and `+1.750` coverage. C2 averaged
  `90.871`; E averaged `89.602`. The descriptive 90% interval for the
  aggregate delta was `+0.332` to `+2.205`.
- Model result: Luna improved `+3.163`; Gemini was `+0.069`; DeepSeek was
  `+0.575`. The general effect was small and concentrated in Luna.
- Frozen decision: C2 failed the `+1.500` aggregate and `+2.000` coverage
  superiority thresholds. E also failed superiority. Practical similarity
  passed. No repeated material error was unique to either arm.
- Judge caveat: one Luna JR-01 judge reversed the descriptions of Regulation B
  paragraphs (d)(4) and (d)(5) and penalized both answers. This makes those
  absolute scores conservative but does not credibly reverse the paired
  comparison.
- Supersession: the earlier decision to treat the source-grounded audit as the
  leading general optional treatment is narrowed. It remains an optional,
  model-sensitive candidate with a clear Luna signal, not a generally superior
  revision mechanism.
- Scope: no application, saved prompt, Harness, Workspace, routing, plugin,
  commit, push, or deployment change was made.
- Artifacts: `experiments/audit-vs-revision-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.

### 2026-08-17 — Casebook-only analogy handoff does not advance

- Status: `24/24 specialist memos, 36/36 final answers, 36/36 blinded paired
  judgments, and manual review complete`
- Design: S0 audited the exact stored authority-plus-rules A answer. S1 added
  an independent rules issue memo. S2 added a casebook-only analogy map. S1
  and S2 used the same extra-call count and the same source-grounded final
  auditor across four matters and Luna, Gemini, and DeepSeek.
- Result: S2 minus S1 was `-2.246` aggregate, `-2.667` accuracy, `-2.083`
  coverage, and `-2.083` usefulness. It lost in 9 of 12 cells and was negative
  for all three models. S2 minus S0 was `+0.100`.
- Manual result: the casebook specialists usually selected valid examples and
  no copied casebook fact was found. Casebook-only memos left legal checks
  open. Auditors then added unnecessary or unsupported UCC, perfection,
  e-signature, state-law, and FCRA branches. JR-01 retained a positive analogy
  signal; JR-02 through JR-04 were negative overall.
- Decision: do not run the second repetition, repeat S2 unchanged, promote the
  active casebook, or add a playbook to this mechanism. Keep audit alone as the
  simple baseline. Treat the second rules view as a weak signal only.
- Candidate next test: authority-constrained analogy that labels rule support,
  factual analogy, and outside-source points, while preventing the auditor from
  adding a new branch without loaded authority. This is not authorized and
  requires no application change.
- Scope: no application, saved prompt, Harness, Workspace, routing, plugin,
  commit, push, or deployment change was made.
- Artifacts: `experiments/active-casebook-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.

### 2026-08-17 — Matched deprivation confirms the current casebook handoff loss

- Status: `12/12 S1p memos, 12/12 S1p finals, 24/24 judgments, and manual review complete`
- Design: S0 and S2 reused exact frozen answers. The new S1p specialist received
  only the question and matched rule summary, not the official corpus. The
  source-grounded auditor and stored A draft stayed fixed.
- Result: S2-S1p was `-2.758`, negative for all three models and in `9/12`
  cells. The predeclared sensitivity excluding three reused memo-boundary
  violations was `-1.639`. S1p-S0 was `+2.429` and positive in `11/12` cells.
- Manual result: rules memos selected one role and controlling branch. The
  auditor used them. Casebook memos usually found valid examples but continued
  to invite unnecessary FCRA, UCC, perfection, notice, and state-law branches.
- Integrity: version 1 remains a failed provider attempt. Version 2 reran every
  S1p cell. One Gemini connection failure was retained and retried after the
  user's express authorization.
- Decision: unequal specialist official-source access does not explain the
  current casebook loss. Do not promote the casebook-only handoff or add a
  playbook to it.
- Artifacts: `experiments/active-casebook-matched-deprivation-v2/results-v2.md`,
  `analysis-v2.json`, and `manual-review-v2.md`.

### 2026-08-17 — Neutral revision does not beat independent resampling at matched budget

- Status: `36/36 candidate answers, 36/36 blinded judgments, and manual review complete`
- Design: each cell created a shared first draft A. The matched second call
  either answered independently from scratch (I) or neutrally revised exact A
  (R). All calls used the same authority-plus-rules packet, core prompt, model,
  effort, and 500-word limit. No audit, casebook, playbook, Workspace, routing,
  or research was added.
- Result: R-I was `+0.071`; accuracy and coverage deltas were both `0.000`.
  Revision won `7/12` cells. Luna was `+1.525`, Gemini `-0.637`, and DeepSeek
  `-0.675`. Matter effects also reversed direction.
- Diagnostics: R-A was `+0.700`, but one `+5.150` DeepSeek cell repaired an A
  answer that ended mid-sentence. R-A was `+0.295` across the other eleven
  cells. I-A was `-0.471`, with `3.871` mean absolute cell variation.
- Manual result: every revision changed its draft and often improved structure
  or action steps. It also retained source and branch errors. Revision did not
  add a reliable independent error signal.
- Integrity: version 1 stopped during its first matter because A and I lacked
  the frozen word-limit instruction. Corrected version 2 reran every cell and
  had no failure, retry, word-limit violation, or degenerate output.
- Decision: do not make neutral revision a default. Keep it as a bounded
  recovery option for visibly malformed or incomplete output. A selective
  trigger or independent error signal is the next candidate if authorized.
- Artifacts: `experiments/matched-pass-v2/results-v2.md`, `analysis-v2.json`,
  and `manual-review-v2.md`.

### 2026-08-17 — Focused rules associate remains the only specialist worth extending

- Status: `48/48` specialist memos, `60/60` final answers, `72/72` blinded
  paired judgments, and manual legal review complete.
- Design: S0 was audit only. S1 added one focused rules decision memo. S2 used
  the same memo plus an independent rules challenge. P used a rules-plus-
  playbook memo. C used a rules-plus-casebook memo. Every final auditor received
  official authority, matched rules, the same stored draft, and only the short
  applicable memo or memos.
- Result: S1-S0 was `+0.588` and positive in `7/12` cells. Luna gained
  `+2.362`; Gemini was `-0.438`; DeepSeek was `-0.163`. This did not replicate
  the prior `11/12` result.
- Extensions: S2-S1 was `-0.125`, P-S1 was `-0.825`, and C-S1 was `-1.712`.
  P beat C by `+1.608`, with `8` wins, `1` tie, and `3` losses.
- Manual result: the rules memos usually selected the correct role and branch.
  Challenge memos mostly repeated them. Playbook memos added no stable gain.
  Casebook memos chose relevant examples and did not copy facts, but the final
  answers again opened unnecessary FCRA, E-SIGN, notice, state-law, and contract
  branches. JR-02 collateral access was the one combined casebook-positive
  matter.
- Integrity: a Gemini candidate `429` and a later stalled Gemini judge process
  were preserved and retried separately under the user's standing connection
  instruction. Both retries succeeded. No usable output was replaced.
- Decision: keep S1 as an experimental candidate. Do not promote S2, P, or C
  or change the application. If authorized, compare S1 with a matched-budget
  two-pass control on new answerable-now questions before any product change.
- Artifacts: `experiments/focused-specialists-five-arm-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.

### 2026-08-17 — Sol Light shows a four-matter playbook signal

- Status: four fresh baselines, `16/16` specialist memos, `20/20` final
  answers, `24/24` blinded judgments, and manual legal review complete.
- Design: the exact five-arm specialist experiment was repeated with
  `chatgpt / gpt-5.6-sol / low` for every candidate call and the same isolated
  `chatgpt / gpt-5.6-sol / medium` judge. Each matter received a fresh Sol
  Light authority-plus-rules baseline draft.
- Result: P-S1 was `+2.225` and positive in all four matters. P-C was `+2.150`
  and also positive in all four. S1-S0 was `+0.275`, S2-S1 was `+0.863`, and
  C-S1 was `-0.450`. Descriptive averages were S0 `95.050`, S1 `95.209`, S2
  `96.175`, P `97.000`, and C `94.569`.
- Manual result: Sol Light used the playbook memo as a short decision path and
  did not add the branch expansion seen in earlier model lanes. The casebook
  also stopped causing severe branch expansion, but did not add net value.
  Challenge memos mostly repeated the decision memo.
- Shared error: several answers imprecisely treated FCRA § 1681e(a) as a
  direct lender duty. This appeared across conditions and is not attributed to
  a specialist treatment.
- Integrity: there were no connection or provider failures and no retry. Two
  memos exceeded the 250-word limit. Two schema-valid memos nested their text
  in a JSON string. All final answers remained usable and within their limit.
- Decision: do not change the application from four matters. Preserve the
  Sol Light playbook arm as the leading candidate and directly replicate
  `P-S1` on new answerable-now questions. If it transfers, compare P with
  audit only at matched total call cost. Do not add challenge or casebook arms
  to that replication.
- Artifacts:
  `experiments/focused-specialists-five-arm-sol-light-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.

### 2026-08-17 — Raw Sol Light is strong, but the scaffold adds coverage

- Status: `4/4` fresh raw answers, `12/12` blinded judgments, and manual legal
  review complete.
- Design: B0 received only the exact question, fixed facts, and core prompt.
  It received no legal packet, passive aid, draft, audit, Workspace, research,
  or tools. Exact frozen A, S0, and P answers from the completed Sol Light run
  provided a direct ladder. Sol Medium remained the blinded judge.
- Base result: B0 averaged `90.154`, with accuracy `94.250`, coverage `84.750`,
  usefulness `90.250`, support `87.333`, and communication `95.417`. It reached
  the correct bottom-line result in every matter.
- Paired result: A-B0 was `+4.125`, S0-B0 was `+5.300`, and P-B0 was `+7.775`.
  Each contrast was positive in all four matters. The descriptive 90%
  intervals were `+1.301` to `+6.949`, `+1.053` to `+9.547`, and `+1.778` to
  `+13.772`, respectively.
- Mechanism: the scaffold mainly added issue coverage, verifiable source use,
  and product controls. A-B0 accuracy was `-0.750` because added detail also
  added § 1681e(a) imprecision. P-B0 improved every dimension, including
  accuracy `+3.250` and coverage `+14.500`.
- Matter result: raw JR-03 was a ceiling case at `94.267`; P added only
  `+0.350`. The other matters had larger P gains where more roles, statutory
  branches, and controls were needed.
- Integrity: all B0 source lists were empty and frozen inputs contained no
  authority or rule-aid identifiers. There were no failures or retries. A,
  S0, and P were not regenerated.
- Decision: preserve B0 as the true raw baseline. The next transfer experiment
  should use new answerable-now questions and compare B0, A, and P. Do not
  infer transfer or change the application from this four-matter result.
- Artifacts: `experiments/sol-light-raw-baseline-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.

### 2026-08-17 — Raw Gemma 4 31B is fast but materially weaker than raw Sol Light

- Status: `4/4` fresh Gemma answers, `4/4` direct blinded judgments, and
  manual legal review complete.
- Design: `neuralwatt / gemma-4-31b / default` received only the exact JR-01
  through JR-04 questions, fixed facts, and core prompt. Each answer was
  compared with the exact frozen Sol Light B0 answer. Sol Medium remained the
  blinded judge, with label order balanced two-to-two.
- Result: Gemma averaged `66.688`; Sol Light averaged `89.638`. Gemma-minus-Sol
  was `-22.950`, with zero wins and four losses. The descriptive 90% interval
  was `-34.642` to `-11.258`.
- Dimensions: Gemma-minus-Sol was accuracy `-21.000`, coverage `-21.250`,
  usefulness `-17.250`, support `-44.250`, and communication `-12.500`.
- Manual result: Gemma reached the correct bottom line in every matter. It
  replaced exact legal routes with broad consent or fairness language, made
  incorrect notice claims in two matters, omitted material branches and
  controls, and provided no pinpoint citation. JR-02 was the one strong answer.
- Source interpretation: the large support gap partly reflects the intended
  no-source condition. Sol recalled controlling provisions more precisely.
  The gap is base knowledge and traceability, not failure to use supplied
  materials.
- Resources: Gemma averaged about `5.552` seconds per answer versus about
  `16.082` seconds for the prior Sol raw calls. Gemma answers were longer.
- Integrity: no failure or retry occurred. Every Gemma input had an empty
  source list and no frozen authority or aid identifier. Sol answers were not
  regenerated.
- Decision: Gemma is not competitive with Sol Light as a raw legal model for
  this family. This test does not establish how Gemma responds to a scaffold.
  If speed or cost makes that question important, test one-pass authority plus
  rules before adding a playbook.
- Artifacts: `experiments/gemma-raw-baseline-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.

### 2026-08-17 — Higher deliberation strengthens the focused-rules arm, not specialist ensembles

- Status: `108/108 candidate outputs, 72/72 within-run judgments, 60/60
  direct new-versus-prior judgments, and manual review complete`
- Design: rerun S0, S1, S2, P, and C on the exact stored repetition-two
  drafts and four frozen answerable-now matters. Luna used x-high, Gemini used
  3.6 Flash High, and the official DeepSeek API used V4 Flash max with
  thinking enabled. Sol Medium remained the fixed blinded judge.
- Direct result: Luna medium to x-high was `+0.183`, with `11` wins and `9`
  losses. Gemini's version-and-effort change was `+1.131`. DeepSeek's
  provider-and-effort change was `+2.723`. Only Luna isolates effort; it does
  not support a drastic effort-only gain.
- Arm result: `S1-S0` was `+2.221` and positive in `10/12` cells. `S2-S1`
  was `-1.683`, `P-S1` was `-0.958`, and `C-S1` was `-1.171`. The earlier
  lower-setting S1 result was `+0.588`, with `7/12` wins.
- Manual result: higher deliberation often added useful coverage, but also
  opened unsupported FCRA, notice, state-law, contract, and collateral
  branches. DeepSeek's JR-02 challenge memo invented advice to proceed without
  offered collateral if the co-owner refused to sign the required control
  agreement. S2 used the advice and lost `11.950` points against S1.
- Casebook/playbook result: C improved against its own prior answers but still
  lost to S1 in `8/12` cells. P also lost to S1. Higher effort does not justify
  adding either specialist for this family.
- Integrity: all active candidate calls returned usable text. Official
  DeepSeek reported reasoning tokens for all `36` candidate calls. Four
  DeepSeek finals missed the JSON schema but were preserved under the usable-
  output rule. The earlier OpenCode Go max attempt failed with a regional HTTP
  `403`; it remains preserved and excluded. Two memos and two finals exceeded
  their word limits.
- Decision: keep S1 as the leading experimental arm. Do not promote S2, P, or
  C or change the application. If authorized, compare S1 with a matched-budget
  generic two-pass control on new answerable-now matters before promotion.
- Artifacts:
  `experiments/focused-specialists-five-arm-high-deliberation-synthesis-v1/results-v1.md`,
  `analysis-v1.json`, and `manual-review-v1.md`.

### 2026-08-17 — Corrected Gemini 3.7 Flash High preserves the focused-rules result

- Status: `16/16` specialist memos, `20/20` final answers, `24/24`
  within-run judgments, `40/40` direct judgments, and manual review complete.
- Correction: the earlier higher-deliberation Gemini lane used Gemini 3.6
  Flash High. The corrected lane used the requested `antigravity /
  gemini-3.7-flash-high / high`. The 3.6 run remains preserved as historical
  evidence and is not silently rewritten.
- Clean effort result: 3.7 High minus the frozen 3.7 Medium answers was
  `+0.905`, with `12` wins, one tie, and seven losses. All five dimensions
  were positive, from usefulness `+0.450` to accuracy `+1.150`. The gain was
  positive but not drastic.
- Within-run result: `S1-S0 +2.175`, positive in all four matters. Accuracy
  gained `4.250` and source support `5.500`; coverage was flat and usefulness
  fell `0.500`. `S2-S1 +1.025`, `P-S1 -0.462`, and `C-S1 +1.800`; C's mean
  was driven mainly by JR-04 and split two wins and two losses.
- Corrected pooled result: replacing Gemini 3.6 High with Gemini 3.7 High
  changes the three-model `S1-S0` mean from `+2.221` to `+2.013`.
  `S2-S1` is `-1.242`, `P-S1 -0.671`, and `C-S1 -0.029`. One focused rules
  associate remains the only arm positive for Luna x-high, DeepSeek max, and
  Gemini 3.7 High.
- Manual result: all finals reached the correct bottom line. The rules memo
  mainly improved branch selection and source precision. Higher effort still
  produced overbroad FCRA certification, authorization, state-law, document,
  retention, and notice statements. It did not prevent fact drift.
- Integrity: there were no provider, connection, judge, or usable-output
  failures and no retries. One memo and one final exceeded their caps. Two
  schema-valid memos retained a JSON wrapper without affecting the final.
- Decision: preserve S1 as the leading experimental arm. Do not promote S2,
  P, or C or change the application. The next clean test is S1 against a
  matched-budget generic second pass on new answerable-now matters.
- Artifacts: `experiments/focused-specialists-five-arm-gemini-37-high-v1/results-v1.md`,
  `analysis-v1.json`, `manual-review-v1.md`, and `corrected-synthesis-v1.md`.

### 2026-08-18 — Test focused rules at equal budget with a separate blind review

- Status: handoff design complete; experiment not run in this thread.
- Reason: Opus reported that two independent blind graders did not reproduce
  the Sol judge's positive S1 result. Its temporary grading artifacts were
  lost, so the exact regrade is not durable. The user chose the higher-value
  new-question matched-budget experiment rather than making the lost regrade a
  prerequisite.
- Design: compare `G`, a generic independent second-opinion memo, with `R`, a
  focused rules decision memo. Both memo associates receive the same question,
  fixed facts, short rules, provider, model, effort, no draft, no authority
  body, no tools, and a `250`-word cap. Identical final auditors receive the
  same authority, rules, shared draft, and one memo.
- Matters: prepare and freeze four new answerable-now matters derived from
  RB-11, RB-13, CX-09, and a repaired CX-10. Verify repository exposure and
  current primary authority before calls. Substitute only before calls if a
  listed matter cannot qualify.
- Models: Luna x-high, official DeepSeek max, and Gemini 3.7 Flash High.
- Evaluation: Sol Medium performs the primary paired review. Opus later grades
  the exact same answers from a neutral package. Opus must persist and hash its
  independent item-level review before opening the arm map or Sol results.
- Scoring: required-issue status and critical errors are co-primary with the
  paired comparison. Do not average Sol and Opus scores. Advance only if both
  judges agree in overall direction and the focused arm does not reduce
  correct coverage or increase material errors.
- Scope: direct experiment only. Do not change the application, default
  Harness, Workspace, routing, or production prompts.
- Artifacts: `experiments/focused-rules-matched-budget-transfer-v1/`.

### 2026-08-18 — Focused rules does not win the primary matched-budget transfer test

- Status: `12/12` drafts, `24/24` memos, `24/24` finals, `12/12` Sol
  judgments, and primary manual review complete. Independent Opus review is
  pending.
- Result: overall R-minus-G is `-0.413`. Luna is `+0.100`, DeepSeek is
  `+2.987`, and Gemini is `-4.325`. R improved communication by `+0.833` but
  reduced accuracy, coverage, usefulness, and source support overall.
- Checklist: G has 74 correct, 1 incorrect, and 3 missing required issues. R
  has 73 correct, 3 incorrect, and 2 missing. Neither arm triggered a critical
  error guard.
- Manual finding: DeepSeek R and Gemini R both treated the unstated RB-11
  residence fact as if it removed the applicant-specific community-property
  branch. Their G answers kept the unresolved branch. The repeated
  treatment-caused error fails the manual advancement gate.
- Limitations: the frozen RB-13 summary has an overbroad general-income
  statement shared by both arms. CX-09 produced inconsistent judge treatment
  of a score threshold versus underlying principal reasons.
- Integrity: four candidate provider failures are preserved. The user
  expressly authorized the third Gemini attempt that completed the final
  pair. One memo and one final exceeded their caps, and one usable memo missed
  its schema.
- Decision boundary: do not promote the focused instruction on the primary
  evidence. Do not make the final protocol decision until independent Opus
  freezes and unblinds its separate review.
- Artifacts: `experiments/focused-rules-matched-budget-transfer-v1/results-v1.md`,
  `analysis-v1.json`, `manual-review-v1.md`, and
  `blind-opus-package-v1/blind-package-manifest-v1.json`.

### 2026-08-18 — Two independent reviews agree: focused rules does not advance

- Status: complete. Both the primary Sol review and the independent Opus
  review are frozen, unblinded, and reconciled on
  `experiments/focused-rules-matched-budget-transfer-v1/results-v1.md`. This
  entry supersedes the decision boundary of the preceding `2026-08-18` entry,
  which held the protocol decision open pending Opus.
- Independent review: Claude Opus 5 graded all 12 neutral pairs from
  `blind-opus-package-v1/` alone and hashed its artifacts in
  `opus-review-freeze-v1.json` before opening the arm map, the protocol, or
  any Sol output. All 48 package hashes and all 13 freeze-manifest artifact
  hashes verified. Disclosed exposure: the freeze manifest's one-line
  hypothesis string and the three lane names were visible while enumerating
  keys to verify hashes and judge identity. Neither reveals an arm mapping,
  so the review stands as blind.
- Opus result: overall R-minus-G is `-0.056`. Luna is `-0.056`, DeepSeek is
  `+0.069`, and Gemini is `-0.181`. Preferences are G six, R five, one tie.
  Of 78 required issues per arm, G has 76 correct, 0 incorrect, and 2 missing;
  R has 77 correct, 0 incorrect, and 1 missing. Zero critical-error guard
  failures on both arms across 42 guard evaluations each.
- Agreement: the two reviews agree on the sign of the overall contrast (both
  negative) and on two of three model lanes — DeepSeek positive, Gemini
  negative. Luna disagrees in sign but is null under both judges (`+0.100`
  and `-0.056`). The outcome is therefore not `judge-dependent`.
- Disagreement, preserved for adjudication: magnitude (`-0.413` against
  `-0.056`, with Sol's lane spread `+2.987` to `-4.325` against Opus's
  `+0.069` to `-0.181`); which dimension R helps (Sol communication `+0.833`
  and support `-0.083`; Opus support `+0.208` and communication `-0.083`); and
  incorrect-item counts (Sol R 3 / G 1; Opus 0 / 0, having graded the RB-11
  residence overstatement as an accuracy and coverage penalty rather than an
  incorrect item). The underlying defect direction is the same in both.
- Blind corroboration: before unblinding, Opus independently reproduced all
  three primary manual findings — the repeated RB-11 residence error in the
  DeepSeek and Gemini R answers and its absence in Luna R; the shared RB-13
  rule-summary overstatement against official interpretation comment
  5(d)(2)-2; and the CX-09 conflict between the sole-reason fixed fact and
  12 CFR 1002.9(b)(2) plus comment 9(b)(2)-4.
- Advancement rule as frozen: gate 1 (sign agreement) met; gate 2 (R positive
  in at least two of three lanes per judge) fails, Opus reaching one; gate 3
  (no reduction in correct coverage) fails on the primary evidence; gate 4 (no
  increase in critical errors) met, zero under both judges; gate 5 (no
  repeated treatment-caused legal error) fails; gate 6 (gain large enough)
  fails, with R also costing more in tokens and latency.
- Decision: the focused-rules memo instruction does not advance and is not
  adopted as a durable experimental option. Park it with its trace preserved.
- Do not repeat: do not reuse RB-13 or CX-09 in a further matched-budget
  comparison until the RB-13 rule-summary overstatement and the CX-09
  specific-reason conflict are repaired. Both reviewers found each defect
  independently, so both matters are compromised as evidence rather than
  mis-scored.
- Method note for future blind packages: hash `authority.txt` in the top-level
  blind manifest, not only inside each `review-input.json`. Candidate labels
  were correctly balanced within each model lane, but A/B position was
  constant within each matter across all three lanes, so any position bias
  would express itself as a matter-level effect.
- Artifacts: `experiments/focused-rules-matched-budget-transfer-v1/results-v1.md`,
  `opus-independent-review-v1.json`, `opus-independent-review-v1.md`, and
  `opus-review-freeze-v1.json`.

### 2026-08-18 — Cross-judge analysis reframes the transfer result as a null plus one replicated matter effect

- Status: secondary analysis of the two already-frozen reviews. It regrades
  nothing and does not change the decision recorded in the preceding entry.
  The focused-rules memo instruction still does not advance.
- Judge calibration: Sol and Opus track each other at cell level with
  `r = 0.846` and `10/12` sign agreement, related by `Sol = 9.36 x Opus`. The
  recorded magnitude disagreement is a gain difference, not a substantive one.
  Standardized, the two agree closely: overall effect `-0.082 SD` and
  `-0.124 SD`; RB-11 versus other matters `-1.53 SD` and `-1.67 SD`. Rescaled,
  four of five dimensions agree in sign and the two that flip are both within
  `0.1` of zero, so neither judge found a real dimension effect.
- Effect size: the overall contrast is a statistical null under both judges,
  `t = -0.28` (Sol) and `t = -0.43` (Opus) at `n = 12`. The accurate summary is
  "overall null with a large replicated harm on one matter," not "R is worse."
- Replicated effect: RB-11 is negative in three of three lanes under both
  judges, about `-1.6 SD` below the other matters under each independently, and
  sweeps the three most negative Opus cells (`p = 0.0045` by rank).
- Mechanism: not memo volume. R fills `90%` of the 250-word cap against G's
  `59%` in `12/12` cells, yet memo-length delta correlates `+0.311` with
  outcome. The harm traces to the frozen focused instruction's own clause
  directing the memo to identify "irrelevant branches to avoid," which rewards
  pruning on the one matter whose correct answer required preserving an
  unresolved branch.
- Do not repeat: do not write advancement gates on raw judge aggregate points.
  Gate 1 ("judges agree on sign") mostly measures judge calibration — at
  `r = 0.846`, correlated judges agree in sign about `82%` of the time even
  when the true effect is zero. Gate 6 ("gain large enough") uses a unit this
  run shows to be judge-specific by roughly an order of magnitude. Restate both
  in standardized units, ranks, or per-cell sign counts, and record a
  minimum-detectable effect before freezing so a null is recorded as a null.
- Design rule accepted: an instruction that asks a model to discard irrelevant
  branches is unsafe on any matter whose correct answer is that a branch is
  unresolved on the given facts. Pair any future prune clause with an explicit
  preserve-open-branches clause.
- Confirmatory: the largest cross-judge residual falls on CX-09, the matter
  both reviewers independently flagged as defective. The judge divergence is
  the matter defect propagating, not judge noise. Repair CX-09 rather than
  re-scoring it.
- Proposed next candidate, not authorized: a citation-verification pass against
  the loaded authority. Source support was the weakest dimension for both arms
  (`7.98` of 10), its failures were verification failures rather than reasoning
  failures, and no memo-wording change addresses it.
- Artifacts: `experiments/focused-rules-matched-budget-transfer-v1/opus-cross-judge-analysis-v1.md`
  and `opus-cross-judge-analysis-v1.json`.

### 2026-08-18 — Context-dose version 1 is a failed setup attempt

- Authorization: the user instructed this context to run
  `experiments/context-precision-v1/run-experiment-prompt-v1.md`.
- Execution: the run reused the exact stored original controls and completed
  `59/60` new candidates and `44/45` fresh blinded Sol judgments. One Gemini
  inflated H1 playbook call produced no answer after a provider-wrapper error;
  it was not retried or scored.
- Fatal defect: the oracle § 1002.9 file does not retain subsections (a), (b),
  and (c) in full as frozen. It omits the operative text of (a)(1)(i)-(iv),
  (a)(2)(i)-(ii), (c)(1)(i)-(ii), and (c)(2), all used by scored H1, H3, H4,
  or H5 checks. The comparison therefore changes legal coverage as well as
  authority volume.
- Decision: version 1 produces no hypothesis result. No mechanism advances.
  Do not cite its descriptive dose pattern as causal evidence, run the second
  repetition, repair the frozen version, or pool it with a corrected version.
- Descriptive only: B-minus-A aggregate is `+1.350`, `+3.150`, and `+1.275`
  for oracle, original, and inflated. Coverage is `+3.000`, `+2.533`, and
  `+1.429`. Every standardized effect is below the frozen `0.723 SD` minimum
  detectable effect.
- Independent review: an Opus configuration with an unsupported effort flag
  failed before any valid review generation. The user then stated that Opus is
  offline and will run the neutral 44-pair package separately. Preserve the
  failed attempts; do not count them as reviews.
- Future rule: a reduced authority packet needs a fail-before-call assertion
  for every exact section, paragraph, subparagraph, and comment named in the
  private checks. Subset provenance alone is insufficient.
- Artifacts: `experiments/context-precision-v1/results-v1.md`,
  `analysis-v1.json`, `manual-review-v1.md`, and
  `blind-independent-package-v1/`.

### 2026-08-18 — Independent context-dose review confirms a narrow playbook signal, not a dose result

- The user's separate Opus review completed all `44` neutral pairs. Its JSON,
  Markdown, and score stream were hashed before the arm map or prior conclusion
  artifacts were opened; the recorded hashes re-verify.
- Opus observed playbook minus rules of `+0.294` on its 0-to-10 weighted scale,
  with direct preferences of `29` playbook, `9` rules, and `6` ties. Sol's
  corresponding mean is `+1.940` on a 0-to-100 scale, with `30` playbook,
  `13` rules, and one tie.
- The paired score deltas correlate at `0.803`. Both reviewers prefer the
  playbook in `24/44` same pairs and rules in `5/44`; eight direct preferences
  conflict and seven include a tie.
- The repeated gain is narrow. It is strongest in operational completeness,
  especially the counteroffer notice path. Source support changes least. The
  complete right-to-request procedure, deny-for-another-reason branch, exact
  citation support, and Gemini JSON presentation remain weak.
- The playbook is not promoted. The oracle defect still prevents any context-
  dose conclusion, and both standardized aggregate effects remain below the
  frozen detectable-effect screen. The large accepted-counteroffer gain is
  partly one preserved rules-only failure.
- Proposed next candidate, not authorized: a bounded post-draft citation and
  unresolved-branch verification pass against loaded authority, compared with
  a matched extra-pass control. Do not substitute another passive-playbook
  rewrite, generic worksheet, or retrieval build; prior tests already show
  those mechanisms do not target the observed binding errors.
### 2026-08-18 — Run a separate corrected-oracle probe; keep rules unchanged

- The user authorized correction of the faulty oracle and execution of that
  part of the experiment. The user will run Opus separately and asked this
  context to synthesize Sol.
- Create a new version. Do not repair version 1 in place and do not pool the
  new observations with the failed three-dose run.
- Repair source coverage only. Keep the same five matters, three candidate
  model lanes, matched rules, playbook, core prompt, scoring checks, and Sol
  Medium judge.
- Run 30 candidate calls and 15 blinded Sol judgments. Prepare a neutral
  15-pair independent-review package, but make no Opus call.
- Treat the result as a corrected-oracle playbook contrast. It cannot establish
  the original predicted order across oracle, original, and inflated doses.

### 2026-08-18 — Corrected oracle validates a small coverage gain, not playbook promotion

- The corrected-oracle probe completed `30/30` candidate calls and `15/15`
  blinded Sol judgments. No Opus call was made.
- Sol measured B-minus-A at `+1.463` aggregate and `+2.133` coverage, with 11
  positive and four negative pairs. The standardized effect was `0.438 SD`,
  below the frozen `0.723 SD` screen.
- Do not promote the playbook. It increased mean visible length by `17.2%`,
  latency by `15.4%`, and reported Gemini/DeepSeek input tokens by `14.0%`.
- Do not change the matched rules to address the observed misses. The rules
  already contain the full right-to-request procedure, both counteroffer
  clocks, the no-fixed-offer-period rule, the actual-other-reason branch, and
  the conditional FCRA branches.
- The next smallest candidate is a last-mile verification card placed at the
  point of final output. It must be tested as a separate treatment. A post-
  draft model call is a later option only if the same-call card fails.
- The H3 checklist needs two negative checks in a future experiment: reject
  nonexistent citations and reject advice to send a combined counteroffer
  notice after acceptance or use. This is an evaluation repair, not a legal-
  rule change.
- Keep this corrected-oracle result separate from version 1 and from the user's
  later independent Opus review. Compare judges; do not average them.

### 2026-08-18 — Run a corrected-oracle casebook factorial with Sol only

- The user authorized a new experiment over the same H1-H5 matters and three
  candidate model lanes. No Opus call or independent package is requested.
- Use the corrected oracle, repaired `casebook-v2.md`, clean
  `matched-rule-summary-v2.md`, and accepted experimental
  `adverse-action-playbook-v1.md` without editing any source file.
- Compare four arms: casebook, casebook plus rules, casebook plus playbook, and
  casebook plus rules plus playbook. Run 60 candidate calls and 15 blinded
  four-way Sol judgments.
- Treat this as a 2×2 factorial on a common casebook base. Estimate the rules
  main effect, playbook main effect, and rules-by-playbook interaction. Also
  report all six direct arm contrasts.
- Repair only the evaluator defects found in the corrected-oracle manual
  review. Add negative H3 checks for nonexistent citations and late combined-
  notice advice, plus an H4 guard against treating a provisional non-CRA
  disclosure as a substitute for a required CRA notice. Candidate context must
  not receive these private checks.
- Keep this result separate from prior casebook and context-dose experiments.
  Prior artifacts may provide interpretation context but are not controls and
  must not be pooled.

### 2026-08-18 — Casebook plus playbook leads, but no factorial treatment promotes

- The experiment completed `60/60` candidate answers and `15/15` blinded
  four-way Sol judgments. No Opus call was made.
- Rules main effect is `+0.417` aggregate, `dz 0.111`, with `-0.467` coverage.
  Do not promote the clean rules file.
- Playbook main effect is `+2.123`, `dz 0.653`, with `+1.733` coverage. Its
  `+2.933` actionability effect has `dz 1.044`, but the treatment fails the
  frozen aggregate and coverage screens. Do not promote it as a default.
- Rules plus playbook scored highest at `94.923`, but rules added only `+0.677`
  over playbook, `dz 0.170`, while adding `13.8%` reported input tokens. Keep
  casebook plus playbook as the smaller leading experimental packet.
- The repaired H3 checks were effective. The combined arm cleared citation
  validity and no-late-combined-notice checks in all lanes. Only `4/12`
  answers cleared the repaired H4 future-CRA-notice guard.
- The next smallest candidate is a four-item same-call final-check card. It
  must target the observed execution defects, not repeat the broad rules
  summary. An additional verifier call remains deferred unless the same-call
  card fails.

### 2026-08-19 — Direct audit aids do not advance

- The authorized corrected-oracle direct-audit screen completed `15` D0
  drafts, `75` five-arm audit answers, and `15` blinded Sol Medium judgments.
  No Opus call occurred.
- The user's retry instruction authorized replacement of one unusable Gemini
  H3 rules answer. The successful second attempt is the only scored answer;
  the failed first attempt remains only in the append-only diagnostic trace.
- The first `15` judge requests exposed a setup defect: OpenAI rejected the
  frozen schema keyword `uniqueItems` before judgment. The correction removed
  only that unsupported keyword and enforced unique ranking labels after
  output. All frozen packets then completed. Preserve both failed request
  evidence and the repair runner.
- Rules minus no aid was `+2.067` aggregate, `+2.200` coverage, and `+2.533`
  accuracy, but only `dz 0.482` with `9/15` positive cells. It does not pass.
- Casebook minus no aid was `+1.787`; playbook was `+0.410`; all aids were
  `+1.847`. All aids minus rules was `-0.220`. No arm passes all frozen gates.
- Manual review covered all `90` candidate answers and all `15` judgments.
  Every DeepSeek H4 audit arm repeated the same material error by treating a
  combined notice as the condition that creates the 90-day counteroffer rule.
  No direct aid repaired it.
- Do not promote any direct-audit packet and do not run repetition two. The
  result weakens the case for more passive text in the same call. A future
  candidate, if authorized, should test a narrow output-time check for the
  repeated execution rules rather than another broad packet.

### 2026-08-19 — Run the smallest output-time check-card probe

- The user authorized the proposed narrow test by saying `try it` after review
  of the error hypotheses.
- Reuse the exact `15` corrected-oracle D0 drafts and `15` no-aid audit answers
  from `oracle-direct-audit-aids-v1` as immutable shared controls.
- Add one same-call, four-question silent final check to the no-aid auditor.
  Make `15` new candidate calls and `15` blinded pairwise Sol Medium judgments.
- The primary target is the five previously incorrect H4 items covered by the
  check: both counteroffer deadlines, vendor status versus report status, and
  the complete non-CRA procedure. Measure harm on H1-H3 and H5 rather than
  assuming a targeted check is free.
- Do not add another broad packet, separate verifier model call, application
  integration, Opus review, second repetition, or promotion decision.

### 2026-08-19 — Output-time check card does not advance

- The authorized probe completed `15/15` new check-card answers and `15/15`
  blinded pairwise Sol Medium judgments. No provider failed, no retry was
  needed, and no Opus call occurred.
- The card repaired only `2/5` frozen target items. DeepSeek kept the central
  material H4 error that incorrectly makes a combined notice a condition of
  the 90-day unaccepted-counteroffer rule.
- H4 improved `+4.217`, below the frozen `+5.000` gate. Overall gain was
  `+1.060`, with an exploratory 95% interval of `-0.425` to `+2.545` and
  `10/15` positive cells.
- One new material error appeared in DeepSeek H3: it reopened the fixed fact of
  use and recommended an unnecessary adverse-action notice as a safe fallback.
  The error did not repeat across lanes, so the manual no-repeat gate passes.
- Mean answer length increased `13.7%`, from `410.5` to `466.7` words, and four
  answers exceeded the frozen 500-word limit.
- Keep the four-item card experimental and disabled. Do not integrate it or
  run a second repetition. A claim-to-authority comparison would be a distinct
  future hypothesis and requires new authorization.

### 2026-08-19 — Run a no-code H4 claim-to-authority pilot

- The user authorized the proposed next mechanism and required no code change.
- Run the smallest discriminating probe: H4 only for Luna, Gemini, and
  DeepSeek, using exact frozen D0 drafts, S0 controls, sources, models, efforts,
  and H4 checks.
- Each lane gets one same-model claim ledger and one same-model final revision.
  Compare each final answer with exact S0 in one blind Sol Medium judgment.
- Use experiment prompts and saved run artifacts only. Do not change
  application code, experiment Python files, provider adapters, shared prompts,
  or frozen controls. A temporary external caller must be removed after use.
- Stop unless at least `4/5` named targets are correct, DeepSeek H4 issue 2 is
  correct, mean H4 gain is at least `+5`, and no new material incorrect item
  appears.

### 2026-08-19 — H4 claim-to-authority pilot does not advance

- The no-code pilot completed three verifier calls, three same-model final
  revisions, and three blind Sol Medium judgments. Every call completed on
  attempt one; all final answers were valid and under 500 words; no Opus call
  occurred.
- Only `3/5` named targets were correct. DeepSeek issue 2 remained incorrect,
  and mean H4 quality fell `-2.70`. The pilot fails three frozen gates.
- DeepSeek's ledger quoted the correct § 1002.9(a)(1)(iv) rule, but its final
  answer again made a combined notice a condition of the 90-day rule. A
  correct intermediate record did not transfer into the answer.
- The official candidate packet contains Regulation B but not governing FCRA
  text. The verifier therefore marked detailed FCRA claims unsupported and the
  final answers omitted material details expected by the private evaluator.
  Gemini lost `10.25` points, including one correct-to-missing FCRA item.
- The two-call treatment used about `2.9x` latency, `2.2x` reported input
  tokens, and `3.9x` reported output tokens while keeping final length flat.
- Do not run the 15-cell extension or integrate this mechanism. A future probe
  would need complete authority for all evaluated claims and a final-output
  enforcement check; that is a different mechanism requiring authorization.

### 2026-08-19 — Reclassify H4 as confounded and run full-authority H5

- The earlier H4 interpretation was too broad. H4 candidate context contained
  Regulation B official text but omitted governing FCRA text required by the
  private checks. The private judge had those FCRA rules in its evaluation
  summary. H4 is a mixed-cause, confounded mechanism screen.
- Preserve the valid DeepSeek transfer finding: its supplied Regulation B rule
  and ledger were correct, but its final answer reversed them.
- The user authorized another-question testing with supplied materials. Select
  H5 because a pre-call map verifies all `9/9` required items against exact
  candidate-supplied §§ 1002.2 and 1002.9 text.
- Run only three same-model ledgers, three final revisions, and three blind Sol
  Medium judgments against exact H5 S0 controls. Do not change repository code.

### 2026-08-19 — Full-authority H5 verifier pilot passes

- Pre-call coverage mapped all `9/9` H5 required items to exact candidate-
  supplied official text in §§ 1002.2 and 1002.9.
- The no-code pilot completed three ledgers, three same-model revisions, and
  three blind Sol Medium judgments on attempt one. No Opus call occurred.
- Verifier answers reached `27/27` correct items against control's `24/27`, won
  all three blind comparisons, and gained `+5.13` aggregate on average. No
  correct control item became incorrect or missing.
- DeepSeek gained `+8.00` and reached `9/9`; its named issues 5, 6, and 8 were
  all correct. This contrasts with its H4 ledger-to-answer failure.
- Secondary defects remain: Gemini exceeded 500 words; Gemini suggested an
  unsupported response-period range; Gemini and DeepSeek handled a possibly
  expired initial deadline imprecisely; DeepSeek overstated one consumer-report
  fallback and added unsupported E-SIGN and retention points.
- The treatment used about `3.8x` latency, `2.3x` reported input tokens, and
  `2.5x` reported output tokens, while final length stayed flat.
- The pilot supports one larger replication with proposition-level source
  coverage verified before calls. It does not support application integration
  or default use. No replication is authorized yet.

### 2026-08-19 — Run covered H1-H3 verifier replication; exclude H4

- The user authorized the larger replication after directing proposition-level
  review of H1-H4 packets.
- H1 maps `8/8`, H2 `6/6`, and H3 `9/9` required items to exact candidate-
  supplied §§ 1002.2 and 1002.9 text. Include these questions.
- H4 lacks the FCRA definitions and § 1681m(a) and (b)(1) procedures required
  by checks 6-12. Exclude it before calls.
- Run nine same-model ledgers, nine same-model revisions, and nine blind Sol
  Medium judgments against exact S0. No repository code or Opus call.
- Passing supports a disabled experimental application option only after
  separate authorization; it does not make the mechanism a default.

### 2026-08-19 — Covered H1-H3 verifier replication fails and is parked

- The clean coverage prerequisite held: H1 mapped `8/8`, H2 `6/6`, and H3
  `9/9` to candidate-supplied official text. H4 remained excluded for missing
  FCRA authority.
- The treatment reached `64/69` correct items against `61/69` for S0, but mean
  quality increased only `+0.21` and only `5/9` cells improved. It failed the
  frozen `67/69`, `+2.00`, and `6/9` gates.
- H1 improved `+2.42`. H2 was nearly flat at `+0.18`. H3 fell `-1.98`; the
  mechanism repaired DeepSeek's acceptance/use error but introduced that error
  in Luna by reopening fixed signing-and-draw facts.
- Manual review found incomplete ledger coverage, loss between ledger and
  final answer, fixed-fact reopening, and new unsupported material. DeepSeek
  H1 and H2 also exceeded 500 words.
- Candidate latency was about `2.6x` S0 including one DeepSeek timeout; reported
  input and output tokens were about `2.0x` and `2.1x`.
- The first nine judge requests were rejected for an unsupported temporary
  schema keyword and produced no judgments. After correction, all nine retry
  requests completed. Preserve both attempts for integrity.
- Park this claim-to-authority version. Do not integrate it into the
  application or default-enable it. No repository application code changed,
  and no Opus call occurred.

### 2026-08-19 — AltBench adopts one evidence-led experiment standard

- The user directed a review of the `Experiments #1`, `Experiment #2`,
  `Experiment #3`, and `Example #4` tasks and requested an AltBench-only skill
  for consistent future experiments.
- The review found recurring late validity discoveries: missing candidate
  authority, evaluator-source mismatch, wrong model identity, unsupported
  provider or judge schemas, lost independent-review artifacts, unmatched
  cross-run explanations, and correct intermediate findings reversed in final
  answers.
- New experiments must use `.agents/skills/run-altbench-experiment/` and
  preserve standard origin, protocol, source-coverage, freeze, run-log,
  machine-analysis, manual-review, and result roles.
- Source coverage is proposition-level. A packet label such as `oracle`,
  `corrected`, or `full` is not evidence of completeness. Each scored item and
  critical guard must map to exact candidate-visible authority before calls.
- Every causal analysis must trace candidate input, intermediate work, final
  answer, evaluator judgment, and matched counterfactual. Causes are labeled
  verified, supported, plausible, contradicted, or unknown.
- Design approval remains separate from run, replication, application,
  promotion, commit, push, and deployment approval.
- Existing experiment folders and frozen results remain historical. Do not
  rewrite them only to match the new layout.

### 2026-08-19 — Run clean versus oracle without H4

- The user authorized a verifier experiment with existing rules, casebook,
  playbook, and combined aids under clean and narrow authority, then explicitly
  removed H4 and selected clean and corrected oracle as the two doses.
- Use H1, H2, H3, and H5 only. Both doses independently map to all `32/32`
  scored items. Do not add the H4 FCRA excerpt.
- Old drafts already saw oracle authority. They cannot support a clean-oracle
  comparison. Create one fresh source-free draft for each model-question cell
  and share it across all ten dose-aid conditions.
- The authorized boundary is 252 successful candidate calls, 12 blind ten-way
  Sol Medium judgments, and one judge-schema dry probe. Retry only a genuine
  provider failure once. Do not call Opus or change application code.

### 2026-08-19 — No verifier teaching aid advances

- The clean-versus-oracle H1/H2/H3/H5 factorial completed all `252` candidate
  successes and `12` blind judgments. Ten failed provider attempts were
  preserved and recovered. The user explicitly directed the final Gemini retry
  after checking quota.
- Combined aids minus verifier alone was `+0.135`, positive in `14/24`, and
  produced zero net satisfied items. It failed every frozen gate and caused
  repeated material DeepSeek H3 losses.
- Rules alone was `+0.629`; casebook was `-2.325`; playbook was `-2.271`. No
  aid advances or is authorized for application integration.
- Oracle minus clean was `+0.706` and positive in `33/60`, below the frozen
  authority gate. H3 was a narrower `+6.610` in `12/15`, so only an unseen-
  counteroffer replication could test whether that focus signal transfers.
- Do not repeat the full five-aid factorial. A possible next test is a small
  clean/oracle by verifier/verifier-plus-rules 2×2 on unseen counteroffer and
  acceptance matters. It requires new authorization.

### 2026-08-19 — Neutral judge correction supersedes repository-visible scores

- The 12 judgments used in the prior decision ran with the repository visible.
  Their traces show reads of repository control and experiment files. Preserve
  them as invalid records, but exclude them from all experiment conclusions.
- Twelve replacements ran from empty temporary directories and completed on
  attempt 4 after 24 preserved pre-model CLI setup failures. Use only records
  with `blind_environment: neutral_temp`.
- The corrected results are: VALL minus V `-0.102`, positive in `13/24` with
  one tie, and `-3` net satisfied items; VR `+0.800`; VC `-2.965`; VP
  `-2.529`; oracle minus clean `+0.531`, positive in `34/60`; H3 oracle minus
  clean `+5.613`, positive in `12/15`.
- This decision supersedes the numeric results in the preceding decision. The
  action does not change: no aid or source dose advances. Any unseen-matter 2×2
  requires new authorization.

### 2026-08-19 — Select experiment winners by legal quality before resources

- The user rejected the unsupported premise that a mechanism must clear a
  fixed quality gain to justify undefined cost. AltBench does not yet have a
  valid metric or rule that converts calls, latency, monetary cost, artifact-
  development effort, dependency, or maintenance into an acceptable loss of
  legal quality.
- New quality-selection experiments rank every tested configuration first by
  absolute weighted aggregate, then show every absolute dimension, consistency
  across the stated target matters and models, required-item findings,
  material errors, and paired causal contrasts.
- Distinguish the observed quality leader, the consistent quality leader, and
  a later application default. A fixed raw-point gain near a bounded-score
  ceiling requires a stated ceiling-aware rationale. Otherwise report
  remaining headroom and the fraction recovered rather than using the fixed
  threshold to erase the absolute winner.
- Resource and artifact-effort measurements remain visible and separate. They
  receive decision weight only under a predeclared rule that defines their
  units and relationship to legal quality.
- This method applies prospectively. Preserve frozen historical gates and
  results. Any quality-first reinterpretation of old artifacts must be labeled
  separately and must not rewrite the original protocol.

### 2026-08-19 — Oracle VALL is the observed all-around leader, not a consistent default

- The five-new-matter Luna/Gemini experiment completed `210/210` usable
  candidate outputs across clean/oracle and V/VR/VC/VP/VALL.
- Both candidate doses covered `40/40` scored items, oracle text was exact from
  clean, and the rules, casebook, and playbook passed independent legal review
  before candidate calls.
- `oracle:VALL` leads the new exact ranking at `96.790`. The top four are
  within `0.150`, and Gemini ranks oracle:VALL sixth, so it fails the frozen
  consistency test.
- Across the prior corrected neutral Luna/Gemini cells plus the new cells,
  `oracle:VALL` leads 18 model-question cells at `96.831`, followed by
  `oracle:V` at `96.469` and `oracle:VR` at `96.431`.
- This supports oracle:VALL as the best all-around tested configuration. It
  does not authorize application integration, a default, or model-specific
  routing.
- The initial evaluator incorrectly used clean-only retention authority
  outside four checklists when scoring oracle answers. Preserve and exclude
  those ten judgments. A first correction still failed on two RB-05 judgments;
  preserve those rows too. The final result uses eight corrected judgments and
  two narrow RB-05 replacements. Candidate outputs were never changed.
- Future dose experiments must preflight evaluator scope as well as candidate
  source coverage. If one judge cannot assess different source doses without
  using out-of-universe law, use dose-matched blind comparisons and a separate
  calibrated cross-dose analysis.

### 2026-08-19 — Track model-specific packet response as a baseline hypothesis

- Accepted learning: the best aid packet can depend on the candidate model.
  This is a supported working hypothesis, not a proven universal rule.
- Evidence: across five new answerable-now matters, Luna's winner was
  `oracle:VALL` at `98.460`; Gemini's winner was `oracle:VP` at `95.990`.
  Luna placed `oracle:VALL` `1.170` points above `oracle:VP`, while Gemini
  placed `oracle:VP` `0.870` points above `oracle:VALL`.
- Keep the aggregate result: `oracle:VALL` remains the observed all-around
  leader in the pooled new and nine-matter results. The model crossover is an
  additional learning, not a replacement for that result.
- Prospective comparison rule: any experiment that changes a candidate model
  or version, effort, core prompt, authority packet, aid content, or verifier
  flow must report configuration ranks and all five legal-quality dimensions
  by model as well as in aggregate. Do not let a pooled score hide a
  model-level reversal.
- Revisit this assumption when it is tested on new unseen matters or with an
  independent valid judge. Repeated model-by-packet preferences strengthen it.
  A stable shared top configuration across models weakens or supersedes it.
- This decision preserves an analysis baseline only. It does not authorize
  model-specific routing, application integration, or an application default.

### 2026-08-19 — VALL universal-winner hypothesis is falsified; VR is the narrow cumulative observed leader

- Status: `accepted`
- The oracle-only RB-06 through RB-10 replication completed `110/110`
  candidate outputs, `10/10` blind Sol Medium judgments, and the triggered
  `10/10` fresh blind Sol High judgments. The pre-call material gate passed
  after one repair, with exact `40/40` source coverage.
- Primary pooled result: VP `93.425`, VR `93.120`, VC `92.960`, V `91.905`,
  and VALL `91.785`. Second-judge pooled result: VC `92.965`, VP `92.940`, VR
  `92.740`, VALL `92.350`, and V `91.380`. Do not average the judges.
- Both judges independently selected Luna VR and Gemini VP. This strengthens
  the model-specific packet-response hypothesis. It does not authorize
  model-specific routing because each model-question cell has one candidate
  realization.
- VALL fails the frozen universal-winner gate. It is below top two for both
  models under both judges. Gemini RB-10 VALL also changed V's correct answer
  into the only directly incorrect required item by holding an age-62 bonus.
- The RB-10 error was not caused by missing authority. The oracle, rules, and
  casebook contained the exact any-system elderly rule. The verifier marked
  the draft contradicted, then invented an unsupported integrated-feature
  exception that the revision copied. A verifier is therefore an aid, not a
  correctness gate.
- Across the equal-cell 28 Luna/Gemini observations in the 14-matter oracle
  record, VR is the narrow observed leader at `95.248`, followed by VP at
  `95.107`, VALL at `95.029`, VC at `94.957`, and V at `94.839`. The small
  margins and changed pooled judge order prevent a universal-default claim.
- This decision supersedes the aggregate-baseline parts of “Oracle VALL is the
  observed all-around leader” and “Track model-specific packet response as a
  baseline hypothesis.” It preserves their historical experiment results.
- Prospective learning target: test all existing arms on fresh matters and add
  a rules-plus-playbook/no-casebook `VRP` arm to distinguish a useful generic
  combination from the stable Luna-VR/Gemini-VP split. This is a proposal, not
  authorization.
- Boundary: no application integration, default, model-specific routing,
  commit, push, deployment, DeepSeek, or Opus action is authorized by this
  result.

### 2026-08-19 — VRP wins the fresh six-arm replication and becomes the next working hypothesis

- Status: `accepted`
- The fresh RB-12, RB-14, RB-15, RB-18, and RB-19 replication completed
  `130/130` candidate outputs and `10/10` blind Sol Medium six-way judgments.
  There were no provider failures or retries. Four usable Gemini verifier
  outputs required one recorded nested-wrapper unwrap.
- The final pre-call package passed exact `40/40` item and `5/5` guard coverage.
  Independent material review attempt 8 found no missing law, current-branch
  conflict, aid conflict, fixed-fact problem, or leakage.
- VRP ranked first pooled at `93.460`, first for Luna at `94.730`, and first
  for Gemini at `92.190`. It led four of five pooled dimensions. VALL ranked
  second pooled at `92.825` and led communication. The `0.635` gap did not
  trigger Sol High.
- VRP had 63 correct, 15 partial, two not-addressed, and zero incorrect items.
  It gained three items over V and reduced two correct items to partial. It did
  not cause an incorrect item or critical breach.
- The only incorrect item across all 480 item scores was Gemini RB-14 VC. The
  verifier and revision changed “current evidence does not show” intentional
  proxying into a claim that the facts “expressly negate” it. This supports a
  fixed-fact calibration error and a plausible casebook-anchoring risk. It was
  not caused by missing authority.
- This result weakens, but does not falsify, the model-specific packet-response
  hypothesis. One generic VRP arm won both models, but Luna VRP exceeded VC by
  only `0.010` and each cell has one candidate realization.
- The longer 28-cell legacy-arm record still narrowly favors VR at `95.248`.
  VRP has only ten new cells. Do not compare VRP directly with the longer
  legacy means as if the exposure were equal.
- Decision: use VRP as the new fresh-set working hypothesis and run one more
  fresh six-arm oracle replication before any product decision. Include one
  self-test matter and four other current Regulation B branches.
- Boundary: no application integration, default, model-specific routing,
  commit, push, deployment, DeepSeek, or Opus action is authorized.

### 2026-08-19 — VRP does not repeat as the stable generic packet

- The fresh five-matter stability replication completed `130/130` candidate
  outputs, `10/10` blind Sol Medium judgments, and the triggered `10/10` blind
  Sol High judgments. There were no provider errors or retries.
- All `40/40` required items and `5/5` critical guards mapped to exact current
  candidate-visible CFPB text. Independent material review passed with no
  finding after four attempts. Missing source coverage is not the best cause.
- Sol Medium ranked VALL first at `94.845`, VR second at `94.440`, and VRP
  third at `94.270`. Sol High ranked VC first at `94.110`, VR second at
  `93.950`, and VRP fourth at `93.395`. Do not average the judge score sets.
- VRP was not top two for Luna or Gemini under either judge. This falsifies the
  registered VRP stability rule and supersedes VRP as the generic working
  hypothesis. Preserve the earlier VRP win as historical evidence.
- Neither judge marked any required item incorrect, and no critical guard was
  breached. The remaining defects were omissions and scope calibration errors.
- Four of five matter winners were stable across judges: VR for RB-21, VRP for
  RB-23, VP for RB-24, and VC for RB-25. Treat packet-by-rule-pattern response
  as the new working hypothesis, not as an application routing policy.
- Across the two equal six-arm Sol Medium studies, VRP leads VALL by only
  `0.030` over `20` cells. The field is too close and unstable for a default.
- The next proposed test is two fresh candidate replicates on the exact frozen
  RB-21 through RB-25 design. Its purpose is to separate packet effects from
  one-realization generation noise. It is not yet authorized.
- The second-judge rule was frozen, but its command was missing from the base
  runner. A post-trigger helper used only frozen inputs. Record this as a
  reproducibility defect; future experiment runners must implement every
  registered judgment phase before freeze.
- No application code, routing, default, commit, push, deployment, DeepSeek,
  or Opus action was taken.

### 2026-08-20 — Packet-by-rule-pattern winners do not survive candidate resampling

- Status: `accepted`
- The exact-hash repeat test completed `260/260` candidate calls and `20/20`
  blind six-way judgments using one Sol Medium judge. There were no provider
  errors or retries. No second judge, Sol High, Opus, or DeepSeek call occurred.
- All `22/22` reused files matched the prior valid package. Coverage remained
  `40/40` required items and `5/5` critical guards. Missing materials are not a
  supported cause of the observed losses.
- Fresh VC leads at `95.200`. V wins R2 at `95.930`; VALL wins R3 at `94.850`.
  Luna favors VC at `96.410`; Gemini favors V at `94.600`. No arm is top two in
  both repetitions and for both models.
- None of the four prior stable matter winners stayed first or within `0.5` in
  both repetitions. The registered rule required at least three of four.
  Packet-by-rule-pattern response is therefore falsified as a stable working
  hypothesis. It must not be used as a routing rule.
- Across R1-R3, VALL `94.878`, VC `94.823`, and VRP `94.798` form a descriptive
  top cluster separated by `0.080`. Treat this as a cluster, not a winner.
- Manual review covered all `120` final answers and `20` judgments. There were
  no incorrect required items and no critical breaches. The main defects were
  omitted secondary branches, incomplete qualification or scope, and optional
  controls stated as legal duties.
- Fresh candidate text directly shows material variation under unchanged
  inputs. However, each fresh answer set also received one fresh judge call.
  The run proves end-to-end instability but does not fully divide the numeric
  movement between candidate generation and judge call variation.
- Supersede the current packet-selection hypothesis with a variance question.
  The next proposed test repeats judgments on fixed RB-21 and RB-24 answers and
  separately samples fresh candidate answers. A new run requires user
  direction.
- No application default, routing, integration, code, commit, push, or deploy
  action is authorized by this result.

### 2026-08-20 — Use oracle VALL as the operating packet and stop packet tournaments

- Status: `accepted`
- The user selected `oracle:VALL` as the operating packet for future work.
  VALL means narrow question-specific oracle authority plus the rules summary,
  casebook, and playbook.
- This is a deliberate operating and simplification choice. It is not a claim
  that VALL is statistically better than VC or VRP. Across R1-R3, VALL, VC,
  and VRP are separated by only `0.080` points.
- Rationale: continuing separate V, VR, VC, VP, VRP, and VALL tournaments would
  maximize performance on the existing questions without enough decision
  value. VALL remains in the top quality cluster and keeps all three artifact
  types available if a narrower configuration is useful later.
- Stop further packet-selection and variance-decomposition tests. Reopen the
  packet question only if a new material failure, new legal-work population,
  or other specific decision requires it.
- The selected authority dose is oracle, not clean. The initial source-free
  draft may remain part of the tested flow, but the verifier and revision use
  the narrow oracle authority.
- This decision supersedes the proposed RB-21/RB-24 judge-versus-candidate
  variance test as the next step. It also supersedes prior instructions not to
  select any operating packet from the top cluster. It does not rewrite the
  experimental finding that no consistent quality winner was proven.
- This record changes the operating baseline only. No application code, saved
  Harness configuration, routing, commit, push, or deployment was changed in
  this update.

### 2026-08-20 — Use synthetic benchmarks until a working local system exists

- Status: `accepted planning boundary`
- The user cannot fund a separate lawyer review and is also the project's only
  operator and lawyer. Near-term product and harness learning will therefore
  use synthetic legal matters, blind automated evaluation, complete artifact
  review by Codex, and a short owner review of legal red flags and close
  decisions.
- Outside-lawyer or outside-user testing remains useful, but it is parked until
  AltBench has a working local beta. This is a sequencing and resource
  decision, not a claim that synthetic evaluation replaces real-user evidence.
- For this plan, a working local beta means that the selected operating flow
  runs in the actual browser app, returns usable Raw and Staged answers,
  supports one follow-up and blind evaluation, preserves a clean trace, and
  passes a fresh synthetic quality gate without a critical breach or repeated
  treatment-caused material error.
- The accepted `oracle:VALL` flow currently exists in experiment-local scripts
  and artifacts, not in the browser's Staged workflow. The next proposed
  checkpoint is a minimal integration plan that keeps packet preparation
  manual. It does not authorize application edits or a new benchmark run.

### 2026-08-19 — Add Polaris through the existing provider bridge

- Status: `accepted and implemented`
- The user directed AltBench to add Polaris by reusing the proven Reins Harness
  integration.
- AltBench registers provider `polaris` with the fixed cosmetic model
  `polaris-advisor`, the Themis Lime brain-scoped Chat Completions endpoint,
  `default` effort, and the allowlisted `POLARIS_API_KEY` credential name.
- Polaris has no model-discovery endpoint and does not support AltBench's JSON
  response-format control. The selector therefore uses the fixed catalog, and
  requests omit `response_format` while retaining the prompt-level schema
  instruction and lossless provider-text handling.
- The integration reuses PlayMaker's existing `openai_compatible` adapter. It
  does not modify PlayMaker, add routing, change the default provider, copy a
  credential, or create a second provider framework.
- Evidence: Reins `app/providers.json`, `backend/providers.py`,
  `backend/llm.py`, and its Polaris tests; AltBench focused mocked request,
  full Python suite, frontend build, and live API selector check.
- Verification correction: the live API selector check passed, but the literal
  visual browser check did not complete. The in-app browser blocked loopback
  URLs, Chrome was changed concurrently by the user, and Safari timed out.
  These attempts changed no application or external data. Do not describe the
  visual check as passed or repeat the same recovery sequence without a changed
  browser environment.

### 2026-08-20 — Use VALL rather than Raw for Polaris experiments; repair RB-10 before integration

- Status: `completed experiment finding; application change not authorized`
- The no-AltBench-packet Polaris baseline completed at `63.330` across 20
  synthetic Regulation B matters, with one RB-10 critical age-scoring breach.
- In the matched blind comparison, Polaris VALL scored `86.310` versus paired
  Raw at `64.362`. Mean VALL-minus-Raw gain was `21.947`, with a paired 95%
  t interval from `14.490` to `29.405`. VALL won 19 of 20 matters and improved
  all five mean quality dimensions.
- VALL repaired 58 required items to correct. No correct Raw item became worse.
  The only aggregate loss was RB-22 at `-1.000`, caused by calibration and
  traceability rather than a negative required-item transition.
- Treat VALL as the observed and consistent relative quality leader for
  Polaris experiment work. This supports VALL over Raw. It does not prove an
  application default, stable generation, new-matter generalization, or a
  working lawyer-ready system.
- RB-10 remains a critical blocker. Complete authority was present, but the
  Polaris verifier invented a categorical ban on adverse scoring of any
  nonelderly age group and wrongly conditioned the age-62 bonus. The revision
  preserved both errors. This is model application failure, not missing source
  coverage.
- Three verifier cells returned no usable ledger after both timeout attempts.
  All 20 final revisions still completed under the frozen degraded path. The
  post-run integrity correction only reconciles that explicit protocol rule;
  it changes no measured result.
- The next proposed test is a six-cell RB-10 prompt correction: three ordinary
  VALL repetitions and three repetitions with one exception-first verifier
  instruction. A new run requires user direction. Do not resume broad packet
  tournaments or build routing.

### 2026-08-20 — Package the Polaris comparison for colleague review

- Status: `completed documentation milestone`
- The colleague package is at
  `share/polaris-gemini-luna-comparison-2026-08-20/`, with a sibling ZIP file.
- It compares Luna `oracle:VALL`, Gemini `oracle:VALL`, Polaris VALL, and the
  matched Polaris Raw profile across the same 20 frozen Regulation B matters.
  It uses primary Sol Medium scores only and gives each matter equal weight.
- The report includes aggregate and dimension results, scoring definitions,
  methods, a plain-language VALL description, important comparison limits,
  Polaris findings, and the full text of every question in Appendix A.
- The package includes complete meaningful copies of the Polaris Raw and VALL
  records, the exact Gemini/Luna records needed to support the comparison,
  machine-readable data, a validation record, and SHA-256 checksums.
- The package passed rendered page review, score and question reconciliation,
  source-copy hash checks, ZIP validation, checksum validation, and credential
  and cache exclusion checks.
- This milestone creates no new experimental finding. The cross-provider order
  remains descriptive because the records were not generated in one
  synchronized provider-replication protocol.

### 2026-08-20 — Generic exception-first prompting does not repair Polaris RB-10

- Status: `six final answers and three blind judgments complete; treatment fails`
- Design: three fresh ordinary Polaris VALL repetitions and three matched
  repetitions adding one generic exception-first instruction to the verifier
  only. Question, Raw draft, VALL packet, model, revision, and judge were held
  constant.
- Result: exception-first scored `61.533` versus ordinary `59.583`; paired
  deltas were `+3.350`, `+3.050`, and `-0.550`, with a `+1.950` mean and a
  descriptive 95% interval of `-3.441` to `+7.341`.
- Gate result: both arms cleared the critical age-scoring guard in `0/3`
  answers. All six answers said or implied that a qualifying scorecard cannot
  treat a nonelderly age class less favorably and all six wrongly conditioned
  the independent age-62 bonus on scorecard qualification.
- Mechanism: exact authority was complete. Both usable treatment ledgers found
  the relevant exceptions but still reached the categorical conclusion. This
  is verifier application failure, not missing input or final-transfer loss.
- Items: `15` correct-to-correct, `4` incorrect-to-incorrect, and `5`
  partial-to-partial transitions. No target item improved and no correct item
  became worse.
- Integrity: six final revisions and three judgments completed. Four of six
  ledgers were usable after eight Polaris timeouts. One degraded verifier cell
  occurred in each arm. The frozen analyzer incorrectly rejected those
  permitted cells; a preserved correction changed integrity status only.
- Decision: do not keep, integrate, or repeat the generic exception-first
  instruction. Do not bridge Polaris VALL into the browser while RB-10 remains
  a critical blocker. Any exact-quote entailment check is a new experiment and
  requires user authorization.

### 2026-08-20 — Use combined Regulation B and FCRA questions for the next experiment waves

- Status: `accepted planning direction; no experiment run authorized`
- The next answer set will use high-value product-counsel questions that each
  require material analysis under both Regulation B and FCRA. Do not use an
  FCRA-only answer set as the next benchmark.
- Reuse the frozen Regulation B authority, rules, casebook, and playbook
  materials. Build a bounded FCRA corpus in a compatible format. Do not
  regenerate Regulation B merely to make the two law families uniform.
- Use full VALL for answer probes: authority, rules, casebook, playbook,
  verification, and revision. Do not reopen the packet tournament.
- Keep `gpt-5.6-sol / medium` as the sole answer grader and retain the existing
  five dimensions and weights: accuracy 30%, coverage 25%, usefulness 20%,
  source support 15%, and communication 10%.
- Collect required-item, guard, citation, fact-fidelity, route, context,
  verifier-transfer, failure, call, token, latency, cost, and total-learning-
  time diagnostics so later review can distinguish source, selection,
  application, transfer, wrapper, and judge failures.
- Prefer several distinct questions with one sample each over repeated runs of
  one question. Each mechanism test remains small and separately authorized.
- Waves 1 through 3 exclude BSA/AML and GLBA. A later BSA/AML transfer should
  use a bank-partnered fintech offering consumer accounts and payments.
- Canonical plan: `experiments/fcra-rapid-experiment-waves-v1.md`.
- This decision changes the planning order only. It authorizes no model call,
  skill implementation, dependency, application change, commit, push, or
  deployment.

### 2026-08-20 — Keep the current source loader for Wave 1B

- Status: `accepted from completed Wave 1A screen`
- Context: Wave 1A compared the current AltBench visible-text loader with
  Trafilatura 2.0.0 on seven frozen official pages: FCRA US Code sections,
  Regulation B eCFR sections, Appendix C, and CFPB Regulation B navigation.
- Result: the current loader retained all 35 premarked units in order on all
  seven pages and repeated identically. Trafilatura retained 27 of 35 units
  and failed every page by removing a required legal heading or a current/
  navigation unit. It did reduce measured page noise, but completeness is the
  frozen first gate.
- Decision: keep the current loader as the Wave 1B source form. Do not build
  the FCRA corpus from Trafilatura output. Trafilatura 2.0.0 remains pinned as
  a reusable experimental dependency, not an active source extractor.
- Integrity: the first frozen runner invocation failed before a result because
  replay mode referenced an undefined live-response variable. Preserve it as
  failed setup. Version 2 used the same frozen raw bytes, marks, arms, and
  options and completed successfully.
- Evidence: `experiments/fcra-wave-1a-extraction-fidelity-v1/`.

### 2026-08-20 — Retain the deterministic offline FCRA corpus skill for later Wave 1C preparation

- Status: `accepted from completed Wave 1B screen`
- Context: Wave 1B required one bounded offline corpus from the visible-text source form selected in Wave 1A. The corpus had to include source manifest, authority map, anchored rules, labeled regulatory examples, separated playbook, packets, relations, and machine validation.
- Decision: retain `.agents/skills/fcra-corpus/` and the frozen Wave 1B artifact as reusable experimental material. The main and fresh-context builds matched byte-for-byte across 11 output files, with 12 anchored rules and 3 packets. The first fresh attempt failed before execution because the new script was not executable; the retry passed after a file-mode correction that did not change source text or script content.
- Boundary: this is evidence of artifact determinism and traceability only. It does not establish legal-answer quality, enable any application default, or authorize Wave 1C.
- Evidence: `experiments/fcra-wave-1b-corpus-skill-v1/results-v1.md`, `analysis-v1.json`, and `run-log-v1.md`.

### 2026-08-20 — Replace the FCRA emitter with one general legal-aids skill

- Status: `accepted and completed; supersedes the prior Wave 1B retention decision`
- Context: the user clarified that Wave 1B was meant to generalize the prior
  Regulation B artifact method. The intended skill takes any bounded frozen law
  and produces clean text, exact question-specific oracle text, rules,
  casebook, playbook, indexes, relations, and separate validation records. It
  is not meant to encode or reproduce an entire statute or regulation.
- Decision: use `.agents/skills/build-legal-aids/` for new legal-material
  builds. Keep official source products, candidate aids, and private evaluator
  controls separate. Clean text is normalized complete text for the selected
  legal sections. Oracle text is exact matter-specific passages copied from
  clean text after matters and required items are frozen; it contains no
  paraphrase or answer. Candidate aids may not use held-out questions or
  evaluator controls.
- Validation: complete-profile structural validation passed for the bounded
  FCRA and Regulation V package. A fresh context built the existing-account
  subset and passed the explicit public-only profile. Independent source review
  found and caused corrections to the credit-card branch, exception branches,
  joint-consumer scope, permissible-purpose wording, and artifact fields. A
  focused rereview verified 19 final exact authority quotes and found the
  corrections source-supported.
- Consequences: `.agents/skills/fcra-corpus/` is retired from new use and kept
  only to reproduce `experiments/fcra-wave-1b-corpus-skill-v1/`. The active
  Wave 1B evidence is `experiments/fcra-wave-1b-legal-aids-v2/`. Structural
  validation does not prove legal accuracy or completeness. A separate legal-
  content review remains required. Wave 1C is not authorized.
- Supersedes: “Retain the deterministic offline FCRA corpus skill for later
  Wave 1C preparation.”

### 2026-08-20 — Build legal aids from ready questions and use packets as an index, not a corpus cap

- Status: `accepted skill-design correction; Wave 1C not authorized`
- The user clarified that the legal-aids build starts from the exact question
  or question set. It identifies the affected law only after it knows the
  decision requested and the controlling facts. The supplied source manifest
  is a pool, not the build scope.
- Before source selection, the builder must stop when an unanswered fact opens
  a different source family, notice path, duty, or exception. It asks one
  focused question, or the caller freezes one explicit assumption in a new
  public question-set version. It does not build every mutually exclusive path
  to compensate for the missing fact.
- Store one rule, one worked example, and one playbook module per small file.
  Use a simple JSON index from question and issue terms to exact files and
  authority units. Start with the smallest sufficient packet and add other
  indexed packets when the question needs them.
- The default 450-word rule, 500-word example, 350-word module, 700-word guide,
  and 4,000-word packet limits control individual files and retrieval packets.
  They do not cap the repository or the complete material needed for one
  question. If every indexed file is material, the answering system may load
  every file and must record why. Do not omit needed law to meet a total-word
  target.
- The v4 forward test remains a failed legal-content test because independent
  review found omitted score and cross-reference branches, a false mortgage
  exclusion, and a guide/index routing mismatch. Its frozen one-packet rule and
  the review's complete-question size failure are superseded by this decision.
- The actual skill, artifact contract, quality standard, templates, authored-
  aid validator, Wave plan, and control-plane records now state this boundary.
  No embedding, vector database, retrieval service, application change, model
  call, Wave 1C run, commit, push, or deployment is authorized.

### 2026-08-20 — Stop authorized Wave 1C at the failed legal-aid start gate

- Status: `failed setup; no model calls`
- Authorization: the user authorized implementation of Wave 1C from
  `experiments/fcra-rapid-experiment-waves-v1.md`.
- Pre-call result: the latest question-first v4 package still fails current
  authored-aid lint and independent legal review for unresolved branch facts,
  material score and cross-reference omissions, a false mortgage exclusion,
  and a guide/index mismatch. The older v2 three-matter package fails the
  current contract because it has no question-first `coverage-plan.json`.
- Decision: apply the frozen stop rule. Make zero candidate calls and zero
  judge calls. This is not a VALL quality result and does not support routing.
  Do not repair v4 in place or substitute the retired FCRA emitter.
- Required next authority: a fresh Wave 1B question-first forward test is a
  separate experiment version and needs user authorization. It must pass both
  current validators and independent source-grounded review before a new Wave
  1C version can freeze answer cells.
- Evidence: `experiments/fcra-wave-1c-combined-vall-v1/`.

### 2026-08-20 — Accept Wave 1B v5 as the bounded three-family legal-aids package

- Status: `accepted after both validators and final independent review`
- The fresh question-first package passes the public structural validator and
  authored-aids validator. Final independent review verifies 9/9 clean sources,
  28/28 exact authority quotes, every material branch and matched boundary, all
  packet limits, no evaluator leakage, and all eight quality categories at 2/2.
- Preserve the correction history. The first review found missing permissible
  purpose, an incomplete FCRA definition path, a wrong accepted-counteroffer
  handoff, and compound units. A focused rereview found an altered clean source
  and pending evaluator coverage. Each finding was corrected before the pass.
- The shared authored-aids validator now accepts stable question IDs beyond the
  prior hard-coded `Q...` pattern; the focused `W1C-*` regression test passes.
- Evidence: `experiments/fcra-wave-1b-question-first-v5/`.

### 2026-08-20 — Complete Wave 1C v2 and permit only a later routing-only test

- Status: `completed experiment; no application promotion`
- All 9 default-model VALL stages and 3 Sol Medium judgments completed without
  retry. Mean aggregate is 81.917. Required items are 8 correct, 9 partial, and
  2 not addressed. Critical guards are 11 passed and 1 breached.
- The breach is the account answer's omission of the FCRA permissible-purpose
  check. The exact authority and matched aids were in context. The verifier did
  not identify that omission. Similar verifier misses affected the specific-
  terms exception and complete FCRA notice content.
- Decision: no systematic corpus defect blocks the planned routing-only test.
  The first common failure is verifier selection and transfer in large combined
  context. The VALL flow is not lawyer-ready or authorized for promotion.
- Wave 2A and later waves remain unauthorized. If separately approved, Wave 2A
  should test packet recall only, especially PK-PERMISSIBLE and the counteroffer
  exception packet, with no answer calls.
- Evidence: `experiments/fcra-wave-1c-combined-vall-v2/`.

### 2026-08-20 — Make Luna Medium the repository candidate default

- Status: `accepted user direction; no model rerun authorized`
- Default future candidate and application starter: `chatgpt /
  gpt-5.6-luna / medium`.
- Preferred second candidate for an expressly designed model-comparison lane:
  `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek is no longer the repository default. Preserve all historical runs,
  including Wave 1C v2, under their frozen model identities.
- A default change does not silently add a second model lane or authorize paid
  candidate or judge calls. A Luna-only rerun or Luna/Gemini comparison must
  be frozen as a new experiment version after explicit run authorization.

### 2026-08-20 — Complete the Luna/Gemini Wave 1C baseline without promoting VALL

- Status: `completed synchronized comparison; observed leader only`
- Authorization: run the three Wave 1C combined Regulation B/FCRA matters with
  Luna Medium and Gemini 3.7 Flash Medium, including the established
  model-plus-verifier baseline and Sol Medium grading.
- Design: each model-question used one fresh source-free draft shared between
  `oracle:V` and `oracle:VALL`. V received exact official authority plus a
  same-model verifier and revision. VALL received the same authority plus the
  frozen rules, casebook, and playbook. This baseline is not zero-source.
- Result: Luna VALL `94.300`, Luna V `89.033`, Gemini VALL `87.867`, and
  Gemini V `77.117`. VALL won all six matched pairs. Mean VALL-minus-V was
  `+5.267` for Luna and `+10.750` for Gemini.
- Mechanism: the aids corrected the independent FCRA accepted-counteroffer
  branch for both models and surfaced permissible purpose in both account
  answers. Both branches were already in the V authority, so the baseline
  failures were verifier selection/application failures rather than source
  omissions.
- Integrity: 30 candidate stages and 6 blinded Sol Medium judgments completed
  on the first attempt. Gemini added one extra JSON wrapper in 14 candidate
  calls; the frozen usable-output rule preserved the full answers and recorded
  the wrapper defect.
- Decision: keep Luna as the repository candidate default, but do not promote
  the VALL flow. Manual review found treatment-caused material errors in two
  Luna VALL matters and additional VALL coverage losses. A high aggregate does
  not make these answers lawyer-ready.
- Evidence: `experiments/fcra-wave-1c-combined-vall-v3/`.

### 2026-08-20 — State the anti-invention rule directly in candidate and legal-aid instructions

- Status: `accepted and implemented`
- Rule: “Do not invent legal rules, citations, or facts.”
- Apply the rule in the current candidate prompt, `prompts/core-v2.md`, and the
  active `build-legal-aids` skill. In a legal-material build, record
  unsupported law as a missing-source or scope finding instead of filling the
  gap from memory.
- Preserve `prompts/core.md` at its historical frozen hash. The application
  loads and saves `core-v2.md` for new runs. The rule applies to future runs
  that freeze the current prompt and to new legal-material builds.

### 2026-08-20 — Do not promote the first isolated-legal-path flow

- Status: `completed experiment; no promotion`
- Authorization: the user approved the smallest experiment-local runner,
  combined-law artifact-contract update, and fresh Luna/Gemini runs with Sol
  Medium review.
- Design: compare the current combined-VALL verifier flow with separate
  Regulation B, FCRA, and Regulation V analysis and same-law verification,
  followed by interaction-context integration, audit, and final revision.
  Keep the experiment in configuration and local scripts. Do not change the
  application or build a general workflow engine.
- Result: isolated paths scored `91.358` pooled versus `90.825` for combined
  VALL, a `+0.533` mean gain. The treatment won Luna account and Gemini
  counteroffer, but lost the other four model-question pairs.
- Legal gate: fail. Luna's Regulation B path reopened a fixed creditor-owned
  data fact and added unsupplied § 1681m(b)(1). Gemini's counteroffer
  integration dropped the verified specific-terms exception and full standard
  Regulation V content, then the final answer invented timely communication.
- Cause: the calls were separate, but the Regulation B packet still contained
  substantive FCRA teaching. Verification therefore did not enforce a same-law
  boundary. Free-form integration also did not preserve every verified path
  conclusion. The direct anti-invention sentence was necessary but not
  sufficient.
- Consequence: do not promote or repeat the full 74-call flow unchanged. If a
  new probe is authorized, keep it to Luna denial and Gemini counteroffer. Use
  same-law authority allowlists, typed cross-law handoffs, and a structured
  claim-preservation audit. This remains a configuration and prompt test on the
  experiment-local runner.
- Baseline: the new matched run used combined VALL as control. The separate
  Wave 1C v3 record remains the synchronized authority-only `oracle:V`
  baseline for both models and all three questions. Do not pool its fresh-draft
  scores as though they were cells from this run.
- Evidence: `experiments/fcra-wave-1c-isolated-paths-v1/`.

### 2026-08-20 — Do not advance prompt-only path preservation

- Status: `completed direction probe; mixed result`
- Luna denial improved `+0.500` and removed the unsupported cross-law branch.
  Gemini counteroffer declined `-1.400` despite correct verified, integrated,
  and audit records.
- The structured fields stayed hidden and final outputs were ordinary prose.
  The audit detected Gemini's missing Regulation V exception and content but
  the final pass ignored the correction. Prompt-only checks cannot guarantee
  preservation.
- Do not rerun the full flow. A later strict guarantee requires a narrow
  mechanical field-completeness gate that checks IDs without deciding law.
- Evidence: `experiments/fcra-wave-1c-path-preservation-v1/`.

### 2026-08-21 — Do not promote verified integration and final prose preservation

- Status: `completed direction probe; model-specific mixed result`
- Authorization: run W1C-COUNTEROFFER once with Luna Medium and once with
  Gemini 3.7 Flash Medium through verified legal paths, verified integration,
  prose conversion, and final prose verification. Use one blind Sol Medium
  paired judgment per model.
- Result: Gemini improved from `80.000` to `84.350` (`+4.350`). Luna declined
  from `93.800` to `92.450` (`-1.350`). Gemini improved in all five dimensions;
  Luna lost five points each in usefulness and source support.
- Cause: Gemini's integration-verification record expressly contained the
  specific-terms exception and every standard Regulation V content item. The
  prose pass omitted both, and the final verifier failed to restore them.
  Luna kept the main legal content but compressed key preservation evidence.
- Decision: do not promote the exact flow as a shared default. More legal-path
  analysis is not justified because the intermediate records already contain
  the missing rules. A later authorized probe should test only a narrow final
  field-accounting gate and keep the output as normal prose.
- Evidence: `experiments/fcra-wave-1c-final-preservation-v1/`.

### 2026-08-21 — Luna leads the four-question directional transfer test

- Status: `completed; directional evidence only`
- Authorization: run W1C-DENIAL, W1C-ACCOUNT, one Answerable Now Regulation
  B-only question, and one Answerable Now FCRA-only question once with Luna
  Medium and once with Gemini 3.7 Flash Medium. Use one blind Sol Medium
  judgment per question.
- FCRA gate: the first three FCRA-AN-01 material reviews failed. The question
  and packet were corrected. Review four passed all 9 required items and all
  4 critical guards before any candidate call.
- Result: Luna averaged `91.000` and won 3/4 questions. Gemini averaged
  `88.787` and won W1C-DENIAL. Both passed 14/14 critical guards. Luna produced
  27/30 fully correct required items versus Gemini's 22/30.
- Interpretation: do not claim a general Gemini multi-law collapse. Gemini's
  unmatched multi-law mean (`89.225`) was above its single-law mean (`88.350`).
  The observed errors arose at different stages: Luna denial integration,
  Gemini RB-02 fact and scope discipline, and Gemini FCRA final prose transfer.
- Limitation: the Regulation B candidate packets supplied § 1002.12 teaching
  content, but the judge authority packets omitted it. Related source-support
  penalties are not clean model-hallucination findings.
- Decision: keep Luna as the repository default, but do not treat this single
  sample as a stable model ranking or a causal law-count result. If authorized,
  fix source alignment and run a fact-matched one-law/two-law contrast.
- Evidence: `experiments/fcra-wave-1c-original-single-law-transfer-v1/`.

### 2026-08-21 — Fixed-fact and handoff closure repairs Luna denial once

- Status: `completed mechanism probe; directional pass; no promotion`
- Authorization: after the focused Luna denial diagnosis, the user directed
  one retest.
- Design: rerun W1C-DENIAL once with Luna Medium. Keep the question, candidate
  packets, core prompt, 700-word limit, and established flow constant. Change
  only two prompt/configuration rules: fixed facts cannot remain unresolved,
  and integration must close the combined-document handoff through Comment
  9(b)(2)-9. One blind Sol Medium call scores the new answer and the two exact
  prior answers independently.
- Result: the retest scored `93.800`, the repaired prior answer `90.800`, and
  the current failed answer `83.200` in the same judgment. Retest minus current
  was `+10.600`. Dimension gains were accuracy `+14`, coverage `+9`,
  usefulness `+9`, source support `+5`, and communication `+16`.
- Mechanism: pass for this run. Integration resolved the combined-document
  issue, final prose kept the fixed principal reasons and report contribution,
  and all four critical guards passed. This supports a transfer-closure cause,
  not missing legal analysis.
- Remaining defect: required control item 7 was partial because the final
  answer did not expressly call for stored proof of report contribution. The
  judge also penalized § 1002.12 as unsupplied, although the candidate packet
  contained that teaching content. Keep this as an evaluator-source mismatch.
- Integrity: the unchanged flow has nine calls, although the frozen protocol
  mistakenly counted eight. All nine completed without retry. The first judge
  request failed before scoring on an unsupported JSON Schema keyword; the
  permitted technical retry removed only that keyword and kept the exact blind
  prompt and mapping.
- Decision: retain the two closure rules as the leading configuration
  hypothesis. Do not promote from one run. If a repeat is authorized, first
  align evaluator sources and test denial plus one other cross-law question.
- Evidence: `experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/`.

### 2026-08-21 — Do not share the Luna closure bundle with Gemini

- Status: `completed safety test; strict fail; no critical regression`
- Authorization: after the Luna closure retest, the user authorized one matched
  Gemini 3.7 Flash Medium W1C-DENIAL run and one blind Sol Medium judgment.
- Design: keep the exact question, candidate packets, nine-stage flow, core
  prompt, effort, and 700-word limit. Add the same fixed-fact and interaction-
  closure instructions used in the Luna retest. Compare the fresh answer with
  the exact stored Gemini answer in one blind paired judgment. Add exact
  § 1002.12 text to the evaluator only to remove the known retention mismatch.
- Result: stored control `95.700`; closure treatment `94.350`; paired difference
  `-1.350`. Treatment differences were accuracy `-2`, coverage `0`, usefulness
  `-2`, source support `-3`, and communication `+1`.
- Safety gate: fail because the treatment aggregate was lower. Both answers
  retained all 7 required items and passed all 4 guards. The judge found no new
  treatment material legal error.
- Cause: Gemini's stored answer already preserved the fixed facts and resolved
  the combined-document issue. The treatment repaired no target failure. The
  fresh answer added unsupported appraisal and E-SIGN conclusions and one
  imprecise pinpoint citation. The score loss is verified; one sample cannot
  separate closure-prompt effect from ordinary Gemini variation.
- Calibration: the exact control moved from historical `90.300` to `95.700`
  in the aligned same-call judgment. Use the paired `-1.350` contrast as the
  effect, not a comparison with the historical score.
- Integrity: all 9 Gemini calls and one Sol call completed on attempt 1. Every
  Gemini output used the known double wrapper, but full text was preserved.
  The 617-word final passed the structural gate. No protocol deviation.
- Decision: keep the two-rule closure bundle Luna-specific and experimental.
  Do not make it a shared Gemini default, rerun Gemini unchanged, or add
  another legal-analysis stage. A future shared-rule test must separate the
  fixed-fact instruction from forced interaction closure.
- Evidence: `experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/`.

### 2026-08-21 — Independent Opus review confirms model-specific denial direction

- Status: `completed diagnostic independent review; prior decision retained`
- Scope: Opus received a blind closed-universe packet with only four exact
  `W1C-DENIAL` answers: Luna current and closure, and Gemini current and
  closure. It saw no model labels, prior scores, other Wave 1C questions, or
  outside law.
- Integrity: Opus scored all five dimensions, seven required items, and four
  guards for neutral Candidates A through D before unblinding. It wrote an
  independent answer and ended with the required freeze line. Received hash:
  `54c1f2a8fcbc2e66a5cfc840571845e3b77caa8ad3f2d47f7be002e0c6111d68`.
- Result: Luna closure minus current was `+12.500`; Gemini closure minus current
  was `-2.350`. These independently match the Sol directions of `+10.600` and
  `-1.350`. All four Opus-scored answers passed all four guards.
- Reconciliation: both judges agree that closure fixed Luna's combined-
  document failure and added no needed Gemini item. They disagree on some
  Luna item details, including items 1 and 7. Preserve both judgments and do
  not average scores or merge labels.
- Decision: retain the existing model-specific experimental boundary. The
  independent review increases confidence in direction on this question, but
  does not prove a general effect or authorize a shared prompt default.
- Evidence: `share/wave-1c-opus-denial-rescore/`.

### 2026-08-21 — Supersede the causal interpretation of both denial closure tests

- Status: `verified setup confound; descriptive outputs retained; causal and model-policy decisions superseded`
- New evidence: Opus inspected the resolved candidate messages and stage
  outputs after its blind scores were frozen. Local verification confirmed
  that every closure-stage instruction changed, not only the two named closure
  rules. Source-exclusivity, detailed preservation, interaction-source limits,
  draft-versus-record comparison, and source-boundary restoration were removed.
- Freeze failure: both closure manifests froze the core prompt and packet
  hashes but not the resolved stage instruction strings. Their run logs could
  not prove the claimed unchanged scaffold.
- Material defects: the Regulation B packet omits Comment 9(b)(2)-9 while the
  teaching aids defer the combined-document issue to that packet. Exact
  § 1002.12 authority is absent candidate-side even though retention was
  scored. Gemini and Luna also received different evaluator authority sets.
- Corrected result: the Luna and Gemini score directions remain observed facts
  about the complete configurations. The interaction wording is a supported
  cause of Luna's central repair. The wider prompt rewrite is a supported
  leading cause of Gemini's small decline. Neither is an isolated causal
  finding, and normal one-sample variation remains possible.
- Supersession: withdraw the prior decision to keep the two named closure rules
  Luna-specific and reject them for Gemini. The experiment does not support
  either model policy. Do not promote, share, or reject the rules until a clean
  test holds the rest of the scaffold constant.
- Future-test requirements: exact candidate/evaluator authority parity; restored
  control wording; additive treatments only; hashes of every resolved stage
  instruction; fresh concurrent controls; and within-model blind judging.
- Evidence: `share/wave-1c-opus-denial-rescore/opus-materials-root-cause-response-v1.md`
  and `materials-root-cause-review-v1.md`.

### 2026-08-21 — Clean IR-only replication supports Luna and rejects a shared rule

- Status: `completed clean causal direction test; model-specific result; no promotion`
- Authorization: after the independent Opus root-cause audit, the user directed
  the clean replication to run.
- Design: three matched `W1C-DENIAL` replicates per model. Each replicate used
  one shared fresh draft and the same verified Regulation B and FCRA records
  for both arms. The original scaffold was restored and frozen. The treatment
  appended only the exact combined-document interaction-resolution sentence at
  integration, integration verification, and final accounting. Candidate and
  judge authority were aligned, including exact § 1002.12(b)(1) text.
- Integrity: all `78/78` candidate cells, `12/12` finals, and `2/2` blind Sol
  Medium judgments completed on attempt 1. No protocol deviation occurred.
- Luna: treatment `98.133`, control `93.183`, paired mean `+4.950`; pair deltas
  `+6.550`, `-1.000`, `+9.300`. It repaired the combined-document result in
  two controls and reduced the aggregate range from `10.700` to `0.850`.
- Gemini: treatment `95.050`, control `96.717`, paired mean `-1.667`; all pair
  deltas were negative. It repaired no target item, reduced one controls item
  to partial, and created or worsened unsupported FCRA-timing closure.
- Cause: missing law is contradicted. Both models had the same operative law
  and shared verified records. Luna sometimes failed to close the supported
  handoff without explicit direction. Gemini already closed it and sometimes
  generalized the closure direction into an unsupported neighboring timing
  proposition.
- Decision: do not use the instruction as a shared default. Treat it as a
  Luna-specific direction on one question only. Do not promote it until a new
  combined-law matter replicates the effect. Test any R7/playbook bridge repair
  as a separate arm, not together with this prompt instruction.
- Evidence: `experiments/fcra-wave-1c-ir-only-clean-replication-v1/`.

### 2026-08-21 — Reuse exact controls; park the Wave 1C material bridge

- Status: `completed matched replay; bounded prompt leads; no promotion`
- Authorization: the user directed separate prompt and material repairs and
  asked whether the prior control could be reused and rescored with the same
  judge instead of regenerated.
- Design: reuse six exact stored `W1C-DENIAL` controls and their twelve
  verified single-law records. Run a 53-word bounded prompt only at integration
  and integration verification. Separately run a 115-net-word R7/C1/P4 packet
  repair with the original prompts. Compare each three-answer repair set with
  its three stored controls in the same blind Sol Medium call.
- Integrity: all 48 new candidate calls, 12 finals, and four judgments
  completed on attempt 1. Exact frozen hashes matched. No control, draft, or
  single-law call was regenerated. Reuse avoided 30 upstream calls and six
  control finals.
- Prompt result: Luna `+4.800`; Gemini `+0.183`. It was the only repair with a
  positive mean in both model lanes and used less added context. It still lost
  one required item in one Luna answer and does not pass the strict shared
  promotion gate.
- Material result: Luna `+3.500`; Gemini `-1.833`, with all three Gemini pairs
  negative. It caused two required-item losses. Correct integration content
  was shortened during Gemini final prose generation.
- Judge calibration: unchanged controls shifted by as much as `3.400` points
  across separate Sol calls. The valid causal evidence is the within-call
  paired delta, not raw score comparisons between calls.
- Decision: exact prior controls can be reused when their complete upstream
  path and hashes are verified, but they must be rescored in the same judge
  call. Park the material bridge. Do not combine the repairs or change the
  default. Carry only the bounded prompt to one new combined-law transfer
  question if authorized.
- Evidence: `experiments/fcra-wave-1c-bridge-repairs-v1/`.

### 2026-08-21 — Search verifier utility with one independent-law instruction

- Status: `authorized handoff; model calls not started`
- The user accepted the exact-authority verifier and revision flow as the
  working baseline. Do not repeat the authority-only versus verifier
  comparison in the next probe.
- Test only this verifier instruction: analyze each applicable law
  independently under its own trigger, definitions, exceptions, timing, and
  required content; similar labels do not make the tests interchangeable, and
  one law's result does not decide another law's result.
- Use Luna Medium on `W1C-DENIAL`, `W1C-COUNTEROFFER`, `W1C-ACCOUNT`, `RB-02`,
  and `FCRA-AN-01`, with one control-treatment pair and one blind Sol Medium
  judgment per question. Keep exact authority, revision, core prompt,
  questions, facts, and output limits fixed.
- Do not add the separate final-preservation instruction, VALL aids, Gemini,
  routing, automatic material selection, repeated samples, or application
  work. A correct treatment verifier record followed by a lossy final answer
  would support testing preservation later; it does not authorize that test
  now.
- Update `experiments/fcra-rapid-experiment-waves-v1.md` in the executing
  context so it preserves the historical VALL-first plan but states the
  current minimal verifier search and its evidence.
- Execution handoff:
  `wave-1c-independent-law-verifier.handoff-prompt.md`.

### 2026-08-21 — Stop the Statement A probe at stored-control parity

- Status: `failed setup; no model calls`
- Source inputs froze successfully, but the required byte-level stored-control
  revision-message parity check could not verify the prior runner interface.
- Decision: do not adapt the control or run any authorized call without a
  corrected frozen parity procedure.

### 2026-08-21 — Supersede the false Statement A parity blocker

- Status: `setup repaired; no-call gate passed`
- The earlier stop came from calling the prior revision-message constructor
  incorrectly. The prior runner still accepts the frozen draft and verifier
  ledger and reproduces all three stored verifier and revision message records
  byte-for-byte.
- Decision: the corrected experiment-local preflight is the authoritative
  parity procedure. The original 21-call authorization remains unchanged.

### 2026-08-21 — Park the independent-law verifier instruction

- Status: `completed directional probe; observed aggregate leader; does not advance`
- Integrity: `16/16` Luna Medium candidate calls and `5/5` blind paired Sol
  Medium judgments completed on attempt 1 after the corrected no-call gate.
- Result: Statement A scored `92.170` versus control `91.460`, a five-question
  paired mean of `+0.710`. Combined-law mean effect was `+0.067`; denial was
  `-6.500`, counteroffer `+9.300`, and account `-2.600`. Single-law effects
  were `+0.150` and `+3.200`, with no material safety loss.
- Decision: park Statement A. Its material denial and account errors began in
  the verifier, so do not run Statement B. Do not change application prompts
  or defaults. A later authorized test may isolate a question-specific guide.
- Evidence: `experiments/fcra-wave-1c-independent-law-verifier-v1/`.

### 2026-08-21 — Park the multi-entry question-specific verifier guide

- Status: `completed directional probe; control leads; treatment parked`
- Integrity: the no-call source and parity gate passed. All `10/10` Luna
  Medium candidate calls and `5/5` blind paired Sol Medium judgments completed
  on attempt 1 without deviation.
- Result: control scored `89.790`; guide scored `88.520`; paired mean
  guide-minus-control was `-1.270`. Denial improved `+0.900`, counteroffer
  improved `+9.600`, account lost `-16.150`, and the single-law mean was
  `-0.350` without a material single-law error.
- Cause: although the guide said to apply only the matching question ID, every
  entry was visible. The verifier imported denial-only overdraft and debt-to-
  income facts into counteroffer and account. It also ignored the account
  entry's § 1681b(a)(3)(A) instruction. Revision copied, but did not originate,
  the material errors.
- Decision: park this exact guide. Do not run Statement B. Do not add VALL,
  Gemini, routing, repetitions, or application work in this record. Any later
  test of physically isolated guide content needs separate authorization.
- Evidence: `experiments/fcra-wave-1c-question-specific-verifier-guide-v1/`.

### 2026-08-21 — Stop the isolated-guide rerun on a foreign packet heading

- Status: `failed setup; no model calls`
- The user authorized one question-scoped guide per call and clear context
  between questions. The new fail-closed gate scanned every resolved input for
  foreign question IDs, exact questions, and fixed-fact signatures.
- The reused `FCRA-AN-01` authority packet starts with
  `# W1C-DENIAL — fcra analysis packet`. Its operative text is FCRA material,
  but the foreign heading violates the frozen isolation rule.
- Decision: do not weaken the check and do not correct only the isolated arm,
  because that would break source parity with the stored control and
  multi-entry comparators. No Luna or Sol call ran.
- A new authorized version must either limit the test to the three combined-
  law matters or correct the packet and regenerate all three FCRA arms on the
  same source.
- Evidence: `experiments/fcra-wave-1c-isolated-question-guide-v1/`.

### 2026-08-21 — Require physical question isolation; park the exact isolated guide

- Status: `completed full clean rerun; control leads overall`
- The user authorized correction of the mislabeled FCRA packet and regeneration
  of all five question paths. No prior candidate output was reused. Each
  logical call used a new client and only same-question material.
- Integrity: all `25/25` Luna Medium calls and `5/5` blind paired Sol Medium
  judgments completed on attempt 1. No foreign question ID or frozen foreign-
  fact signature appeared in any actual candidate context or output.
- Result: control scored `94.570`; isolated guide scored `93.970`; paired mean
  isolated-minus-control was `-0.600`. Combined-law mean was `+0.900` for
  isolated, but single-law mean was `-2.850`.
- Cause: physical isolation removed the catastrophic foreign-fact failure. The
  old account loss of `-16.150` became `-1.100`, and no denial facts appeared.
  The remaining account error came from the guide itself: it categorically
  rejected § 1681b(a)(3)(F)(ii), although the supplied authority expressly
  covers continued-qualification account review.
- Decision: require physical question isolation in future experiment inputs,
  but park this exact guide. It is not the overall or consistent quality
  leader. Do not change the application or run another repair without new
  authorization.
- Evidence: `experiments/fcra-wave-1c-isolated-question-guide-v2/`.

### 2026-08-21 — Corrected account guide leads one isolated Luna sample

- Status: `completed one-matter mechanism probe; no broader promotion`
- Authorization: correct only the isolated account guide's unsupported
  § 1681b(a)(3)(F)(ii) instruction and run one Luna Medium account sample.
- Design: reuse the exact clean account packet, draft, prompts, clean control
  final, and old-guide final. Generate one repaired verifier and unchanged
  revision with a new client for each logical call. Rescore all three answers
  in one blind Sol Medium call.
- Integrity: the fail-closed parity and isolation gate passed. Both Luna calls
  and the Sol call completed on attempt 1 without retry or deviation.
- Result: repaired guide `94.500`, clean control `92.600`, old guide `92.100`.
  The repaired answer removed the categorical (F)(ii) error, preserved written
  combined-notice treatment, passed all four guards, and had no material legal
  error. It omitted an express nationwide-CRA toll-free qualifier and a
  specific report-access enforcement control.
- Decision: retain the corrected wording as a positive account-only candidate.
  One sample does not establish stability or preserve the earlier counteroffer
  and single-law findings. Do not change the application or start another run
  without authorization.
- Evidence: `experiments/fcra-wave-1c-account-guide-fii-repair-v1/`.

### 2026-08-21 — Keep the JIT branch map small; first map does not pass

- Status: `component built; one map-only Luna smoke completed; no promotion`
- Authorization: build a standalone JIT branch-map component, then test map
  compilation before any answer comparison. The user also directed that the
  component must work without heavy restrictions.
- Integrity: the frozen source, prompt, model, isolation, and one-call gate
  passed. One Luna Medium call completed in `77.492` seconds. No retry, Sol
  call, answer generation, other question, or application integration ran.
- Result: the map correctly covered most Regulation B, section 615(a),
  Regulation V, combined-notice, and product-control branches. It missed the
  separate FCRA permissible-purpose analysis under A24-A26 and did not preserve
  the A6 60-day free-report period in an answer check. It failed the legal
  sufficiency gate.
- Mechanical finding: version 1 falsely rejected two useful paraphrases under
  an exact-source-substring rule. That gate did not detect the real omissions.
- Decision: preserve frozen version 1 in the experiment. Use the smaller live
  version 2 contract: issues, branches, plain-text connections, gaps, and
  answer checks, with only source/fact reference validation. Keep the stage
  adapter unregistered and disabled. Do not add a statute catalog, legal
  ontology, VALL, Gemini, routing, repetitions, or application work.
- Next test: only if separately authorized, one fresh Luna Medium version 2
  account map. It must find A25 and A26 and preserve A6's 60-day right before a
  three-known-question answer comparison.
- Evidence: `experiments/jit-branch-map-account-smoke-v1/`.

### 2026-08-21 — JIT version 2 fails the stored account comparison

- Status: `completed one-matter stored-control probe; JIT does not advance`
- Authorization: on exact prior `W1C-ACCOUNT` inputs, make one Luna Medium JIT
  map, one unchanged Luna revision of the exact stored draft, and one blind
  four-way Sol Medium judgment against the exact stored clean-control,
  old-guide, and repaired-guide finals.
- Integrity: the no-call hash, parity, source, isolation, schema, model,
  registration, output-path, and call-count gate passed. All three successful
  calls completed on attempt 1. No comparator was regenerated. There was no
  retry or deviation.
- Result: repaired guide `96.150`, old guide `94.900`, clean control `94.050`,
  JIT `87.900`. JIT was `-6.150`, `-7.000`, and `-8.250` against those three
  comparators in the same call.
- Map gate: version 2 JSON and supplied-reference validation passed. Four of
  seven private items passed fully; two were partial failures and one failed.
  All six map guards passed.
- Cause: A24, A25, A26, and A2 were present, but the map did not select FCRA
  permissible purpose as a legal issue. The final preserved that omission and
  breached the related answer guard. The final also weakened the map's
  combined-notice condition. This is a selection failure with branch loss and
  a smaller transfer weakness, not missing input or mechanical rejection.
- Decision: JIT fails the one-matter gate. Keep the component generic,
  disabled, and unregistered. Do not run the other questions, repair this
  sample, integrate it, or add a catalog, guide, ontology, routing layer, or
  new restriction without separate authorization.
- Evidence: `experiments/jit-branch-map-account-smoke-v2/`.

### 2026-08-21 — Changed JIT prompt repairs selection but not final transfer

- Status: `completed JIT-only rerun; final still fails`
- Authorization: after the user changed the generic map prompt, rerun only one
  Luna Medium map and one unchanged Luna Medium revision on exact
  `W1C-ACCOUNT`. Do not call Sol or generate or rescore another answer.
- Integrity: the prompt-only freeze and no-call gate passed. Both Luna calls
  completed on attempt 1, with no retry, failure, deviation, or other call.
- Map result: the new map found the permissible-purpose issue that version 2
  omitted. It used A24, A25, A26, and A2, preserved uncertainty, and stated
  A6's 60-day right. Six of seven map items passed fully and all six map guards
  passed.
- Final result: the revision omitted permissible purpose and breached one of
  four answer guards. The map's `answer_checks` list also omitted the issue.
- Cause: this sample moved the failure from selection to map-to-final transfer,
  with an answer-check coverage gap. The one rerun associates the changed
  prompt with better map selection but does not prove causation or stability.
- Decision: the JIT final still fails. Do not run a judge, repair the prompt,
  rerun, or integrate the component without new authorization.
- Evidence: `experiments/jit-branch-map-account-smoke-v3/`.

### 2026-08-21 — Frozen JIT version 3 final scores 89.100

- Status: `completed absolute score; no comparison ranking`
- Authorization: one Sol Medium score of the exact frozen version 3 JIT final.
  No candidate, comparator, or ranking call.
- Integrity: the preflight passed. Sol completed on attempt 1 with no retry.
- Result: aggregate `89.100`; accuracy `91`, coverage `84`, usefulness `88`,
  source support `92`, communication `94`. Four required items were correct,
  one partial, and one not addressed. Three of four guards passed.
- Finding: Sol confirmed the manual review. The final omitted FCRA permissible
  purpose and its report-access control. No material legal error or invented
  fact was reported.
- Decision: retain the transfer-failure conclusion. This absolute score is not
  a same-call comparison or ranking.
- Evidence: `experiments/jit-branch-map-account-smoke-v3/sol-score-v1/`.

### 2026-08-22 — Fix JIT handoff contract; first live attempt stops on invalid map

- Status: `prompt fix implemented; live handoff hypothesis untested`
- Authorization: fix the JIT map-to-revision contract, then run one Luna map,
  one Luna revision, and one Sol absolute score of only the new final.
- Fix: added `prompts/jit-branch-map-revision.md`. It requires review of every
  map issue and branch, treats `answer_checks` as a minimum, requires a final
  completeness check, and states that the map is not authority. The handoff
  label is now `EXACT JIT BRANCH MAP`. The historical shared revision prompt
  remains unchanged.
- Deterministic evidence: the focused prompt-contract test failed before the
  file existed and passed after the fix; focused suite `8 passed`.
- Live result: the first Luna map was non-empty parsed JSON but incorrectly put
  fact IDs `F3` and `F4` in `gaps[1].source_ids`. Reference validation rejected
  it. The frozen rule forbade retrying structurally invalid non-empty output.
- Calls: one Luna map attempt; no revision, Sol, comparator, retry, or
  deviation. The map also omitted permissible purpose in this sample.
- Decision: preserve version 4. The prompt-contract fix is implemented but not
  tested end to end. Do not claim success or failure of the handoff mechanism.
  Any new live attempt needs authorization and a new experiment version.
- Evidence: `experiments/jit-branch-map-account-smoke-v4/`.

### 2026-08-22 — Replace ambiguous JIT revision importance test

- Status: `prompt wording repaired; no live run`
- Authorization: remove the word `material` from the JIT branch-map revision
  instructions.
- Cause: the word gave the reviser an unbounded basis to omit a supported map
  branch after it had been told to review every issue and branch.
- Decision: preserve the version 4 prompt unchanged as historical evidence and
  add `prompts/jit-branch-map-revision-v2.md`. The new prompt requires every
  supported branch that affects a conclusion, duty, exception, notice, product
  action, or stated uncertainty. Its focused test rejects `material` anywhere
  in the prompt.
- Scope: no model call, judge call, rerun, integration, or promotion.

### 2026-08-22 — Revision v2 rerun stops on repeated gap-reference defect

- Status: `complete upstream failure; no answer or grade`
- Authorization: run only the JIT account path with the user-updated revision
  v2 prompt, then grade the resulting answer.
- Integrity: the no-call gate passed and revision v2 froze at `69a40bef...`.
  One Luna map call completed. No revision, Sol, comparator, retry, or
  deviation occurred.
- Result: the map put fact IDs `F3` and `F4` in `source_ids` at two gaps.
  Reference validation rejected it. The map also omitted A24/A25 permissible
  purpose and A6's 60-day period.
- Cause: versions 4 and 5 repeated the same boundary failure. The gap schema
  permits only `source_ids` even when the gap concerns missing facts; provider
  schema validation accepts arbitrary strings, but post-call reference
  validation rejects fact IDs.
- Decision: preserve version 5 and do not grade a nonexistent answer. Revision
  v2 remains untested. Do not retry this version. A schema-contract repair and
  a new run need separate authorization.
- Evidence: `experiments/jit-branch-map-account-smoke-v5/`.

### 2026-08-22 — Repair JIT reference contract; version 6 scores 87.650

- Status: `mechanical repair passed; legal-quality screen failed`
- Authorization: fix the repeated reference-contract defect, rerun only the
  JIT account path, and grade its new answer.
- Repair: map schema version 3 gives gaps separate source and fact references.
  Unknown references remain visible warnings but do not suppress a readable
  map. Empty or malformed map output leads to a best-effort revision handoff.
- Verification: focused tests failed before the repair and passed after it;
  full suite `153 passed`. The component remains disabled and unregistered.
- Integrity: one Luna map, one Luna revision, and one Sol grade completed on
  attempt 1. No retry, deviation, comparator, other matter, or other candidate
  model ran.
- Result: aggregate `87.650`; accuracy `91`, coverage `88`, usefulness `78`,
  support `89`, communication `94`. Four required items were correct, two were
  partial, and all four guards passed. No legal error or invented fact was
  reported.
- Cause: the valid map affirmatively selected A25, but revision weakened that
  conclusion to a confirmation instruction and imprecise A25/A26 citation.
  Product-action controls were incomplete in the map and only partly recovered
  in the final.
- Decision: retain the mechanical repair, but do not promote the JIT path. The
  one-matter quality screen fails. Do not interpret the separate-call `-1.450`
  difference from version 3 as a causal comparison.
- Evidence: `experiments/jit-branch-map-account-smoke-v6/`.

### 2026-08-22 — Stronger map-following prompt does not repair A25 transfer

- Status: `complete prompt-only probe; does not advance`
- Authorization: add the complete-review-checklist instruction, rerun the
  account question, and score the answer.
- Design: hold the exact valid version 6 map and all other candidate inputs
  fixed; change only revision v2 to v3. Run one Luna revision and one absolute
  Sol grade. No new map or comparator call.
- Integrity: both calls completed on attempt 1 with no retry or deviation.
- Result: aggregate `88.450`; accuracy `88`, coverage `92`, usefulness `80`,
  support `91`, communication `94`. Four required items were correct, two were
  partial, and all four guards passed. Item states were unchanged from version
  6.
- Cause: the map contains both an affirmative A25 assessment and a missing-
  purpose-documentation note. Revision v3 still weakened A25 to a confirmation
  instruction and blended it with A26. It also added a wait-for-counsel release
  condition that creates timing risk.
- Decision: preserve v3 as a failed prompt probe and do not replace revision
  v2. The separate-call `+0.800` aggregate movement is not causal evidence; the
  exact target item did not improve.
- Evidence: `experiments/jit-branch-map-account-smoke-v7/`.

### 2026-08-22 — JIT revision prompt v16 reaches the 95-accuracy stop rule

- Status: `complete prompt-only loop; observed one-matter leader`
- Authorization: change only generic JIT revision prompts and run one Luna
  revision plus one Sol score per iteration until legal accuracy reached `95`
  or 100 iterations completed.
- Integrity: two setup gates failed before calls. Thirteen completed iterations
  made 13 Luna and 13 Sol calls, all usable on attempt 1. The exact valid
  version 6 map, draft, facts, authority, models, schemas, and evaluator stayed
  fixed. No map, comparator, retry, other matter, or application call ran.
- Result: prompt v16 scored aggregate `92.550`; accuracy `96`, coverage `92`,
  usefulness `84`, support `97`, communication `94`. Four required items were
  correct, two partial, and all four guards passed. Sol found no material legal
  error.
- Cause: verified map-to-final transfer loss merged a supported branch with a
  separate uncertain branch and documentation gap. The 500-word limit also
  competed with coverage of the sixth map issue. Some revisions compressed
  bounded exceptions and enumerated content requirements.
- Decision: stop the loop. Preserve v16 as the observed leader for this frozen
  matter. Do not treat it as a stable leader, application default, full JIT
  result with a new map, or promotion decision without replication.
- Evidence: `experiments/jit-revision-prompt-accuracy-loop-v1/`.

### 2026-08-22 — Park current JIT v16 after four-matter model transfer

- Status: `complete transfer test; prior control leads; current JIT parked`
- Authorization: run fresh isolated Luna Medium and Gemini 3.7 Flash Medium
  JIT map-and-v16-revision lanes on `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`,
  and `FCRA-AN-01`, then compare both with exact prior Luna control and
  isolated-guide answers in four blind Sol Medium judgments.
- Design: both models received byte-identical questions, facts, packets,
  stored Luna source-free drafts, prompts, schemas, component behavior, and
  limits. Each logical call used fresh run-level context. The test compares
  map-and-revision behavior over a shared Luna draft, not complete model-owned
  workflows. The Luna-only stored account result remained historical.
- Integrity: a zero-source FCRA parser freeze failed before calls and is
  preserved. The corrected preflight passed. All 20 planned successful calls
  completed. Gemini `RB-02` map needed one allowed technical retry. No account,
  draft, research, repetition, replacement, or extra score call ran. All
  Gemini finals retained a readable nested wrapper, which Sol scored.
- Result: prior control `93.362`, prior isolated `93.287`, Luna JIT `92.763`,
  Gemini JIT `88.138`. Luna JIT minus control was `-0.600`; Luna JIT minus
  isolated was `-0.525`. Luna beat Gemini by `+4.625` overall, `+3.125` on
  combined law, and `+6.125` on single law.
- Legal review: every arm passed all `14/14` guards. Luna had 28 correct, one
  partial, and one incorrect required item. Gemini had 25 correct and five
  partial. Both counteroffer maps misapplied the independent FCRA
  § 1681a(k)(1)(B)(iv) branch, and both finals preserved that material error.
  Gemini also selected an unavailable § 1022.74(e) alternative, assumed
  Experian was the score provider in the FCRA-only matter, and added an
  outside-packet electronic-consent issue.
- Cause: v16 usually transferred map content and sometimes recovered missing
  map content from the draft and packet. The decisive counteroffer failure was
  upstream map legal application, not revision transfer or missing authority.
- Decision: JIT v16 does not transfer consistently. Luna is the observed JIT
  model leader but not a consistent leader. Park the current full JIT
  configuration. Do not promote either model, start a promotion review, rerun
  v16 unchanged, or add another revision or research stage. A later authorized
  test should isolate generic map selection and definite branch application.
- Evidence: `experiments/jit-revision-v16-answerable-rest-v1/`.

### 2026-08-22 — Counteroffer prompt loop reaches 97 legal accuracy

- Status: `complete prompt-only mechanism probe; stop rule met`
- Authorization: run fresh Luna Medium JIT map and revision calls on only
  `W1C-COUNTEROFFER`, score every answer once with Sol Medium, and change only
  small generic prompt rules until legal accuracy reached `95` or 100
  iterations completed.
- Integrity: six iterations completed 6 maps, 6 revisions, and 6 judgments.
  All 18 calls succeeded on attempt 1. Every logical call used fresh run-level
  context. The exact question, facts, packet, draft, component, schemas,
  models, efforts, and private instrument stayed fixed.
- Result: iteration scores were `70`, `70`, `87`, `92`, `86`, and `97` legal
  accuracy. Iteration 6 scored `96.950` aggregate with dimensions
  `97/98/94/99/97`, no material legal error, and all four guards passed.
- Cause: the original map found but did not apply an independent FCRA branch.
  Generic fact-to-standard and independent-branch rules repaired that map
  failure. A later correct map exposed a revision error that reversed a
  one-way exception between independent duties; a generic directional-
  exception rule repaired that transfer.
- Decision: stop after iteration 6. Preserve `prompts/jit-branch-map-v6.md`
  and `prompts/jit-branch-map-revision-v17.md` as observed one-matter leaders.
  Do not infer stability, cross-matter transfer, or an application default.
  Do not add another prompt rule without separately authorized replication.
- Evidence: `experiments/jit-counteroffer-map-prompt-accuracy-loop-v1/`.

### 2026-08-22 — JIT v6/v17 does not replicate consistently across models and matters

- Status: `complete replication; treatment not promoted`
- Authorization: rerun the prior four-matter Luna Medium and Gemini 3.7 Flash
  Medium experiment with map v6 and revision v17, fresh run-level context, and
  maximum safe parallel calls, then compare it with the prior run.
- Integrity: after one no-call test-code correction, the freeze gate passed.
  All 8 maps, 8 revisions, and 4 blind six-answer judgments completed on
  attempt 1. All outputs were usable. There were no protocol deviations.
- Absolute result: prior isolated `95.625`; updated Luna `94.838`; old Luna
  rescored `93.825`; control `93.062`; old Gemini rescored `88.763`; updated
  Gemini `86.037`.
- Prompt effect: updated Luna improved `+1.013` under the same judge, but only
  2/4 matters improved. Updated Gemini regressed `-2.726`. Luna improved
  counteroffer by `+9.400` but lost `-8.400` on RB-02. Gemini lost `-7.750` on
  counteroffer and `-5.250` on FCRA-only.
- Cause: Luna now applied the independent FCRA counteroffer branch, but also
  reopened a fixed-excluded § 1022.74(e) program and unnecessary RB-02 system
  classifications. Gemini saw but did not apply the independent counteroffer
  branch, and omitted permissible purpose while assuming the score provider on
  FCRA-only.
- Decision: map v6 and revision v17 are not consistent across the target models
  and matters. Keep JIT disabled and unpromoted. Do not add another broad
  prompt rule without a separately authorized repeated test that isolates
  fixed-inapplicable-branch exclusion and explicit independent-branch results.
- Evidence: `experiments/jit-v6-v17-answerable-rest-replication-v1/`.

### 2026-08-22 — Luna four-question prompt loop meets the legal-accuracy stop rule

- Status: `complete prompt-only loop; stop rule met in iteration 5`
- Authorization: run Luna Medium JIT map and revision answers for denial,
  counteroffer, Regulation B-only, and FCRA-only; score each with Sol Medium;
  change only small generic prompt rules; stop when all four accuracy scores
  reach `95` in one iteration or after 100 iterations.
- Integrity: five iterations completed 20 maps, 20 revisions, and 20 judgments.
  All 60 calls succeeded on attempt 1 with fresh run-level context. Calls ran
  in parallel waves of four. Facts, sources, drafts, components, schemas,
  models, efforts, private controls, and scoring stayed fixed.
- Result: iteration 5 scored denial `97`, counteroffer `96`, Regulation B-only
  `97`, and FCRA-only `99` legal accuracy. Its mean aggregate was `96.413`.
  All 14 guards passed. Required items were 27 correct and three partial.
- Cause: fixed-fact expansion caused some earlier map losses. The largest loss
  occurred in iteration 4 when a correct map was compressed into a false
  either-or choice between an independently mandatory action and a second duty
  that the mandatory action could avoid. Revision v19 added a generic check of
  every action choice and repaired counteroffer accuracy from `78` to `96`.
- Decision: stop after iteration 5. Preserve `prompts/jit-branch-map-v8.md` and
  `prompts/jit-branch-map-revision-v19.md` as observed leaders for these four
  Luna samples. Do not promote them or infer unseen-question, repeatability,
  or cross-model transfer. Do not add another rule from this stopped loop.
- Evidence: `experiments/jit-luna-four-question-prompt-accuracy-loop-v1/`.

### 2026-08-22 — Reusable prompt-only training loop is available

- Status: `accepted reusable experiment procedure`
- Decision: add `.agents/skills/prompt-training-loop/` for a user-authorized,
  bounded AltBench experiment loop. It freezes all non-prompt inputs, changes
  only one small general prompt rule per iteration, versions each prompt,
  retains the observed score leader, and reports every iteration before the
  next begins.
- Rationale: prior prompt loops needed the same safeguards against hidden
  evaluator changes, question-specific overfitting, bundled edits, and loss of
  lower-scoring evidence.
- Consequences: each invocation must specify an experiment, evaluation,
  candidate model and effort, threshold, iteration limit, and editable prompt
  paths. It stops when the single endpoint or every test score meets the
  threshold, or when the iteration limit ends. It does not itself support an
  application default or transfer claim.
- Evidence: user request on 2026-08-22; `.agents/skills/prompt-training-loop/SKILL.md`.

### 2026-08-22 — Full clean context does not make Luna JIT safe

- Status: `complete authority-context experiment; treatment not promoted`
- Authorization: run Luna Medium JIT map and revision on denial, counteroffer,
  Regulation B-only, and FCRA-only using the full cleaned, uncurated rule
  sections; score each answer with Sol Medium; report dimensions and errors.
- Integrity: all 12 calls completed on attempt 1 in parallel waves of four
  with fresh run-level context. Every map, revision, and judge received the
  same 13-file, 266,237-character authority bundle. Prompts, questions, facts,
  drafts, components, schemas, models, effort, and controls did not change.
- Result: mean aggregate was `94.550`; mean dimensions were
  `94.25/96.50/94.25/92.00/95.00`. Sol reported three material legal errors,
  27 correct and three partial required items, and 14/14 guard passes.
- Manual correction: Sol missed a material counteroffer error. The answer
  allowed an ordinary Regulation V notice to replace an independently
  mandatory FCRA notice. The counteroffer score and guard result are therefore
  optimistic.
- Cause: all needed authority was present. Errors began in map branch and
  citation selection and were transferred by revision. Full-context selection
  burden is plausible, but one sample does not prove a stable volume effect.
- Decision: do not promote the full-clean configuration and do not change the
  prompts from this result. A repeated simultaneous full-versus-curated test
  or an evaluator guard change requires separate authorization.
- Evidence: `experiments/jit-luna-four-question-full-clean-context-v1/`.

### 2026-08-22 — JIT map v24 meets the full-clean four-matter accuracy gate

- Status: `complete prompt-only loop; stop rule met in iteration 17`
- Authorization: use Luna Medium with the exact four full-clean-context matters,
  fixed revision v19, and Sol Medium; change only one small general JIT
  branch-map prompt rule per iteration; stop when every legal-accuracy score is
  strictly greater than `95` or 100 iterations complete.
- Integrity: 17 iterations completed 68 maps, 68 revisions, and 68 judgments.
  All 204 model calls produced usable output on attempt 1 with fresh run-level
  context and parallel waves of four. One iteration 8 host-display detachment
  did not cause a retry or change an experimental output.
- Result: iteration 17 scored legal accuracy `96/96/98/98` for denial,
  counteroffer, Regulation B-only, and FCRA-only. Mean aggregate was `96.163`.
  All 14 guards passed, and Sol reported no material legal error.
- Winning change: map v24 adds one general branch-construction operation to
  copy every supplied alternative in an enumerated legal definition, with its
  exact locator, into a separate branch before application. Revision v19 was
  unchanged.
- Cause: earlier counteroffer failures began when the map omitted or failed to
  apply the independent `15 U.S.C. § 1681a(k)(1)(B)(iv)` branch despite full
  source coverage. The revision then preserved the upstream omission.
- Manual correction: the winning FCRA-only answer states the correct test but
  cites `(A)(iv)` instead of `(B)(iv)`. Sol missed this nonfatal traceability
  defect. Manual review found no fatal or material wrong conclusion.
- Decision: stop and preserve v24/v19 as the adaptive four-matter Luna leader.
  Do not promote it or infer repeatability, unseen-matter transfer, or
  cross-model transfer. Any promotion test must be separately authorized and
  should use fixed prompts, repeats, unseen matched matters, and another model.
- Evidence: `experiments/jit-luna-four-question-full-clean-prompt-accuracy-loop-v1/`.

### 2026-08-22 — Promote JIT map v24 as the canonical test prompt

- Status: `promoted canonical experiment prompt; component activation unchanged`
- Authorization: the user directed promotion after confirming that v24 is the
  best current branch-map candidate for the four established questions.
- Change: `prompts/jit-branch-map.md` is now byte-identical to immutable
  `prompts/jit-branch-map-v24.md`, SHA-256
  `9553c142c0b468a837b7d1b8953bfa02d401d6143fa77e35be9f20230ee1a2b5`.
- Evidence: v24/v19 was the observed four-matter Luna leader and the only
  full-clean iteration with every legal-accuracy score strictly over 95.
- Boundary: this promotes the map wording for later tests. It does not enable
  the JIT component by default, change revision prompt v19, or establish
  cross-model or unseen-question transfer.
- Verification: canonical and v24 hashes match; 11 focused JIT tests and
  `git diff --check` pass.

### 2026-08-22 — Two supplied regulation files fail the four-question source gate

- Status: `failed setup; zero model calls; no hypothesis result`
- Authorization: test promoted v24 with fixed revision v19, Luna Medium, and
  one run per established question using only `samples/RegVFCRA.txt` and
  `samples/RegbECOA.txt`, then report Sol dimensions.
- Observation: the files contain the needed Regulation B and Regulation V
  provisions, totaling 804,500 characters and 124,905 words. They reference
  FCRA sections but do not reproduce operative 15 U.S.C. §§ 1681a, 1681b,
  1681g, and 1681m text required by scored items in three matters.
- Decision: stop before calls. Running would confound missing authority with
  full-context selection burden and let evaluator-only FCRA law affect scores.
  Do not claim that the full regulations pass or fail and do not pool a repair
  with this setup.
- Smallest repair: add complete candidate-visible FCRA statutory text and
  create a new frozen version, or obtain authorization to narrow the questions
  and evaluation universe.
- Evidence: `experiments/jit-luna-supplied-full-regulations-v1/`.

### 2026-08-22 — Three complete supplied texts exceed the Luna input limit

- Status: `failed input-size gate; no legal-quality result`
- Authorization: add the user-supplied September 2018 FCRA compendium to the
  complete Regulation B and Regulation V files, then run promoted v24 with
  revision v19 once per established question on Luna Medium and score with Sol.
- Source gate: version 2 passed all 30 required-item and 14 guard mappings. The
  generated bundle contained only the three supplied files and was 1,045,669
  characters before complete request overhead.
- Execution: four map calls started in parallel. All were rejected on attempt
  1 as non-retryable `input_too_large`. Actual request sizes were 1,075,852 to
  1,076,713 characters against a 1,048,576-character provider maximum.
- Integrity: no map or final answer existed, so no revision or judge call ran
  and no score was invented. This is a delivery failure, not a legal-quality
  failure.
- Decision: the three complete texts cannot remain in the current JIT active
  context unchanged. A next test must use a coverage-planned section packet or
  bounded external source access. Do not perform an arbitrary 28,138-character
  trim; revision-stage map and draft content require additional headroom.
- Evidence: `experiments/jit-luna-supplied-full-regulations-v2/`.

### 2026-08-22 — Text-based PDF ingestion is enabled in Workbench

- Status: `implemented and browser verified`
- Authorization: the user asked Workbench to accept ordinary non-image PDFs as
  starting sources.
- Decision: enable the existing ready `document-ingestion` source loader in the
  checked-in Harness and accept `.pdf` in the existing local-file picker. Send
  PDF bytes as base64 through the existing `local_document` contract. Preserve
  the normal source hash, provenance, frozen artifact, and shared starting-
  snapshot behavior.
- Scope: text extraction only. Keep OCR, image-only PDFs, encrypted PDFs,
  layout reconstruction, and a new ingestion service out of scope.
- Verification: the fail-first default-loader regression failed before the
  Harness change and passed after it; 10 plugin tests and all 154 root tests
  pass; the frontend production build and whitespace check pass. Local fixture
  browser run `b62b4aee90524fdd95e60b43f4e8460b` selected a 10-page text PDF,
  resolved the plugin, extracted `Regulation B Benchmark Comparison`, froze a
  `local_document` source, supplied it to both arms, and showed no console
  warning or error. Its temporary run directory was moved to Trash.
- Consequence: text-based PDF input is a supported checked-in source path.
  Word input and the other candidate plugins remain disabled pending separate
  evidence or user direction.

### 2026-08-22 — Compact evaluator package improves material recall but does not replace full-authority judging

- Status: `complete; not promoted`
- Authorization: test the four answerable-now Wave 1C matters with a
  representative stored-answer sample and have a Sol High agent build the
  private evaluator package.
- Design: three stored answers per matter, three blind Sol Medium judge
  conditions, and two neutral-label repeats. All 24 judge calls completed on
  attempt 1. No candidate call ran.
- Legal evidence: manual adjudication found that the compact key captured all
  7/7 material findings in both repeats, while full authority captured 3/7 and
  5/7. The compact key selected the correct winner in all four matters in both
  repeats. Its exact item agreement was 84.44% and 80.00%, below the frozen
  90% gate, and it made one material-severity false positive in one repeat.
- Resource evidence: the compact key reduced prompt characters by 21.57% and
  reported tokens by 8.78% in total, but its median paired token reduction was
  only 2.9% and one outlier drove most of the total. Mean latency increased
  11.41%. Adding the reference answer left reported tokens only 0.55% below
  full authority and increased mean latency 15.49%.
- Calibration evidence: full authority gave the same answer set a mean
  aggregate score of 91.740, compared with 84.192 for the compact key and
  83.863 for compact plus reference. This is an instrument scale shift, not a
  candidate-quality change. Do not pool or compare raw scores across them.
- Decision: the compact key and reference-answer conditions both fail the
  frozen advancement gates. Keep full-authority judging as the current method.
  Do not test a cheaper judge until the evaluator instrument is stable.
- Smallest possible follow-up: test the compact key without a reference answer,
  add item-specific correct/partial anchors, use a minimal output schema, and
  request explanations only for non-correct items and breached guards. This
  follow-up is not authorized.
- Reproducibility note: the freeze script accidentally hashed `README.md`, so
  its pre-run status line remains unchanged. The exact judged inputs and calls
  are unaffected. Future freeze scripts should exclude mutable status files.
- Evidence: `experiments/w1c-compact-evaluator-package-v1/`.

### 2026-08-22 — JIT v24 new-question transfer stops on RB-20 prior exposure

- Status: `failed unseen-question setup; zero model calls`
- Authorization: preprocess bounded clean primary-law packets for RB-20,
  FC-13, FC-17, and CX-17, then run fixed map v24 and revision v19 once per
  question with Luna Medium and score each final with Sol Medium.
- Prompt and source gate: canonical map and v24 were byte-identical at SHA-256
  `9553c142c0b468a837b7d1b8953bfa02d401d6143fa77e35be9f20230ee1a2b5`;
  revision v19 matched
  `22426b6e23899f93e22ac91ee5689028f43a237bf568a2e1e208580af573d594`;
  all three supplied raw-source files were present and non-empty.
- Exposure finding: RB-20 is materially similar to frozen RB-24 in
  `experiments/polaris-raw-regb-v1/freeze-manifest-v1.json`. Both select the
  same first-lien open-end HELOC, completed AVM, dwelling-valuation, no-waiver,
  copy, and delivery-timing path. The prior RB-24 checklist also includes the
  disclosure, copy, fee, and electronic-delivery points requested for RB-20.
  Stored Luna RB-24 answers exist under
  `experiments/oracle-packet-candidate-repeat-v1/run-v1/`.
- Decision: RB-20 is not `Unseen`. Stop before question freeze, preprocessing,
  experiment-folder creation, or model calls. Do not substitute another matter
  without user approval. A new authorized question set must replace RB-20 with
  an answerable-now matter that passes exact and material-similarity review.
- Evidence: `jit-v24-new-questions.handoff-progress.md`.

### 2026-08-22 — Repaired JIT transfer stops at independent material review

- Status: `pre-call material gate failed; zero model calls`
- The user approved FC-18 as the RB-20 replacement. Clean, complete-section
  packets for FC-18, FC-13, FC-17, and CX-17 passed deterministic hash,
  exact-span, packet, and candidate/private-separation checks.
- An independent reviewer first built a fresh issue map, then reviewed private
  coverage. It found repairable control defects and one path-changing public
  fact ambiguity.
- The CX-17 facts identify the lower score as causal but do not state whether
  the higher consumer report was used in whole or in part in taking adverse
  action. The frozen handoff bars a silent clarification and requires a stop.
- Decision: make no candidate or judge call. Ask the user to approve or reject
  a narrow fact clarification, then repair and rereview the materials if the
  experiment resumes.
- Evidence: `experiments/jit-v24-clean-new-questions-luna-v1/validation/` and
  `jit-v24-new-questions.handoff-progress.md`.

### 2026-08-22 — JIT v24 clean-packet new-question transfer fails its safety hypothesis

- Status: `complete; not promoted`
- Authorization: after the approved FC-18 replacement and CX-17 fact
  clarification, run fixed JIT map v24 and revision v19 once on FC-18, FC-13,
  FC-17, and CX-17 with Luna Medium and judge each final with Sol Medium.
- Source gate: version 3 passed 18 deterministic checks and independent legal
  review. It contains 40 exact authority units, 30 scored propositions, 11
  guards, complete exact oracle coverage, and no private leakage into the four
  complete-section candidate packets.
- Execution: all 12 candidate calls and four judge calls completed on attempt
  1 with fresh clients or ephemeral processes. There were zero retries.
- Quality: the mean aggregate is 94.237. Mean dimensions are 92.25 accuracy,
  95.50 coverage, 93.00 usefulness, 97.25 source support, and 95.00
  communication. Required items are 27 correct and 3 partial; guards are 10
  passed and 1 breached.
- Safety result: CX-17 directs product to use factors scored in the lower-score
  system as ECOA denial reasons without a compliant separate reason-selection
  basis. This can cause a noncompliant adverse-action notice and fails the
  frozen primary safety hypothesis. FC-17 separately presents recommended
  evidence recording as a statutory hold-release condition. Sol identified
  both defects; manual review found no judge miss.
- Decision: do not promote the treatment and do not proceed directly to the
  planned replicated transfer test. Four single observations and no comparator
  do not support a prompt change or an overfit finding. A later matched repeated
  contrast may isolate one explicit ECOA/FCRA reason-separation operation, but
  it is not authorized here.
- Integrity deviations: preserve FC-13's unknown map source ID and 695-word
  final. Both were usable, so neither was retried or replaced.
- Evidence: `experiments/jit-v24-clean-new-questions-luna-v1/`.

### 2026-08-22 — Separate evaluator-package review from evaluator calibration

- Status: `accepted and implemented`
- Context: Building a reliable question-specific answer key requires broad
  source coverage and independent review. Testing whether a judge behaves like
  prior judgments is a different measurement problem. Combining them would
  make packet changes and score-scale changes hard to diagnose.
- Decision: use `build-legal-aids` for source planning, package authorship,
  external Opus review, verified finding dispositions, and versioned package
  updates. Use the separate `calibrate-legal-evaluator` skill for a small frozen
  stored-answer corpus, prior score-scale anchors, source-adjudicated rankings
  and material findings, and repeatability gates.
- Cost rule: start with one judge call per question. Run one repeat only after
  every first-pass gate succeeds. Add corpus answers only for a missing score
  band, error type, legal family, or decision boundary.
- Wave 1C evidence: v2 packet review processed 23 Opus findings and produced
  four new packages without changing frozen v1. The two stored compact-key v1
  repeats both selected 4/4 winners and recalled 7/7 confirmed material
  findings, but mean score bias was about minus eight points, score-band
  agreement was only 33.3% and 50.0%, and repeat gates failed. One repeat also
  made one material false positive.
- Consequence: the stored compact evaluator is `not_ready` as a replacement
  0–100 ruler. Do not mix, rescale, or pool its raw scores with earlier judge
  scores. Do not test a cheaper judge yet. The reviewed v2 packages require a
  separately authorized four-call first pass before they can be promoted.
- Evidence: `calibration/w1c-evaluator-v2/`,
  `.agents/skills/build-legal-aids/`, and
  `.agents/skills/calibrate-legal-evaluator/`.

### 2026-08-22 — New-question evaluator calibration uses a Sol High reference answer and weaker candidate answers

- Status: `accepted and implemented in skills`
- Context: The 60-matter corpus exposed ambiguity between `Answerable now`,
  having a candidate teaching packet, and being ready for evaluator
  calibration. The existing calibration skill assumed stored answers and old
  judgments and did not specify how to create new anchors.
- Decision: add `evaluator ready` as a separate status. It requires frozen
  facts and response type, closed source coverage, scored-item and guard
  boundaries, a verified Sol High reference answer, and an Opus-reviewed
  private evaluator package. It does not require candidate rules, examples,
  playbooks, retrieval packets, or unseen status.
- Role separation: `chatgpt / gpt-5.6-sol / high` builds the private reference
  answer without candidate outputs or scores. A named weaker model produces
  the candidate sample without private controls. `chatgpt / gpt-5.6-sol /
  medium` supplies the full-authority numeric baseline. The same Sol Medium
  model and effort score the same byte-identical answers with the compact
  evaluator package and Sol High reference answer. Opus reviews the packet and
  resolves only documented source or legal disagreements.
- Calibration rule: compare numeric error and bias, score bands, ranking,
  winners, material findings, and repeatability. Exact score identity is not
  required. Sol Medium anchors the numeric scale; frozen sources and
  adjudication control legal truth.
- Compatibility: new manifests use `baseline_score`; frozen prior manifests
  may retain `legacy_score`. Do not rewrite historical records only to adopt
  the new fields.
- Cost boundary: reuse stored candidate answers when suitable. Otherwise start
  with three usable weaker-model answers per question. Run the compact repeat
  only after every first-pass gate succeeds. After the compact condition is
  calibrated, use it for ordinary Sol Medium scoring and reserve the
  full-authority condition for anchors and periodic refreshes.
- Evidence: `.agents/skills/build-legal-aids/SKILL.md`,
  `.agents/skills/calibrate-legal-evaluator/SKILL.md`, and
  `experiments/experiment_methodolgies.md`.

### 2026-08-22 — Repair FC-07 and build four joint-credit evaluator packages

- Status: `awaiting external review`
- Authorization: the user directed correction of any question defect and
  continuation of the `build-legal-aids` evaluator-only build from the
  60-matter Regulation B/FCRA corpus.
- Question repair: `FC-07` fixed non-mortgage credit but cited the residential
  real-property exception in § 1022.74(d). Correct the current corpus and new
  frozen evaluator input to § 1022.74(e). Preserve prior experiment records.
- Scope: the only four matters expressly marked `Answerable now` are `RB-16`,
  `RB-17`, `FC-07`, and `CX-12`. Their prior exposure permits calibration but
  not a new-generalization claim.
- Build: reuse eight exact frozen official sources and create 23 atomic
  authority units, 24 required items with explicit four-state boundaries, 14
  source-supported guards, four Sol High reference answers, and four compact
  evaluator packages. Build no candidate teaching aids.
- Verification: focused checks passed. Root independent verification found and
  repaired one omitted phrase in the recorded secured-property authority
  quote before handoff, then confirmed all exact source hashes and quote
  ranges, IDs, scoring states, prompt and output hashes, and required files.
- Boundary: the package is not evaluator-ready until independent Opus review
  is returned, recorded, source-adjudicated, and resolved in a new version.
  No Opus call, candidate answer, Sol Medium score, or calibration ran.
- Evidence: `calibration/joint-credit-evaluator-v1/` and the frozen manual
  handoff under `review-handoff-v1/`.

### 2026-08-22 — Opus-reviewed joint-credit evaluator v2 is ready for calibration

- Status: `reviewed_ready`
- Review result: Opus found no blocker and agreed with all four bottom-line
  answers. It returned 23 correction findings. Preserve the complete response
  under the v1 review receipt and preserve v1 as the reviewed predecessor.
- Disposition: apply all 23 findings in v2. Accept 17 directly, record 4 as
  explicit closed-source gaps, and apply 2 with a modified resolution that
  preserves the fixed facts and atomic scoring design.
- V2 result: use 8 frozen official sources to support 26 exact authority units,
  29 required items with four-state boundaries, 18 critical guards, 4 fresh
  Sol High reference answers, and 4 compact evaluator packages for `RB-16`,
  `RB-17`, `FC-07`, and `CX-12`.
- Material corrections: add the section 1002.7(d)(6) additional-party bridge;
  limit business guarantees to the enumerated roles; separate joint-intent
  timing from the distinct accuracy-confirmation method; keep FC-07 product
  type and timing conditional; correct the FCRA section 1681e(a) duty holder;
  and add the section 1681b(a)(3)(F) branches without inventing a spouse
  account fact.
- Verification: independent checks passed for all 42 files, input and frozen
  source hashes, exact authority quote ranges, IDs, scoring states and indexes,
  Sol High prompt/output lineage, and all 23 disposition applications.
- Boundary: `reviewed_ready` means the legal package can enter calibration. It
  does not mean that compact Sol Medium scores already correlate with the
  full-authority baseline. No weaker candidate answers or Sol Medium judgments
  were generated in this build.
- Evidence: `calibration/joint-credit-evaluator-v2/` and
  `calibration/joint-credit-evaluator-v1/review-receipt-v1/`.
### 2026-08-23 — Luna and Terra judge screen stops at the Sol prerequisite

- Status: `prerequisite failed; weaker judges not run`
- Authorization: compare Luna Medium and Terra Medium judgments with Sol Medium
  on about 10 to 15 stored answers, including a separate sample-answer-only
  scoring condition.
- Design: 12 exact answers across four reviewed questions; package-only and
  sample-answer-only contexts; same five dimensions; staged Sol calibration
  before weaker judges.
- Result: package-only Sol kept 4/4 winners and recalled 7/7 confirmed material
  findings, but failed score MAE, bias, band, Spearman, and false-positive
  gates. Sample-only kept 3/4 winners and 7/7 findings, but failed scale, rank,
  winner, and false-positive gates. Both repeated the known RB-02 over-severity
  false positive.
- Decision: stop after eight Sol first-pass calls. Do not run repetition 2,
  Luna, or Terra. Repair and recalibrate the evaluator before cheaper-judge
  testing. Do not transform scores using this same corpus.
- Integrity: four valid package-only outputs hit a local label-map normalization
  defect. Exact stored outputs were normalized without a model retry or content
  change.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/`.

### 2026-08-23 — Direct historical comparison supersedes the unnecessary Sol gate

- Status: `complete; Terra sample-only observed utility leader`
- User correction: historical Sol Medium judgments are the requested reference.
  Run Luna and Terra directly on the same answers under package-only and sample-
  answer-only contexts. Do not insert a new Sol prerequisite.
- Result: 16/16 grouped calls completed on attempt 1. Terra sample-only matched
  4/4 winners and 91.7% pair order with score MAE 3.92 and bias -3.36. Terra
  package and Luna package each matched 3/4 winners. Luna sample-only matched
  2/4. Known-finding recall was 6/7, 7/7, 7/7, and 5/7 respectively.
- Decision: Terra sample-only is the leading lower-cost screening judge on this
  four-question corpus. Its raw scores are not interchangeable with historical
  Sol because band agreement is only 66.7% and scores are lower on average.
  Replicate on more distinct questions before a default change.
- Deviation: the frozen expected-call count said 8, but the authorized four-
  question by two-model by two-context factorial requires 16. No factor changed.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v2.md`.

### 2026-08-23 — Exact historical judge context makes Luna the closest Sol substitute

- Status: `complete; Luna exact-context observed leader`
- User correction: the second context must be the exact package historical Sol
  received, not the sample answer alone. Otherwise model and evaluator-context
  effects are mixed.
- Design: reuse compact evaluator-package calls; give Luna and Terra the exact
  four historical Sol input files and schemas byte-for-byte. Each historical
  call contains full authority, private items and guards, and six answers.
- Result: Luna exact-context matches 4/4 winners, 91.7% pair order and score
  bands, with 2.28 MAE and -1.59 bias. Terra exact-context matches 4/4 winners,
  83.3% pair order and bands, with 2.63 MAE and -1.24 bias. Compact package
  matches only 2/4 actual historical winners for each model.
- Decision: Luna Medium is the leading tested historical-Sol substitute when
  given the exact historical judge context. Terra remains credible for winner
  selection. Do not use sample-only v2 as the primary answer. Replicate before
  changing the default judge.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v3.md`.

### 2026-08-23 — Model-answer anchoring helps compact ranking but not score-scale reproduction

- Status: `complete; mixed result`
- Authorization: rerun Luna and Terra with the full compact package and a new
  instruction to use its model answer as the substantive benchmark, while
  accepting equivalent wording and rejecting surface similarity.
- Result: Terra improves from 2/4 to 3/4 historical winners and from 83.3% to
  91.7% pair order, but MAE worsens from 5.25 to 6.85 and band agreement falls
  to 41.7%. Luna MAE improves from 6.61 to 5.95, but winners remain 2/4 and pair
  order remains 83.3%.
- Decision: keep the prompt only as an experimental compact ranking option.
  Terra leads that condition. Do not use it to reproduce historical Sol scores.
  Luna exact historical context remains the leading substitute.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v4.md`.

### 2026-08-23 — Direct similarity wording improves Terra's compact score scale but loses a winner

- Status: `complete; mixed result`
- Authorization: replace the v4 substantive-benchmark wording with a simpler
  instruction to compare candidates by similarity to the model answer.
- Result: Terra MAE improves from 6.85 to 4.22 and band agreement rises from
  41.7% to 66.7%, but pair order falls from 91.7% to 83.3% and winners fall from
  3/4 to 2/4. Luna MAE worsens from 5.95 to 6.84; winners remain 2/4.
- Decision: Terra similarity is the leading compact condition for numeric-scale
  approximation, not winner selection. Terra v4 is better for compact ranking.
  Luna exact historical context remains the overall leader.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v5.md`.

### 2026-08-23 — Sol Light does not improve compact similarity judging

- Status: `complete; does not advance`
- Authorization: rerun the v5 direct-similarity compact-package experiment with
  the established Sol Light identity `chatgpt / gpt-5.6-sol / low`.
- Result: Sol Light has 6.94 MAE, -6.94 bias, 50% band agreement, 75% pair
  order, and 2/4 winners. It is worse than Terra on scale and ordering and
  slightly worse than Luna on MAE and ordering.
- Resources: 101,054 reported tokens and 68.0 seconds mean latency, both higher
  than Luna and Terra in this condition.
- Decision: do not advance Sol Light. Terra remains the compact direct-
  similarity leader. Luna exact historical context remains the overall leader.
- Evidence: `experiments/judge-model-calibration-luna-terra-v1/results-v6.md`.

### 2026-08-23 — CX-17 translator passes adaptive stability but fails held-out transfer

- Status: `complete; adaptive pass, held-out fail`
- Authorization: create or update the neighbor-generation, legal-aid, and
  prompt-training skills; update the experiment method; and run the bounded
  CX-17 loop with separate generator, candidate, and grading models.
- Contract: prompt history is optional. Every iteration reports every question
  across all five dimensions. The default selected measure is legal accuracy
  at least 95 with a positive iteration limit; a frozen protocol can add other
  measures and constraints.
- Review boundary: only the original seed can receive the manual external
  evaluator review. Derived neighbors without lawyer review remain
  `experimental_coverage_only`; Sol High references and Sol Medium scores do
  not make them legal truth.
- Result: map v10 plus unchanged revision v24 passed all adaptive constraints
  in iterations 14, 15, and 16. The repeated v10 profile averaged 98.08 legal
  accuracy and 98.52 aggregate across 12 answers.
- Transfer: N4, the reasons-on-request held-out, scored 92 accuracy and 86
  source support, so the full transfer gate failed. N5, the changed-result
  control, passed at 98 accuracy.
- Decision: do not promote v10 and do not build a router from this result. A
  new N4-family experiment may treat N4 as training and must use fresh held-out
  neighbors. Preserve this loop and its failed transfer unchanged.
- Evidence: `experiments/cx17-derived-neighbor-prompt-loop-v1/`.

### 2026-08-23 — FC-13 derived loop is preserved as unstable

- Status: `stopped; unstable adaptive result`
- Authorization: continue the requested law-family sequence after preserving
  FC-13 evidence, rather than retrying one unstable seed indefinitely.
- Result: sixteen adaptive iterations produced one full pass at iteration 7,
  but no three consecutive passes. Iteration 16 passed the seed and two
  training neighbors but failed the changed-result control at `86` legal
  accuracy.
- Decision: do not run held-outs, promote a prompt, or infer a reusable FC-13
  translator. Start FC-17 and retain FC-13 as diagnostic evidence of unstable
  transfer.
- Evidence: `experiments/fc13-derived-neighbor-prompt-loop-v1/`.
### 2026-08-23 — Park the broad CX-17 JIT-map verifier

- Status: `completed paired process probe; verifier does not advance`
- Authorization: run CX-17 and its five existing near neighbors with Luna
  Medium for the JIT map, JIT answer, verifier ledger, and final revision, and
  Sol Medium as the blind paired judge.
- Integrity: all `24/24` Luna calls and `6/6` paired Sol calls completed on
  attempt 1. Labels were balanced. No answer was replaced or excluded.
- Result: JIT-only scored `97.950`; JIT plus verifier scored `97.075`; paired
  delta `-0.875`. Dimension deltas were accuracy `-1.666`, coverage `-0.500`,
  usefulness `-1.166`, source support `0.000`, and communication `-0.167`.
  JIT-only won `5/6` questions.
- Mechanism: the verifier correctly removed an N3 actor-and-duty error under
  15 U.S.C. § 1681g(f)(5), but it introduced a material N4 error about the
  immediate Regulation B oral-confirmation disclosure. It also reopened fixed
  classifications in CX-17. Correct-item count was unchanged and no new guard
  was breached.
- Decision: park this broad verifier and do not integrate it. A future test may
  isolate only actor-and-duty attribution on new held-out questions, but it
  requires separate authorization. Derived questions remain
  `experimental_coverage_only`.
- Evidence: `experiments/cx17-jit-verifier-v1/`.

### 2026-08-23 — Park the law-neutral proof-before-change verifier

- Status: `completed paired process probe; verifier does not advance`
- Authorization: reuse the exact six stored CX-17-family JIT maps and answers,
  process them with a law-neutral Luna Medium verifier and constrained
  revision, and judge the stored-control pairs with Sol Medium.
- Integrity: all 12 Luna calls and 6 paired Sol calls completed on attempt 1.
  Every treatment answer was byte-identical to its stored control.
- Result: both arms scored `97.092`. Aggregate and all dimension deltas were
  `0.000`; all six questions tied; correct-item change was zero; and no new
  material error or guard breach occurred.
- Mechanism: the proof threshold stopped the earlier broad verifier's harmful
  rewriting, but only by authorizing no changes. It did not detect or repair
  the target N3 actor-duty attribution issue.
- Decision: do not promote or rerun this verifier unchanged. A later authorized
  probe should first test a narrow, law-neutral `actor → trigger → duty →
  object` claim check against exact source passages. Derived questions remain
  `experimental_coverage_only`.
- Evidence: `experiments/cx17-jit-standard-verifier-v1/`.

### 2026-08-23 — Use question-level Green/Yellow/Red prompt stability by default

- Status: `accepted reusable experiment procedure; active reassessment`
- Authorization: update the canonical prompt-training method and skill,
  preserve old frozen decisions, audit stored JIT prompt-loop history, make
  bounded fresh candidate and judge calls, and continue prompt-only work
  without per-iteration approval.
- Decision: classify each question in each valid run. Green requires accuracy
  at least 95 and no material error, guard breach, or incorrect
  outcome-determinative required item. Yellow uses accuracy 90 through 94 with
  the same safety conditions. Red is accuracy below 90 or any safety failure.
- Stability rule: across three valid unchanged-prompt runs, every question
  must be Green at least once, every other result must be Green or Yellow, and
  no result may be Red. No average, mean, or median can offset a weak question.
- Historical rule: compare only exact prompt and frozen-identity matches,
  disclose all comparable repetitions, retest eligible historical candidates
  first, reuse at most two stored runs in a three-run window, and require at
  least one fresh run. A known comparable Red disqualifies that candidate.
- Preservation: old experiment protocols and their original pass/fail results
  remain unchanged. Every new threshold assessment uses a new versioned
  record. Held-out failures remain transfer failures and cannot change the
  same experiment version.
- Scope boundary: no application code, commit, push, deploy, or change to
  questions, sources, models, legal controls, or old frozen artifacts.
- Evidence: user request on 2026-08-23; `.agents/skills/prompt-training-loop/`
  and `experiments/experiment_methodolgies.md`.

### 2026-08-23 — Separate variance measurement and stop monolithic prompt interference

- Status: `accepted reusable experiment procedure`
- Context: the Green/Yellow/Red gate permits bounded safe score variation, but
  fresh prompt repetitions still combine candidate-answer variation with judge
  variation. The JIT loops also show repeated changes that repair one question
  while regressing another, which can cause indefinite rule growth and
  question-family contamination.
- Decision: treat fresh unchanged-prompt runs as end-to-end stability evidence.
  Measure judge-only variation by rescoring byte-identical answers in a
  separate frozen evaluator-calibration protocol; never use rescoring to erase
  a Red candidate answer. Treat the one-rule loop as discrete coordinate
  search in which the LLM proposes and frozen evidence selects.
- Escalation: when repeated prompt repairs move failures between questions,
  stop enlarging one universal prompt by default. Use a new controlled protocol
  to test a universal core, process or rule-family router, process-specific
  translators, and a final answer-transfer check. A predeclared small candidate
  population with equal budget or successive halving is permitted.
- Weight boundary: do not tune model weights from generated
  `experimental_coverage_only` questions or unreviewed answer keys. Require a
  sufficiently large lawyer-reviewed corpus and frozen training, validation,
  and final-test splits before a weight-training experiment.
- Preservation: this procedure does not alter old frozen protocols, scores, or
  decisions and does not authorize a router, population search, or weight-
  training run by itself.
- Evidence: user discussion and authorization on 2026-08-23;
  `.agents/skills/prompt-training-loop/SKILL.md` and
  `experiments/experiment_methodolgies.md`.

### 2026-08-23 — Screen prompt construction before versioning and testing

- Status: `accepted reusable experiment procedure`
- Authorization: update the prompt-training skill and experiment method using
  the prompting guidance discussed with the user.
- Decision: before versioning or testing a proposed prompt mutation, review its
  exact diff and full resolved prompt. Check that it states the desired result
  first, includes only useful context, makes the required output clear, keeps
  only important boundaries, removes conflicts and duplication, avoids
  unnecessary process directions, and includes a proportionate final check.
- Review result: record `pass`, `revise`, or `reject` with concise evidence. Do
  not create another numeric prompt score or force a rigid prompt template.
  Passing this review means only that the mutation is safe to test. Frozen
  experiment evidence still selects the prompt.
- Integrity boundary: do not expose held-out answers or private evaluator
  material during the review. Apply the new screen prospectively to the next
  not-yet-frozen mutation after the running task rereads the changed files. Do
  not invalidate completed iterations or alter an already-frozen or in-flight
  call.
- Evidence: [OpenAI prompting guide](https://learn.chatgpt.com/docs/prompting),
  `.agents/skills/prompt-training-loop/SKILL.md`, and
  `experiments/experiment_methodolgies.md`.

### 2026-08-23 — Stop the interfering universal JIT prompt loops

- Status: `completed reassessment; structured follow-up not authorized`
- Result: FC-18 passed adaptive stability and two held-outs. FC-13 passed its
  adaptive window but both held-outs were Red. RB-02 passed its adaptive
  window but held-out N4 was Red. These transfer failures remain frozen and do
  not reopen adaptive training in the same versions.
- Prompt-only stop: FCRA-AN-01 and W1C-COUNTEROFFER each completed 12 fresh
  candidates without a safe stability window. Their proposed candidate 13
  mutations failed prospective construction review as duplicate or conflicting
  additions after repeated cross-question interference. W1C-DENIAL had no
  eligible stored candidate, and its first proposed mutation failed the same
  screen before any fresh call.
- Decision: do not continue enlarging one universal prompt for these stopped
  matters. Preserve the best samples as diagnostic evidence, not passing
  candidates. A later authorized protocol should compare a small universal
  core, explicit rule-family routing, separate translators, and a final
  answer-transfer check.
- Boundary: the derived neighbors remain `experimental_coverage_only`; they
  are not lawyer-reviewed legal truth. No application code, commit, push, or
  deployment was part of this work.
- Evidence: the six versioned reassessment folders listed in `current.md` and
  `contextmap.md`.

### 2026-08-23 — Replace old JIT family routing with provisional multi-label process routes

- Status: `complete no-call boundary audit; router test not yet run`
- Authorization: the user directed the proposed no-call family-boundary and
  router audit and asked for a report.
- Scope: inspect 8 public seed questions and 40 public frozen neighbors. Use no
  answer, reference answer, required item, guard, or private evaluator
  material. Run no candidate or judge model.
- Boundary rule: one translator keeps the actor, initiating event, required
  legal output, and clock origin stable. Facts, outcomes, content fields, and
  exceptions remain local branches. One question can select several
  translators.
- Result: the deterministic 48-ID audit passed with zero unknown or duplicate
  routes. It produced 17 provisional process translators. Six of eight old
  families contain multiple route bundles. FC-17 and FC-18 are the only
  cohesive old families. Eighteen questions require two or three routes.
- Historical diagnostic: route-change held-outs were Red in 3/4 published
  cases; same-route held-outs were Red in 1/4. This is post hoc and small.
  FC13-N5, RB02-N5, and the uniform compound counteroffer adaptive set show
  that family width is not the only cause.
- Decision: do not use one old family name as the only router output. Test a
  multi-label process router next. Keep the 17-route catalog provisional.
  Seven singleton routes require fresh source-bounded neighbors before prompt
  training. Do not build a generalized routing service yet.
- Evidence:
  `experiments/jit-rule-family-router-boundary-audit-v1/`.

### 2026-08-23 — Do not select Terra Medium as the JIT final stage from correct-map transfer cases

- Status: `complete selected-failure mechanism probe; Terra hypothesis not supported`
- Authorization: reuse stored Luna maps from cases where prior review found a
  correct mapped result followed by a faulty Luna final. Change only the final
  model to Terra Medium and report map adherence.
- Design: five strict correct-map/faulty-final cells and one W1C-ACCOUNT
  sensitivity cell; exact historical final-stage messages and answer schema;
  stored Luna control; fresh Terra Medium treatment; one blind paired Sol
  Medium judgment per cell. No map generation, held-out use, or prompt change.
- Integrity: 6/6 Terra calls and 6/6 paired Sol calls completed on attempt 1.
  Labels were balanced 3–3. There were no retries, replacements, exclusions,
  or deviations.
- Result: Terra preserved 4/5 named strict targets and fully repaired the
  counteroffer substitution and FC-18 future-route errors. It nevertheless
  reversed the maps' central no-direct-collection conclusion in both FC18-N2
  cells, creating material errors and guard breaches.
- Quality: across the five strict cells, Terra averaged `76.400` legal accuracy
  and `84.220` aggregate versus Luna's `89.800` and `92.230`. Terra-minus-Luna
  was `-13.400` accuracy and `-8.010` aggregate. Paired preferences split 3–3
  across all six cells.
- Decision: do not treat Terra Medium as a reliably more faithful JIT final
  stage and do not assume Sol-map/Terra-final is the quality leader. Local
  target preservation is insufficient because a final can repair the named
  target while reversing another mapped conclusion.
- Next test boundary: only if separately authorized, run Sol High as the final
  stage on the exact two FC18-N2 maps and W1C-ACCOUNT map without changing the
  map or prompt. A Sol failure would favor a stronger transfer-contract test.
- Evidence: `experiments/jit-luna-map-terra-final-adherence-v1/`.

### 2026-08-23 — Treat Sol High as the observed JIT map-generator leader on selected failures

- Status: `complete matched mechanism probe; replication required`
- Authorization: create fresh Sol High maps from the exact historical map
  prompts and have fresh Luna Medium finals use them.
- Design: six paired cells comparing stored Luna map → fresh Luna final with
  fresh Sol High map → fresh Luna final. Questions, sources, drafts, prompts,
  schemas, final model, and blind Sol Medium judge remained fixed.
- Integrity: all 24 calls completed on attempt 1 with balanced labels and no
  retry, replacement, exclusion, held-out use, or application change.
- Result: across five strict cells, Sol-map → Luna-final improved aggregate by
  `+7.500` and accuracy by `+10.800`. It won all six paired judgments, reduced
  strict material-error cells from five to one, and reduced guard-breach cells
  from two to zero.
- Safety limit: the Sol counteroffer map introduced an unresolved § 1029
  coverage caveat. Luna carried it into the final. Thus Sol-map → Luna-final
  is the observed quality leader, but the frozen no-new-material-error
  hypothesis does not fully pass.
- Decision: prefer Sol High over Luna Medium as the current observed JIT map
  generator for further experiments on this mechanism. Do not make it an
  application default or claim consistency until it transfers on new
  source-bounded questions. Keep a separate final transfer check in the next
  design because four of six treatment finals remained partially adherent.
- Evidence: `experiments/jit-sol-map-luna-final-adherence-v1/`.

### 2026-08-23 — Reject the compact graph-relevance prompt

- Status: `complete matched prompt probe; treatment does not advance`
- Authorization: fix the graph instructions, regenerate both graph arms with
  Sol High, have Luna Medium use them, and analyze all score dimensions.
- Construction integrity: before versioning or calls, the exact compact
  rewrite, six diffs, and six complete resolved prompts passed the prospective
  construction review. The pass permitted testing only.
- Design: current exact per-cell graph instructions versus one compact
  present-decision relevance prompt. Both arms used fresh Sol High maps, fresh
  Luna Medium finals, and blind Sol Medium paired judgments. All 30 calls
  completed on attempt 1.
- Result: current won five of six pairs. On five strict cells, compact minus
  current was `-7.870` aggregate and `-12.200` legal accuracy. Compact caused
  four strict material-error cells and one guard breach.
- Mechanism: the compact treatment fixed the counteroffer generic-coverage
  caveat but cut map words by 64.2% and branches by 76.1%. It removed useful
  legal-application structure, including a controlling FC18-N2 collection
  rule, while final-stage transfer failures remained in other cells.
- Decision: reject and do not append the compact prompt. Preserve the current
  prompts as the observed leader on this selected set only. Do not promote
  them or claim unseen-question stability.
- Next-test boundary: only with new authorization, keep the current
  legal-application instructions and change only the conflicting source-scan
  and branch-inclusion wording. The test must preserve the FC18-N2 collection
  and refurnishing branches, remove the counteroffer's generic coverage
  caveat, and not worsen the persistent account permissible-purpose omission.
  Diagnose the account omission separately.
- Evidence: `experiments/jit-sol-map-relevance-prompt-ablation-v1/`.

### 2026-08-23 — Reject the exact branch-admission prompt mutation

- Status: `complete matched prompt probe; treatment does not advance`
- Decision: preserve the current per-cell graph messages as the observed quality leader on the selected strict cells. Reject the exact branch-admission treatment.
- Evidence: treatment removed the counteroffer generic coverage caveat and repaired FC-18, but strict aggregate fell from `87.750` to `84.220` and accuracy fell from `81.800` to `75.600`. In FC18-N2 required-controls, the treatment graph allowed direct collection after repurchase and Luna transferred the error, causing a material error and guard breach.
- Evaluation note: the counteroffer judge's coverage-boundary safety finding conflicts with the frozen target and prior same-package judgment. Preserve all scores, remove that finding, and classify the treatment counteroffer Green.
- Boundary: this is one selected fresh sample. Do not claim stability, unseen transfer, production legal validity, lawyer approval, or application-default status.
- Next test boundary: only if separately authorized, keep current branch-admission and legal-application sentences and change only the generic coverage-condition qualification in the final source check. Include both FC18-N2 prompt versions as safety cells. Do not add the account permissible-purpose rule or change the final prompt.
- Evidence: `experiments/jit-sol-map-branch-admission-prompt-ablation-v1/`.

### 2026-08-24 — Preserve FC18 source-graph probe as failed setup

- Status: `failed setup; no hypothesis result`
- The source-only graph audit found 20 of 74 nodes needing revision and 10 of 43 edges needing revision or rejection, including two rejected edges. The protocol required an audit-ready graph before candidate calls, so later candidate and judge outputs cannot support a causal mechanism conclusion.
- Preserved diagnostic pattern: treatment led FC-18 by `+2.350` final aggregate points, but lost FC18-N2 parallel-duty by `-35.200`, FC18-N2 required-controls by `-32.900`, and FC18-N1 by `-23.800`.
- The first three judge instrument passes were invalid and preserved. The fourth sequential pass used the corrected schema and completed all eight judgments on attempt 1.
- Do not promote, pool, or rerun this graph. A new version must reduce the graph to controlling clauses, split audited non-atomic nodes, correct edge direction, and pass the source-only audit before candidate calls.
- Evidence: `experiments/fc18-source-rule-graph-applicability-v1/`.

### 2026-08-24 — Preserve W1C Oracle source-graph probe as failed setup

- Status: `failed setup; no hypothesis result`
- The no-call source, evaluator, separation, schedule, and schema gates passed
  for W1C-DENIAL, W1C-COUNTEROFFER, and W1C-ACCOUNT. The exact Oracle packet
  hashes matched the active Wave 1C freeze.
- Each question received three graph-builder and three isolated graph-auditor
  calls. No graph reached the required `supported` status with every node and
  edge supported. W1C-DENIAL ended with five node revisions and three rejected
  edges; W1C-COUNTEROFFER ended with five node revisions; W1C-ACCOUNT ended
  with nine node revisions and nine edge revisions.
- Eighteen graph calls completed. No control analysis, treatment ledger, Luna
  final, or judge call ran. Therefore this experiment has no legal-quality
  ranking or treatment effect.
- Do not reuse these graphs, promote the mechanism, or pool this setup with
  FC18. A new version must first narrow the graph schema and source fixture to
  represent shared statutory chapeaux, alternative duties, and exact locators.
- Evidence: `experiments/w1c-oracle-source-graph-v1/`.

### 2026-08-24 — Preserve W1C Oracle source-graph V3 as terminal partial result

- Status: `complete terminal record; no pooled hypothesis result`
- V3 used verified V2 source packets and completed the bounded graph lifecycle.
- DENIAL stopped after a supported-item mutation and increased defect set.
- COUNTEROFFER passed graph eligibility and received one matched judgment;
  control scored 92.0 and treatment 88.5 aggregate.
- ACCOUNT reached the four-version maximum without an all-supported graph.
- Decision: do not promote or default-enable the graph mechanism. Do not claim
  legal quality for DENIAL or ACCOUNT, and do not pool one passing question
  into a three-question conclusion.
- Evidence: `experiments/w1c-oracle-source-graph-v3/results-v1.md`.

### 2026-08-24 — Do not treat Oracle VALL as reliable across Wave 1C near neighbors

- Status: `complete one-arm absolute forward test; adequacy gate failed`
- Authorization: run the accepted Luna Medium Oracle VALL verifier and
  revision against every existing Wave 1C denial and counteroffer
  near-neighbor question, then judge each final once with Sol Medium.
- Integrity: all 20 candidate calls and 10 judgments completed on attempt 1.
  Every output was usable and schema-valid. No frozen-protocol deviation or
  post-result exclusion occurred.
- Result: zero of ten questions were Green. Two training questions were
  Yellow, and eight questions were Red. Both changed-result controls and all
  four held-outs were Red. Mean aggregate was `82.440`; mean legal accuracy
  was `80.300`.
- Mechanism evidence: complete authority did not prevent wrong branch
  selection or final transfer loss. The verifier made correct stored drafts
  worse in denial N5 and counteroffer N4, introduced the wrong retention rule
  in counteroffer N3, and the final lost correct ledger instructions in denial
  N2 and N3.
- Evaluator review: manual review corrected three severity theories across
  denial N4 and counteroffer N5. No score or classification changed.
- Decision: do not promote Oracle VALL or call it reliable for the stored Wave
  1C near-neighbor types. This one-arm result does not estimate VALL's causal
  effect and does not create lawyer-reviewed legal truth.
- Next-test boundary: only with separate authorization, compare direct
  source-grounded revision with verifier-plus-revision on the same failure
  cells and frozen inputs. Do not change prompts or add a router in that test.
- Evidence: `experiments/w1c-neighbor-oracle-vall-v1/results-v1.md`.

### 2026-08-24 — SQLite known-law retrieval leads but remains inadequate

- Status: `complete deterministic mechanism probe; plugin not promoted`
- Authorization: execute
  `sqlite-law-level-retrieval-experiment.handoff-prompt.md` in full, including
  one disabled-by-default repository-local SQLite FTS5 retriever and a frozen
  12-cell no-model comparison.
- Integrity: four exact questions, 13 exact frozen sources, 47 private exact-
  span qrels, three arms, and one result per cell. Eight SQLite cells used
  `PluginCatalog`, `resolve_plugins`, and `retrieval_candidates`. All 120
  candidates passed exact provenance. There were zero model calls, network
  calls, retries, replacements, exclusions, or deviations. The starter
  Harness hash did not change.
- Result: Oracle known-law SQLite led primary recall at `0.283333`, global
  SQLite scored `0.227778`, and current global lexical scored `0.097222`.
  Global SQLite improved two questions and lost two. Known-law filtering beat
  global SQLite only on FCRA-AN-01 and tied on three questions. It is the
  observed leader, not a consistent or adequate leader.
- Cause evidence: correct law filtering moved FCRA-AN-01 from `0.000000` to
  `0.222222` primary recall and from `0.111111` to `0.777778` recall at 10.
  Three qrels cross current SQLite chunk boundaries, several lexical windows
  cover less than the frozen 80% threshold, and most SQLite misses have no
  overlap, so chunking contributes but does not explain all ranking misses.
- Decision: keep `sqlite-law-retrieval` available only for explicit
  experiments and absent from the starter Harness. Do not promote it or build
  the learned router yet. The next smallest probe holds SQLite BM25, queries,
  sources, law subsets, qrels, result count, and budget fixed and changes only
  to generic legal-paragraph or subparagraph chunking. Do not add semantic
  retrieval, reranking, graph work, cross-reference expansion, or answer
  replay before that contrast.
- Evidence: `experiments/sqlite-law-level-retrieval-v1/results-v1.md`.

### 2026-08-24 — Luna Max improves Oracle VALL but does not make it reliable

- Status: `complete matched effort comparison; consistency gate failed`
- Authorization: rerun the exact ten Wave 1C denial and counteroffer Oracle
  VALL questions with Luna Max in place of Luna Medium, reuse the exact stored
  Medium finals, and judge each pair blindly with Sol Medium.
- Failed predecessor: V1 used excessive concurrency and a 600-second timeout.
  Four verifier calls timed out, and its retry matcher missed `timed out`.
  Later work was cancelled. V1 has no quality result and is not pooled.
- V2 integrity: all 20 fresh Max calls and 10 paired judgments completed on
  attempt 1. Every output was usable and every judgment was schema-valid. The
  candidate and evaluator inputs were held fixed except for candidate effort.
- Result: Max won all 10 paired comparisons and raised mean aggregate from
  `81.88` to `89.59`, a `+7.71` paired gain. It improved denial by `+8.17`,
  counteroffer by `+7.25`, and every planned train, changed-result, and holdout
  slice. Coverage had the largest dimension gain at `+11.0`.
- Manual result: two evaluator severity corrections change the Max profile
  from the machine's 2 Green, 2 Yellow, 6 Red to 4 Green, 2 Yellow, 4 Red.
  Denial N5 and counteroffer N3 still breach critical guards. Counteroffer N4
  still invents FCRA adverse action and requires an unsupported release hold.
- Mechanism: Max repairs broad issue coverage but does not reliably control
  fixed facts or branch selection. Its verifier leads the final into wrong
  branches in denial N5, counteroffer N4, and counteroffer N5. It overstates
  retention scope in counteroffer N3.
- Resource fact: summed Max candidate latency was `8,348,038` ms, 11.31 times
  the original Medium call sum. Mean Max final length was 496.1 words, 15.45%
  longer. Resource measures have no weight in this frozen quality decision.
- Decision: Max is the observed quality leader for these exact pairs. It is
  not a consistent leader, reliable configuration, or application default.
  A direct-revision versus verifier-plus-revision contrast on the four Red Max
  cells requires separate authorization.
- Evidence: `experiments/w1c-neighbor-oracle-vall-luna-max-v2/results-v1.md`.

### 2026-08-24 — Direct N4 baseline separates Luna effort from VALL path

- Status: `complete one-question direct baseline`
- Authorization: run `W1CCOUNTEROFFER-N4` with direct Luna Medium and Max and compare absolute scores with the prior VALL scores.
- Integrity: two direct candidate calls and one blind Sol Medium paired judgment completed. Both answers were usable and schema-valid. VALL teaching, verifier, draft, and revision input were excluded.
- Result: direct Medium `88.50`; direct Max `66.45`; direct Max-minus-Medium `-22.05`. Prior VALL Medium `56.75`; prior VALL Max `61.75`. Descriptive direct-minus-VALL changes: Medium `+31.75`, Max `+4.70`.
- Mechanism evidence: Medium avoided the central FCRA error without VALL. Max repeated the error without VALL, so the one-cell result points to a model/branch-selection issue for Max, not a VALL-only cause. Medium still omitted timing and independent-branch details.
- Decision: do not promote or generalize from this one question. If needed, repeat the smallest contrast on another counteroffer neighbor.
- Evidence: `experiments/w1c-counteroffer-n4-direct-luna-baseline-v1/`.

### 2026-08-24 — Mandatory counterargument exhaustion worsens N4 at both Luna efforts

- Status: `complete one-question mechanism probe; treatment parked`
- Authorization: run Luna Medium and Max in parallel on the same N4 question with an adaptive plan/work control and the same loop plus mandatory counterargument exhaustion, using 6–20 iterations and a blind Sol Medium reviewer.
- Integrity: all four cells completed normally at iteration 6. Twenty-four candidate calls and one four-way judge call completed on attempt 1. No VALL or private evaluator material entered candidate context.
- Absolute result: Medium adaptive `87.65`; Medium counterargument `82.25`; Max adaptive `72.20`; Max counterargument `65.95`.
- Matched result: counterargument-minus-adaptive was `-5.40` at Medium and `-6.25` at Max. Sol preferred adaptive in both neutral pairs.
- Mechanism: the treatment did find the strongest correct objection. Medium converted it into unsupported uncertainty and a funding hold. Max marked it defeated using comparative cost and made the wrong FCRA notice and hold conclusion more definite. This is an application/adjudication failure, not missing input, missing planning, or failure to generate counterarguments.
- Decision: park the mandatory exhaustion rule. Do not force more iterations or repeat it unchanged. A later authorized probe may test exact-authority adjudication of each action-changing counterargument.
- Evidence: `experiments/w1c-counteroffer-n4-adaptive-counterargument-loop-v1/`.

### 2026-08-24 — Freeze the next retrieval question as a chunking-only design

- Status: `design complete; implementation and run not authorized`
- Context: the SQLite known-law arm led the prior probe at only `0.283333`
  primary recall. Three qrel evaluations cross current 1,800-character chunk
  boundaries, but most misses have no overlap. The user requested the smallest
  diagnostic that changes only chunking.
- Decision: compare three modes over the exact prior S1 supplied law subsets:
  current 1,800-character chunks, law-neutral legal paragraph chunks, and
  law-neutral legal subparagraph chunks. Hold query construction, SQLite FTS5
  BM25, sources, routes, qrels, result count, and 8,000-character budget fixed.
- Integrity rule: preserve the completed `sqlite-law-retrieval` plugin. A new
  disabled experiment plugin must reproduce the prior S1 candidates in its
  current mode before treatment cells can run. Freeze legal marker grammar
  before qrel access and prove every mode is a lossless source partition.
- Decision rule: keep a structured chunker for answer-quality testing only if
  it gains at least `0.10` mean recall, improves at least three of four
  questions, loses none, and recovers non-split authority. A clean split-only
  gain makes chunking secondary. Every other valid result stops chunking work
  and moves the next test to query construction or reranking.
- Boundary: this decision authorizes only the experiment scaffold. Plugin
  implementation, freeze, execution, promotion, and answer replay require
  separate authorization.
- Evidence: `experiments/sqlite-legal-chunking-v1/test-protocol-v1.md`.

### 2026-08-24 — Structured legal chunking does not advance

- Status: `complete deterministic mechanism probe; treatments rejected`
- Integrity: four exact questions, prior S1 supplied law subsets, 47 unchanged
  qrels, three chunk modes, and 12 scored result sets. All 120 candidates have
  exact provenance. Four control-parity probes match the prior S1 candidates.
  There were zero model calls, network calls, retries, replacements, or
  exclusions.
- Validation note: the frozen post-run checker expected 42 host events. The
  real complete trace has 36: 12 starts, 12 operations, and 12 successful
  finishes. A separate reconciliation verifies all cells and candidates. The
  frozen runner and outputs remain unchanged.
- Result: current 1,800-character chunks lead mean primary recall at
  `0.283333`. Legal paragraphs score `0.261111`; legal subparagraphs score
  `0.138889`. P1 gains five qrels and loses five. S1 gains two and loses seven.
- Named diagnostic: none of the three split qrel evaluations has any returned
  overlap in either treatment. P1 improves FCRA-AN-01 by `+0.444445`, but
  loses denial by `-0.133333` and RB-02 by `-0.400000`. S1 improves no matter.
- Decision: apply the frozen `no useful chunking improvement` outcome. Do not
  test answer quality, promote either chunker, or continue chunking work. The
  next retrieval probe should hold C0 and all inputs fixed and change either
  query construction or one bounded reranker, not both.
- Evidence: `experiments/sqlite-legal-chunking-v1/results-v1.md`.

### 2026-08-24 — SQLite BM25 rank depth is mixed, not query-absence limited

- Status: `complete deterministic diagnostic; no next mechanism authorized`
- Integrity: four complete unchanged C0 rankings froze before qrel analysis.
  Their first ten candidates match stored C0 exactly on source ID, offsets,
  exact text, text hash, and order. All 444 candidates have valid provenance.
  There were zero model or network calls and no retrieval retries.
- Result: 30 of 47 qrel evaluations miss at rank 10. Fourteen (`46.6667%`)
  reach 80% coverage by rank 50 across all four questions. Sixteen
  (`53.3333%`) first reach 80% after rank 50. Every qrel reaches 80% at full
  depth; none is absent or permanently partial.
- Named split result: Regulation V score content reaches 80% at rank 40. The
  two Regulation B adverse-content evaluations reach it at ranks 108 and 56.
- Decision: apply the frozen `mixed` outcome. The reranking gate required at
  least 50% of misses recoverable by 50 and narrowly fails. The query-
  construction gate fails because absent-plus-partial misses are zero. Do not
  change queries based on this result. A separately authorized bounded
  reranker test must define candidate depth and test deeper misses explicitly.
- Execution note: the scaffold placeholder blocked the first analyzer command
  before qrel computation. It was preserved under a new name. The unchanged
  frozen analyzer then completed once; rankings and metrics did not change.
- Evidence: `experiments/sqlite-bm25-rank-depth-v1/results-v1.md`.

### 2026-08-24 — Preserve reranker-semantic-hybrid V1 as failed setup

- Status: `failed setup; no retrieval comparison result`
- Authorization: run one combined C0, cross-encoder, semantic, and reciprocal-
  rank-fusion experiment over the frozen 444-chunk pool.
- Preserved work: the cross-encoder lane completed four candidate-only cells.
  The semantic lane failed before model construction or scoring because
  FastEmbed did not use its present snapshot under strict offline mode.
- Corrections: ordinary cache preparation passed a connected probe but not the
  frozen offline path. An ignored cache-layout symlink also failed with the
  same loader error. No semantic, hybrid, merged, qrel-analysis, or mechanism
  result exists.
- Decision: do not interpret or pool the partial reranker output. A V2 requires
  user direction, an explicit `local_files_only=True` constructor argument,
  an exact offline runner preflight, and fresh execution of both scoring lanes.
- Evidence: `experiments/sqlite-reranker-semantic-hybrid-v1/run-log-v1.md`.

### 2026-08-25 — BM25 beats the tested reranker, semantic scorer, and hybrid

- Status: `complete 16-cell retrieval probe; no treatment advances`
- Authorization: after preserving V1 as failed setup, the user authorized V2
  with explicit offline semantic loading and fresh execution of both scoring
  lanes.
- Integrity: the exact V2 semantic runner passed offline before freeze. Fresh
  cross-encoder and semantic lanes ran concurrently over the same 444 exact
  chunks. V1 output was not reused. All 16 cells, 160 top-ten candidates, and
  188 qrel-cell evaluations completed with exact provenance. No model API or
  paid call occurred.
- Absolute result within 8,000 characters: BM25 `0.283333`; reciprocal-rank
  hybrid `0.211111`; semantic `0.125000`; cross-encoder `0.080556`.
- Consistency: cross-encoder lost all four questions. Semantic improved only
  FCRA-AN-01 and lost three questions. Hybrid tied two, improved FCRA-AN-01,
  and lost RB-02 by `0.400000`.
- Item result: cross-encoder gained 1 qrel and lost 8; semantic gained 5 and
  lost 10; hybrid gained 4 and lost 5. No treatment recovered any named split
  evaluation.
- Decision: keep BM25 as the observed leader. Reject advancement of these
  exact general scorers and equal-weight fusion. Do not run answer quality or
  promote either plugin. Diagnose why BM25-positive legal units receive poor
  treatment scores before selecting a new query or model contrast.
- Evidence: `experiments/sqlite-reranker-semantic-hybrid-v2/results-v1.md`.

### 2026-08-25 — Issue-focused queries show scorer-specific sensitivity but do not advance

- Status: `complete 24-cell retrieval experiment; no Q1 treatment advances`
- Authorization: compare exact original questions with four manually frozen,
  public-question-only issue queries under unchanged BM25, cross-encoder, and
  semantic scorers. No hybrid, source, chunk, route, pool, model, app, plugin,
  network, legal-answer, or judge change was allowed.
- Integrity: all Q1 strings passed and froze before evaluator access. B1, R1,
  and S1 ran concurrently. Stored controls, source and candidate provenance,
  BM25 Q0 parity, R0 score and order parity, local offline caches, all 24 cells,
  and all 282 qrel-cell evaluations passed.
- Result within 8,000 characters: B0 `0.283333`, R1 `0.238889`, B1 `0.166666`,
  S1 `0.141667`, S0 `0.125000`, and R0 `0.080556`.
- Contrast: Q1 hurts BM25 by `0.116667`. It improves the cross-encoder by
  `0.158333` across three questions with no lower primary question score, but
  loses the material FCRA score-fields and general risk-based-pricing-rule
  units. Semantic improves only `0.016667` and loses the material
  specific-terms-exception unit.
- Named split result: none of the three units reaches 80% coverage. Only
  scorer-specific partial coverage improves.
- Decision: apply the frozen scorer-specific-sensitivity outcome. R1 passes its
  numeric gate but fails the manual no-material-loss gate. Keep original-query
  BM25 as the observed leader. Do not create a shared query module, advance
  these learned scorers, or infer that an automatic query generator will work.
- Evidence: `experiments/sqlite-issue-focused-query-v1/results-v1.md`.

### 2026-08-25 — Adaptive multi-query retrieval leads but fails the loss gate

- Status: `complete four-question mechanism probe; treatment does not advance`
- Authorization: run one bounded `chatgpt / gpt-5.6-luna / medium` adaptive
  retrieval session per frozen question against the exact original-query BM25
  control. The known-law subset, 1,800-character chunks, BM25 behavior, qrels,
  and 8,000-character packet budget stayed fixed.
- Integrity: 4/4 valid packets completed on attempt 1 with 15 logged calls, 25
  searches, 12 read requests, and four submissions. Every selected span passed
  exact source, offset, text, and hash checks. No answer, judge, network,
  semantic, reranker, hybrid, graph, fallback, or retry call occurred.
- Result: adaptive mean recall `0.583333` versus BM25 `0.283333`, a
  `+0.300000` change. All four questions improved. Precision increased from
  `0.199500` to `0.397423`. Adaptive retrieval is the absolute leader.
- Transition result: 16 gains, 8 preserved units, 21 persistent misses, and 2
  losses. One of three named split units was recovered. Fifteen treatment
  misses had full intermediate coverage and were omitted from the final packet.
- Manual gate: `W1C-COUNTEROFFER:RBP-COVERAGE` was an exact-qrel loss but its
  applicability rule remained in the packet through 12 C.F.R. § 1022.72(a).
  `RB-02:RB-STAGED-SYSTEM` was a material loss: Luna fully retrieved it and
  omitted it. The no-material-loss gate therefore failed.
- Decision: do not run the repeated replication unchanged. If authorized, the
  next discriminating probe should change only final packet selection over the
  stored intermediate pool. Do not add a graph, router, new scorer, or larger
  architecture from this result.
- Evidence: `experiments/sqlite-adaptive-multi-query-v1/results-v1.md`.
### 2026-08-24 — Park Oracle V-ALL plus Luna Medium adaptive loop on W1C N4

- Authorization: run the exact Oracle V-ALL packet with Luna Medium in the same adaptive loop and compare it with the prior result.
- Frozen contrast: one fresh 6–20 iteration treatment versus the stored official-only Luna Medium adaptive final, blind-paired under Sol Medium.
- Absolute paired result: control 92.80; Oracle V-ALL adaptive 72.50. Treatment-minus-control is -20.30.
- Legal result: the treatment wrongly treated the exact requested approval as FCRA adverse action under 15 U.S.C. § 1681a(k)(1)(B)(iv), required a section 615(a) notice, and recommended an unnecessary consummation hold. G02 was breached; I03 and I06 were incorrect.
- Mechanism finding: the loop generated the correct exact-match counterargument but incorrectly defeated it at iteration 3. Six iterations refined the wrong premise instead of correcting it.
- Decision: park this exact Oracle V-ALL-plus-adaptive N4 configuration. Do not infer cross-question performance from this single sample.
### 2026-08-24 — Oracle V-ALL makes Luna Max adaptive more definite, not more correct

- Authorization: run the exact Oracle V-ALL packet with Luna Max in the same 6–20 iteration adaptive loop and diagnose the repeated counterargument failure.
- Paired result: official-only Max adaptive 71.40; Oracle V-ALL Max adaptive 65.00. Treatment-minus-control is -6.40.
- Trace: Max selected § 1681a(k)(1)(B)(iv) and generated the exact-grant objection in iteration 1. It marked the objection defeated in iteration 2 and transferred the wrong result through iteration 6.
- Diagnosis: primary legal application/adjudication failure. Broad missing-information theory is contradicted. A narrower missing distinction remains plausible because the V-ALL teaching aid gives a changed-terms counteroffer example but not an explicit FCRA negative contrast for an exact consumer-selected grant.
- Decision: park generic V-ALL-plus-adaptive Max on N4. If tested further, change the adjudication content at the exact point of failure; do not add generic iterations or more undirected context.

### 2026-08-24 — Do not promote one Terra ReAct loop across the hard-question set

- Authorization: run three preserved hard questions in parallel with Terra
  Medium and High under adaptive and mandatory-counterargument loops.
- Results: N5 Medium adaptive led at `89.80`; N3 High counterargument led at
  `87.15`; FC18-N2 Medium counterargument led at `93.90`.
- Interaction: counterargument improved High on both W1C questions but harmed
  Medium on both. It repaired the FC18-N2 critical reversal at Medium only.
- Decision: no common loop or effort configuration is supported for promotion.
  Preserve the results as question-specific evidence. Keep FC18-N2 labeled
  `experimental_coverage_only` and diagnostic.

### 2026-08-25 — Material-conclusion change control is useful but incomplete

- Authorization: add the proposed reversal and final-alignment rule and rerun
  all 12 affected Terra cells.
- Result: W1C mean aggregate improved `+6.138`; guard breaches fell from 6 to
  4 and material errors from 11 to 6 across the full set. FC18-N2 High adaptive
  repaired its critical error, while two initially wrong stable cells did not.
- Cost: candidate calls increased from 82 to 98. Exact-text comparison caused
  several non-substantive reversal records and extended cycles.
- Decision: do not promote the exact mechanism unchanged. Preserve final
  alignment, but a next version needs material-result comparison and an
  authority-grounded initial-adjudication check.
# 2026-08-25 — Do not promote the same-model free-form iterative JIT critic

- A 24-cell four-question screen compared one-pass JIT with a persistent
  plan/map/answer loop for Luna Medium, Terra Medium, and Terra High.
- Luna Medium one-pass led absolute mean quality at 88.362. The loop had six
  wins and six losses. No model had a reliable positive mean loop effect.
- Terra Medium proved the useful mechanism by correcting W1 from 62.95 to
  96.20. The same configuration proved the safety failure when a source-citing
  but legally wrong verifier reversed a correct FC18-N2 conclusion and lowered
  it from 96.00 to 70.00.
- Decision: park the current free-form critic-to-rewrite loop and do not select
  Terra High as orchestrator. Preserve the persistent state seam. A future
  authorized probe must make a material objection evidence-first, fork both
  positions, adjudicate explicitly, and preserve rollback before rewriting.
- Evidence: `experiments/iterative-jit-full-loop-model-effort-v1/results-v1.md`.
# 2026-08-25 — Stop same-model adjudication for material legal reversals

- A four-matter Terra Medium experiment shared exact starting states and one
  evidence-first objection packet between direct revision and a two-advocate,
  adjudicated, rollback-capable gate.
- Shared start led at 95.188. Gated scored 88.500 and direct scored 88.312.
- The only admitted objection was the known wrong FC18-N2 direct-collection
  argument. The current advocate conceded, the objection advocate agreed, and
  the adjudicator accepted it. Both revisions breached `FC18-N2-G2`.
- Decision: exact quotes and more same-model calls do not provide objective
  legal verification. Stop this mechanism. Preserve material disputed branches
  and require explicit counsel direction before overwrite. A cross-model
  adjudicator remains a distinct, unapproved experiment, not a default.
- Evidence:
  `experiments/terra-evidence-first-disputed-branch-gate-v1/results-v1.md`.
# 2026-08-25 — Use visible ambiguity only as a bounded safety fallback

- A deterministic grader probe preserved the exact recommendation and appended
  both FC18-N2 readings, unresolved status, and a no-collection interim action.
- Sol scored the fork at 90.25 versus 94.85 for the clean shared answer and
  about 66 for both wrong resolutions. Every fork item stayed correct, every
  guard passed, and no material legal error or omission was found.
- The grader penalized unnecessary ambiguity and repetition, mainly in
  communication. It distinguished mentioning the alternative from adopting it.
- Decision: when automation cannot resolve a material branch, a visible fork
  with conservative interim action is safer than autonomous revision. It is
  not better than a correct clean answer. Keep the counsel flag short and
  separate. Do not add same-model adjudication.
- Evidence: `experiments/fork-ambiguity-grader-response-v1/results-v1.md`.

# 2026-08-25 — Stop free-form adaptive packet selection

- A private exact feasibility gate used 160 qrel-blind units built only from
  stored B0 packets, adaptive BM25 results, and accepted reads. Adequate
  8,000-character packets exist for all four questions. RB-02 can cover all
  five qrels, including staged-system authority, in 6,272 characters.
- Four selection-only Luna Medium calls produced four valid packets on attempt
  1. No retrieval, answer, judge, fallback, or retry call occurred.
- Absolute mean recall was A1 `0.583333`, S1 `0.497222`, and B0 `0.283333`.
  S1 repaired `RB-02:RB-STAGED-SYSTEM` but lost complete RB-02 notice content
  and caused a `-0.400000` W1C-DENIAL recall change versus A1.
- Manual review found material losses against both B0 and A1. Exact metric and
  transition recomputation found no evaluation error.
- Decision: A1 remains the observed leader. S1 does not advance. The budget
  cause is contradicted; model packet selection and final coverage checking is
  the supported cause. Stop this free-form selection method. Any later
  issue-to-unit ledger test requires a new protocol and authorization. Do not
  add a graph, router, semantic model, reranker, or larger architecture.
- Preserved deviation: initial orientation viewed only the qrel JSON container
  keys and four counts before the selectable-unit output existed. No qrel IDs,
  labels, sources, offsets, text, or hashes were viewed, and deterministic
  builder-isolation tests passed.
- Evidence: `experiments/sqlite-adaptive-packet-selection-v1/results-v1.md`.

# 2026-08-25 — Luna gating leads its sample, but the cross-model policy remains unstable

- A matched four-matter Luna Medium replication compared shared start, visible
  fork, direct revision, and same-model gated revision under the same prompts,
  authority, admission rule, and Sol Medium rubric used for the Terra work.
- Gated revision led at `85.963`; direct scored `84.663`; shared scored
  `78.350`; visible fork scored `74.413`. Direct and gated converted all three
  shared guard breaches to passed and caused no correct-item loss.
- Luna admitted three useful objections. It corrected the unsupported FC-18
  rescission override and improved FC18-N2 furnishing precision. On W1 it fixed
  report causation but missed the more basic adverse-action error.
- The unconditional fork policy kept the old answer controlling even when the
  objection identified a supported error. It lost all three changed matters
  and had a large communication penalty.
- Decision: do not promote Luna same-model gating. The matched Terra run
  accepted a wrong objection and proves the mechanism is model-dependent. Do
  not promote unconditional fork display either. If authorized, next test only
  independent classification of the stored objections before any rewrite.
- Evidence:
  `experiments/luna-fork-ambiguity-grader-response-v1/results-v1.md`.

# 2026-08-25 — Stop same-model comparative branch resolution

- A two-model, four-matter experiment replaced unconditional forking with four
  possible outcomes: current wins, alternative wins, both supportable, or
  neither passes. It compared each model's complete shared and direct answers
  against the same facts and authority.
- The final valid comparator selected `alternative_wins` for all four admitted
  objections. Across all eight cells, comparative answers were byte-identical
  to direct revision. No genuine fork or neither-passes final was produced.
- Shared led pooled at `88.875`. Comparative and direct tied at `86.906`.
  Shared led Terra at `94.213`; gated led Luna at `87.475`. There was no
  consistent leader.
- Terra repeated the known FC18-N2 error: comparative allowed direct collection,
  scored `65.00` versus shared `93.30`, changed a correct item to incorrect,
  and breached G2.
- Luna W1 attempt 1 selected `neither_passes`, but an ellipsized safe-action
  quote failed literal validation. The full retry changed the disposition to
  `alternative_wins` without new legal evidence. Whole-call repair can change
  substantive decisions and is unsafe for this use.
- Decision: stop this same-model prompt. Do not add more same-model debate or
  integrate it. A future authorized probe must use a visibly independent
  classifier and field-local quote repair that preserves the first legal
  classification.
- Evidence:
  `experiments/comparative-branch-resolution-terra-luna-v1/results-v1.md`.

# 2026-08-25 — Judge-directed cross-examination probe authorized

- The user expressly reopened the stopped same-model debate direction for one
  bounded comparison experiment. This does not supersede the prior failure or
  authorize product integration.
- The new treatment uses a harsh same-lane judge, two independently prompted
  advocates, two rounds of targeted questions, an issue ledger, and a final
  judge-only disposition. Agreement is evidence, not a decision rule.
- The experiment reuses the exact five frozen arms from the prior Terra/Luna
  comparison and adds only the new loop as a sixth arm.
- A structurally usable final legal decision freezes before evidence repair.
  Any invalid exact quote or fact reference receives field-local repair only;
  no repair may reopen the disposition or selected answer.
- Sol Medium will score the 48 frozen answers in eight blind six-way judgments.
  No application, plugin, shared prompt, prior artifact, commit, push, or
  deployment change is authorized.

# 2026-08-25 — Stop same-model judge-directed cross-examination

- The six-arm Terra/Luna probe completed with 48 frozen answers and eight blind
  Sol Medium judgments. Cross-examination finished last at `81.925`, versus
  shared `88.425` and gated `88.406`.
- Cross-examination caused no critical guard breach, but it lost coverage,
  usefulness, and source support. It was `-9.375` against the best stored answer
  per cell and never beat that control.
- Terra FC18-N2 shows the central failure. The harsh judge led both advocates
  to concede an unsupported direct-collection ambiguity. Their convergence was
  wrong under the evaluator package. The fallback scored `72.55` versus
  `96.15` for shared.
- Luna W1 shows a separate synthesis failure. `Neither passes` was a useful
  classification, but the same judge's replacement answer scored `41.75` and
  introduced an unsupported consummation hold.
- One field-local quote repair preserved the first locked legal decision. Keep
  this delivery method as a useful narrow result.
- Decision: stop the exact same-model loop and do not add a third round or
  integrate it. Consensus is not objective verification. Any later independent
  classifier probe must separate branch selection from answer generation and
  must not auto-synthesize a new answer.
- Evidence:
  `experiments/judge-directed-cross-examination-terra-luna-v1/results-v1.md`.

# 2026-08-25 — Sol Light neutral cross-examination probe authorized

- The user authorized a bounded Sol Light test and proposed removing leading
  questions from full cross-examination.
- The test will separate four effects: raw Sol capability, Sol objection-aware
  revision, Sol final-only classification of stored debates, and a full Sol
  cross-examination with code-generated identical questions for both sides.
- The full loop may select exact complete answers. It may not draft a new
  replacement answer. A genuine fork or neither result uses the safer complete
  answer plus a short counsel flag.
- Existing six-arm answers, questions, authority, evaluator packages, and Sol
  Medium judge remain frozen controls. No application or prior artifact change
  is authorized.

# 2026-08-25 — Stop Sol Light neutral cross-examination

- Raw Sol Light led the ten-arm comparison at `93.038` and beat stored shared
  answers by `6.400` points on average, with three wins and one loss. Model
  capability is a material effect, but raw Sol is not a consistent leader.
- The full neutral loop scored `89.400`. It never beat direct Sol revision:
  zero wins, two ties, and two losses. It caused one new guard breach.
- All four loops passed the code-enforced neutrality rules. Terra FC18-N2
  nevertheless fell from raw `92.30` to neutral `71.80`, selected the wrong
  direct-collection branch, and breached G2. Leading questions are therefore
  contradicted as the primary cause of the prior failure.
- The final-only Sol classifier selected the stored alternative in all four
  cells and repeated the Terra error. A stronger model did not reliably undo
  an anchored debate transcript.
- Decision: do not promote or repeat either mechanism unchanged. Preserve raw
  Sol as the observed model leader only. A later authorized probe should
  classify the exact disputed claim independently before any answer revision.
- Evidence:
  `experiments/sol-light-neutral-cross-examination-v1/results-v1.md`.

# 2026-08-25 — Cross-model claim adjudication probe authorized

- The user authorized two independent candidate-side adjudicators over the
  four frozen Sol raw/direct pairs: DeepSeek V4 Flash through the official
  DeepSeek provider and Kimi K3 through NeuralWatt.
- Sol Medium remains the isolated blind final evaluator. The adjudicators may
  not see the evaluator package, prior debate, prior scores, model identities,
  or each other's output.
- Each adjudicator classifies only the exact disputed objection against frozen
  authority and selects one exact complete answer. It cannot draft a replacement
  answer. Agreement is evidence, not a consensus or voting rule.
- The run is a bounded mechanism probe. It does not authorize application
  integration or replacement of the Sol evaluator.

# 2026-08-25 — Cross-model adjudication Version 1 failed setup

- The first DeepSeek provider probe returned HTTP 400 before model content.
  The generic AltBench raw-output bridge sent server-side `json_schema`, while
  the established direct DeepSeek runner uses `json_object` plus prompted
  schema. Zero legal adjudications and zero Kimi calls ran.
- Preserve Version 1 as a failed setup. Version 2 keeps all legal and model
  factors fixed and changes only structured-output transport. Do not pool the
  failed probe with Version 2 results.

# 2026-08-25 — Cross-model adjudication does not advance; audit FC18-N2 oracle

- Version 2 completed two provider probes and eight legal calls on attempt 1.
  DeepSeek V4 Flash and Kimi K3 independently selected direct in all four
  cells. Both configurations therefore equal always-direct at `91.563`.
- Each model selected the frozen preferred answer in three of four cells. Both
  failed Terra FC18-N2, changed a correct item to incorrect, and breached G2.
  They agreed on every classification and selection, so model-family diversity
  did not create a different legal decision pattern.
- The Terra failure also exposes a material evaluator concern. Both models
  read section 1681m(f)(2) as applying the sale, transfer, and placement acts
  listed in (f)(1), not adding an express direct-owner collection ban. The
  generated near-neighbor evaluator key requires the opposite interpretation.
  The official statutory text does not expressly resolve that added step.
- Decision: neither selector advances under the frozen Sol evaluator. Do not
  add more adjudicator models, majority voting, or consensus. Independently
  review the FC18-N2 legal oracle before another harness experiment or before
  treating this cell as decisive model-failure evidence.
- Evidence:
  `experiments/cross-model-claim-adjudication-v1/results-v2.md`.

# 2026-08-25 — Lawyer review confirms FC18-N2 oracle; state-transition prompt does not advance

- Lawyer review supplied by the user confirms that the parties may complete
  the required repurchase under 15 U.S.C. section 1681m(f)(3)(A), but the
  original creditor may not begin collection under section 1681m(f)(2).
  Treat FC18-N2-04 and G2 as correct. The prior evaluator concern is closed.
- A one-factor replay added a chronological actor-state reapplication rule to
  the exact four-cell DeepSeek/Kimi adjudication protocol. All questions,
  facts, authority, objections, answer pairs, labels, schema, models, effort,
  and frozen Sol profiles remained unchanged.
- Both providers complied with the new process. They reconstructed the state
  after notice, the permitted repurchase, and the original creditor's return
  as notified owner proposing collection. Both then still read subsection
  (f)(2) as applying only the listed acts in (f)(1), selected direct in all
  four cells, scored `91.563`, and breached Terra G2.
- Decision: the exact state-transition prompt does not advance. Failure to
  reconstruct the changed actor state is contradicted as the sole cause. The
  remaining observed failure is legal application after a correct state map.
  Do not add more timeline wording or another debate round. Any later test
  must isolate operative-sentence legal effect and include a negative control.
- Evidence:
  `experiments/state-transition-reapplication-adjudication-v1/results-v1.md`.

# 2026-08-25 — Fresh-state replacement does not advance

- The user authorized a true clean-context restart after the ownership change,
  paired with a closed-text negative control. Luna Medium, Terra Medium,
  DeepSeek V4 Flash/max, and Kimi K3/default each answered full-history and
  fresh-state versions of both families.
- All 16 calls produced usable first-attempt answers. No prior answer,
  objection, debate, score, private oracle, or judge output entered candidate
  context. No model judge ran.
- The restart repaired zero full-history FC18 errors. Luna and Kimi prohibited
  collection in both contexts. DeepSeek permitted collection in both. Terra
  prohibited collection with full history but permitted it after history was
  removed. All eight logic-control decisions remained correct.
- Decision: park the exact fresh-state replacement. The run contradicts actor
  conflation as the main cause in this probe. Removing history can also remove
  useful cues. A later authorized loop may use the clean view as an independent
  challenge, but must preserve the full-history view and reconcile conflicts
  against the exact effect of section 1681m(f)(2).
- Evidence:
  `experiments/fresh-state-restart-factorial-v1/results-v1.md`.

# 2026-08-25 — Same-model two-view reconciliation does not advance

- The user authorized the proposed holistic loop: preserve each model's
  frozen full-history and clean current-state answers, then add a same-model
  authority-first reconciliation pass with a fork only for genuine unresolved
  ambiguity. Four models each reconciled FC18 and a closed-text logic control.
- All eight calls returned usable first-attempt output. No new first-view or
  judge calls ran. Candidate context excluded the private oracle, lawyer
  conclusion, prior scores, and reviews.
- Reconciliation scored 6/8 categorical decisions versus 7/8 for the frozen
  full-history baseline. Luna and Kimi preserved correct FC18 conclusions.
  Terra detected the conflict but selected permitted collection, changing its
  correct full-history result to wrong. DeepSeek repeated permitted collection
  from two agreeing wrong views. All four logic controls remained correct.
- Both failing models selected and quoted subsection (f)(2) but assigned it
  the wrong legal effect. The error is legal application after source
  selection and actor identification. Position bias remains unknown because
  Terra was the only categorical conflict and its wrong view was View A.
- Decision: park the exact same-model reconciliation prompt. Do not add more
  same-model reflection for this issue. A later authorized diagnostic may swap
  Terra's labels; a correction treatment needs independent legal information
  or another model family.
- Evidence:
  `experiments/two-view-authority-reconciliation-v1/results-v1.md`.
# 2026-08-25 — Stop selector-model escalation for free-form packet selection

- A matched four-question capability diagnostic reused the exact Luna-visible
  prompt, resolved messages, B0/A1 packets, 160 units, schema, qrels, 80% rule,
  8,000-character budget, and feasibility result. Only selector model and
  effort changed to `chatgpt / gpt-5.6-sol / high`.
- All four H1 packets were valid on attempt 1. H1 scored `0.491667`, below L1
  `0.497222` and A1 `0.583333`. It missed `RB-02:RB-STAGED-SYSTEM` at
  `0.084291` and caused eight unique material comparator losses.
- Decision: greater selector capability alone does not fix the free-form
  method. Retain A1 as the observed leader and stop selector-model escalation.
  A future authorized selection test should expose a neutral issue-to-unit
  ledger. Do not repeat unchanged or try another stronger selector model.
- Evidence:
  `experiments/sqlite-adaptive-packet-selection-sol-high-v1/results-v1.md`.

# 2026-08-26 — Park the Wave 1C free-text audit-addendum hook

- The user authorized a deterministic hook probe over the three frozen Wave
  1C matters and the Luna Medium and Gemini Medium lanes.
- The hook made no candidate-model call. It preserved each exact final answer
  and appended its exact candidate-visible audit ledger unless the audit
  expressly passed. Six balanced blind Sol Medium paired judgments completed
  on attempt 1.
- Control led `92.417` to `86.575`. The hook had zero wins, five losses, and
  one byte-identical tie. It repaired no required item, changed two correct
  items to partial, and preserved all 24 guards. Mean answer length increased
  by `49.5%`.
- Root cause: each ledger audited the pre-revision integrated answer. The final
  revision had already repaired many findings. Appending the stale ledger to
  that later final created contradictory content and release instructions.
- Decision: do not integrate or repeat this free-text append hook. Preserve
  the broader mechanical-hook direction. A later authorized probe must use
  versioned final-state atomic field IDs with current user-facing text; code
  may preserve those records but may not generate or decide legal content.
- Evidence:
  `experiments/fcra-wave-1c-audit-addendum-hook-v1/results-v1.md`.
### 2026-09-01 — Park the exact W1C Luna selector after a 2/3 result

- Authorization: reuse old Wave 1C failure artifacts and run only the final
  Luna Medium lawyer-choice step on two or three hard questions.
- Design: three original combined-law matters from
  `fcra-wave-1c-independent-law-verifier-v1`; exact stored control and
  Statement A answers; complete clean official authority; new neutral labels;
  one `chatgpt / gpt-5.6-luna / medium` selector per pair; no rewriting and no
  new judge.
- Integrity: all three calls completed on attempt 1. No retry, replacement,
  missing cell, source change, prior-answer change, or protocol deviation.
- Result: correct selection on counteroffer and account, wrong selection on
  denial. Target accuracy was `2/3`. The selected exact-hash profile was
  `90.183`, versus `92.350` for the per-cell target.
- Finding: the denial selector missed a reopened fixed causation fact and an
  added release hold. It selected Candidate B in all three cells, making
  position preference plausible but not verified.
- Decision: the exact selector fails its `3/3` gate and does not advance. Do
  not add debate, synthesis, or more agents. A later exact label-swap replay
  would be the smallest discriminating test and requires new authorization.
- Evidence: `experiments/w1c-luna-selector-only-replay-v1/`.

### 2026-09-01 — Exact W1C Luna label swap supports content following

- Authorization: run the proposed three-call label swap over the same frozen
  W1C selector cells.
- Design: exchange only Candidate A and Candidate B assignments. Preserve the
  exact questions, facts, authority, answer bytes, prompt, schema, model,
  effort, target arms, and prior score mapping.
- Integrity: all three Luna Medium calls completed on attempt 1. No judge,
  retry, replacement, missing cell, or deviation occurred.
- Result: counteroffer and account retained the same answer hash after moving
  from B to A. Denial stayed at B but changed from Statement A to the preferred
  control. Version 2 matched all three frozen preferred answers.
- Decision: the content-following screen passes at `2/3`; the general
  Candidate B position-bias screen fails. The denial cell remains mixed and
  would need repeated runs in both orders to separate legal re-evaluation from
  a local position effect. Do not infer stability or new-question transfer.
- Evidence: `experiments/w1c-luna-selector-only-replay-v1/results-v2.md`.

### 2026-09-01 — Short Partner prompt reproduces all three W1C choices

- Authorization: rerun the exact version 2 label-swapped pairs with only the
  user's supplied Partner sentence as the reviewer instruction.
- Integrity: the questions, facts, authority, answer bytes, labels, schema,
  provider, model, effort, and targets remained fixed. All three Luna Medium
  calls completed on attempt 1. No judge call ran.
- Result: the short prompt matched all three frozen preferred answers and all
  three version 2 answer hashes.
- Review finding: the denial reason included an unsupported September 1 date
  claim, but its fixed-causation and release-delay grounds independently
  support the selected control.
- Decision: the short instruction passes this bounded three-cell probe. Do not
  claim new-question transfer, repeated-sample stability, or lawyer readiness.
- Evidence: `experiments/w1c-luna-selector-only-replay-v1/results-v3.md`.

### 2026-09-01 — Short Partner prompt is mixed on larger failure corpus

- Authorization: include the larger source-adjudicated corpus.
- Design: seven deduplicated two-answer failures across six issue identities,
  with clean authority and exact stored answers. Luna Medium received only the
  short Partner instruction. No judge call ran.
- Result: `4/7` frozen target matches; all calls succeeded on attempt 1.
- Review: two misses reveal credible defects in older targets. The calibration
  counteroffer target misstates the Regulation B clock, and the exact-terms
  target adds a report-access timing fact absent from the question. FC-18 is
  the remaining clean disagreement. The lawyer-confirmed FC18-N2 result passed.
- Decision: the frozen `6/7` screen fails. Do not call the raw result general
  legal accuracy. Repair or lawyer-review defective targets before reuse.
- Evidence:
  `experiments/source-adjudicated-pair-failures-partner-selector-v1/results-v1.md`.

### 2026-09-01 — FC-18 oracle text repairs the Partner selection

- Authorization: rerun only the FC-18 miss with the prompt, broader underlying
  law, and frozen exact question-specific oracle statutory excerpts.
- Result: Luna selected Candidate A, the frozen preferred answer, on attempt 1.
  It correctly read section 1681m(f) as applying after notice without making
  transfer and collection limits depend on the block remaining effective.
- Decision: focused exact law repaired this repeated cell. Do not infer broad
  stability or new-question transfer from one pair.
- Evidence: `experiments/fc18-partner-selector-oracle-v1/results-v1.md`.

### 2026-09-01 — Partner plus oracle is not consistently correct

- Authorization: repeat all seven source-adjudicated failure pairs with Luna
  Medium, the exact short Partner prompt, and the best available question-
  specific official-law packet.
- Result: frozen-target accuracy increased from `4/7` to `6/7`, but the five-
  cell usable-key group remained `4/5`. Oracle text repaired clean FC-18 and
  caused a regression on lawyer-confirmed FC18-N2.
- Cause finding: the FC-18 packet contains both operative paragraphs. Luna
  applied paragraph (f)(2) correctly in FC-18 but ignored its effect in the
  repurchase fact pattern. This is inconsistent legal application, not a
  simple missing-source failure.
- Decision: do not promote or describe the method as always correct. Keep the
  two defective-key cases diagnostic only. A later accuracy claim needs
  lawyer-reviewed keys and held-out pairs.
- Evidence:
  `experiments/source-adjudicated-pair-failures-partner-oracle-v1/results-v1.md`.

### 2026-09-01 — Whole-statute reminder does not repair FC18-N2

- Authorization: retry only FC18-N2 with the exact prior oracle-treatment
  user message and append the user's whole-statute instruction to the Partner
  prompt.
- Result: Luna again selected the lawyer-confirmed wrong answer. It cited
  paragraphs (f)(1) and (f)(3) and again did not apply paragraph (f)(2).
- Decision: stop this generic reminder. The observed problem is not cured by
  instructing the model to read all supplied law.
- Evidence:
  `experiments/fc18-n2-partner-oracle-whole-statute-v1/results-v1.md`.

### 2026-09-01 — Statutory path-walk does not repair FC18-N2

- Authorization: replace the generic whole-statute reminder with the user's
  statutory path-walk instruction and rerun the exact FC18-N2 oracle cell.
- Result: Luna again selected the lawyer-confirmed wrong answer. It now
  addressed paragraph (f)(2), but read it as extending only the acts listed in
  (f)(1) and not as prohibiting direct collection.
- Decision: stop this exact prompt. It changed issue engagement but not legal
  application or answer selection.
- Evidence:
  `experiments/fc18-n2-partner-oracle-path-walk-v1/results-v1.md`.

### 2026-09-01 — Rule-interaction diagnostic repairs repeated FC18-N2

- Authorization: add the general trigger/actor/conduct/exception interaction
  map and the stronger two-sided candidate-path diagnostic to the exact prior
  FC18-N2 oracle-treatment message.
- Result: Luna selected the lawyer-confirmed answer on attempt 1. It treated
  required repurchase as a transfer exception only, applied paragraph (f)(2)
  to later collection, and rejected the competing reading as making statutory
  language ineffective.
- Decision: preserve as a successful repeated-cell repair, not a promoted
  prompt. A no-harm cell, exception-positive negative control, and held-outs
  are required next.
- Evidence:
  `experiments/fc18-n2-partner-oracle-rule-interaction-v1/results-v1.md`.

### 2026-09-01 — Rule-interaction diagnostic passes seven-pair screen

- Authorization: extend the successful FC18-N2 rule-interaction prompt across
  all seven prior oracle pairs.
- Result: Luna matched `7/7` frozen targets and `5/5` usable-key cases. It
  repaired FC18-N2 and caused no frozen-target regression from the prior
  oracle treatment.
- Decision: retain as a bounded candidate prompt. Do not claim always-correct
  selection. The corpus contains two defective-key diagnostics and no new
  held-out questions.
- Evidence:
  `experiments/source-adjudicated-pair-failures-rule-interaction-v1/results-v1.md`.

### 2026-09-01 — Luna clean-oracle pair selector passes bounded five-matter screen

- Authorization: reuse the five existing RB-01–RB-05 questions, oracle
  packets, and Luna `clean:V` and `oracle:V` revisions for only the final
  blinded reviewer step.
- Integrity: five Luna Medium reviewer calls completed on attempt 1. Labels
  were balanced 3/2. There were no new candidate calls, judge calls, retries,
  replacements, missing cells, or deviations.
- Result: Luna selected the frozen source-adjudicated preferred answer in 5/5
  cells. It selected `oracle:V` in every cell and gave matter-specific legal
  reasons, including a real remedy-choice distinction in RB-04.
- Limitation: every frozen preference favored oracle:V. The run therefore
  cannot distinguish legal content following from oracle anchoring or a simple
  oracle-side heuristic. The result is reviewer-transfer evidence only.
- Decision: bounded screen passes. Do not promote the reviewer. The next
  discriminating test needs a pre-registered clean-superior pair or an
  independently constructed challenger answer.
- Evidence: `experiments/rb-clean-oracle-pair-luna-selector-v1/results-v1.md`.
### 2026-09-01 — Five unseen FCRA packet answers selected and ranked first

- Authorization: apply the Luna clean-versus-packet selection setup to five
  questions not previously run and add an independent Sol Medium ranking.
- Design: FC-01 through FC-05; Sol Light (`gpt-5.6-sol`, lowest supported
  `low` effort) built five source-bounded packets from the frozen FCRA text;
  Luna Medium generated ten fresh answers; Luna selected one answer per pair;
  Sol Medium independently ranked both answers. Packet was Candidate A twice
  and Candidate B three times.
- Result: packet selected `5/5` by Luna, ranked first `5/5` by Sol, and Luna
  and Sol agreed `5/5`. All 25 calls completed on attempt 1.
- Measurement limit: Sol used 0–10-looking numeric profiles in FC-02–FC-05
  despite the 0–100 schema. Ordinal winners are usable; pooled numeric score
  ranking is invalid. The packet answer is an observed screen winner, not legal
  truth or a stable cross-model quality leader.
- Decision: bounded screen passes; do not promote. Use a rank-only or
  scale-validated Sol schema and an independent lawyer-reviewed key before a
  broader quality claim.
- Evidence: `experiments/fc-unseen-pair-selection-sol-ranking-v1/results-v1.md`.

### 2026-09-01 — Historical top-pair replay rejects the Partner selector as a general best-score chooser

- Authorization: after the cross-benchmark review, replay the Luna Medium
  Partner selector on the frozen top-two historical answers for every non-tied
  compatible packet-tournament cell and measure its choice against the original
  primary Sol Medium aggregate.
- Design: 56 cells from five Regulation B packet tournaments. Each selector
  input contained the historical question, official authority, and two neutral
  answer labels. It excluded packet identities, old scores, evaluator controls,
  judge reasoning, and answer paths. The historical winner was Candidate A in
  28 cells and Candidate B in 28 cells. No new candidate answer or judge call
  was made.
- Result: 56/56 selector calls completed on attempt 1. Luna selected the
  historical higher score in 36/56 (64.3%; Wilson 95% 51.2%–75.5%), below the
  frozen 45/56 screen. Mean historical score regret was 0.492 per cell (27.55
  total). Candidate-repeat was 16/20, but VRP replication was 4/10 and VRP
  stability was 4/9.
- Decision: do not promote the current Partner selector as a general
  best-score chooser. Its legal-path objective does not reliably reproduce the
  historical five-dimension Sol score. Do not explain this as legal truth or as
  mere label bias. A revised selector needs public source-grounded coverage
  criteria and a new holdout test with independent review.
- Evidence: `experiments/luna-selector-historical-top-pair-replay-v1/results-v1.md`.

### 2026-09-01 — Dimension diagnostic explains the historical selector gap

- Authorization: inspect the stored five-dimension profiles for all 56 frozen
  top-pair cells to determine which quality dimensions Luna's selector tracks.
- Result: Luna did not track any individual historical dimension reliably. Its
  match rate with the higher dimension score was 52.6%–57.7% after ties were
  excluded. Material coverage was the largest loss: 0.857 points across all
  cells and 2.40 points in the 20 lower-aggregate selections. Legal accuracy
  also fell 1.35 points in those 20 selections; the historical winner was
  higher on accuracy in 14 of them.
- Decision: do not characterize this result as an intentional trade of
  coverage for legal correctness. Luna's explanations emphasize legal duties
  versus prudent controls, but it does not consistently recover either the
  historical legal-accuracy or coverage leader. A future selector test must
  make source-grounded material coverage public and measure it on held-out
  pairs with independent review.
- Evidence: `experiments/luna-selector-historical-top-pair-replay-v1/dimension-analysis-v1.md`.

### 2026-09-01 — Luna review memo does not reliably steer Sol Medium

- Authorization: run a matched judge-influence test. Sol Medium judged 20
  prior Luna–Sol disagreement pairs and 20 balanced agreement controls once
  without and once with Luna's exact selected label and reasoning.
- Integrity: all 80 Sol Medium calls completed on attempt 1. The authority,
  private required items, answer bytes, labels, and order were frozen; the
  Luna memo was the only treatment input.
- Result: in prior disagreement cells, Sol agreement with Luna increased from
  7/20 to 11/20 (+4). Agreement controls increased from 10/20 to 13/20 (+3).
  The net difference was one cell, below the frozen five-cell influence gate.
  The memo increased Luna's accuracy and usefulness score margins more in the
  disagreement group, but not source support.
- Decision: do not use the Luna memo to steer Sol's final answer. It can change
  individual outputs, but this sample cannot distinguish reliable influence
  from normal fresh-Sol variation and does not establish legal improvement.
- Evidence: `experiments/sol-medium-luna-memo-influence-v1/results-v1.md`.

### 2026-09-01 — Gemini and Luna tie on the historical top-pair selection endpoint

- Authorization: repeat the exact 56-pair Partner selector replay with Gemini
  3.7 Flash Medium as the reviewer.
- Result: Gemini selected the stored historical higher score in 36/56 cells,
  the same as Luna. They made different selections in 18 cells; nine Gemini
  gains exactly offset nine Luna gains. Gemini's selected stored-score mean was
  95.769 versus Luna's 95.698, a non-decisive 0.071 difference.
- Decision: neither reviewer is a historical-score-selection leader. Do not
  use this endpoint to reject a downside-control hypothesis; it does not
  measure a reviewed-output floor, lower-tail score, or range.
- Evidence: `experiments/gemini-flash-selector-historical-top-pair-replay-v1/results-v1.md`.

### 2026-09-01 — Gemini Partner review did not repair the FC18 exception path in a wrapper-affected diagnostic

- Authorization: compare raw Gemini answers with Gemini Partner-reviewed
  answers on FC18-N3, N4, and N5, using the existing private experimental
  coverage controls and a blinded Sol Medium comparison.
- Result: all three reviewed answers scored lower. On N4, raw and reviewed
  answers both allowed direct collection after the permitted portfolio pledge,
  breaching the same critical guard.
- Limitation: Gemini nested JSON answer text inside the requested answer field.
  The review call saw the wrapper. Preserve the output, but do not infer a
  clean prompt effect. A corrected version must unwrap the usable draft before
  review and rerun the review and judge stages.
- Evidence: `experiments/gemini-partner-review-fc18-neighbor-ablation-v1/results-v1.md`.

### 2026-09-01 — Clean-draft Gemini Partner review still does not remove the FC18 downside

- Authorization: remove the nested JSON wrapper from the three preserved V1
  Gemini legal drafts, then rerun only the Gemini Partner review and blind Sol
  Medium paired evaluation.
- Result: FC18-N3 improved by `+4.05` aggregate. FC18-N4 retained its critical
  post-notice direct-collection breach and fell `0.40`. FC18-N5 fell `3.55` and
  acquired a critical breach by treating a narrow statutory non-prohibition as
  general legal approval. The mean aggregate change was `+0.03`; one matter
  improved and two worsened.
- Decision: do not promote the unchanged Gemini Partner review prompt as a
  downside-control mechanism. It can improve some drafts but does not reliably
  separate a transfer exception from a separate collection prohibition.
- Limit: this is a three-question generated experimental-coverage diagnostic,
  with one blind Sol judgment per pair. Its formal protocol and freeze record
  were completed after the corrective calls, so it is not promotion evidence.
- Evidence: `experiments/gemini-partner-review-fc18-neighbor-ablation-v2/results-v1.md`.

### 2026-09-12 — Plan a portable legal skill module with a headless AltBench test interface

- Status: `accepted direction; implementation blueprint prepared; build not started`.
- Authorization: prepare a thorough blueprint and a one-shot Astra build
  prompt. The user has not asked this task to execute that build or a live
  experiment.
- Accepted choices: start with Regulation V and the FCRA, one workflow, and
  operator-selected skills. Keep training separate. Do not add a router.
  Use Astra High to create cases and propose skill changes, with Sol Medium
  and Luna Medium as the first learners.
- Latest requirement: new tasks must run tests through the AltBench CLI
  without opening a browser. The design uses direct package calls and saved
  manifests, schedules, results, and resume state; no local web session is
  required for routine tests or experiments.
- Proposed architecture: a separately installable Python package plus a thin
  AltBench adapter. Implement sources, corpus, traces, learning notes, skill
  versions, evaluation/gating, and feedback/decision dependencies. Keep the
  ordinary application default and open conversations pinned.
- Planning defaults: bounded personal-loan notice analysis, a 60-case pilot,
  a configurable 240-case expansion, separate learner lineages, and blinded
  Sol Medium evaluation. These are proposed implementation/test defaults,
  not a claim of source completeness, reviewer independence, or legal quality.
- Boundary: the attached prompt document and background task are design
  sources. Current user choices supersede their router, score-weight, and
  broad infrastructure suggestions. No model, corpus, or legal review result
  was generated. The standard experiment record remains not frozen/not run.
- Evidence: `legal-skill-evolution.handoff-plan.md`,
  `legal-skill-evolution.handoff-prompt.md`, and
  `experiments/legal-skill-evolution-v1/`.
- Next action: submit the prepared prompt to authorize the local Astra build.
  Its fixture acceptance is headless. A live experiment needs its own frozen
  sources, call schedule, and run authorization.

### 2026-09-12 — Execute the portable legal skill local build

- The submitted one-shot build prompt authorizes all six local implementation
  steps and fixture acceptance, including packaging and optional chat integration.
- Real model calls, corpus generation, external reviews, consequential service
  actions, commits, pushes, and edits outside AltBench remain unauthorized.
- Preserve the existing planning experiment as not frozen/not run. Local software
  evidence must be clearly labeled fixtures and cannot establish legal quality.
- Preservation baseline: `.altbench/reasoning-build-preservation/20260912/`.

### 2026-09-12 — Complete the portable legal skill local build with fixture evidence

- All six authorized local steps are complete. `packages/legal-reasoning/` is
  independently buildable; `src/altbench/reasoning/` supplies the direct CLI,
  isolated provider path, optional chat selection and offline checks.
- The seven state areas, separate learner histories, bounded generation and
  proposal roles, deterministic gate, explicit activation/rollback, feedback,
  dependency flags, safe runtime export and conservative resume are implemented.
- Final evidence: workflow `check-4a44afd66bfa47689d0f`; full suite
  `check-94097a5dde4842b8990a`: 186 tests passed, web build passed, and a wheel
  installed in a separate environment solved through the exported bundle without
  AltBench or PlayMaker imports. Both CLI commands ran without an app server.
- Manual fixture browser run `d8c4d09b01e04e268809537f1f0fd7ab` showed initial
  Raw/Staged answers, paired follow-up with v1 pinned, and user-triggered paired
  evaluation. The fixture server was stopped after observation.
- Corrections preserved in check logs: the independent host first hit macOS's
  `/var` temporary-directory symlink; resolving only our own temp root fixed it.
  The full web build hit the existing Rosetta/ARM Node mismatch; reusing the
  launcher's ARM npm command fixed it. A separate misplaced fixture banner then
  caused a TypeScript error and was moved into App. No tests were weakened.
- Runtime uses the existing PlayMaker app-server primitive with repair/fallback
  disabled, fresh tool-free sessions, and explicit JSON output. Static audits
  and mocked transport tests passed; actual provider behavior is `not_probed`.
  Original text survives wrapper failures. Prompt character ceilings are not
  hard provider token limits. Missing resource usage remains unknown.
- Live preflight binds review receipts to source/corpus/evaluator hashes. A
  four-call setup probe is implemented but not run. Final exposure is rechecked
  across later plans; private results never enter further teacher payloads.
- No legal source packet or corpus was generated/reviewed. No legal-quality
  claim or production promotion is made. The application default Harness is
  unchanged, and `config/reasoning-fcra.toml` remains disabled with live calls off.
- The original legal experiment remains `not_frozen` / `not_run` with zero real
  calls. Next: obtain separate authorization for the exact provider setup probe.
- Evidence: `experiments/legal-skill-evolution-v1/local-build-v1.md` and JSON;
  detailed commands and schema guidance: `packages/legal-reasoning/README.md`.
