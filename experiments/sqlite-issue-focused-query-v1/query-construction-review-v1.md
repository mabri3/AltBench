# Query Construction Review V1

Status: `passed and frozen before evaluator access`

This review is nonnumeric. It uses only the four public questions and the
general construction rule in the authorized prompt. No qrel, evaluator
package, Oracle answer, prior candidate answer, required-item label, or private
score result was opened while the Q1 queries were drafted or reviewed.

## Review standard

Each Q1 query must be one sentence and no more than 45 whitespace-separated
words. It must put the retrieval target first, preserve the supplied actor and
trigger, name the requested legal duties or work product and useful timing or
exception concepts, and name a law only when the public question does. It must
not invent a fact, state a result, cite a source or section, list expected
passages, or import evaluator language.

## W1C-DENIAL — pass

The query starts with the requested determination. It identifies the creditor,
completed application denial, consumer-report and credit-score use, the named
laws, notices, timing, distinct reason and score-factor concepts, possible
combined document, and pre-release records. All concepts are in the public
question. It states no legal conclusion and includes no citation or section.

## W1C-COUNTEROFFER — pass

The query starts with the requested determination. It identifies the creditor,
accepted materially less favorable counteroffer, consumer-report and
credit-score use, the three named legal regimes, the requested notices,
action-taken duty, timing before consummation, and records. All concepts are in
the public question. It removes rates, amounts, and other narrative detail. It
states no legal conclusion and includes no citation or section.

## RB-02 — pass

The query starts with the requested determination. It identifies the creditor,
completed-application denial at the automated cash-flow stage, the unused
consumer-report and credit-score stage, Regulation B notice reasons,
staged-decision duties, and product records. All concepts are in the public
question. It states no legal conclusion and includes no citation or section.

## FCRA-AN-01 — pass

The query starts with the requested determination. It identifies the creditor,
loan denial after use of the Experian report and numerical score, FCRA notice
duties and contents, score and factor disclosures, timing, and pre-release
records. All concepts are in the public question. It states no legal conclusion
and includes no citation or section.

## Freeze decision

All four queries pass. Their exact Q0 and Q1 text is frozen in
`queries-v1.json`. No query can change after evaluator access. A later change
would require a new experiment version.
