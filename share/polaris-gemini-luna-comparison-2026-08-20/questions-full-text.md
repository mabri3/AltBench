# Full Benchmark Questions

## RB-01 — Model explanations and reason mapping

We use an XGBoost model as the sole decision system for a completed consumer
loan application. The model automatically denied the application. No manual or
judgmental review affected the result.

TreeSHAP produces four negative feature contributions after the decision. The
team proposes mapping technical feature names to broader consumer-facing reason
codes and sending the notice automatically. The TreeSHAP output and mapping
have not yet been tested to determine whether they accurately identify the
specific principal factors actually considered or scored by the model.

Can we use that process? What must the notice say, and what controls should we
put in place before automation?

## RB-02 — Sequential underwriting waterfall

A completed consumer application passed an automated fraud stage. It then
failed an automated cash-flow stage because of recurring negative month-end
balances and two recent nonsufficient-funds events. Those were the principal
factors that caused the final denial. The process stopped before the planned
bureau stage, so no bureau report or credit score was ordered or used. There
was no manual or judgmental review.

Must we run the unused bureau stage? Which reasons belong in the Regulation B
notice, and what should the product record?

## RB-03 — Unaccepted lower-amount counteroffer

A consumer submitted a completed application for a $10,000 closed-end loan on
May 10, 2026. The creditor could not approve that amount because the requested
payment was too high relative to verified income. On June 1, 2026, the creditor
offered $3,000. The June 1 message described only the counteroffer. It did not
contain the written adverse-action content required by 12 C.F.R.
§ 1002.9(a)(2). The offer expired on June 15. The consumer did not accept or use
it.

What notices are required? State the outside deadline and whether the offer had
to remain open for 90 days.

## RB-04 — Abandoned incomplete digital application

A consumer requested a loan and provided identity, requested amount, and income
information on August 1, 2026. The written flow puts a button labeled “Submit
application” after the bank-link step. The creditor's actual practice, however,
is to evaluate and sometimes decide requests after the identity-and-income
step. Under those actual procedures, the August 1 request is an application.

The applicant did not link a bank account. Linking is an applicant-completable
step, the bank information is required for this product, and the creditor lacks
enough information to make a credit decision without it. The applicant did not
expressly withdraw. The creditor made no credit decision and sent no notice.

On August 15, can the creditor close and delete the record under a 14-day
abandonment rule? What must it do instead?

## RB-05 — “Check Your Rate” with no offer

A creditor operates a tool called “Check Your Rate.” Under the creditor's
actual procedures, a consumer uses the tool to request consumer credit and
provides all information that the creditor regularly obtains and considers for
that tool. The creditor evaluates the consumer-specific information. Because
verified recurring debt payments are too high relative to verified income, the
creditor makes a final decision for every product in the tool and tells the
consumer, “No offers available—we cannot approve your request.”

Is this an inquiry, a prequalification, or an application? What notice and
product changes are required?

## RB-06 — Education features in underwriting

A consumer lender is considering college identity, school ranking, and degree
major as variables in a new automated scorecard. None of the three variables
is itself a prohibited-basis characteristic. The development team did not use
protected-basis data to define the variables or decision rules. Preliminary
testing shows different approval rates across demographic groups, but the
current evidence does not show that the variables were designed or applied
with the intention of advantaging or disadvantaging applicants on a prohibited
basis. The variables are not in production. Their relationship to repayment,
stability, and available alternatives has not been validated. There is no
manual override stage.

May product launch these variables now? Explain the current Regulation B rule,
what the preliminary disparity does and does not establish, and the controls
needed before a launch decision.

## RB-07 — Overdrafts and protected income

A consumer lender proposes an automated cash-flow policy with three rules:

1. decline after more than two recent overdrafts;
2. discount all income from a part-time gig job by 30 percent solely because
   it is part-time gig income; and
3. exclude state unemployment compensation and Social Security disability
   income solely because they are public-assistance income.

The overdraft rule is applied uniformly and has a documented relationship to
repayment. For the two income rules, the lender performs no review of the
applicant's actual amount, history, eligibility period, or probable
continuance. If an income rule causes a denial, the current notice would state
only “unstable income.”

Which rules may product use? What must change in underwriting and in any
adverse-action reason?

## RB-08 — Device metadata moved from fraud to credit

