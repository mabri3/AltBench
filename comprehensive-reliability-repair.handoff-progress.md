# Comprehensive Reliability Repair — Progress

Status: complete; browser accepted and final Sol review passed

Last updated: `2026-08-15`

## Objective

Execute `comprehensive-reliability-repair.handoff-plan.md` with three Terra
Medium implementers and one read-only Sol Medium reviewer. The reviewer never
edits code. It sends each actionable finding to the original Terra owner, and
that owner makes the correction.

## Resume Protocol

- Before starting, read this file.
- Do not redo a step marked `done`.
- Begin at the first pending step.
- After each step, run its verification and immediately mark it `done`.
- On failure, replace `pending` with `FAILED: <concise evidence>` and apply the
  blocker policy in the plan.
- If a completed step's verification now fails, stop and report. Do not repeat
  edits blindly.

## Authorization

- Planning and these three handoff files are authorized by the user's
  2026-08-15 request.
- Starting `comprehensive-reliability-repair.handoff-prompt.md` in a new task
  authorizes the bounded implementation, automated checks, correction wave,
  and one local browser acceptance described in the plan.
- Commits, pushes, deployment, external communication, legal-prompt changes,
  saved-Harness changes, and historical-artifact rewrites are not authorized.

## Required Agent Routes

- `terra_runtime_repair`: `gpt-5.6-terra`, Medium, implementation/corrections.
- `terra_retrieval_repair`: `gpt-5.6-terra`, Medium, implementation/corrections.
- `terra_ledger_ui_repair`: `gpt-5.6-terra`, Medium, implementation/corrections.
- `sol_reliability_review`: `gpt-5.6-sol`, Medium, read-only review only.
- No worker may spawn agents.
- No model or effort substitution.

## Planning Baseline

- Root tests: `91 passed in 3.28s`.
- Frontend: Vite `8.2.1`, 17 modules, successful production build.
- Python compilation: exit 0.
- `git diff --check`: exit 0.
- Harness SHA-256 before handoff creation:
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- The implementation task must take a fresh launch baseline.

## Step Checklist

- [x] Step P: Create build plan, progress file, and one-shot prompt — done
- [x] Step 0: Preservation inventory and fresh baseline — done
- [x] Step 1: Three-owner fail-first reproduction wave — done
- [x] Step 2: Three-owner integrity implementation wave — done
- [x] Step 3: Runtime publication, bounded trace, lexical-equivalence wave — done
- [x] Step 4: Coordinator integration and assembled lifecycle proof — done
- [x] Step 5: Full automated verification before review — done
- [x] Step 6: Sol Medium combined read-only code review — done
- [x] Step 7: Original Terra-owner correction wave — done
- [x] Step 8: Material Sol Medium read-only re-review — done
- [x] Step 9: Literal browser acceptance and artifact-hash audit — done
- [x] Step 10: Trigger-based historical annotations and closeout — done

## Launch Inventory

Record exact command output here before production edits:

### Working tree

`git status --short` at launch:

```text
 M README.md
 M config/harness.toml
 M contextmap.md
 M current.md
 M decisions.md
 M librarian.handoff-plan.md
 M librarian.handoff-progress.md
 M librarian.handoff-prompt.md
 M src/altbench/api.py
 M src/altbench/harness.py
 M src/altbench/history.py
 M src/altbench/memory.py
 M tests/test_run_history.py
 M tests/test_run_provenance.py
 M web/src/App.tsx
 M web/src/types.ts
?? comprehensive-reliability-repair.handoff-plan.md
?? comprehensive-reliability-repair.handoff-progress.md
?? comprehensive-reliability-repair.handoff-prompt.md
?? model-owned-workspace.handoff-plan.md
?? model-owned-workspace.handoff-progress.md
?? model-owned-workspace.handoff-prompt.md
?? plugins/librarian/
?? src/altbench/workspace.py
?? tests/test_workspace.py
?? tests/test_workspace_flow.py
```

`git diff --stat`: 16 tracked files changed, 2,160 insertions, 105 deletions.
The detailed stat was recorded in the launch command output. All paths above are
pre-existing user-owned changes.

### Changed/untracked path hashes

SHA-256 for every changed or untracked worker-owned file at launch:

