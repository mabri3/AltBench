# W1C Oracle Source Graph V2 — Handoff Plan

Goal: create and run a new experiment version that fixes the false graph-repair
loop, makes the source packets graph-closed, and enforces a stable graph
contract. Preserve Version 1 as a failed setup.

1. Record the Version 1 failure evidence.
   - Verify that all three builder-message hashes were identical within each
     question across Versions 1–3.
   - Verify that `graph_build()` did not accept a previous graph or audit.
2. Create `experiments/w1c-oracle-source-graph-v2/` from the standard AltBench
   experiment scaffold. Do not copy mutable run outputs from Version 1.
3. Build exact, question-bounded, graph-closed authority packets.
   - Start from the reviewed Wave 1C Oracle excerpts.
   - Add only missing parent chapeaux or limiting cross-references identified by
     the Version 1 audits.
   - Remove authority that is not material to the named question.
   - Preserve exact official text, provenance, locators, and hashes.
4. Replace the permissive graph schema with a strict schema.
   - Require every node and edge field.
   - Reject extra fields.
   - Use arrays of authority anchors when one rule depends on a chapeau and a
     child paragraph.
   - Represent shared triggers, composite duties, and alternatives directly.
5. Implement a real repair loop.
   - Version 1 is a fresh build.
   - Each later version receives the complete previous graph and exact failed
     audit reviews.
   - Supported items remain byte-identical.
   - Only revised or rejected items may change, except for a new item strictly
     required by an audit finding.
6. Add no-call tests for the repair lifecycle and malformed model output.
7. Run source and evaluator gates, freeze Version 2, and make no model call
   unless all no-call tests pass.
8. Run at most one initial graph plus three real repairs per question. Report
   every audit loop. Stop early if two consecutive repairs do not reduce the
   defect set or if a repair changes a supported item.
9. Run the original matched control/treatment answer experiment only for
   graphs that pass. Do not pool with Version 1.
10. Complete the standard experiment record and update the control-plane files
    with the durable result.

Acceptance requires:

- a no-call proof that repair messages differ and contain the prior graph and
  audit;
- strict schema validation, including rejection of malformed graph output;
- graph-closed source review;
- source-only audit status `supported` before candidate calls; and
- complete per-question dimension reporting for every answer pair that runs.
