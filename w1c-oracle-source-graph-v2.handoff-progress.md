# Progress — W1C Oracle Source Graph V2

Update this file after each step. Do not batch updates.

- [x] Step 1: Verify and record Version 1 repair-loop defect — verified; all three questions had identical v1/v2/v3 builder-message hashes, and `graph_build()` did not accept prior graph or audit data.
- [x] Step 2: Create the Version 2 experiment scaffold — verified; standard record exists and origin/protocol record the Version 1 defect and Version 2 contrast.
- [x] Step 3: Build and review graph-closed authority packets — verified; all three packets passed dependency-closure checks, exact retained-unit checks, source-hash recording, and the no-call leakage gate. Denial and Counteroffer omit A26; Account includes A11-A14 as the parent duty for A22.
- [x] Step 4: Implement and validate the strict graph contract — verified; valid fixture passes and missing-key, extra-key, unknown-edge, missing-endpoint, and duplicate-node fixtures fail.
- [x] Step 5: Implement the real audit-driven repair loop — verified; initial and repair messages differ, repair messages carry prior graph/audit hashes and all revise/reject findings, and silent supported-item changes are rejected.
- [x] Step 6: Add and run no-call lifecycle and malformed-output tests — verified; malformed JSON, missing/extra fields, unknown statuses, nonexistent review IDs, duplicate IDs, bad endpoints, silent changes, and the failed-audit→repair→passing-audit lifecycle are covered.
- [x] Step 7: Complete preflight and freeze Version 2 — verified; 21 no-call tests passed, the manifest is frozen, all three packet hashes are recorded, and zero paid calls occurred before preflight.
- [ ] Step 8: Run bounded graph construction and repairs — blocked on the first Sol High audit call hanging beyond the emergency timeout; DENIAL build v1 completed and validated, but no audit, repair, or later question ran.
- [ ] Step 9: Run eligible candidate and judge cells — pending
- [ ] Step 10: Analyze, document, and align control-plane files — pending
- [ ] Acceptance check — pending
