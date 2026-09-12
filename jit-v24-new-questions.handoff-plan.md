# JIT v24 Clean-Packet New-Question Transfer — Handoff Plan

## Goal

Test fixed JIT map v24 and revision v19 on four new, answerable matters with
Luna Medium. Build bounded clean legal packets before candidate calls. Build
exact oracle excerpts only to verify source coverage and support evaluation.

## Selected matters

| ID | Legal area | Readiness repair | Exposure evidence |
|---|---|---|---|
| `RB-20` | Regulation B valuation copies | Freeze the HELOC as secured by a first lien on a dwelling. | No prior experiment directory with this ID and no exact-question match found. |
| `FC-13` | Regulation V direct disputes | Freeze the support channel as outside the furnisher's published direct-dispute address and specify the dispute content. | No prior experiment directory with this ID and no exact-question match found. |
| `FC-17` | FCRA extended fraud alerts | Freeze the proposed SMS number as different from the consumer-designated contact method. | No prior experiment directory with this ID and no exact-question match found. |
| `CX-17` | Regulation B and FCRA score notices | Freeze the lower score as the sole score that caused denial and the higher score as non-causal. | No prior experiment directory with this ID and no exact-question match found. |

The new context must independently verify readiness, exposure, and source
coverage before it changes the inventory labels or makes model calls.

## Treatment decision

Use one candidate authority treatment: `clean`.

For each matter, the clean packet contains the complete normalized text of the
selected relevant sections, including needed definitions, exceptions,
cross-references, timing, content rules, and official interpretations. It is
not the complete Regulation B, Regulation V, or FCRA file.

Also build exact question-specific oracle excerpts from the clean files. Keep
them out of candidate calls. Use them for private proposition-level coverage
review and evaluator traceability. This avoids making oracle selection part of
the candidate treatment.

## Steps

1. Verify repository state, prompt hashes, selected-question exposure, and
   exact source availability.
2. Freeze the repaired public questions and a build brief.
3. Use `.agents/skills/build-legal-aids/` to build and review selected clean
   sections, exact oracle excerpts, authority units, packet indexes, and
   private source coverage. Do not create candidate teaching aids.
4. Freeze the experiment protocol, source packets, controls, schedules,
   models, prompts, and schemas. Complete no-call preflight.
5. For each matter, generate one source-free Luna draft, one v24 JIT map, one
   v19 revision, and one blinded Sol judgment. Use isolated context and safe
   parallel waves.
6. Analyze all five judge dimensions, required items, guards, errors, source
   support, calls, tokens, latency, and answer length.
7. Manually review every packet, map, final answer, citation, and judgment for
   fatal or materially unsafe defects.
8. Write the standard experiment record, update control-plane files, and run
   focused validation, `uv run pytest -q`, and `git diff --check`.

## Guardrails

- Do not send the three full source files to any model.
- Do not arbitrarily trim by characters or words.
- Do not use oracle excerpts, private controls, summaries, casebooks,
  playbooks, or prior answers in candidate context.
- Do not edit v24 or v19.
- Do not loop, train, rerun weak usable answers, or select a best sample.
- Do not change application code, commit, push, deploy, or send external
  messages.

## Done when

- All four matters pass documented `Answerable now` and `Unseen` gates.
- Every candidate packet and evaluator item has exact source support.
- One fixed JIT result and one five-dimension judgment exist per matter.
- Manual review states whether any fatal or material defect exists and whether
  the judge found it.
- Exact prompt and packet hashes, call counts, retries, tokens, and latency are
  reported.
- Required checks pass, or the exact blocker is recorded before paid calls.