```text
19f85a6f57a1be354b869221f8c74ee3408c81628f09f4c5fbfb8df19b8742c1  src/altbench/api.py
9caede163266afc1c32e0a3f949ce9f4ec722078cfb31ce4959a8cb54c331711  src/altbench/harness.py
ee0e365e56d71c197d78e97f924576ace4c4766dd14fd1716249a8b0a56202cf  src/altbench/history.py
64ff462553c140bb002a66b0d5e62e33713a321c139ede88430e9f8114c345e4  src/altbench/memory.py
fcf0d3c05e97daa2c8fd29907ffc033c9da4b4b62fab7949d9e0abaea81616ac  tests/test_run_history.py
65035b1ff233488b311f1bd07b89eacd7f0322fd6cf04a3fedc226bd6b4c683c  tests/test_run_provenance.py
1439c68bc0ebbb8ac19df8bacdb5e591479ddec37135950bcdc8f994cb62df29  web/src/App.tsx
989be3dd837794edc2e76db281aeb136e2c9520150abfedbc40c613d2fb80444  web/src/types.ts
90bfedb3be29eb4fcabc992fb31606041daf19f50ae3ebbbd881803337585f87  src/altbench/workspace.py
fe0eb9e33048a499154d2f8aa4e3bb8da7d7f89e96f94dc67b8a0936833d3719  tests/test_workspace.py
803667a10c064cd0ebd1554523b3a8551bed4bfab3789e53895e6b16b692e92e  tests/test_workspace_flow.py
```

### Harness and affected artifact hashes

