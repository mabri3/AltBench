# Gemma 4 31B Raw-Baseline Manual Review, Version 1

Status: complete

## Scope

The review covered all four fresh Gemma G0 answers and all four blinded Sol
Medium judgments. It checked the answers against the frozen private issue
checks and error guards and confirmed the empty legal-source boundary.

## Result

Gemma 4 31B's descriptive raw score was `66.688`. The exact frozen Sol Light
raw answers scored `89.638` in the same direct pairs. Gemma-minus-Sol was
`-22.950`, with zero wins and four losses. The descriptive 90% interval was
`-34.642` to `-11.258`.

Gemma reached the correct bottom-line result in all four matters. The large
score loss came from inaccurate general rules, missing legal branches, weak
source traceability, and incomplete product controls.

| Dimension | Gemma | Sol Light | Gemma minus Sol |
|---|---:|---:|---:|
| Legal accuracy | 72.000 | 93.000 | -21.000 |
| Material coverage | 63.750 | 85.000 | -21.250 |
| Usefulness | 73.750 | 91.000 | -17.250 |
| Source support | 41.500 | 85.750 | -44.250 |
| Communication | 81.750 | 94.250 | -12.500 |

The source-support score partly reflects the intended raw condition. Neither
model received sources, but Sol recalled and named the controlling provisions
more precisely. Gemma usually named only the statute or general topic. This is
a base-knowledge and traceability difference, not a failure to use a supplied
source.

## Matter review

### JR-01 — `56.000`

Gemma correctly permitted evaluation of the voluntarily selected spouse and
recognized the written authorization. It did not identify § 1681b(a)(2), the
specific voluntary-spouse rule, § 1681b(f), or the § 1681e(a) certification
process. It treated Regulation B mainly as a general protected-class concern
and incorrectly suggested that rejecting the spouse would necessarily require
a Regulation B adverse-action notice. It also omitted several role and
documentation controls.

### JR-02 — `86.300`

This was Gemma's strongest answer. It correctly limited the signature to the
control agreement and rejected a note, guarantee, or personal liability. It
gave useful workflow and drafting controls. It did not cite § 1002.7(d)(4),
identify the spouse expressly as a non-applicant co-owner, or warn that the
collateral signature does not prove joint-credit intent.

### JR-03 — `67.750`

Gemma correctly concluded that Regulation B does not require an e-signature
and recognized the authenticated statement as joint-intent evidence. It did
not cite § 1002.7(d)(1) or state the exact evidence-of-each-person's-intent
test. It omitted key factual distinctions and preservation controls. It also
incorrectly said that adverse-action notices must be sent to all joint
applicants; Regulation B permits notice to one applicant in a multiple-
applicant transaction. Its closing clarification was unnecessary because the
fixed facts already answered the controlling question.

### JR-04 — `56.700`

Gemma correctly blocked the pull and separated a contact from a credit
participant. It incorrectly framed express written consent as a universal
requirement and repeated that error in its proposed workflow. Written
instructions are one permissible-purpose route, not the only one. It omitted
the principal § 1681b branches, § 1681b(f), and § 1681e(a). Its statement that
an improper pull exposes the lender to statutory and punitive damages was
overbroad because remedies depend on facts such as willfulness, negligence,
and actual loss.

## Pattern

Gemma was good at classifying the practical result. It was much weaker at the
legal path needed to support that result.

- It replaced exact statutory routes with broad consent or fairness language.
- It added incorrect notice propositions in two matters.
- It omitted role distinctions and source-specific controls.
- It gave no pinpoint legal citation in any matter.
- It asked an unnecessary clarification in two answerable-now matters.

This pattern is important for the scaffold hypothesis. Gemma's problem was not
only missing citations. It lacked the exact decision path and sometimes filled
that gap with an overbroad rule.

## Resources and integrity

- All `4/4` Gemma calls and `4/4` judgments completed.
- There were no provider, connection, schema, or validation failures. No retry
  was needed.
- All Gemma source lists were empty, and the frozen-message check found no
  authority or aid identifiers.
- Gemma averaged `272` words and about `5.552` seconds per answer. The prior
  Sol Light raw calls averaged `218` words and about `16.082` seconds.
- The Sol answers were exact frozen artifacts. They were not regenerated.
- Judge label order was balanced two-to-two.

## Conclusion

Gemma 4 31B is not competitive with Sol Light as a raw legal answer model for
this family. Confidence in that within-family direction is high because it
lost all four direct pairs by a large margin and had repeated legal errors.

This experiment does not test Gemma with authority, rules, or a playbook. It
therefore does not show whether the scaffold could close the gap. If Gemma's
low cost or speed makes that question important, the next bounded test should
compare Gemma G0 with a one-pass Gemma authority-plus-rules answer. A playbook
arm should be added only after that first context gain is measured.

