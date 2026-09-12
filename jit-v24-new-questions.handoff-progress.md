# Progress — JIT v24 Clean-Packet New-Question Transfer

Update this file after each step. Do not redo a step marked `done`.

- [x] Step 1: Verify state, prompts, exposure, and source availability — done
- [x] Step 2: Freeze four repaired public questions and build brief — done
- [x] Step 3: Build and review clean packets, oracle excerpts, and coverage — done after user-approved CX-17 clarification and independent version-3 pass
- [x] Step 4: Freeze protocol, controls, schedules, and no-call preflight — done
- [x] Step 5: Run isolated Luna JIT and Sol judge calls — done
- [x] Step 6: Analyze scores, findings, and resource use — done
- [x] Step 7: Complete manual legal and judge review — done; safety hypothesis failed in CX-17 and Sol found the defect
- [x] Step 8: Write records, update control plane, and run checks — done; 18 material checks, 95 freeze hashes, manifest reconciliation, 154 tests, and `git diff --check` passed
- [x] Acceptance check: Four complete fixed-prompt results with full dimension profiles — done

## Fixed known state

- Workspace: `/Users/bharris/Documents/ChatGPT/AltBench`
- Candidate model: `chatgpt / gpt-5.6-luna / medium`
- Judge model: `chatgpt / gpt-5.6-sol / medium`
- Map prompt: `prompts/jit-branch-map.md`, byte-identical to v24
- Map SHA-256:
  `9553c142c0b468a837b7d1b8953bfa02d401d6143fa77e35be9f20230ee1a2b5`
- Revision prompt: `prompts/jit-branch-map-revision-v19.md`
- Revision SHA-256:
  `22426b6e23899f93e22ac91ee5689028f43a237bf568a2e1e208580af573d594`
- Selected matters: `FC-18`, `FC-13`, `FC-17`, `CX-17`
- Candidate authority treatment: bounded clean relevant-section packets
- Oracle role: private coverage and evaluation support only
- No experiment folder or model call exists for this handoff yet.

## Failed setup evidence

- Prompt checks passed: canonical map and v24 are byte-identical at
  `9553c142c0b468a837b7d1b8953bfa02d401d6143fa77e35be9f20230ee1a2b5`;
  revision v19 is
  `22426b6e23899f93e22ac91ee5689028f43a237bf568a2e1e208580af573d594`.
- All three raw-source files exist and are non-empty.
- No experiment run directory named `RB-20`, `FC-13`, `FC-17`, or `CX-17`
  was found.
- The material-similarity search found frozen `RB-24` in
  `experiments/polaris-raw-regb-v1/freeze-manifest-v1.json` and many stored
  Luna RB-24 candidate answers under
  `experiments/oracle-packet-candidate-repeat-v1/run-v1/`.
- No candidate, judge, or other paid model call was made for this handoff.

## Authorized resume

- The user approved replacing failed-exposure matter `RB-20` with repaired
  `FC-18` on `2026-08-22`.
- The earlier RB-20 failed setup remains preserved above and in `decisions.md`.
- Resume at Step 2 with `FC-18`, `FC-13`, `FC-17`, and `CX-17`.

## Known constraint

The combined full supplied texts exceeded the 1,048,576-character provider
limit. Never load them into one candidate or judge request. Treat them only as
a raw source pool for question-led preprocessing.

## Step 3 blocker evidence

- Deterministic clean-source and exact-span validation passed 16 checks.
- An independent reviewer first made a fresh public-material issue map, then
  reviewed private coverage. The review failed the pre-call gate.
- The clean complete-section packets passed completeness and private-leakage
  review.
- Repairable defects include undefined required-item propositions, unmapped
  guards, compound authority units, two clipped oracle spans, one overbroad
  refurnishing guard, and an incorrect FC-17 subsection reference.
- CX-17 remains path-changingly ambiguous because the facts do not state
  whether the higher consumer report was used in whole or in part in taking
  the adverse action. The handoff requires the public question to be preserved
  exactly and requires a stop for this ambiguity. No model call was made.
- The user approved the narrow CX-17 fact clarification. Version 3 then passed
  18 deterministic checks and the final independent legal-material review.
  It defines 30 propositions and 11 guards against 40 exact atomic authority
  units, with complete oracle coverage and no candidate/private leakage.

## Resume safety

Before starting, inspect this file and the experiment folder. Begin at the
first pending step. After each step, run its verification and immediately mark
that step `done`. On failure, write `FAILED: <reason>` on the step and apply the
blocker policy in the handoff prompt. If a completed step's verification no
longer passes, stop and report instead of repeating it.
