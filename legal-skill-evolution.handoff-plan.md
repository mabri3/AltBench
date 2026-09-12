# Portable legal skill learning — implementation blueprint

Status: **local implementation complete and fixture-verified; live model runs not authorized or started**.

Build evidence: `experiments/legal-skill-evolution-v1/local-build-v1.md`.
Operational commands and limits: `packages/legal-reasoning/README.md`.

Prepared for AltBench on 2026-09-12. This is the build specification for the companion `legal-skill-evolution.handoff-prompt.md`. The user has approved the direction and the three model choices. The present request authorizes preparation of this blueprint and the build prompt. Submitting the build prompt as a new instruction will authorize its stated local build scope.

## 1. Result to build

Build a reusable Python module that learns better legal procedures from cases and recorded results. Integrate it with AltBench. Make the **AltBench CLI the main interface for tests and experiments**. A new task must be able to run, inspect, and resume the work without opening a browser or starting the web servers.

The complete path is: import sources and cases → run the selected learner → evaluate frozen answers → distill training results into learning notes → have Astra propose one skill change → test that change → accept or reject it → use an explicitly selected version → record feedback and dependencies.

The learned asset is a versioned skill written in Markdown. “Training” in this build means improving those instructions. It does not change model weights.

### Simple explanation

Astra writes a practice book. Sol and Luna each try the exercises. We record their mistakes. Astra changes one instruction in the book. We then test the new book on separate exercises. A better book is saved. A worse book is kept in the history but is not selected. The final exam stays closed until the practice is finished.

### Accepted choices

| Choice | Specification |
|---|---|
| First host | AltBench, in this repository. |
| Later host | Counsel OS or another Python host. Do not change that project in this build. |
| First subject | Regulation V and the Fair Credit Reporting Act (FCRA). |
| First workflow | Federal consumer-credit decision notices for an in-house product lawyer. |
| Selection | The operator selects the workflow, skill, version, and learner. No router. |
| Separation | Each workflow and skill has separate cases, learning notes, proposals, and results. |
| Teacher | `chatgpt / gpt-6-astra / high`. |
| Learners | `chatgpt / gpt-5.6-sol / medium` and `chatgpt / gpt-5.6-luna / medium`. |
| Training method | Offline, prompt-only skill evolution. Runtime does not consult the learning wiki. |
| Main test interface | `uv run altbench reasoning ...`, directly in the terminal. |
| Quality objective | Best legal answer under the existing five dimensions. Report cost separately. |
| Runtime behavior | No hidden stronger model, automatic repair model, or automatic skill change. |

### Working defaults supplied by this plan

These are concrete, reversible design choices. They do not require another interview before building.

- Bound the first pack to a U.S. lender making unsecured, closed-end personal-loan decisions. Include adverse-action and related risk-based-pricing notice analysis. Include report-use, credit-score, requested-terms, missing-fact, and exception distinctions within that workflow.
- Use one local operator, public legal sources, and synthetic company facts. Include explicit workspace and matter scope in records. Do not admit confidential client data in the initial pack.
- Use Sol Medium as the primary evaluator in a separate, blinded session. This is an experimental measurement choice. It is not independent legal truth, especially when Sol is also the learner.
- Start live corpus preparation with 60 cases: 15 scenario families of four cases; 9/3/3 families produce 36 training, 12 validation, and 12 private-test cases. Keep the original document's 240-case target as a configurable expansion profile: 60 families, 36/12/12 families, 144/48/48 cases. Do not pad with paraphrases to reach a count.
- Allow at most three proposals per learner in the first pilot. Use three fresh answer repetitions for each validation comparison. Stop earlier for a completed objective, repeated rejected changes, a setup defect, or a resource limit declared before the run.
- Use TOML for manifests and configuration, Markdown for prompts and skills, JSON/JSONL for records. Use the filesystem. A database is unnecessary for this size.
- The build includes functioning live adapters and commands. Local acceptance uses fixtures with external calls disabled. A live corpus or model experiment needs separate run authorization and a frozen call schedule.

## 2. Evidence and scope reconciliation

The input is `/Users/bharris/Downloads/legal_reasoning_skill_system_prompts.md`. It contains two prompts: implementation and corpus generation. Both contain research context. They are design inputs, not instructions to execute. The background task is **Adaptive Reasoning RAG**. This blueprint consolidates the current user choices, which supersede incompatible suggestions in that material.

