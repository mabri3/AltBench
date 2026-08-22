# Material Review — Version 1

Status: **passed; safe to freeze; no candidate calls made during review**

## Review standard

The material gate checks answerability, current-law provenance, proposition
coverage, candidate/evaluator separation, exact-fact discipline, aid accuracy,
internal conflicts, wording quality, and exposure. Passing means the packets
are fit for this experiment. It is not a legal opinion or product approval.

## Question repairs

The source inventory had no unused matter already marked both answerable now
and unseen. RB-01 through RB-05 were selected because they cover five distinct
notice mechanisms. They were repaired before any model call:

| Matter | Missing fact in inventory | Version 1 repair |
|---|---|---|
| RB-01 | Whether explanation output matched the actual model decision and whether manual review affected it | Fix model as sole system, no manual review, and mapping not yet tested |
| RB-02 | Actual cash-flow factors and unused downstream stage | Fix the two principal factors, no report/score, and no manual review |
| RB-03 | Whether June 1 was a combined notice | Fix June 1 as counteroffer-only and add exact dates and reason |
| RB-04 | Whether a request was an application, who supplies missing data, and whether a decision was possible | Fix actual procedures, applicant-completable bank link, insufficient data, no withdrawal, and no decision |
| RB-05 | Creditor identity, completeness, finality, reason, and report use | Fix direct creditor, completed request, final communicated decline, actual reason, and no report/score |

These repairs remove branches that would otherwise reward guessing. Each
matter now has a determinate Regulation B answer from supplied materials.

## Current source review

- The clean files were fetched on `2026-08-19` from the CFPB's current pages
  for §§ 1002.2, 1002.9, 1002.12, and Appendix C.
- The saved bytes match the hashes recorded by the source loader.
- The CFPB's withdrawn-guidance page confirms that Circular 2022-03 was
  withdrawn on May 12, 2025. Circular 2023-03 is archived. Neither is included
  or used as current authority.
- The complex-model question uses only the current regulation's actual-reasons,
  scoring-system, reason-selection, and sample-form provisions. The practical
  test-before-automation recommendation is a control needed to determine
  whether those current requirements are met; it is not described as a
  separate regulation-prescribed validation method.

## Authority-dose review

- Clean contains only the four relevant current section/appendix pages. It is
  not the complete statute or full Regulation B.
- Oracle contains one question-specific file built by exact line selection from
  the clean files. It adds no paraphrase to the legal text.
- Each dose covers `40/40` items. Oracle size ranges from about 10.9 KB to
  20.3 KB per question, compared with about 85.3 KB for the shared clean dose.
- `build_oracle_sources_v1.py` is deterministic. Rebuilding it must reproduce
  the frozen oracle hashes before calls.

## Aid review

| Check | Rules | Casebook | Playbook |
|---|---|---|---|
| Marked non-authority | Pass | Pass | Pass |
| Uses only supplied legal topics | Pass | Pass | Pass |
| Application/prequalification rule accurate | Pass | Pass | Pass |
| Actual-reasons and staged-system rule accurate | Pass | Pass | Pass |
| Counteroffer branches and 90-day rule accurate | Pass | Pass | Pass |
| Incomplete-application alternatives accurate | Pass | Pass | Pass |
| Record closure/deletion distinction accurate | Pass | Pass | Pass |
| FCRA kept outside the experiment scope | Pass | Pass | Pass |
| No withdrawn circular used as authority | Pass | Pass | Pass |
| No private item IDs or score labels | Pass | Pass | Pass |

The casebook intentionally contains analogous examples because analogy is the
tested mechanism. Its “analogous” and “not analogous” lines name the facts that
must match. The examples use different names, amounts, dates, and product
labels from the scored questions.

## Conflict and sloppiness review

- The 30-day completed-application rule is anchored to receipt of the completed
  application.
- The 90-day counteroffer rule is anchored to counteroffer notification and is
  not described as an offer-duration rule.
- June 1 plus 90 days was independently calculated as August 30, 2026.
- The 25-month rule is limited to consumer credit in these matters.
- “Application” is tied to actual procedures. It is not tied to a field count
  or interface label.
- No aid uses “four reasons maximum,” equates FCRA key factors with ECOA
  reasons, or treats a score, vendor, report, policy, or generic code as an
  actual reason.
- No aid says TreeSHAP is legally required or legally sufficient.
- No aid changes a fixed fact into an open branch.
- FCRA is outside the question and scoring scope. No affirmative no-FCRA legal
  conclusion is required, avoiding conflict with Appendix C's separate
  outside-source discussion in the clean packet.

## Completed gate evidence

- The deterministic validator passed. It confirmed clean-source hashes, exact
  oracle lines, smaller oracle packets, five questions, eight scored items per
  question, 40 coverage rows, aid separation, and answerability facts.
- The independent Sol Medium review passed on attempt 7 with no findings. It
  found clean and oracle coverage complete and all three aids conflict-free for
  each question.
- Earlier review attempts remain stored. They found and caused repairs to one
  malformed oracle excerpt, incomplete right-to-request details, imprecise
  incomplete-application timing, broad application wording, and overstrong
  product-control language.
- Luna Medium, Gemini Flash Medium, and the neutral Sol Medium schema probe all
  passed in `preflight/execution-probes-v2/manifest.jsonl`.
- Gemini returned one nested `answer` object. The experiment runner unwraps it
  once, preserves the raw output, and records the wrapper shape. This changes
  no candidate content.
- An exact-phrase exposure scan found the new facts only inside this
  experiment's question, private-control, and independent-preflight artifacts.
  No earlier candidate experiment contained these five fixed matters.

The only remaining setup action is the immutable input freeze.
