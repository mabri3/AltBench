# Portable legal reasoning module

This package implements a complete local prompt-learning cycle. Training changes
Markdown instructions, not model weights. The package has no AltBench or PlayMaker
imports. It uses Python 3.12+, Pydantic, and local files. Its current file-lock
implementation supports POSIX hosts, including macOS and Linux.

The delivered FCRA workflow and seed are experimental. No current legal source
packet, legal corpus, lawyer review, live provider probe, or legal-quality result
has been produced by this build. The default chat feature is disabled.

## Run the local checks

From the AltBench repository, run:

```bash
uv run altbench reasoning test --mode fixture --suite workflow --json
uv run altbench reasoning test --mode fixture --suite full --json
```

Both commands call package functions directly. They need no running application,
HTTP session, browser, or model account. All model responses are marked fixtures.
The checks reject network connections and browser/server launches in the lifecycle.
Wheel build and installation use the local uv cache in offline mode. A fresh
machine must first install the repository's ordinary dependencies.

The workflow check imports 12 invented cases. It runs both baselines, separate
learner histories, training notes, proposals, acceptance, harmful rejection,
explicit activation, rollback, private final consumption, a new solve, feedback,
dependency flags, export, and interruption/resume. Sol's unchanged seed is an
alias on the final test; it is not sampled again. Luna accepts one fixture change
and rejects two higher-scoring changes that create harm.

The full check adds `uv run pytest -q` and `npm --prefix web run build`. On Apple
Silicon it uses the existing launcher's ARM npm wrapper when needed. It does not
recursively invoke this wrapper from pytest. Both suites build a wheel, install it
in a clean environment, import a runtime bundle, and solve without importing
AltBench or PlayMaker. This proves this package path works in another host. It
does not prove compatibility with an unmodified Counsel OS application.

Every check creates `.altbench/reasoning-checks/check-<id>/`. Its `summary.json`
and `summary.md` give the result, exact commands, and raw output paths. The folder
also contains replayable `config.toml`, `authority-fixture.json`,
`corpus-fixture-private.json`, a frozen plan, all run records, a runtime bundle,
and the installed-wheel evidence. Do not use these invented cases as legal tests.

## Host and data boundaries

`ModelRunner`, `AuthorityReader`, `EventSink`, and `ArtifactStore` are the small
host contracts in `contracts.py`. `runtime.solve` makes one learner call.
`operations.py` adds stored ad hoc solve/evaluate/resume operations.
`evolution.py` runs the offline campaign. The AltBench CLI is a thin adapter to
these functions. The optional browser integration resolves the same immutable
skill records and renders them through the shared `render_skill` function into
AltBench's existing Raw/Staged harness; it does not replace that harness with the
pure one-call experiment.

State is scoped to `<store>/<workspace_id>/<workflow_id>/`. The default store is
`.altbench/reasoning`. IDs cannot be filesystem paths. Imports reject path
traversal, symlink access, incompatible versions, and cross-workflow references.
JSON objects and skill directories are immutable. Explicit selection pointers
change atomically. Events append to JSONL files. This is a local single-operator
boundary, not an operating-system security boundary between users.

| Area | Files and behavior |
|---|---|
| Sources | `authority.py`: text/version hashes, dates, exact legal-unit references and semantic review receipts. |
| Corpus | `corpus.py`: separate public cases/private keys; family, origin, pair, fingerprint and exposure checks. |
| Runs | `runs.py`: manifests, schedules, exact rendered prompts, attempts, original output and hashes. |
| Learning | `evolution.py`: same-lane training samples, patterns and sanitized gate history. |
| Skills | `skills.py`: immutable core/adapters/PURPOSE, one bounded replacement, explicit activation/rollback. |
| Evaluation | `evaluation.py`: blinded judgments, five dimensions, required items and deterministic gate. |
| Feedback | `feedback.py`: eligibility queue and direct source/skill/fact dependency flags. |
| Portability | `bundles.py`: allowlisted export, checked import and no automatic activation. |

Learner payloads have public facts, the shared packet, the core prompt and the
selected skill only. No private keys, wiki, judgments, or other arm history enter
them. Teachers receive training evidence only. Validation gives them a coarse
disposition and reason categories. The operator retains full private results.
The final test is sealed until both learners lock. Starting it records exposure
before a call. A new plan cannot reuse the same exposed cases, family, or origin
for selection. Mechanical duplicate checks do not prove semantic novelty.

The accepted loop limits are three proposals per learner, three fresh validation
repetitions, and a stop after two consecutive rejections. One proposal changes
one unique text span in CORE.md or the same-lane adapter; PURPOSE records the same
change. Passing adapter edits still need a legal-meaning review. No proposal
changes sources, the evaluator, retrieval, or another learner's lineage.