Saved Harness SHA-256:
`110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

Each file in each affected run directory was hashed in sorted path order. The
following SHA-256 values hash those per-file hash manifests:

```text
333d4a6d326e4bdf960e707c287c5bfb  19 files  3efe83d5476aa96865238b1968045d8adc3ccc2dfb0f27f3887815f6df037730
bfe14b5a30eb4cdaa060271f7831c84b  13 files  1e83e4de00d0a2e4fdd07d2fc8b54151014ada12271fed7cdff97f1b47402196
508294ff13e546adaad592950067d1e5  16 files  3fd21d7ee37322f57fb61bc1c0cbfab42a8706ab6b2838c6674504784e39b117
d8b951b24f094ac38849a3c224e1f8d7  18 files  705233456b58798e83fac38604bd54d497cfd300339faa60c6437bb2623e0aab
67d50390816d4b90b62cca960862088f  21 files  dfe2fd62fd11c248012ec52210b35895e7f0f62bcb4860adaa25475c3dce63de
```

### Baseline verification

Passed. Root tests increased from the planning count of 91 to 95 because the
pre-existing Workspace pass-instruction work added four tests. This is an
explained user-owned change, not a baseline failure. Exact commands and results
are in the verification log below.

## Agent Registry

Record canonical task names after dispatch:

- Terra Runtime: `/root/terra_runtime_repair`
- Terra Retrieval: `/root/terra_retrieval_repair`
- Terra Ledger/UI: `/root/terra_ledger_ui_repair`
- Sol Reviewer: `/root/sol_reliability_review`

## Verification Log

Record exact commands, exit codes, test counts, and concise outputs. Do not
write only `passed`.

### Fail-first wave

Step 0 baseline, run on 2026-08-15 before worker dispatch:

- `uv run pytest -q` — exit 0; `95 passed in 2.94s`.
- `uv run python -m compileall -q src` — exit 0; no output.
- `npm --prefix web run build` — exit 0; Vite 8.2.1, 17 modules,
  production build completed in 105 ms.
- `git diff --check` — exit 0; no output.
- `shasum -a 256 config/harness.toml` — exit 0;
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.

Step 1 stopped before production edits. `/root/terra_ledger_ui_repair`
verified that `web/src/types.ts:69` already defines
`WorkspaceCondition.min_iterations`. Existing tests also contain the field:
`tests/test_run_provenance.py:140` and `tests/test_run_history.py:203`.
`web/src/App.tsx` still does not display it, and `src/altbench/history.py` still
does not export `workspace_min_iterations`. This is a partial prior fix, so the
required all-three-places fail-first premise differs materially from the
current tree. The owner changed no files. The Runtime and Retrieval owners were
interrupted as soon as the mismatch was reported. A post-stop `git status` has
the same application/test path inventory as Step 0; only coordinator-owned
`current.md` and this progress file changed during this task.

The user then authorized the coordinator to correct this premise and continue
through completion. The plan and prompt now require fail-first proof only for
the missing condition display and CSV output. The existing TypeScript field is
preserved. Step 1 resumes with the same three owners.

Combined Step 1 verification:

- `uv run pytest -q` — exit 1 as required; `24 failed, 98 passed, 1 warning in
  4.80s`. Every failure is a named accepted repair defect. The warning is the
  expected current follow-up thread exception.
- `uv --project plugins/document-ingestion run pytest -q
  plugins/document-ingestion/tests/test_document_ingestion.py::test_nested_docx_table_text_is_preserved`
  — exit 1 as required; `1 failed in 0.37s`.
- `git diff --check` — exit 0; no whitespace errors.
- Path audit: Runtime changed only its five owned root test files; Retrieval
  changed only its three owned root test files plus the owned document-ingestion
  test; Ledger/UI changed only `tests/test_run_history.py`.

Disputed dispositions:

- Runtime cancellation leakage, mixed arm snapshot, and answer/history mismatch:
  rejected; `3 passed`.
- Retrieval output-limit polling and uppercase HTTPS: rejected with direct
  passing proof.
- Stray/unbalanced closing-tag truncation: reproduced and accepted.
- SortHeader focus loss: reproduced by current React component remount behavior
  and accepted for the Ledger/UI owner.

### Integrity implementation wave

All three original owners implemented only owned accepted defects.

- Runtime focused/adjacent owned suites: `70 passed`; rejected disputed tests
  remain `3 passed`.
- Retrieval focused accepted tests: `11 passed in 1.77s`; nested DOCX focused
  test: `1 passed`; owned root suites: `29 passed in 3.89s`; document-ingestion
  suite: `10 passed in 0.48s`.
- Ledger/UI focused history tests: `3 passed`; adjacent history/provenance:
  `24 passed`; frontend production build passed.
- Coordinator combined verification: `uv run pytest -q` — exit 0,
  `123 passed in 4.49s`; document-ingestion suite — exit 0,
  `10 passed in 0.48s`; `npm --prefix web run build` — exit 0, Vite 8.2.1,
  17 modules, 88 ms; `git diff --check` — exit 0.
- Path audit matched permanent ownership. No prompt, Harness, README,
  historical run artifact, or cross-owner file was changed by a worker.
- The reproduced unbalanced-closing-tag and SortHeader-focus defects were fixed
  by their original Retrieval and Ledger/UI owners.

### Runtime/observability/retrieval wave

Runtime:

- Frozen normal snapshot fields: `run_id`, `turn`, `condition`, `raw`,
  `staged`, `evaluation`, `action_running`, `diagnostics`, `event_count`,
  bounded `recent_events`, and `trace_errors`. Normal snapshots omit `events`.
- Frozen on-demand route: `GET /api/runs/{run_id}/trace` returns `run_id`, full
  canonical `events`, and `trace_errors`.
- Focused bounded-publication/partial-error tests: `3 passed`; responsive
  cancellation plus publication tests: `3 passed`. Cancellation returned under
  250 ms while a worker was blocked and exposed a coherent published DTO.
- Runtime root suite at handoff: `128 passed`; compilation and whitespace
  checks passed.

Retrieval:

- Frozen CFPB lexical output length `446` and SHA-256
  `00fb2fcd767c84329966a7ebb37b5ecf7b5e464a0abb318dc6d1535d1ca02d0b`
  were identical before and after optimization. Candidate IDs, order, ranges,
  scores, retriever IDs, and text hashes remained unchanged.
- Focused equivalence/runtime tests: `5 passed in 0.08s`; repeated-term probe:
  4,638 output characters in 0.005355 seconds; owned root suites: `31 passed`;
  document-ingestion: `10 passed`.

Ledger/UI:

- Normal polling uses only the bounded snapshot. Full trace loads only when
  Trace opens or the operator refreshes it. Total event count is separate.
- Frontend build passed; history/provenance tests: `24 passed`; no normal
  `run.events` access remains; Clear Matter behavior is unchanged.

Coordinator combined verification after the three owners completed:
`uv run pytest -q` — exit 0, `128 passed in 4.64s`;
`npm --prefix web run build` — exit 0, Vite 8.2.1, 17 modules, 102 ms;
document-ingestion — exit 0, `10 passed in 0.57s`; `git diff --check` — exit 0.
Path ownership remained exact.

### Combined pre-review verification

Step 4 integration:

- The coordinator compared all worker-reported paths with permanent ownership.
  All repair edits are owner-valid. Pre-existing README, Harness, Librarian,
  control-plane, and historical state remain outside worker edits.
- Added one assembled public-API lifecycle through the Runtime owner. It proves:
  degraded starting-source load with both answers; visible source diagnostic;
  Workspace `answer`-key prose preservation and visible wrapper diagnostic;
  one-answer evaluation without a peer profile; failed then successful
  evaluation using the last successful baseline; follow-up terminal failure;
  later-turn reuse; bounded normal snapshots; and on-demand canonical trace.
- The assembled test found one new Runtime defect. Before fix,
  `uv run pytest -q
  tests/test_demo_flow.py::test_runtime_assembled_degraded_workspace_lifecycle`
  exited 1 with `1 failed` because the alternate-`answer` wrapper diagnostic
  was absent from Staged diagnostics. The original Runtime owner fixed only
  `src/altbench/harness.py`; the same command then exited 0 with `1 passed`.
- Coordinator focused combined command covering assembled lifecycle, complete
  demo, duplicate quota, plugin diagnostics, lexical golden output, and
  Workspace minimum-iteration CSV exited 0 with `6 passed in 0.50s`.
- `git diff --check` exited 0. No unexplained or cross-owner change was found.

Step 5 full gate:

- `uv run pytest -q` — exit 0; `130 passed in 5.15s`.
- `uv run python -m compileall -q src` — exit 0; no output.
- `npm --prefix web run build` — exit 0; Vite 8.2.1, 17 modules,
  successful production build in 117 ms.
- `git diff --check` — exit 0; no output.
- `shasum -a 256 config/harness.toml` — exit 0;
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`,
  equal to the Step 0 launch hash.
