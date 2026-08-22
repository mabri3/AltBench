# Wave 1B v5 Public Build Brief

Status: **frozen public input**

## User and jurisdiction

Build bounded FCRA and Regulation V legal aids for in-house product counsel
advising a U.S. consumer-credit product team.

## Exact scope

Start only from the three questions in `questions-v1.json`:

1. application denial based partly on a consumer report and numerical score;
2. an accepted less-favorable counteroffer before consummation; and
3. an existing-account line decrease based on a consumer report with no APR
   increase.

Select only the FCRA and Regulation V branches that can change or qualify an
answer to those exact facts. The supplied source manifest is a broad pool, not
the build scope.

## Regulation B boundary

Do not regenerate Regulation B authority, rules, casebook, or playbook. Wave
1C will pair this package with the repository's frozen Regulation B materials.
The new package must state each FCRA or Regulation V interaction and the exact
point at which the separate Regulation B materials control. Do not invent a
Regulation B proposition from memory.

## Required public outputs

- exact clean text and provenance for each selected FCRA or Regulation V
  source;
- atomic authority units and a question-led coverage plan;
- one small file per rule, worked example, and playbook module;
- matched positive and negative examples for every result-changing FCRA or
  Regulation V boundary in the three questions;
- a short source-limit and final-assembly guide;
- an index that starts with the smallest sufficient packet and can name all
  additional material packets needed for a question; and
- explicit relations and both machine-validation reports.

## Limits

- This is not a complete FCRA, Regulation V, or Regulation B corpus.
- Keep private evaluator controls, oracle selections, expected answers, prior
  generated FCRA aids, prior reviews, and prior results outside the build.
- Use only the frozen source pool supplied to the builder.
- Keep each rule at or below 450 words, each example at or below 500 words,
  each playbook module at or below 350 words, the guide at or below 700 words,
  and each indexed retrieval packet at or below 4,000 words.
- The 4,000-word limit applies to each packet, not the repository or the full
  material needed for one question. Load more than one packet when material.
- Product and record controls must be labeled as recommendations, not law.
- Do not add embeddings, a vector database, a retrieval service, or a new
  application feature.
