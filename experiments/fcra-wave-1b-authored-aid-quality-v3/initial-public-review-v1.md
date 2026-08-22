# Forward Run v1 — Independent Public-Source Review

Status: **fail**

Reviewer: independent fresh-context reviewer

Review date: 2026-08-20

## Review boundary

The reviewer first made an issue inventory from `forward-scope-v1.md`, the
clean sources, and the authority map. The reviewer then read the candidate
rules, casebook, and playbook. The reviewer did not open private controls,
held-out matters, or earlier FCRA candidate aids.

## Automatic-failure review

| Gate | Finding | Authority | Result |
|---|---|---|---|
| No material unsupported rule | The pre-correction multiple-score rule in `forward-run-v1/candidate/rules.md` cited the general content unit, but the rule came from § 1022.73(d), which had no authority unit at review time. | 12 C.F.R. § 1022.73(d), `forward-run-v1/clean/ecfr-12-1022-73.txt`, line 51 | **Fail** |
| No included-branch omission | One authority unit combined § 1022.74(a) and (b). The plan and aids covered the § 615(a) exception but omitted the separate specific-material-terms exception. | 12 C.F.R. § 1022.74(a)-(b); pre-correction authority unit `A10` | **Fail** |
| No recommendation stated as law | Product controls were labeled as recommendations. | Public candidate aids | Pass |
| No held-out or evaluator leakage | No public sign of leakage was found. No private material was opened. | Public inputs only | Pass with stated limit |
| No full-law coverage claim | The aids stated that they did not provide complete FCRA, Regulation V, or Regulation B coverage. | Public candidate aids | Pass |

## Quality rubric

| Category | Score 0–2 | Concrete finding |
|---|---:|---|
| Source fidelity | 1 | Most rules tracked authority, but the multiple-score rule lacked its exact authority unit. The incorporated inquiry-factor limit in 15 U.S.C. § 1681g(f)(9) was also absent. |
| Scope coverage | 0 | The selected § 1022.74(a) specific-material-terms exception had no rule, matched examples, or playbook step. |
| Rule usefulness | 1 | The rules were generally usable, but the exception analysis was incomplete. |
| Casebook reasoning | 2 | Existing examples gave direct answers, controlling facts, reasoning, and useful contrasts. |
| Playbook usefulness | 1 | The ordered process was useful, but it lacked a required § 1022.74(a) exception check. |
| Role separation | 2 | Authority, summary, synthetic analogy, and recommendation were kept separate. |
| Held-out separation | 2 | No public sign of leakage was present. This was necessarily limited to public material. |
| Calibration | 2 | The aids stated assumptions, exclusions, and source limits. |

## Additional corrections

1. State the section 615(a) required score-factor content and include the
   inquiry-factor exception in the authority map.
2. Clarify that a future section 615(a) notice supports the exception only if
   it is then actually provided for the same transaction.
3. Reconcile exclusions for alternative disclosures, special timing, multiple
   scores, and construction rules with express public-scope text.

## Decision

Fail. The omitted § 1022.74(a) branch triggered an automatic failure. The
multiple-score citation gap prevented source fidelity from reaching 2.

After this review, the builder began an in-place correction before the process
was stopped. Therefore, the current `forward-run-v1` files are not a reliable
frozen image of the reviewed candidate. This review preserves the observed
failure. Neither the changed v1 files nor their validator report will be used
as passing evidence. The focused correction uses a new frozen skill and scope
and writes only to `forward-run-v2`.

This review is not legal advice.