- `uv run --directory plugins/document-ingestion pytest -q` — exit 0;
  `10 passed in 0.69s`.

### Sol findings and owner routing

`/root/sol_reliability_review` completed a read-only combined review and changed
no files. It found no critical defect, one high defect, and six
correctness-affecting medium defects:

- Runtime HIGH: a follow-up that fails before reset can publish the prior
  turn's answer as the new answer.
- Runtime MEDIUM: publication locking does not isolate snapshots from concurrent
  peer-arm mutation.
- Runtime MEDIUM: valid `api_key_env = "OPENCODE_GO_API_KEY"` indirection is
  rejected as a literal secret.
- Retrieval MEDIUM: the 256-window bound keeps early windows before ranking and
  changes the best result on a cap-crossing source.
- Retrieval MEDIUM: Plugin Memory omits the section separator from its fit
  check, then truncates a claimed complete source range.
- Ledger/UI MEDIUM: history can pair a successful score with resource delta
  from a later failed evaluation and hide the later error.
- Ledger/UI MEDIUM: overlapping same-run poll/trace requests can apply an older
  response after a newer response.

Sol sent all Runtime and Retrieval findings to those original owners and the
coordinator. Direct Ledger/UI delivery was blocked by the collaboration
runtime's `agent thread limit reached` while Sol occupied the fourth slot. Sol
sent both to the coordinator and recorded the limitation. The coordinator will
route the exact findings to the same Ledger/UI owner now that Sol has exited,
before any Ledger/UI correction begins.

Sol verification: `130` root tests, `10` document-ingestion tests, frontend
build, Python compilation, whitespace, Harness hash, and all five historical
artifact manifest hashes passed/preserved.

### Terra corrections

All seven findings were corrected by their original owners after focused
fail-first reproduction:

- Runtime: three tests failed, then passed. Failed follow-ups now clear
  current-turn answers; publication updates only the arm at a completion
  boundary while preserving the frozen peer DTO; allowlisted `api_key_env`
  names are accepted while literal secrets remain rejected. Owned suites:
  `78 passed`.
- Retrieval: the cap-crossing lexical regression failed at start 0, then passed
  at the prior-equivalent late start 7375. Plugin Memory's corrected tight
  fixture failed with two truncated characters, then passed with complete
  separator/label/body budgeting. Focused: `2 passed`; owned suites:
  `33 passed`; document ingestion: `10 passed`. CFPB golden remains unchanged.
  The 300,000-character probe completed in 0.844790 seconds.
- Ledger/UI: history pairing test failed, then passed. The deterministic old
  request guards reported `stale overwrite: poll=old, trace=old`; corrected
  per-request sequences reported `latest wins: poll=new, trace=new`.
  History/provenance: `25 passed`; frontend build passed.

Full correction gate:

- `uv run pytest -q` — exit 0; `136 passed in 6.06s`.
- `uv run python -m compileall -q src` — exit 0; no output.
- `npm --prefix web run build` — exit 0; Vite 8.2.1, 17 modules,
  successful build in 128 ms.
