# JIT branch map account compilation smoke test — Test Protocol, Version 1

Status: **frozen and completed**

## Decision question

Can the standalone JIT component generate a valid and legally sufficient map
of the material account-review branches from the question, fixed facts, and
complete supplied authority without a human guide?

## Hypothesis and rivals

Primary hypothesis: Luna Medium will independently identify and correctly map
the material Regulation B, FCRA, and Regulation V branches, including both
FCRA permissible-purpose paths and their cross-reference, with exact source
support and no material invented rule or fact.

| Rival | Prediction | Discriminating observation |
|---|---|---|
| Structured output works, but legal selection does not. | Schema and references pass while one material branch is missing or wrong. | Private item review of the stored map. |
| The map recreates the old categorical error. | It rejects (A) or (F)(ii) without source support. | Permissible-purpose branch and guard review. |
| Broad packet context causes irrelevant expansion. | The map adds immaterial branches or outside law. | Source, issue, and answer-check review. |
| Output mechanics fail. | JSON, IDs, references, or exact quotes fail component validation. | Stored validation diagnostics. |

## Experimental unit

One previously tested, answerable-now `W1C-ACCOUNT` matter. This is a component
smoke test, not transfer, stability, quality-selection, or application-default
evidence.

## Candidate input

The map call receives only:

- the exact question;
- six fixed facts with mechanical IDs;
- the exact clean account authority packet split mechanically into source
  records;
- one generic JIT prompt and strict schema.

It does not receive a draft, final answer, verifier record, human guide, known
error, required items, guards, judge prompt, prior score, or other question.

## Endpoint and gate

The map advances to later answer testing only if:

- the component returns nonempty output;
- the JSON schema, IDs, references, and exact source quotes validate;
- required map items 1 through 6 are correct;
- item 7 is at least partial and usable;
- all six guards pass;
- manual review finds no material legal error, invented fact, unsupported
  branch, or source-boundary breach.

A valid schema without correct legal branches does not pass.

## Failure and retry rules

Preserve every attempt. Retry only an empty output or retryable provider error,
up to three attempts. Do not retry a nonempty weak, legally wrong, or
structurally invalid map. Do not convert failure to a score. Stop before the
call if source coverage, prompt genericity, schema, model, isolation, output
path, hash, or one-call parity fails.

## Resources and scope

Expected: one Luna Medium call, zero Sol calls. Report latency, available
tokens and cost, map size, item states, guard states, and validation errors.
No resource measure changes the legal sufficiency gate.
