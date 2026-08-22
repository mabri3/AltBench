# Joint-Credit Full-Packet Audit Test, Version 1

Status: draft for user review; not frozen; no candidate or judge calls
authorized

## Thesis

A two-call source-grounded audit may unlock useful legal content in a complete
authority, rules, casebook, and playbook packet. The test must distinguish that
effect from an audit over authority and rules alone.

## Held-out matters

Use the exact candidate-facing matter and fixed facts for `RB-16`, `RB-17`,
`FC-07`, and `CX-12` in `evaluator-controls-v1.md`. Do not give candidates the
IDs, material-unknown lists, evaluator checks, or reference analysis.

## Exact candidate content

### Rules packet

The rules packet contains:

1. The frozen official text specified in `authority-manifest-v1.md`.
2. `matched-rule-summary-v1.md`.

### Full packet

The full packet contains:

1. The same frozen official text.
2. The same `matched-rule-summary-v1.md`.
3. `casebook-v1.md`.
4. `playbook-v1.md`.

The audit, stored draft, evaluator controls, and judge are not part of either
underlying packet.

## Four conditions

| ID | Underlying packet | Candidate process | Final answer |
|---|---|---|---|
| A | Rules packet | One direct answer call | Exact A draft |
| B | Full packet | One direct answer call | Exact B draft |
| C | Rules packet | Audit and revise the exact A draft | C revision |
| D | Full packet | Audit and revise the exact B draft | D revision |

C receives the exact A question, sources, candidate instructions, stored draft,
and `audit-instructions-v1.md`. D receives the corresponding exact B inputs.
No independent replacement draft is permitted.

## Required contrasts

Use fresh blinded paired Sol Medium judgments for:

1. `B − A`: casebook and playbook effect before audit.
2. `C − A`: audit effect with rules only.
3. `D − B`: audit effect with the full packet.
4. `D − C`: casebook and playbook effect after audit.
5. `D − A`: total full-packet-audit effect against the rules-only direct
   baseline.

Score each pair independently. Do not substitute scores from a different pair
or compare unpaired judge scores as if they came from one calibration.

The interaction is `(D − C) − (B − A)`. It asks whether the audit changes the
value of the casebook and playbook.

## Models and parallel execution after approval

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge for every pair: `chatgpt / gpt-5.6-sol / medium`.

After user review and separate authorization, start the three provider lanes in
parallel. Keep calls sequential within each model and matter-repetition block
so C always uses the completed A draft and D always uses the completed B draft.

Proposed scale: two repetitions per matter, condition, and model. This creates
`96` candidate calls: 48 direct drafts and 48 audit revisions. The five paired
contrasts create `120` judge calls. These counts are proposed, not authorized.

## Fixed workflow

- Candidate output: answer only.
- Context: `full_context`.
- One direct call for A and B; one additional same-model audit/revision call
  for C and D.
- Same current core prompt and answer schema in every condition.
- No Workspace, research transport, plugins, routing, stage-note carry,
  formatter, claim ledger, third candidate call, retry, or exclusion of a
  completed weak answer.
- Preserve non-empty provider text even if a wrapper or schema expectation
  fails, and record the failure.

## Source freeze before execution

After content review:

1. Fetch A1 through A8 and A14 from their official pages. Resolve the latest
   published Title 12 issue date and fetch A9 through A13 from the official
   eCFR Versioner API patterns in the authority manifest.
2. Confirm the required provisions and official interpretations are present.
3. Freeze final URLs, text, retrieval times, and SHA-256 hashes.
4. Hash every candidate, audit, evaluator, prompt, schema, question, and runner
   artifact.
5. Verify that A/C contain no casebook or playbook bytes.
6. Verify that A/B contain no audit or evaluator-control bytes.
7. Verify that candidate files contain no held-out ID or held-out question
   text.
8. Freeze condition order and candidate-order randomization before calls.

## Proposed advancement screen

The screen must be reviewed and frozen before calls. Proposed requirements:

1. `D − A` equal-model aggregate at least `+3.00` and coverage at least
   `+5.00`.
2. `D − B` aggregate at least `+2.00` and coverage at least `+3.00`.
3. `D − C` aggregate positive, legal accuracy nonnegative, and no repeated
   treatment-caused material error.
4. D has a positive `D − A` aggregate for at least three of four matters and
   at least two of three models.
5. D does not reduce communication by more than `1.00` equal-model point.
6. No repeated copied-example fact, forced spouse role, unsupported consumer-
   report purpose, cross-consumer score disclosure, invented state-law rule,
   or false privacy conclusion occurs in D.
7. At least two models pass every private issue check on at least three of four
   matters in D.
8. Calls, tokens, latency, answer length, and review burden are reported and
   proportionate to the quality gain.

Passing would support a wider repeated family test. It would not establish
complete Regulation B or FCRA coverage, production readiness, automatic source
selection, or default application use.

## Manual review

For every answer, record:

- each required issue present, missing, or wrong;
- each legal proposition supported, unsupported, or outside the packet;
- copied or overgeneralized example facts;
- correct source-limit behavior;
- concrete product, notice, and counsel actions;
- important correct material lost during revision; and
- judge errors or checklist disagreements.

## Stop rule for this construction task

Stop after the packet pieces and repository records are complete and verified.
Do not fetch final frozen snapshots, call a candidate, call Sol, create run
manifests, or execute the proposed test before the user reviews and approves
the pieces.