- `git diff --check` — exit 0.
- Harness SHA-256 remains
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- Document-ingestion suite — exit 0; `10 passed in 0.78s`.

### Sol re-review

The first material re-review accepted all seven original corrections and found
one new Runtime medium defect: `cancel_run` held `RunEntry.lock` across
`trace.append` file open/write/flush/fsync. Sol empirically blocked the trace
append and observed both POST cancel and concurrent GET blocked after 150 ms.

The original Runtime owner added fail-first proof:

- `test_cancel_trace_io_does_not_hold_the_run_entry_lock` — exit 1,
  `1 failed in 0.56s`; concurrent GET was not responsive.
- After moving trace I/O outside the entry lock while preserving atomic signal
  and metadata transitions, the focused cancellation/publication set reported
  `4 passed`; owned suites reported `79 passed`.

Full gate after correction: `137 passed in 6.37s`; document ingestion
`10 passed in 0.82s`; compilation, frontend build, whitespace, and Harness hash
all passed/preserved.

The same read-only Sol reviewer re-reviewed the final correction. Exact blocked
trace plus adjacent tests reported `5 passed`; full `test_demo_flow.py` reported
`19 passed`; whitespace passed. Sol accepted Step 8 with no remaining critical,
high, or correctness-affecting medium finding and made no file changes.

### Browser and artifact audit

Step 9 literal browser acceptance passed:

- Local run `6c4b856fe17b4a31a7a3ee759ff0c35c` used one valid CFPB
  Regulation B URL and one deliberately unavailable local URL. The failed
  source remained a visible run diagnostic. Both arms still answered.
- Raw used one call, 4.2 seconds, and 5,718 tokens. Workspace used two calls,
  10.2 seconds, and 3,551 tokens.
- The frozen condition displayed `Workspace 1-8 iterations · 24 pins · 24,000
  pin characters · 6,000 per pin · review on`.
- Normal polling remained bounded. Opening Trace loaded all 33 canonical events
  on demand. Run History displayed the new setup `9eb2577d490e`.
- The browser console had no warning or error. Evaluate was not clicked because
  the assembled automated lifecycle already proves the evaluation path without
  adding an unnecessary live judge call.
- The browser-only Harness treatment was not saved. The local launcher was
  stopped after acceptance.

Post-browser verification:

- `uv run pytest -q` — exit 0; `137 passed in 9.93s`.
- `uv run --directory plugins/document-ingestion pytest -q` — exit 0;
  `10 passed in 2.22s`.
- `npm --prefix web run build` — exit 0; Vite 8.2.1, 17 modules, successful
  build in 259 ms.
- Python compilation and `git diff --check` — exit 0.
- Saved Harness SHA-256 remains
  `110508bd50c80f325efc04780b4d6203d5ce29f46e1c04b5d883ba25331c5286`.
- All five protected historical run-directory manifest hashes equal their
  Step 0 values.

Step 10 applied only reversible Run History annotations. It excluded the
discarded exploratory Workspace revision `333d4a6d326e4bdf960e707c287c5bfb`
and retained the other six audited runs. Run
`508294ff13e546adaad592950067d1e5` remains `evaluation_error`; no judgment was
backfilled. Notes document duplicate-fetch accounting, the one-character
lexical mismatch, full-context growth, semantic timeouts, and browser-search
no-result evidence. Projection validation passed. The saved Harness and all
five protected historical run-directory hashes remain unchanged.

Final closeout gate after all control-plane updates:

- `uv run pytest -q` — exit 0; `137 passed in 6.11s`.
- `uv run --directory plugins/document-ingestion pytest -q` — exit 0;
  `10 passed in 0.79s`.
- `npm --prefix web run build` — exit 0; Vite 8.2.1, 17 modules, successful
  build in 141 ms.
- Python compilation, `git diff --check`, and the saved Harness hash check —
  exit 0.

## Completion Conditions

- Every accepted finding has fail-then-pass proof.
- Every rejected finding has a passing reproduction or direct code proof.
- The Sol reviewer made no edits.
- Each Sol finding returned to and was corrected by the original Terra owner.
- All root and changed-plugin tests pass.
- Compilation, frontend build, and whitespace checks pass.
- The literal browser demo passes without console errors.
- Saved Harness and historical artifact hashes are unchanged.
- Control-plane files agree on the completed outcome and next action.