A consumer lender's fraud software records device operating system, browser
language, email-domain age, and battery level. Data science wants to reuse the
same fields in an automated credit scorecard. The fields are not prohibited
bases and are not yet used for credit. Correlation testing shows different
distributions across demographic groups, but the current evidence does not
show that any field was designed or applied as an intentional protected-basis
proxy. The team has not completed credit-risk validation, data-quality review,
or a test that the final system can identify the actual principal factors that
cause a denial. The proposed notice would translate any device factor into
“insufficient credit profile.”

What may product do now? Separate the discrimination analysis, prudent launch
controls, and adverse-action reason requirement.

## RB-09 — ZIP code in underwriting and advertising

A consumer lender proposes two uses of five-digit ZIP code. Risk would apply a
uniform ZIP rule in underwriting because some ZIP codes have higher historical
losses. Growth would suppress credit advertisements in those same ZIP codes.
The ZIP codes have materially different racial and ethnic composition. ZIP is
not itself a prohibited basis. The current evidence does not show that either
rule was designed or applied with the intention of advantaging or
disadvantaging applicants on a prohibited basis, and the proposed ad contains
no express discriminatory preference. The lender has not validated the loss
relationship, reviewed whether ZIP is an intentional proxy, defined a neutral
service area, or tested treatment of similarly situated applicants.

May either team launch now? State what the supplied current Regulation B text
does and does not establish, and give the next product controls.

## RB-10 — Age points in a scorecard

A consumer lender wants its automated scorecard to assign fewer points to
applicants under age 25 and bonus points to applicants age 62 or older. The
team calls the scorecard statistically sound, but it has not supplied the
development sample, accepted statistical validation, periodic revalidation,
or the lender's own performance evidence. The program is not a special
purpose credit program. A separate manual-review team also proposes using an
applicant's age by itself as a negative override factor.

May the lender implement the under-25 reduction, the age-62 bonus, or the
manual negative override? What proof and limits apply?

## RB-12 — Voluntary demographic self-test

A consumer lender wants to ask unsecured personal-loan applicants for their
race, national origin, and sex. No law, order, agreement, HMDA rule, or small-
business rule requires this collection. The questions would be optional. The
screen would say only: “Optional information for our internal fairness study.”
The lender will not infer answers by visual observation or surname.

The study has two parts: (1) analysis of existing application and loan files;
and (2) a new applicant survey designed and used specifically to measure the
lender's compliance with ECOA and Regulation B. The new survey creates factual
information that is not available and cannot be derived from existing credit
records. The lender wants both parts to be privileged. Its plan does not state
what it will do if results show that a violation is more likely than not.

May product start the collection as designed? State the required inquiry
disclosure, which work may qualify as a privileged self-test, and what must
happen if the test shows a likely violation.

## RB-14 — Lookalike credit advertising

A lender proposes a neutral personal-loan advertisement. It contains no words,
images, symbols, or video that express a protected-group preference or suggest
that any protected group will be denied or receive worse terms. The lender
would give an advertising platform a seed list of existing customers with
high credit scores. The platform would select a lookalike audience. The lender
has not asked the platform to use a prohibited basis. Current evidence does
not show that the audience method was designed or applied as an intentional
protected-basis proxy. A simulation shows different audience shares across
racial groups. The campaign is not live. It does not route applications or
change underwriting. The lender has not reviewed the seed, delivery rules, or
treatment of comparable consumers.

Does the supplied current Regulation B text establish a violation on these
facts? Separately, should product launch before the stated review is complete?
Separate the exact legal rules from prudent launch controls.

## RB-15 — Marketplace routing by race

An online marketplace regularly selects the lenders to which consumers may
send credit requests. A consumer becomes an applicant for the partner lender
by completing a common credit form. The partner lender regularly participates
in this credit decision and sets the routing and offer terms. The marketplace
and partner jointly approved a routing rule that uses the consumer's self-
reported race. Among applicants with the
same credit facts and requested product, the rule sends Black applicants only
to a higher-price lender and sends White applicants to the partner's lower-
price offer. Both companies knew the rule before using it. The screens contain
no separate statement about race and do not tell applicants why offers differ.

May the marketplace or partner lender use this routing rule? Explain who is a
creditor for the relevant provisions, the controlling discrimination rule,
and the immediate product action.