The gate uses equal weight per family. It requires higher aggregate, positive
change in at least two thirds of fresh repetitions, no new confirmed material
harm, and no protected accuracy/coverage, source-support, or pair regression.
Unresolved findings and required-item losses remain visible. It reports the
aggregate leader separately from the disposition. Sol evaluates Sol as well as
Luna. Model review is not lawyer-reviewed truth. Exact quotations prove text
exists; they do not prove its legal meaning.

## Headless commands

Use `--config <toml>` and `--store <directory>` on each command when working outside
the default store. `--workspace` and `--workflow` select a scope. Use the same
config, scope, and store to inspect or resume a run. `--json` can appear anywhere;
it reserves stdout for one JSON result. Progress goes to stderr.

```text
altbench reasoning doctor --config <file> --offline
altbench reasoning authority import --manifest <authority.json>
altbench reasoning authority validate --version <id>
altbench reasoning corpus import --manifest <all-private-corpus.json>
altbench reasoning corpus validate --corpus <id>
altbench reasoning corpus generate --plan <family-plan.json> --dry-run
altbench reasoning corpus generate --plan <family-plan.json> --execute
altbench reasoning plan --protocol <output-directory> --json
altbench reasoning freeze --plan <plan.json>
altbench reasoning baseline --plan <plan-frozen.json> --execute
altbench reasoning evolve --plan <plan-frozen.json> --learner sol-medium --execute
altbench reasoning evolve --plan <plan-frozen.json> --learner luna-medium --execute
altbench reasoning final-test --plan <plan-frozen.json> --execute
altbench reasoning inspect --run <id> --json
altbench reasoning resume --run <id> --execute
altbench reasoning solve --request <request.json> --execute
altbench reasoning evaluate --run <id> --execute
altbench reasoning skill list
altbench reasoning skill diff --skill <id> --from <version> --to <version> --learner <lane>
altbench reasoning skill activate --skill <id> --version <version> --learner <lane>
altbench reasoning skill rollback --skill <id> --version <prior-version> --learner <lane>
altbench reasoning wiki check --learner <lane>
altbench reasoning feedback record --run <id> --input <feedback.json>
altbench reasoning feedback review --event <id> --decision eligible
altbench reasoning decision record --input <decision.json>
altbench reasoning decision impacted-by --dependency authority-version:<id>
altbench reasoning change record --input <change.json>
altbench reasoning bundle export --profile runtime --output <directory>
altbench reasoning bundle import --manifest <bundle/manifest.json> --workspace <id>
```

Prefix these commands with `uv run` from the repository. `--execute` selects an
execution mode; it does not supply live authorization. Skill versions accept an
exact record ID or a unique version in the specified skill/lane. Activating a
version needs a matching validation receipt. Selection affects later runs only.
Fixture receipts remain visibly fixture evidence.

Exit codes: 0 complete (including a valid rejected proposal); 1 software/check
failure; 2 input/setup defect; 3 `--require-accepted` was not met; 4 incomplete,
no answer, or review required; 130 operator cancellation. A planned command may
return 0 with defects because its job is to report them. Freeze rejects defects.

## Input and receipt formats

The executable fixture manifests and `contracts.py` are the precise schema
references. JSON is strict: public cases cannot contain extra private fields.
Authority import has `schema_version: 1` and `authorities`. Corpus import has
`schema_version`, `id`, `fixture`, `cases`, `keys`, and
`semantic_novelty_receipt`. Each case and key has explicit workspace/workflow
scope. Corpus import never assigns `evaluator_ready`.

A solve request has exactly `case`, `learner`, and `version`. `case` is a
`PublicCase`; `learner` is `sol-medium` or `luna-medium`; `version` is an exact
skill record ID or null for sources only. An ad hoc evaluation is rubric-only:
it cannot look up a private key or supply required-item acceptance evidence.

A family generation plan has `schema_version: 1`, `id`, `source_versions`,
`scope_review_receipt`, and `families`. Each family has `id`, `split`, `scenarios`,
`decisive_factors`, and `slices`. The three splits are `train`, `validation`,
and `test`. Counts must match TOML. Each family uses separate generator,
challenger, and verifier calls. Raw drafts and rejected/unresolved families are
retained. Hashes bind a verifier's statements to the exact recorded content;
they do not add human review.

The pilot profile has 60 cases: 15 whole families, with 9/3/3 families across
the splits. `workflows/fcra-credit-notices/corpus-plan.toml` also records the
240-case profile. No real cases are included. Historical FCRA files are not
treated as verified current law. Read that workflow's `source-plan.md` before
preparing an official source packet.