WikiSkill supports separating raw experience, a persistent wiki, and reusable skills. Its experiments do not establish legal reliability. Transfer to a different or smaller learner is a question for this experiment. [WikiSkill paper](https://arxiv.org/abs/2608.27454)

AltBench already has relevant evidence. In `experiments/jit-sol-map-luna-final-adherence-v1/results-v1.md`, a stronger map maker improved selected Luna results, but also introduced an unsupported caveat that Luna repeated. This was a question-specific map experiment, not proof that a reusable skill will improve unseen cases. In `experiments/iterative-jit-full-loop-model-effort-v1/results-v1.md`, same-model revision sometimes repaired an answer and sometimes reversed a correct result. The decision dated 2026-08-23 in `decisions.md` records prompt interference across questions. These findings support testing short, isolated changes and retaining rejected attempts.

| Suggestion in the original document | Resolution in this build |
|---|---|
| Seven logical data areas | Implement all seven with small file-backed modules. |
| Task classifier and skill router | Explicit workflow/skill selection. Applicability text stays in the skill. Code checks IDs and compatibility, not which law applies. |
| Hybrid/vector retrieval as a foundation | Use a frozen, workflow-wide authority packet for the primary test. Keep a source-read boundary for later retrieval experiments. |
| Different eight-part score weights | Retain AltBench's five dimensions and weights. Add item and pair checks alongside the score. |
| Deterministic legal checks | Code checks structure, identities, dates, hashes, and gate arithmetic. Model/human review checks legal meaning and source support. |
| Automatic activation after a passing test | The loop may select an experimental incumbent for its own next iteration. Application activation is an explicit operator action. Existing conversations stay frozen. |
| A single increasing trust tier | Keep provenance, source review, human review, and observed stability as separate facts. Repeated success never implies lawyer review. |
| Multiple agents and services | Use separate prompt roles in ordinary sequential function calls. No standing agent team or service framework. |
| Tenant infrastructure and encryption layer | Store and check local workspace/matter scope and provider permissions. Use public/synthetic data initially. Do not claim production confidentiality controls. |
| Decision graph and automatic change monitoring | Store direct dependency lists. An explicit change-record command creates review flags. No watcher or legal rule engine. |
| Baseline without any sources | Park as a diagnostic. All primary arms receive the same complete source packet. |
| 240 generated cases immediately | Implement that capacity; use the smaller reviewed pilot before paying for expansion. |

## 3. Legal workflow and authority boundary

Use workflow ID `fcra-credit-notices`. Use skill ID `consumer-credit-notice-analysis`.

The work product answers: given the facts of a consumer credit decision, what consumer-report-related notices or disclosures need analysis, what facts control that answer, what authority supports it, and what should product counsel do next?

The source mapper must cover the portions relevant to this bounded workflow, including definitions and cross-references. Starting authority candidates are:

- FCRA definitions in 15 U.S.C. § 1681a, including the relevant consumer-report and adverse-action definitions.
- FCRA § 615, 15 U.S.C. § 1681m(a), relevant distinctions in (b), and risk-based-pricing provisions in (h).
- The cross-referenced credit-score disclosure provisions in 15 U.S.C. § 1681g(f).
- Regulation V, 12 C.F.R. §§ 1022.70–1022.75, and relevant Appendix H material.
- Only those ECOA/Regulation B definitions or interpretations needed to resolve an incorporated or adjacent concept. Import their actual operative text before scoring that concept. Do not turn the first pack into a complete Regulation B workflow.

This is a source acquisition list, not a completed legal key. The statute and Regulation V contain distinct notice requirements and exceptions. The mapper must preserve those distinctions. [Current U.S. Code § 1681m](https://uscode.house.gov/view.xhtml?req=%28title%3A15+section%3A1681m+edition%3Aprelim%29), [CFPB Regulation V scope](https://www.consumerfinance.gov/rules-policy/regulations/1022/70/), [notice requirements](https://www.consumerfinance.gov/rules-policy/regulations/1022/72/), [notice content and timing](https://www.consumerfinance.gov/rules-policy/regulations/1022/73/).

Exclude full mortgage, auto-dealer, credit-card account-review, employment, tenant-screening, furnishing/dispute, identity-theft, prescreening, state-law, and litigation workflows. Include boundary examples that identify these exclusions without pretending to decide excluded law. An exclusion from this pack is not a finding that no legal duty exists.

Freeze the legal as-of date only after checking the actual source versions. Store retrieval time separately from legal effective dates. The existing `samples/RegVFCRA.txt` and `samples/fair-credit-reporting-act-0918.txt` are useful historical inputs. They are not proof that the text is current. Never invent an effective date from a download date.

For every scored item, record the operative section, definitions, exceptions, required cross-references, exact candidate-visible text, and a private support explanation. A valid source ID does not establish that the source supports the proposition. Missing coverage is a setup defect. Resolve it before a live scored run.

## 4. Architecture and portability

Use a package under `packages/legal-reasoning/`, with import name `legal_reasoning`. It must build and install without importing AltBench or PlayMaker. AltBench supplies the host adapters. The same exported workflow pack must also work in a small standalone example host.

```mermaid
flowchart TD
    CLI[AltBench CLI] --> Host[AltBench adapter]
    UI[AltBench chat] --> Host
    Host --> Core[legal_reasoning package]
    Core --> Sources[Frozen authority versions]
    Core --> Skills[Selected skill version]
    Core --> Learner[Sol or Luna adapter]
    Learner --> Trace[Immutable run records]
    Trace --> Train[Training-only learning notes]
    Train --> Astra[Astra proposal role]
    Astra --> Candidate[Isolated candidate version]
    Candidate --> Validation[Private validation runner]
    Validation --> Gate[Recorded gate decision]
    Gate --> Skills
    Core --> Feedback[Feedback and decision records]
```

The arrow from the gate selects an incumbent inside an experiment. It does not change an open chat or the application default. The runtime model receives the selected skill, permitted facts, and authority. It receives no wiki, proposal history, answer key, or evaluator findings.

### Proposed files

```text
packages/legal-reasoning/
  pyproject.toml
  src/legal_reasoning/
    contracts.py          # typed records and the few host boundaries
    storage.py            # scoped file store, immutable objects, events
    authority.py          # source versions, units, references, date checks
    corpus.py             # import, generation pipeline, split and coverage checks
    runtime.py            # assemble permitted context and invoke one learner
    evaluation.py         # blind payloads, result validation, gate arithmetic
    evolution.py          # training, learning notes, proposals, isolated versions
    feedback.py           # feedback eligibility and decision dependencies
    bundles.py            # explicit runtime/research export and import
  examples/standalone_host.py
  tests/
src/altbench/reasoning/
  adapters.py             # existing provider and trace integration
  cli.py                  # headless command handlers
  api.py                  # small optional web-facing adapter
workflows/fcra-credit-notices/
  workflow.toml
  source-plan.md
  corpus-plan.toml
  prompts/                # corpus roles, maintainer, proposer, evaluator
  skills/consumer-credit-notice-analysis/
    v1/manifest.toml
    v1/CORE.md
    v1/PURPOSE.md
    v1/adapters/sol-medium.md
    v1/adapters/luna-medium.md
config/reasoning-fcra.toml
tests/fixtures/reasoning/ # invented mechanics fixtures, visibly labeled
tests/test_reasoning_cli.py
tests/test_reasoning_integration.py
```

File names may be consolidated where responsibilities remain clear. Do not create one class for each noun or one service for each role. Keep the public package API small.

### Reuse and concrete integration points

| Existing file or boundary | Use or required change |
|---|---|
| `src/altbench/cli.py` | Dispatch `reasoning` before the existing web-launch path. Keep plain `altbench` behavior. Headless commands must never start Uvicorn, Vite, or a browser. |
| `src/altbench/contracts.py` | Map `ModelChoice`, `ModelCallResult`, and `SourceRecord` through the adapter. Do not import them into the package. |
| `src/altbench/providers.py` | Reuse provider factories and allowlisted credential handling. Add only narrow local glue if needed. |
| `src/altbench/trace.py` | Reuse redaction and host trace references. The new package must enforce write-once finalized objects itself; the existing artifact writer permits replacement. |
| `src/altbench/judge.py` | Reuse rubric names, weights, and blindness principles. Its current web-search Codex runner is not a closed-source corpus evaluator. Add a separate tool-free evaluator adapter for this experiment. |
| `src/altbench/api.py` | Add small skill-list and run-selection hooks. Do not embed the evolution loop in endpoint code. |
| `src/altbench/harness.py` | Freeze selected skill context with each run. Keep ordinary Raw/Staged behavior intact. |
| `web/src/App.tsx`, `web/src/types.ts`, `web/src/api.ts` | Add explicit workflow/skill/version selection and visible run identity. Reuse existing chat and prompt UI. |
| Root `pyproject.toml`, `uv.lock` | Add the local package dependency through the existing build system. No new package manager. |
| `.agents/skills/run-altbench-experiment/` | Use its common evidence record. Do not rewrite historical experiments. |

The present plugin host has source, research, retrieval, reranking, and prompt-stage slots. A complete learning lifecycle is broader than a prompt stage. Do not force it into a plugin or add a second generalized plugin host.

### Small host contracts

Define ordinary typed records and protocols. These names describe the required behavior; adapt them to normal Python conventions during implementation.

| Boundary | Required behavior |
|---|---|
| `ModelRunner.run(request) -> ModelResponse` | Request includes role, exact model/effort, rendered messages, optional schema, call ID, and observable execution restrictions. Response includes original text, parsed value if valid, all visible attempts, and usage/diagnostics. |
| `AuthorityReader.read(scope, version_ids, unit_ids) -> SourceSlice[]` | Return only explicitly allowed, pinned source versions with pinpoint metadata. No unscoped filesystem read. |
| `EventSink.append(scope, event) -> receipt` | Append an event and return its persisted identity. Record failures; never fabricate success. |
| `ArtifactStore.put_once(scope, bytes, metadata) -> artifact_id` | Create an immutable object; identical content may reuse a content hash. Different content may not replace an existing finalized ID. |

`solve`, `run_baseline`, `run_evolution`, `evaluate`, `record_feedback`, and `impacted_decisions` are package functions composed from these boundaries. The CLI and web adapter call these same functions. Do not implement a second algorithm in the CLI.

The standalone host supplies in-memory or local-file implementations and a fixture model. A packaging test installs the built wheel in a temporary environment without AltBench/PlayMaker, imports a runtime bundle, and runs the same solve function. Passing this test proves portability of the implemented path, not compatibility with an unmodified Counsel OS application.

## 5. Data, scope, and visibility

Use versioned JSON records and JSONL event logs. Keep public workflow templates in Git. Keep run state under ignored `.altbench/reasoning/`. Keep real private test content outside exported runtime bundles and outside any model-visible directory or index. The operator owns that private storage location; prompts never choose paths.

Every record includes `schema_version`, stable ID, `workspace_id`, `workflow_id`, and relevant `matter_id`, `skill_id`, or `learner_lane_id`. IDs are validated identifiers, never arbitrary paths. Reject traversal, symlink escapes, cross-workflow references, and incompatible schema versions.

| Record | Minimum content |
|---|---|
| Authority version | Source identity/type/weight, jurisdiction, canonical and final URL, citation, publication/effective/supersession metadata with evidence or unknown status, retrieved time, text hash, legal-unit paths, direct relationships. |
| Public case | Case ID, workflow, as-of date, question, supplied facts, permitted source snapshot, requested response type. Keep evaluator-derived issue lists and decisive-fact labels private. |
| Private case key | Scenario family, split, normalized/decisive/missing/flip facts, expected outcomes and acceptable range, prohibited claims, required authorities and support text, protected slices, pair IDs, assertions, provenance/review records. |
| Run | Exact configuration, role, model/effort, input/skill/source hashes, exposure IDs, attempts, answers, diagnostics, timing, token and cost metadata, completion/integrity state. |
| Learning pattern | Observation, hypothesized cause and confidence, evidence trace IDs, successful comparison, corrective procedure, limits, source references, status, contradictions, first/last observation. |
| Skill version | Core and adapter hashes, parent version, scope, source dependencies, proposal ID, validation receipts by exact model and effort, experimental/review status. |
| Proposal | One target skill, parent hash, one bounded diff, evidence pattern IDs, rationale, expected improvement, possible regressions, permitted file list, outcome receipt. |
| Feedback | Original answer/version, edit or correction, type, author/review status, permission scope, eligibility decision, links to derived artifacts. |
| Decision | Recommendation, product/matter, facts/assumptions, authority and skill versions, actual approval status/actor, review date, direct dependency list, supersession link, review flags. |

Expose separate public-case and private-key types. Never serialize a combined “case” object into a learner prompt and then try to remove sensitive fields. Test the full assembled input with private sentinel values.

### Role access

| Role | May read | Must not receive |
|---|---|---|
| Learner | Current public question/facts, permitted authority, selected core/adapter, its isolated conversation history | Case key, expected answer, private checks, learning wiki, judge findings, other arm history |
| Corpus generator/challenger | Source packet, assigned scenario plan, assigned draft/key in a fresh session | Prior benchmark answers, learner rankings, other split's cases |
| Wiki maintainer/proposer | Training-only traces and judgments, eligible feedback, same-lane patterns, incumbent skill, sanitized proposal history | Validation case content or item results; private-test content or results |
| Validation runner/evaluator | Its public cases, private keys, frozen anonymous outputs and source packet | Training wiki, proposal rationale, model/harness identity, earlier scores |
| Final-test runner/evaluator | Sealed final cases/keys and frozen outputs | Tools that alter skills, sources, or the training state |
| Local operator | Permitted full records through explicit inspection commands | No additional user role system is required |

Validation supplies only a gate disposition and coarse reason categories to the proposer. Full per-case validation evidence remains in the private evaluation record for the operator. Training judgments may inform later offline proposals; live chat evaluation must never alter its conversation or configuration.

Use tool-free, isolated model calls. A prompt that says “do not read the test set” is insufficient. Verify the actual provider path, including fallbacks. The current PlayMaker ChatGPT app-server path disables tools, but its one-shot fallback and JSON-repair behavior also need an explicit audit. Do not silently allow a fallback with broader file access or an uncounted model call. If isolation cannot be enforced through the selected adapter, block that live role and leave a concrete adapter defect; complete fixture verification. This is a local single-operator boundary, not a claim of OS-level multi-user security.

## 6. Corpus generation and freeze

Implement the generator as a resumable sequence of ordinary role calls:

1. **Map sources.** Build a reviewed scope list, legal-unit index, proposition/source matrix, and known gaps. Relationships are stored edges, not executable legal rules.
2. **Plan families.** Identify decisive factors, positive/negative outcomes, missing facts, misleading labels, exceptions, and interaction cases. Assign whole families to splits before drafting examples.
3. **Generate.** Astra High produces source-linked drafts and private keys for one family at a time.
4. **Challenge.** A fresh Astra High session looks for unsupported conclusions, invented facts, false minimal pairs, and exceptions. Same-model challenge is review evidence, not independent truth.
5. **Verify.** Check every material proposition against the exact frozen legal text. Code verifies references/quotes/versions; a model or human reviews legal support and acceptable answer ranges. Store disagreements and resolutions.
6. **Audit and freeze.** Check family and pair separation, duplicate provenance, public/private payloads, missing coverage, distribution, and review status. Freeze only the accepted, fully enumerated set. Retain rejected and unresolved cases separately.

At least one case in each proposed family should exercise a positive/negative distinction; missing-fact and exception coverage is spread across the scope matrix. Cases may belong to several challenge slices. Four cases per family is a planning count, not permission to omit a needed branch. Adjust the count and protocol before freeze if the legal map requires more.

Split by material scenario family and factor combination. Place both members of a minimal pair in the same split. Broad skills can occur in all splits, but materially identical stories and templates cannot. Use origin lineage and normalized comparison fingerprints to flag near duplicates. Require a semantic review of suspicious matches; a string similarity check is not proof of no leakage.

Maintain an exposure registry for this project. Previously tested questions, examples used in skills, and their near duplicates remain training or regression material. Do not call old AltBench questions unseen. A second workflow in tests uses invented nonlegal facts to prove storage isolation, not a second delivered legal domain.

Final-test cases are created in isolated role calls and stored without displaying their content to maintainer/proposer roles. Only a coverage manifest and hashes are public. Final evaluation consumes a sealed test set after both learner lineages are locked. The set cannot be reused to select another skill. Any later diagnosis that exposes test details retires that set for selection purposes.

Use separate labels: `raw_synthetic`, `source_linked`, `model_source_checked`, `human_reviewed`, plus review receipts and a separate stability record. Generated material is experimental coverage until review supports more. Do not overwrite AltBench's existing `evaluator_ready` definition, which has additional reference-answer and external-review requirements. Do not add an Opus call or another teacher by implication. Prepare the existing external-review handoff if that status is later requested.

Provide both an all-private research import format and the safe public projection. The runtime exporter includes neither keys nor hidden challenge annotations.

## 7. Skills and the runtime path

`CORE.md` contains purpose, applicability, fact handling, an ordered analysis procedure, source checks, meaningful branches, missing-fact handling, common failure modes, and answer checks. Legal policy remains prose in this file and the configured answer prompt. Code does not decide which notice is legally required.

`PURPOSE.md` maps each material instruction to its source, motivating pattern, proposal, and validation receipts. It is for maintainers; runtime does not need the learning history. Adapters contain execution guidance such as field conventions and concise reminders. They cannot silently change legal rules. Every adapter hash is tested with the core. Structural checks enforce permitted files and hashes; semantic review is still needed to detect a substantive adapter change.

Keep immutable version directories. Store the operator's selected version in a small separate pointer record. A frozen run resolves the pointer once and stores the exact version and content hashes. Activation and rollback create events and affect new runs only.

Start both learners from the same `v1` core. Give each learner a separate optimization lineage, wiki, and selected incumbent. A change found for Luna does not silently change Sol. A core may remain model-independent while evidence about its performance remains model-specific. Reusing a proposed version across learners is an explicit transfer test.

The primary runtime call receives:

1. The frozen core legal-assistant instructions.
2. The selected skill core and exact model adapter, if the arm uses a skill.
3. The case's actual supplied facts and question.
4. The same frozen workflow-wide source packet used by the control.
5. That arm's isolated history for a follow-up, if applicable.

Make one learner call for the first answer in the primary experiment. No separate extractor, planning teacher, model verifier, or formatter assists that call. Analysis and checks are instructions within the selected skill. This keeps the skill as the changed factor. Store only observable text, tool events, and metrics; do not claim provider-internal reasoning access.

The initial closed-source experiment uses a complete bounded packet shared across cases and arms. A teacher must not select a question-specific packet with knowledge of the private key. If the packet exceeds a model's context, stop preflight and revise the design; do not silently truncate different material for different models. Retrieval methods remain a later, separately named comparison.

If a provider returns usable text with a malformed wrapper, preserve and display it with diagnostics. Do not silently regenerate a better answer. A failed source load or trace write in an ordinary chat still permits a best-effort answer. In an experiment, the same event may invalidate that cell's evidence or prevent skill acceptance. Distinguish answer availability from experimental integrity.

## 8. Learning notes, proposals, and acceptance

Run the complete loop independently for each learner:

1. Freeze the source/corpus/prompt/configuration versions and the current incumbent.
2. Run that learner on the declared training cases. Evaluate frozen training answers in separate sessions.
3. Give the maintainer a stratified sample of failures and successes. Default maximum: five failure traces and three success traces, with the sampling schedule saved.
4. Astra High adds or updates learning patterns. Require trace evidence and an uncertainty label for a proposed cause. “The model ignored the rule” is not an established cause unless the actual input and intermediate/final output support that claim.
5. Astra High proposes one change to the selected skill. It reads relevant rejected changes first. It receives training evidence and a sanitized history, not private validation results.
6. Apply the diff in a new isolated candidate directory. Check parent hash, scope, allowed files, source references, and patch size. Reject path escapes, executable files, scoring changes, and attempts to change several skills. `PURPOSE.md` may accompany one core/adapter change as provenance for the same proposal.
7. Run a fresh matched validation comparison of candidate and incumbent on the exact target learner. Freeze and judge the outputs before any selection decision.
8. Code computes the gate from validated judgments and review records. Store `accepted_experimental`, `rejected`, `needs_review`, or `invalid_setup`, with reasons and all per-case evidence.
9. If accepted, select the new incumbent only within that optimization run. Preserve every proposal, rejected patch, wiki update, and gate result. Never roll back the wiki with the skill.
10. Lock the chosen versions for both learners. Run the private final test as a terminal campaign. Save its result without modifying the skills.

Pattern maintenance is modest: stable IDs, normalized duplicate flags, proposed merges, contradiction links, and last-reviewed metadata. A `wiki check` command reports stale source references and duplicate/contradictory records. It does not delete or rewrite patterns autonomously.

### Proposed pilot gate

Freeze this rule before live optimization. A later change creates a new protocol version; it cannot rescore an old run into a success.

- The setup, source coverage, isolation, output provenance, and scheduled cells are valid and complete. Missing results are not legal-quality zeros.
- The candidate has a higher pooled weighted aggregate than the incumbent, with a positive aggregate difference in at least two of the three fresh repetition blocks. Use equal weight per scenario family, then equal weight for its cases and repetitions. Do not count repeated answers as new cases.
- No newly confirmed material legal error or critical-guard breach occurs relative to the incumbent. Flag uncertain findings for review; do not turn a judge's unsupported accusation into legal truth.
- Each protected slice's mean legal accuracy and material coverage is no lower than the incumbent's. Citation-support item rate and minimal-pair consistency are also no lower. Report the full profiles even if these checks block acceptance.
- Required-item losses, contradictory reviewer findings, an invalid score scale, or a claimed gain that cannot be distinguished from a known measurement defect produce `needs_review` or `invalid_setup`, as appropriate. The gate does not average away a legal disagreement.
- The exact model, effort, core, adapter, source pack, and evaluation method match the proposed activation receipt.

There is no arbitrary fixed `min_delta` and no cost penalty inside the legal score. A rejected candidate may still be the observed aggregate leader. Report that fact separately from its failure to meet the consistency/acceptance rule. A passing experiment does not change the application default or establish production legal reliability.

Stop after three proposals per learner, two consecutive rejected proposals, no admissible new hypothesis, a predeclared resource ceiling, or a setup fault. Do not keep adding instructions that move the same failure between cases. A stopped experiment with a usable incumbent and a clear negative result is a valid outcome.

## 9. Evaluation and the first experiment

The primary scientific question is whether the offline learning cycle improves the selected learner beyond the starting skill on new scenario families. A second question is how much either skill helps compared with the same learner given only sources and the core legal-assistant prompt.

Use three conditions for each of Sol Medium and Luna Medium:

| Condition | Input |
|---|---|
| `sources_only` | Shared legal-assistant prompt, facts, and frozen authority; no skill. |
| `seed_skill` | Same input plus the starting `v1` core and that learner's adapter. |
| `evolved_skill` | Same input plus that learner's frozen selected version. If nothing advances, record that it is still `v1`. |

The primary contrast is `evolved_skill - seed_skill` within each learner. The secondary contrast is `evolved_skill - sources_only`. Report Sol and Luna's absolute scores too. Do not infer a skill effect from comparing a cheap model with a skill against a strong model without one. Do not pool the two independent learning histories into one universal skill claim.

If no version advances, `evolved_skill` is an alias of the identical seed configuration. Reuse that condition's frozen final-test outputs and report no learned version change. Do not generate another identical arm and call random answer variation an evolution gain. Resolve this alias in the sealed final schedule before any final-test call.

Retain the current score weights:

| Dimension | Weight |
|---|---:|
| Legal accuracy | 30% |
| Material issue coverage | 25% |
| Practical usefulness/actionability | 20% |
| Source support/traceability | 15% |
| Communication quality | 10% |

The evaluator assesses required items, material errors, source support, uncertainty, and minimal pairs as additional findings. Code verifies citation existence and pinpoint resolution. Semantic review determines whether a citation supports a claim and whether the conclusion applies to the facts. Minimal-pair comparison uses reviewed outcome/branch findings; a keyword match cannot establish legal sensitivity.

Sol Medium evaluates frozen, neutrally labeled answers in new tool-free sessions. The evaluator receives the full frozen source packet and the private key. It does not receive the skill diff, model identity, earlier score, or training history. Score each answer before comparison. Randomize and balance labels; persist the mapping separately until results are frozen. Generalize the small evaluator schema to the explicitly scheduled two- or three-answer comparison only.

Validate 0–100 dimension scores, finite values, required fields, and item references. Compute the weighted aggregate in code. Do not silently clamp invalid scores or convert an apparent 0–10 response into 0–100. Preserve unusable judgments with their attempts. Calibrate the measurement on frozen example answers before interpreting small gains. A separate reviewer or lawyer can resolve material disagreements; do not add a hidden fourth model.

Judge-only repetitions of byte-identical answers measure evaluator variation. Fresh learner repetitions measure end-to-end variation. Keep these records distinct. A private final-test campaign can contain three preregistered fresh repetitions, but it is consumed once as a selection-independent campaign. No intermediate final-test results reach the proposer.

The live experiment record is `experiments/legal-skill-evolution-v1/`. Its current status is `not_frozen` / `not_run`. Preserve origin, protocol, source coverage, freeze manifest, run log, analysis, manual review, and results. Mark all preliminary source rows as planning until the actual text and case keys are checked.

### Resource accounting and failure rules

Before execution, expand the protocol into an explicit call schedule by role, learner, case, repetition, and proposal allowance. Record exact output ceilings and provider settings. Report actual model IDs, effort support, hidden wrapper repairs if any, tokens, calls, latency, wall-clock learning time, and estimated monetary cost. Unknown subscription billing or token usage stays unknown; it is never zero. Price estimates include their source/date and remain separate from actual charges.

For illustration, one validation round over 12 cases, two versions, two learners, and three repetitions schedules 144 learner calls. A paired judge call per case, learner, and repetition adds 72 calls. That is 216 calls before training, Astra work, or final tests. The CLI must calculate these counts from configuration rather than hardcode this example.

Default retry rule: at most one retry for a transport failure that produced no usable answer, if the frozen schedule authorizes it. Never replace weak usable output. Record uncertain timeouts separately because the provider may have processed the request. Never reuse an attempt ID or erase an original response. A repair call is an additional call and must be visible. If the adapter cannot expose or disable its automatic repairs, the matched-call claim fails preflight.

Resource ceilings stop new calls and preserve partial results. They do not convert an incomplete test into a pass. Preflight with no model calls does not establish that account access, effort handling, or schemas work live; report `not_probed` honestly until an authorized bounded probe runs.

## 10. CLI contract and a new-task runbook

**These command families are implemented.** The package README documents the
delivered options, input formats, probe boundary, and saved verification results.

The main command is `altbench reasoning`. It runs package functions directly. It must not depend on the web server, React, a browser session, or HTTP round trips to the local app. Use standard `argparse`; do not add a command framework only for this feature.

### Local verification

```bash
uv run altbench reasoning test --mode fixture --suite workflow --json
```

This is the default command for a fresh task. It creates a unique local output directory and proves the complete lifecycle with labeled fixture responses. It makes zero model, search, or paid-service calls. It proves software behavior, not legal quality. Its JSON result includes the run ID, status, check results, and artifact paths.

```bash
uv run altbench reasoning test --mode fixture --suite full --json
```

The full suite runs the workflow verification, package portability checks, repository `uv run pytest -q`, and `npm --prefix web run build`, then writes a combined report. It still opens no browser. Avoid recursion: its subprocess tests must not invoke the full-suite wrapper again.

### Preparation and live operations

```text
altbench reasoning doctor --config <file> --offline
altbench reasoning authority import --config <file> --manifest <file>
altbench reasoning corpus import --config <file> --manifest <file>
altbench reasoning corpus validate --config <file> --corpus <id>
altbench reasoning corpus generate --config <file> --plan <file> --dry-run
altbench reasoning corpus generate --config <file> --plan <file> --execute
altbench reasoning plan --config <file> --protocol <directory> --json
altbench reasoning freeze --plan <plan-file>
altbench reasoning baseline --plan <frozen-plan> --execute
altbench reasoning evolve --plan <frozen-plan> --learner sol-medium --execute
altbench reasoning evolve --plan <frozen-plan> --learner luna-medium --execute
altbench reasoning final-test --plan <frozen-plan> --execute
altbench reasoning inspect --run <id> --json
altbench reasoning resume --run <id> --execute
```

`--execute` is an explicit command mode, not permission to bypass the operator's run authorization. All live execution checks a frozen, complete plan and the configured role limits. `plan` reports missing evidence and a call estimate; `freeze` refuses unresolved legal coverage, isolation, model settings, or required reviews. A call-free local test plan can use fixture roles and is labeled accordingly. Schema/account smoke probes belong to a separately bounded setup schedule and are retained even if setup fails.

Inspection and routine operations also have headless commands:

```text
altbench reasoning skill list --workflow <id>
altbench reasoning skill diff --skill <id> --from <version> --to <version>
altbench reasoning skill activate --skill <id> --version <version> --learner <lane>
altbench reasoning skill rollback --skill <id> --version <prior-version> --learner <lane>
altbench reasoning solve --config <file> --request <json-file> --execute
altbench reasoning evaluate --run <id> --execute
altbench reasoning wiki check --workflow <id> --learner <lane>
altbench reasoning feedback record --run <id> --input <json-file>
altbench reasoning feedback review --event <id> --decision <eligible|rejected>
altbench reasoning decision record --input <json-file>
altbench reasoning decision impacted-by --dependency <id>
altbench reasoning change record --input <json-file>
altbench reasoning bundle export --workflow <id> --profile runtime --output <directory>
altbench reasoning bundle import --manifest <file> --workspace <id>
```

Evaluation is explicit. Neither `solve` nor the ordinary web answer triggers a judge. The separate `evolve` command includes scheduled evaluations because the operator explicitly starts that offline job. `skill activate` requires a matching validation receipt and records experimental status; it does not rewrite the checked-in default Harness.

An ad hoc answer without a reviewed case key may receive a rubric-only evaluation. Label that limitation. It cannot supply missing required-item evidence for a skill acceptance gate.

### Output and resume requirements

- Text mode gives short progress and a final path. `--json` reserves stdout for one machine-readable result; progress goes to stderr. Do not depend on terminal prompts.
- Return `0` for a completed operation, including a valid experiment whose proposal was rejected. Use `1` for a software/check failure, `2` for invalid input/preflight, `3` for a failed requested quality requirement such as `--require-accepted`, `4` for incomplete execution, and `130` for operator cancellation. Always include the gate disposition separately.
- Save `manifest.json`, `schedule.json`, append-only `events.jsonl`, immutable input/output artifacts, per-case results, and `summary.json`/`summary.md`. Include code and config hashes and a clear next action.
- `resume` verifies those hashes. It skips completed cells and starts only allowed incomplete cells. It preserves uncertain attempts and follows the frozen retry rule. Changed code, prompts, sources, or models require a new run with a parent link, not silent continuation.
- Handle Ctrl-C by finishing the trace and stopping new calls. Use atomic pointer updates and a narrow per-lineage lock for acceptance/activation. A lock must not prevent inspection.
- Keep diagnostics on disk when a new task has no earlier chat history. A run must be understandable from its manifest and summary alone.

### Configuration example

This TOML schema is implemented in `config/reasoning-fcra.toml`. The delivered
file also includes explicit role output limits. The chat feature remains disabled.

```toml
schema_version = 1
workflow_id = "fcra-credit-notices"
skill_id = "consumer-credit-notice-analysis"
workspace_id = "local-demo"
enabled = false

[teacher]
provider = "chatgpt"
model = "gpt-6-astra"
effort = "high"

[[learners]]
id = "sol-medium"
provider = "chatgpt"
model = "gpt-5.6-sol"
effort = "medium"

[[learners]]
id = "luna-medium"
provider = "chatgpt"
model = "gpt-5.6-luna"
effort = "medium"

[evaluator]
provider = "chatgpt"
model = "gpt-5.6-sol"
effort = "medium"
source_mode = "frozen_only"

[corpus]
profile = "pilot-60"
target_cases = 60
family_split = [9, 3, 3]

[evolution]
max_proposals_per_learner = 3
validation_repeats = 3
stop_after_consecutive_rejections = 2
failure_trace_sample = 5
success_trace_sample = 3

[runtime]
source_mode = "frozen_packet"
learner_calls_per_answer = 1
wiki_access = false

[execution]
default_mode = "fixture"
live_calls_enabled = false
max_transport_retries = 1
```

The frozen run adds resolved corpus/source/skill versions, role-specific output limits, schedule, probe receipts, and any authorized resource ceiling. The global feature flag affects optional chat integration; explicit CLI fixture tests remain available. No configuration contains credentials or shell commands.

## 11. Feedback, decisions, and export

Keep the original document's full feedback path with a small local queue. Types include format edit, fact correction, missing issue, source correction, conclusion correction, approval, and later outcome. A format edit is not evidence that a legal rule should change. Approval without edits is weak evidence unless its review scope is known.

A user correction creates a pending event. The operator can mark it eligible for a new training case, regression check, or pattern. Derived records inherit workspace/matter access restrictions. Record any deliberate de-identification and wider use. No feedback event changes an active skill or silently becomes an expected legal answer.

Decisions store explicit dependencies such as `authority-version:<id>`, `skill-version:<id>`, and `fact:<id>`. The `change record` command saves a changed source or fact and flags directly dependent decisions for review. A list scan is sufficient. Do not infer a legal reversal or rewrite a prior approval. Test both source changes and changed company facts.

A runtime bundle contains the workflow manifest, permitted authority versions, skill core/adapters, source dependencies, and validation/status receipts. It excludes wiki, traces, private keys, test cases, feedback, decisions, and secrets by default. A separate explicit research export can include scoped learning records, with a manifest of what it contains. Import validates hashes, schema versions, path boundaries, and scope. It must not overwrite an existing version or auto-activate imported content.

## 12. AltBench browser integration

Provide a small optional selection surface: workflow, skill, version, and a visible “experimental” status. Keep the learner selector operator-controlled. Show the exact skill/version used in run details. Reuse the existing Markdown editor for an editable draft; saving creates a draft for a future run rather than mutating a frozen version.

The existing Raw/Staged demo remains its own comparison. When a selected skill is used there, give both arms the same selected core and adapter so stage behavior remains the compared factor. Do not rename Raw/Staged to imply a clean skill ablation. The six-condition skill experiment runs through the new headless CLI. Web follow-ups retain existing paired, isolated histories and manual **Evaluate** behavior.

The CLI is sufficient for every corpus, learning, evaluation, and inspection operation. Do not require the user to click through the browser to run an experiment or obtain a run ID. One builder-run browser smoke test verifies the optional integration; future tasks can run the full routine verification without a browser.

## 13. Implementation sequence

The companion build prompt authorizes all local implementation steps below when the user submits it. These steps are delivery order, not repeated approval gates. Complete the local result without stopping after a scaffold.

| Step | Deliverable | Required proof |
|---|---|---|
| 1. Preserve and reconcile | Read state and Graphify, inventory dirty files, record build authorization, establish module boundary and CLI dispatch | Plain `altbench` still follows the existing launcher path; `reasoning --help` exits without servers |
| 2. Sources, cases, records | Packaged schemas, scoped storage, immutable artifacts, public/private cases, import/validation and version filters | Import valid fixtures; reject bad references, family leakage, invalid dates, scope escape, and overwrite |
| 3. Headless runtime and evaluator | Shared solve functions, provider adapter, baseline/evaluate commands, blind item scoring | Same input/authority across conditions; exact role/model settings; no wiki/key leakage; usable text retained |
| 4. Corpus and learning cycle | Generation roles, wiki maintenance, isolated proposals, gate, version receipts, resume | Complete generated-fixture import through accepted and rejected proposals; reject a higher mean with new material harm |
| 5. Feedback and portability | Eligibility queue, decision dependencies, import/export, independent example host | Correction is queued; dependency change flags review; wheel and runtime bundle work outside AltBench |
| 6. Host integration and delivery | Small web selection, docs, full CLI verification, experiment preflight/report | Headless full suite passes; browser integration observed once; live readiness is reported honestly |

A real provider integration may need a narrow adapter repair. Keep that work in AltBench when possible. Do not edit PlayMaker or Counsel OS without separate authorization. If a shared provider change is indispensable, finish all independent local work and prepare the exact required change with its evidence.

## 14. Acceptance tests and literal demonstration

Use focused tests for these distinct contracts. Do not create a generalized test platform or brittle tests of private implementation details.

| Test group | Required behavior |
|---|---|
| Source/corpus integrity | Missing IDs, incomplete coverage, unsupported temporal claims, cross-family/split leakage, invalid pairs, and private-field serialization are rejected or marked unresolved correctly |
| Role isolation | Candidate, maintainer, and proposer payloads/tool capabilities cannot retrieve forbidden sentinels; fallback paths obey the same limits; workspace/skill/learner boundaries hold |
| Runtime preservation | Same public facts/sources; exact model/effort; no hidden teacher or formatter; malformed usable text remains available; no-answer stays distinct from quality |
| Gate and provenance | Positive consistent fixture accepted; higher-mean harmful fixture rejected; unresolved judgment needs review; arithmetic is checked; rejected history stays intact |
| Version/resume | Parent mismatch, path escape, and finalized overwrite fail; interrupted run resumes without replacing completed cells; model/source/prompt drift blocks reuse; open chat remains pinned |
| Private final test | Unlocked lineages cannot start it; test content stays private; consumed test cannot be reused for selection; a partial campaign is not a success |
| Feedback/dependencies | Correction requires eligibility disposition; no automatic core change; changed source/fact produces review flags; scope follows derived records |
| CLI | Subprocess invocation, JSON contract, exit status, empty/error states, cancellation, and fresh-task resume; browser/server startup functions fail the test if called |
| Portability | Build wheel, install without AltBench/PlayMaker, import safe bundle, run standalone fixture host; exports omit every private sentinel |
| Host regression | Existing Raw/Staged, source loading, follow-ups, manual Evaluate, and defaults still work |

The fixture test command must perform this visible terminal demonstration:

1. Create an isolated fixture workspace and import authority/corpus fixtures.
2. Print the selected workflow and the simulated role identities.
3. Run sources-only and seed-skill baselines through the real package path.
4. Record training traces, a learning pattern, and one isolated proposed diff.
5. Show one accepted experimental version and one rejected harmful proposal in separate test scenarios. Fixture responses are chosen to exercise the code, and the output says so.
6. Prove that the rejected proposal did not change the selected version and did not erase the learning notes.
7. Run a sealed final-test fixture campaign and demonstrate its reuse restriction.
8. Solve a fresh fixture request with the selected version.
9. Record a correction, queue a regression candidate, record a decision, and show a dependency review flag.
10. Export a runtime bundle and run it in the independent host.
11. Resume an interrupted fixture run without repeating a completed call.
12. Write and print the final JSON/Markdown reports. Assert zero external calls and zero browser/server launches.

For the local implementation, run `uv run pytest -q` and `npm --prefix web run build` through the full CLI test command and retain their raw outputs. Also verify the new CLI command itself from a new shell. Observe the ordinary end-to-end browser demo once for the host integration, with fixture providers visibly identified. A live legal-quality result is separate and remains absent until authorized real calls run against a reviewed frozen corpus.

## 15. Completion, limits, and parked work

Technical completion means the full local lifecycle works, the real adapters and live commands are implemented, the CLI and portability proofs pass, the browser integration is verified, and the documentation gives a fresh task exact commands. It does not require inventing a legal-quality gain. If all real proposals later fail, preserve that result.

The build report must state separately: implemented behavior; tests actually run; fixture-only evidence; live probes/runs actually performed; source/corpus review state; unverified provider limits; and any external prerequisite. Never label `not_probed`, `not_frozen`, or model-only review as completed legal validation.

| Parked capability | Evidence needed to revisit |
|---|---|
| Automatic skill router | Operators cannot reliably or conveniently select among a tested set of skills |
| More legal workflows | First workflow has a useful measured result and the user selects the next one |
| 240-case live expansion | Pilot source review and family diversity justify spending on the larger corpus |
| DeepSeek/GLM runtime comparisons | Exact model access is verified and a new model-comparison schedule is authorized |
| Weight training | Adequate lawyer-reviewed data and a separately approved weight-training experiment |
| Embeddings, reranking, graph traversal | A separate frozen contrast can measure their benefit without changing the skill test |
| Runtime critics, extra planning calls, automatic refinements | A named failure and an explicit equal-budget comparison justify the extra call |
| Multi-tenant deployment, encryption/key management | A real confidential-data or remote-user deployment is requested |
| Scheduled source monitoring | Manual change records demonstrably fail a real need |
| Counsel OS integration | The standalone package/bundle test passes and integration is separately requested |

## 16. Sources and design basis

- User attachment: `/Users/bharris/Downloads/legal_reasoning_skill_system_prompts.md`; two prompt specifications, reconciled above.
- Background task: **Adaptive Reasoning RAG**; user-selected manual workflow scope supersedes routing suggestions.
- Repository instructions and state: `AGENTS.md`, `current.md`, `contextmap.md`, relevant `decisions.md` entries, and `.agents/skills/run-altbench-experiment/`.
- [WikiSkill research](https://arxiv.org/abs/2608.27454): research basis for separating experience, learning notes, and skills; no legal validity claim.
- [Astra model documentation](https://developers.openai.com/api/docs/models/gpt-6-astra) and [Astra prompting guidance](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices): basis for the selected teacher and clear build instructions. Local provider support must still be verified.
- Primary legal acquisition references are in section 3. They have been located for planning; no corpus source freeze or proposition review has occurred.

## 17. Next action

The local build is complete. Read the build report and package README, then use
`altbench reasoning doctor --offline --json` to inspect the exact four-call setup
probe. That probe needs separate user authorization. Real source review, corpus
generation, calibration, and an experiment freeze remain separate prerequisites.
Do not start a live model experiment merely because the local build is complete.