## RB-18 — For-profit program limited to women

A for-profit lender proposes a special purpose consumer-credit program limited
to women who apply as natural persons. Its draft written plan identifies the class,
sets underwriting procedures, provides market evidence of need, explains why
the class would not receive this credit under the lender's standards without
the program, explains why the need requires the sex characteristic and cannot
be met by a program without it, and sets a one-year reevaluation date. The
program would use sex
as an eligibility factor. It is not authorized by federal or state law and is
not offered by a nonprofit. It has not launched.

Does this design qualify under the supplied current § 1002.8? State the
controlling limit, what the otherwise complete plan does and does not cure,
and the product decision.

## RB-19 — Age inquiry for a valid nonprofit program

A nonprofit organization has established a valid § 1002.8(a)(2) special
purpose credit program for applicants age 62 or older. Each applicant has the
capacity to enter a binding contract. The program was not
established and is not administered to evade Regulation B, and it does not
discriminate among eligible participants on another prohibited basis. The
creditor wants to ask each applicant's age and use it only to decide program
eligibility. It will not use age to score creditworthiness or make decisions
outside this program.

May the creditor request and consider age for this purpose? State the limits
that keep the inquiry and use inside the supplied exception.

## RB-21 — Matched-pair self-test result

A consumer lender voluntarily hired independent matched-pair testers to make
fictitious preapplication inquiries at selected branches. No government
authority required the test. The study was designed and used specifically to
measure the lender's compliance with ECOA and Regulation B. It created factual
information that was not available and could not be derived from actual loan
or application files.

The completed test shows that it is more likely than not that a loan-officer
script caused a Regulation B violation. The test identifies no actual applicant
whose rights were violated; every tester was fictitious. The lender has not yet
changed the script or adopted a corrective-action plan.

What parts of this work may receive the supplied self-test privilege? What must
the lender do now for the privilege to apply, and what remedial relief is or is
not required on these fixed facts?

## RB-22 — Marital-status choices for secured individual credit

A consumer applies individually for a loan secured by the applicant's own
certificate of deposit. The spouse will not use the account, sign the note, or
provide property or income. The proposed application requires one selection:
“Single,” “Married,” “Divorced,” or “Widowed.” It does not offer “Unmarried” or
“Separated.” It asks no separate question about the spouse.

May the creditor ask marital status for this application? If it may, can it use
the proposed choices? Give the exact product change required by the supplied
rule without inventing a spouse-information requirement.

## RB-23 — Support obligations and support income

A personal-loan applicant's salary is enough to qualify. The applicant does not
want the creditor to consider alimony, child-support, or separate-maintenance
income. The digital form has two required fields:

1. “Monthly alimony, child-support, or separate-maintenance payments you must
   pay”; and
2. “Other income source,” with examples that include alimony, child support,
   and separate maintenance.

The form gives no notice that an applicant need not reveal support income when
the applicant does not want it considered. The creditor evaluates any income
that an applicant chooses to rely on.

Which field may remain, which field must change, and how must the creditor
evaluate support income if an applicant later chooses to rely on it?

## RB-24 — Completed AVM for a first-lien HELOC

A consumer applies for an open-end home-equity line of credit that will be
secured by a first lien on the consumer's one-unit dwelling. On the second
business day after the application, the creditor sends the written notice of
the right to valuation copies. On the fifth business day, the creditor receives
an automated valuation model report, accepts it without revision, and treats it
as complete. The report estimates the dwelling's value and was developed for
this application. Account opening is scheduled for the twentieth business day.
The applicant has not waived the timing rule.

Product plans to give the AVM report to the applicant at account opening. Is
that plan compliant? State why the report is or is not covered, the controlling
delivery time, and the practical correction.

## RB-25 — Oral request on an incomplete application

A creditor received a consumer application that lacks a tax return the
applicant can provide. Without it, the creditor has insufficient information
to make a credit decision. On day 5, an employee orally asked for the return.
The applicant did not respond. The creditor sent no written notice. On day 35,
its system silently closed the file as “withdrawn.” The creditor received more
than 150 applications in the preceding calendar year.

Did the creditor comply with the supplied incomplete-application rule? State
the permitted notice paths, the required written-notice contents when that path
is used, and the immediate product correction.
