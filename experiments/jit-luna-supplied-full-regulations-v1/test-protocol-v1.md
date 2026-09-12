# Luna JIT with supplied full Regulation B and Regulation V texts — Test Protocol, Version 1

Status: **failed source-coverage preflight; no model calls**

## Decision question

Can promoted JIT map v24 with fixed revision v19 answer all four established
questions accurately when the candidate receives only the two complete
regulation files supplied by the user, without reducing their size?

## Hypothesis and rival

- Primary hypothesis: the promoted branch map can select the needed rules from
  the two large regulation files without source reduction.
- Strongest rival: any FCRA loss is caused by absent operative FCRA statutory
  text, not by context size or branch-map selection.
- Discriminating gate: every scored legal proposition and guard must map to
  candidate-visible text before calls.

## Planned unit and schedule

- Matters: `W1C-DENIAL`, `W1C-COUNTEROFFER`, `RB-02`, and `FCRA-AN-01`.
- Exposure: all are previously tested and serve as regression matters.
- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Prompts: canonical map v24 and fixed revision v19.
- Sources: only `samples/RegVFCRA.txt` and `samples/RegbECOA.txt`, supplied in
  full to each logical call.
- Planned calls: four parallel maps, four parallel revisions, then four
  parallel isolated judgments; one run per question; 12 successful calls.
- Each logical call would have fresh run-level context.
- Evaluation: the same 30 required items, 14 guards, five dimensions, and
  weights used in the prior four-question runs.

## Failure rules

Any source-coverage, leakage, identity, schema, path, count, or context-size
failure stops the experiment before model calls. A corrected source packet is
a new experiment version and cannot be pooled with this failed setup.

## Gate result

Fail. The supplied files do not reproduce the operative text of 15 U.S.C.
§§ 1681a, 1681b, 1681g, and 1681m. These provisions are needed for required
items and guards in three of the four matters. Version 1 made zero model calls
and provides no evidence about full-regulation context performance.

## Authorized scope

Authorized: canonical map-prompt promotion, experiment records, source
inspection, one valid run per question, scoring, analysis, manual review, and
control-plane updates. Not authorized: adding an unsupplied source, changing
questions or private scoring items, extra repetitions or models, commit, push,
deployment, or external communication.
