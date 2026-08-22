# Material Review — Version 1

Status: **material and execution gates passed; frozen for execution**

## Review standard

The gate checks answerability, novelty, current-law provenance, exact
source-to-score coverage, candidate/evaluator separation, fixed-fact
discipline, aid accuracy, internal conflicts, leakage, and wording likely to
cause a wrong answer. Passing makes the materials fit for this experiment. It
is not a legal opinion or product approval.

## Matter selection and repair

RB-06 through RB-10 were unclassified in the source corpus and had not appeared
in prior candidate runs. Version 1 fixes each decisive fact before calls:

| Matter | Repaired uncertainty |
|---|---|
| RB-06 | Production status, protected-data design, present intent/proxy evidence, validation, and manual review |
| RB-07 | Exact income sources, reason for each categorical treatment, individualized review, overdraft evidence, and notice wording |
| RB-08 | Credit production status, intentional-proxy evidence, validation, reason capability, and proposed wording |
| RB-09 | Separate underwriting and advertising designs, current intent and message evidence, service-area and comparator review, and loss validation |
| RB-10 | Score-validation evidence, special-purpose status, exact nonelderly and elderly changes, and separate judgmental override |

Each question now supports a present product decision from the supplied
Regulation B text. Remaining unknowns qualify controls; they do not block the
answer.

An exact-phrase repository scan found the repaired facts only in the corpus
source and this experiment. Prior candidates did not answer these versions.

## Current source and oracle review

- The four current CFPB pages for §§ 1002.2, 1002.4, 1002.6, and 1002.9 were
  fetched on `2026-08-19`; loader hashes are preserved.
- The current § 1002.6(a) page states that the Act does not provide an effects
  test and describes intentional protected-basis proxy design or application.
  Every question, aid, checklist, and oracle file uses this current rule.
- Five oracle files contain only exact lines copied from those frozen pages.
  They range from about 11.8 KB to 15.5 KB; the four-page clean library is
  about 76.1 KB.
- Deterministic validation confirms exact-line reproduction and `40/40`
  unique source-coverage rows.

## Aid review

| Check | Rules | Casebook | Playbook |
|---|---|---|---|
| Marked non-authority | Pass | Pass | Pass |
| Current no-effects-test text | Pass | Pass | Pass |
| Disparate treatment and intentional proxy kept distinct | Pass | Pass | Pass |
| Protected-income rules accurate | Pass | Pass | Pass |
| Predictive and judgmental age branches accurate | Pass | Pass | Pass |
| Discouragement text kept statement-specific | Pass | Pass | Pass |
| Law and prudent controls separated | Pass | Pass | Pass |
| Actual-reasons rule accurate | Pass | Pass | Pass |
| No item IDs, grading terms, or exact matter leakage | Pass | Pass | Pass |

## Independent review and repair history

Sol Medium ran in a neutral temporary directory and received no candidate
answers.

- Attempt 1 returned `repair_required`. It found that RB-10 omitted operative
  § 1002.6(b)(2)(i) and (iii) text and that reused prior prompts forced notice
  deadlines, counteroffers, incomplete-application procedures, and record
  rules into unrelated underwriting questions.
- The repair added the missing exact RB-10 text, removed the unscored RB-10
  notice-control demand, and replaced all four reused process prompts with
  underwriting-specific prompts that follow each oracle boundary.
- Deterministic validation then passed again.
- Attempt 2 reviewed all `40` items, five critical guards, five oracle files,
  and all aid and process text. It returned `pass` with no material or minor
  findings. All five questions were marked answerable now, oracle-complete,
  current-rule correct, and aid-conflict-free.

Both attempts and their complete inputs, schemas, outputs, stderr, stdout, and
hash records remain preserved.

## Gate result

The legal-material part of preflight passes. Luna Medium, Gemini Flash Medium,
the Sol Medium primary schema, and the Sol High trigger schema all passed on
attempt 1. Gemini returned a nested `answer` object; the runner preserves the
raw output and unwraps it once without changing its text. No candidate call has
occurred. The balanced schedules, expected calls, exact inputs, and scripts are
now hash-frozen in `freeze-manifest-v1.json`.