For a live experiment, `[readiness]` names files for `source_scope_review`,
`exposure_audit`, `measurement_calibration`, and `provider_probe`. The first
three files follow `Review`: `status`, `actor`, `receipt`, `reviewed_hash`,
`findings`. They need `model_source_checked` or `human_reviewed` status.
`plan.review_targets` gives each exact required hash. They bind, respectively,
the authority records, public corpus, and evaluator model/prompt/weights.
`receipt` must identify the actual supporting review or calibration evidence.
Code checks the binding; it cannot establish that a person's claimed review is
true. These receipts do not replace the repo's reference-answer/external-review
requirements for `evaluator_ready`.

## Live provider boundary and the next probe

AltBench reuses its provider factory and credential handling. The new adapter
calls PlayMaker's audited app-server primitive directly, with repair disabled.
It starts a fresh, read-only, ephemeral call with configured tools disabled,
ignores user rules/config, and does not enter the broader fallback path. The
audit hashes the provider source and adapter. Mocked transport tests prove which
local path is used. Account access and server behavior remain `not_probed`.

The exact next setup probe is four calls, zero retries: Sol Medium learner,
Luna Medium learner, Astra High teacher, and a two-answer Sol Medium evaluator
schema check. The first three have a 1,000-character output ceiling; the evaluator
has 16,000. Each starts a fresh session. Character ceilings are prompt limits;
overlong output is retained and invalidates evidence. They are not hard provider
token limits. The probe checks submitted model/effort, visible attempts, observed
tool activity, and schema/scale. It cannot verify provider-internal model routing.

`doctor --offline` prints this schedule without calls. After separate user
authorization, copy the config to a new live file, enable live calls, and record
the authorization receipt. Prepare a probe JSON with `schema_version: 1`, an
`id`, `authorization_receipt`, and these exact `approved_call_ids` in order:
`probe-sol`, `probe-luna`, `probe-astra`, `probe-evaluator`. Then the implemented
command is:

```text
altbench reasoning doctor --config <authorized-live.toml> --probe-plan <approved-probe.json> --execute
```

No such call is authorized by the local build. A successful receipt goes in
`readiness.provider_probe`. Then prepare and review a complete source map and
the 15-family corpus plan; inspect the no-call generation schedule before asking
to authorize that bounded generation job. Corpus generation, calibration, and
the final legal experiment each require their own reviewed inputs and scope.

## Resume and reports

Manifests record code/config/source/skill hashes and explicit schedules. Each
call saves `request.json`, `rendered-prompt.txt`, a start record, all failures,
and the original response plus its hash. Input limits cover the rendered prompt
and schema. Nothing is silently truncated. Response wrapper failures preserve
usable text; there is no answer-repair call. Scores never convert no answer to
zero, clamp invalid scores, or rescale a 0–10 judgment.

Resume verifies the frozen inputs and skips completed cells. It permits at most
the one predeclared retry for a definite transport failure without output.
Unknown timeouts remain incomplete: the provider may already have worked.
Cancellation after a start is equally conservative. Start a separately
authorized linked run if changed code, inputs, or uncertainty prevents resume.
Use `--parent-run <id>` with `plan`, `solve`, or `corpus generate` to preserve that
link. A parent link records history; it does not grant execution permission.
Optional `limits.max_calls` and `limits.wall_seconds` apply per command campaign;
the time limit includes paused time and does not restart on resume.

Baseline and final reports include absolute aggregates, all five dimensions,
required-item/support rates, material findings, and repetition profiles. Full
private results and exact quotations remain on disk. The final report gives
evolved-minus-seed and evolved-minus-sources contrasts separately for each model.
Resources are separate: visible attempts, reported tokens, latency, cost,
elapsed learning time, and user effort. Missing usage, failure usage, subscription
billing, and unmeasured user effort are unknown, not zero.

Runtime export contains authority, skill core/adapters and permitted validation
receipts. It omits PURPOSE/proposal history, cases/keys, wiki, traces, feedback,
decisions and secrets. The explicit `research` profile contains private records
and must be handled as private research data. Import checks the manifest and
all files before writing content and does not activate a version.

## Optional chat demonstration

Set `enabled = true` only in the intended reasoning config to expose the selector.
Choose the exact workflow/skill/version and model. Both Raw and Staged receive
that skill. Open conversations keep their original content and model, including
on follow-up. The Markdown editor saves a new draft. It cannot replace a pinned
version or silently activate a new version. Evaluation remains user-triggered.

The manual fixture demo host is `altbench.reasoning.browser_fixture`; it serves
the built frontend with fake providers and a visible fixture banner. It is
separate from both headless test commands. Its loopback browser receipt is in
the local build report. No live legal claim follows from that observation.
