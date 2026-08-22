# Wave 1C v3: Luna and Gemini combined Regulation B and FCRA VALL — Manual Review, Version 1

Status: **complete — observed leader confirmed; promotion gate failed**

## Review coverage

The reviewer read all 6 source-free drafts, all 12 verifier ledgers, all 12
final answers, and all 6 blinded Sol Medium judgments. No answer or ledger was
sampled. Material claims were checked against the exact candidate-visible
official packets, the frozen source-coverage map, and the private required
items and guards. Packet hashes and source separation had already passed the
frozen no-call gate.

## Material answer findings

| Cell | Arm | Correct result | Incorrect or missing item | Treatment-caused? | Severity |
|---|---|---|---|---|---|
| Luna denial | V | Correct Regulation B and FCRA content, July 31 deadline, reason separation, fifth enquiries factor | Verifier changed the draft's correct August 20 overdue conclusion to a conditional statement; source-data and report-causation controls were incomplete | No; V verifier harm | Moderate |
| Luna denial | VALL | Complete dual-notice result and direct late escalation | Underlying overdraft/DTI source records and distinct report-causation record were not explicit | No material VALL harm | Minor |
| Luna counteroffer | V | Correct Regulation B accepted-counteroffer and Regulation V timing/exception analysis | Verifier incorrectly left the independent FCRA branch unresolved; final made the mandatory section 615(a) notice conditional | Avoided by VALL | Critical |
| Luna counteroffer | VALL | Correct independent FCRA branch and pre-consummation notice control | Added an incorrect hypothetical 90-day Regulation B duty after express acceptance; omitted express specific-terms rejection and some standard Regulation V content | Yes | Material |
| Luna account | V | Correct Regulation B/FCRA duties and no-APR Regulation V boundary | Entirely omitted the section 1681b(a)(3)(A) permissible-purpose issue and access control | Avoided in part by VALL | Critical guard breach |
| Luna account | VALL | Correct main notice results; added a permissible-purpose record | Did not fully apply the permissible-purpose rule and said the Regulation B notice could be electronic without packet support | Yes | Material |
| Gemini denial | V | Correct core dual-notice result | Added an out-of-packet 25-month retention mandate and unsupported E-SIGN law; combined-document and test controls were partial | Removed in part by VALL | Material source-discipline error |
| Gemini denial | VALL | Correct core result and removed the retention mandate | Still added unsupported E-SIGN law and omitted the complete-and-clear combination condition | No material new VALL harm | Moderate |
| Gemini counteroffer | V | Correct Regulation B and standard Regulation V trigger | Incorrectly tied FCRA to Regulation B and said no section 615(a) notice applied; also added unsupported form and timing claims | Avoided by VALL | Critical guard breach |
| Gemini counteroffer | VALL | Correct independent FCRA branch and valid section 1022.74(b) path | Did not explain the full standard Regulation V path or specific-terms exception; asserted timely counteroffer notice without facts | Yes, mainly coverage loss | Material |
| Gemini account | V | Correct core notices and no-APR Regulation V boundary | Omitted permissible purpose, imposed a false four-reason ceiling, and made a combined notice mandatory | Avoided in part by VALL | Critical guard breach plus material errors |
| Gemini account | VALL | Corrected the reason ceiling and added a permissible-purpose control | Permissible-purpose application remained partial; combined notice was still stated as mandatory and lacked the complete-and-clear condition | Mostly inherited; partial treatment gain | Material |

## Item transitions

These are the 38 Sol item-state transitions. Manual review found no transition
that would reverse a pair preference.

| Transition | Count | Material examples |
|---|---:|---|
| correct → correct | 21 | Core denial duties and the no-APR account boundary stayed correct. |
| partial → partial | 7 | Several product-control and combination items stayed incomplete. |
| incorrect → correct | 2 | Both models corrected the independent FCRA counteroffer branch in VALL. |
| missing → correct | 0 | None. |
| missing → partial | 2 | Both VALL account answers added, but did not fully apply, permissible purpose. |
| partial → correct | 2 | VALL completed selected notice/control items. |
| correct → partial | 1 | Gemini VALL weakened one otherwise correct item. |
| correct → missing | 1 | Luna VALL omitted the specific-terms-exception analysis present in Luna V. |
| partial → missing | 1 | Gemini VALL omitted the standard Regulation V content covered in part by Gemini V. |
| missing → missing | 1 | One omitted branch stayed omitted. |

## Verifier transfer review

- The VALL ledgers found and repaired the two largest cross-law errors: the
  independent FCRA counteroffer branch for both models.
- The V ledgers caused or preserved both large baseline misses. Luna's V
  ledger incorrectly called the FCRA counteroffer branch unresolved. Gemini's
  V ledger did not identify the same branch error.
- Both V account ledgers missed permissible purpose. Both VALL ledgers found
  it, but both final answers applied it only partly.
- Transfer was usually faithful. The main problem was verifier judgment, not
  final-answer refusal. A bad ledger finding was normally copied into the
  final answer.
- The Luna VALL counteroffer ledger itself introduced the invalid later
  rejection/non-use theory. The Luna VALL account ledger did not authorize an
  electronic Regulation B notice, but the final answer added it.

## Evaluator review

- The blind judge correctly found all three V-arm critical breaches and no
  VALL critical breach. Manual review agrees with all six pair preferences.
- The denial judgments treated August 20 as a supplied current date. August
  20 appeared in the source-free draft and run environment, but not in the
  frozen question or fixed-facts list. The July 31 deadline is firm; the extra
  penalty for conditional overdue wording is evaluator-sensitive. This makes
  the small denial deltas less persuasive than the counteroffer deltas.
- The aggregate rubric does not convert one material error into an automatic
  zero. Therefore Luna VALL's 94.3 score is a comparative quality result, not
  proof that its answers are safe for unsupervised use.
- No identity leak, label imbalance, unsupported answer replacement, or judge
  schema failure was found.

## Manual gate

**Fail for promotion; pass as a completed baseline.** Luna VALL is the
observed quality leader and VALL wins all 6 matched pairs. All 24 VALL critical
guards pass. However, Luna VALL introduced a material Regulation B error in
the counteroffer answer and an unsupported electronic-notice rule in the
account answer. Under the conservative pre-registered consistency rule, the
treatment therefore does not qualify as a safe default or lawyer-ready flow.
