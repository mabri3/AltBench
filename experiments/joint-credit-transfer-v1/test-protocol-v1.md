# Roles-and-Permissions Transfer Test, Version 1

Status: authorized; freeze required before candidate calls

## Thesis

A bounded authority, rules, casebook, and playbook packet can transfer to new,
answerable-now questions in the same roles-and-permissions family. A
source-grounded audit may change that transfer effect.

## Eligibility and novelty

The four `JR-*` matters in `evaluator-controls-v1.md` are the only primary test
matters. Each is answerable now and unseen. `RB-16`, `RB-17`, `FC-07`,
`CX-12`, their repairs, and all candidate packet examples are excluded from the
primary score.

Two repetitions measure model stability. They do not count as additional
question coverage.

## Conditions

| ID | Candidate context | Process |
|---|---|---|
| A | Four official sources plus selected matched rules | One direct answer call |
| B | A plus selected casebook and playbook sections | One direct answer call |
| C | A packet and the exact A draft | One source-grounded audit and revision call |
| D | B packet and the exact B draft | One source-grounded audit and revision call |

Required paired contrasts are `B-A`, `C-A`, `D-B`, `D-C`, and `D-A`. The
teaching-packet main effect is the equal-cell mean of `B-A` and `D-C`.

## Models and scale

- Luna: `chatgpt / gpt-5.6-luna / medium`.
- Gemini: `antigravity / gemini-3.7-flash-medium / medium`.
- DeepSeek: `neuralwatt / deepseek-ai/DeepSeek-V4-Flash / default`.
- Judge: `chatgpt / gpt-5.6-sol / medium` for every pair.
- Four questions, two repetitions, and four conditions create 96 candidate
  terminal cells across the three model lanes.
- Five contrasts create 120 fresh blinded paired judgments.

Run provider lanes independently. Balance A/B and C/D order within blocks.
Randomize every judge pair behind neutral labels. Do not retry, replace,
exclude, or score a no-answer as legal-quality zero.

## Frozen workflow

- Use the current shared core answer prompt and answer-only schema.
- Candidate output is answer only.
- Use full context over the bounded selected packet.
- C and D must revise the exact stored A and B drafts.
- Keep histories and model lanes isolated.
- No Workspace, research, routing, plugins, additional source, stage-note
  carry, formatter, third candidate call, or question-specific candidate
  checklist.
- Evaluator controls and exact matter IDs never enter candidate context.

## Advancement screen

All requirements are frozen before calls:

1. The teaching-packet main effect is positive in aggregate, nonnegative in
   legal accuracy, and at least `+3.00` in coverage.
2. The teaching-packet aggregate effect is positive on at least three of four
   distinct matters for at least two of three models.
3. D passes every critical required issue and error guard on at least three of
   four matters in both repetitions for at least two models.
4. No repeated treatment-caused material legal error occurs.
5. No candidate copies or imports a casebook fact absent from the held-out
   matter.
6. Calls, tokens, latency, cost, answer length, and manual review burden are
   reported and proportionate to any gain.

Automated scores do not replace the manual screen.

## Stop rule

After the freeze preflight, run the authorized calls, analyze the paired
results, complete manual review, update the durable experiment records, and
stop. Do not change the application or promote any treatment automatically.

