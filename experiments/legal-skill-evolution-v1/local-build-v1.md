# Local build report — 2026-09-12

The authorized local build is complete. The portable package, all headless CLI
operations, full offline learning cycle, and optional AltBench chat integration
work with fixture providers. The feature is disabled by default. No live legal
source packet, corpus, provider probe, or quality experiment has run.

The [submitted build prompt](../../legal-skill-evolution.handoff-prompt.md)
authorized all six local implementation steps. It did not authorize real model
calls, external reviews, commits, pushes, deployment, or edits to other projects.
Those actions were not performed. The earlier planning freeze and analysis stay
`not_frozen` and `not_run`. Their preparation-time build notes are superseded only
for local implementation by this report.

## Verified result

Both exact commands passed from a shell without an application server:

```bash
uv run altbench reasoning test --mode fixture --suite workflow --json
uv run altbench reasoning test --mode fixture --suite full --json
```

- Workflow check: `check-4a44afd66bfa47689d0f`.
- Full check: `check-94097a5dde4842b8990a`; **186 pytest tests passed**.
- The web production build passed. The wrapper used the existing ARM npm
  command on this Apple Silicon host.
- The wheel built and installed in a clean environment. The exported runtime
  bundle completed a solve while AltBench and PlayMaker were not importable.
- The lifecycle enforced zero external calls and zero browser/server launches.
  All responses and scores were invented fixtures, not legal-quality evidence.

Raw commands, stdout, stderr and combined results are retained in the
[workflow summary](../../.altbench/reasoning-checks/check-4a44afd66bfa47689d0f/summary.md)
and [full test summary](../../.altbench/reasoning-checks/check-94097a5dde4842b8990a/summary.md).
The [machine-readable build receipt](local-build-v1.json) binds these reports and
the browser trace by hash. Generated test state remains local and ignored.

The literal browser run `d8c4d09b01e04e268809537f1f0fd7ab` showed explicit skill v1
selection, Raw/Staged answers, a paired follow-up retaining v1, and manual paired
evaluation. Fixture labels were visible. The server was stopped afterward. The
[browser observation](../../.altbench/reasoning-browser-20260912/browser-observation.json)
records all five observations and the 55-event trace hash. Headless tests do not
depend on this browser session.

## Delivered behavior

| Build step | Result |
|---|---|
| Preserve and integrate | Saved the original dirty-file baseline; added CLI dispatch before web startup; kept the bare launcher. |
| Sources, corpus, storage | Exact source versions/dates, semantic-review receipts, separate public/private types, family/pair/exposure validation and immutable scoped files. |
| Runtime and evaluation | One learner call, exact model/effort, frozen packets, original text preservation, neutral evaluator labels, strict 0–100 schema and computed five-dimension scores. |
| Corpus and learning | Separate generator/challenger/verifier handlers, training samples, patterns, one bounded diff, matched fresh validation, harmful rejection, final locks and consumed-test protection. |
| Feedback and portability | Explicit eligibility, direct source/skill/fact dependency flags, checked runtime/research bundles, no import activation, and independent installed-wheel host. |
| Optional chat and delivery | Explicit selection, immutable Markdown drafts, pinned conversations, same skill in both arms, user-triggered evaluation and a full CLI runbook. |

Sol and Luna keep separate lineages. The fixture Sol lineage made no change, so
its final evolved arm reused the seed output. Luna accepted one change, then
rejected two changes despite their higher fixture aggregate because they created
material harm. Rejected proposals and learning notes stayed available. Explicit
activation and rollback changed only later selections.

Self-review added checks for receipt/content binding, original provider text,
saved answer/source drift, final exposure across new plans, immutable response
hashes, one-time final use, and time limits across resume. Required-item and full
dimension profiles remain separate from calls, tokens, latency, cost, user
effort and elapsed learning time. Unknown resource usage stays unknown.

The [package runbook](../../packages/legal-reasoning/README.md) contains all CLI
families, strict input formats, exit codes, scope and hash rules, saved-artifact
paths, and the next live setup steps. The package imports no AltBench or PlayMaker
code. AltBench adapters reuse its existing provider factory and credential path.
The checked-in default Harness and existing provider/contracts files are unchanged.

## Corrected local failures and remaining limits

The first standalone-host check failed on macOS's `/var` temporary-directory
symlink. Resolving only the package's own temporary import root fixed it; imported
symlinks still fail. The first full check hit the existing Rosetta/ARM Node
mismatch. Reusing the launcher's ARM npm command fixed that issue. A separate
TypeScript error exposed a misplaced fixture banner; moving it into App fixed
the build. These failed check logs remain under `.altbench/reasoning-checks/`.
No test was weakened or removed. No known failing local check remains.

The live adapter directly calls PlayMaker's app-server primitive with repair and
fallback disabled. It isolates fresh calls and disables configured tools. Static
source audit and mocked transport tests passed. Actual server/account behavior,
effort handling and model access are **not_probed**. The character ceiling is an
instruction with post-call validation, not a hard provider token cap. The audit
does not prove provider-internal routing or operating-system isolation.

No current-law completeness, semantic family novelty, lawyer review, calibrated
live evaluator, `evaluator_ready` corpus, or legal improvement is claimed. Sol
judges Sol, and Astra challenges its own family of models. Those measurement
limits remain. File locking is verified on POSIX; Windows and unmodified Counsel
OS integration are not verified.

## Next bounded prerequisite

`uv run altbench reasoning doctor --offline --json` prints a zero-call preflight
and the exact next setup schedule: **four calls, zero retries**. It uses Sol
Medium, Luna Medium and Astra High schema checks with 1,000-character ceilings,
plus a two-answer Sol Medium evaluator check with a 16,000-character ceiling.
That probe requires separate user authorization and an explicit approval record.
It is implemented as `doctor --probe-plan ... --execute` and has not been run.

After a successful probe, prepare and review the current official source map and
15-family corpus plan. Inspect the no-call generation schedule before authorizing
that job. Corpus review, measurement calibration and a complete experiment freeze
must precede a legal-quality run. The local build itself grants no live permission.
