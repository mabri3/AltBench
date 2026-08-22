# FCRA and Regulation V Product-Counsel Analysis Playbook

Status: proposed teaching material for lawyer review

Version: `1.0`

Reviewed against the linked source family: `2026-08-20`

## Scope and source-limit gate

Use this playbook for one bounded issue: a consumer report changes the terms
offered on a new request for consumer credit. It covers the general Regulation
V trigger, the credit-card application or solicitation branch, the section
615(a) adverse-action notice exception, general notice content and timing, and
conditional score content. It excludes Regulation B application-status,
adverse-action classification, principal-reason, and timing rules; account
review; business credit; alternative score disclosures; state law; and fair
lending. The five boundaries named in the public scope are the complete
inclusion list for this package. Other exceptions, special timing rules, and
construction rules require a separate source review. When authority is
missing: (1) give only the supported in-scope
conclusion, (2) identify the missing source and controlling fact, and (3)
state the focused research or lawyer-review action. Never fill the gap from
memory.

## P1 — Confirm scope and evidence

### Objective

Decide whether the matter belongs in this bounded new-consumer-credit workflow
and whether the transaction record can support a source-grounded analysis.

### Facts to confirm

- The purpose of the requested credit and the product type.
- The application, original request, counteroffer, acceptance, use, funding, and decision timestamps.
- Each consumer report and report-derived input used in the decision.

### Decision process

First exclude business-purpose credit and account review. Confirm that the
question concerns new credit and a person subject to the subpart. Separate an
offer from credit actually granted, extended, or otherwise provided. Inventory
which requested conclusions are FCRA or Regulation V issues and which require
Regulation B or another excluded source. Continue with supported issues even
when an excluded issue remains open.

### Source check

Use `A4-REGV-SCOPE` for the consumer-purpose and report-use boundary. Use
`A1-FCRA-ADVERSE-ACTION-DEFINITION` to identify, but not fill, the incorporated
Regulation B source gap.

### Output check

The work record must state the covered question, excluded questions, known
facts, assumptions, and missing primary authority. Recommended control: link
each fact to a product record rather than relying on a narrative alone.

### Escalate when

Escalate when purpose is mixed or unclear, the product is account review, the
record cannot show acceptance or use, or the requested conclusion depends on
Regulation B classification, status, reasons, or timing.

## P2 — Test provision, report causation, and unfavorable terms

### Objective

Decide whether the general Regulation V risk-based-pricing trigger is present
for the new credit and identify the branch-changing transaction fact.

### Facts to confirm

- Whether credit was granted, extended, funded, opened, drawn, or otherwise provided.
- The material term for the product and the term actually provided.
- The report input's causal effect and the favorable comparison benchmark.

### Decision process

Confirm actual provision of credit before comparing prices. If the consumer
did not accept or use a counteroffer and no credit was provided, state that the
general Regulation V trigger is absent and route any adverse-action question
to the missing Regulation B authority. If credit was provided, identify the
correct material term under § 1022.71(n). Confirm that report information
caused that term and that the resulting cost is significantly greater than the
cost on the favorable benchmark terms for the relevant product.

### Source check

Use `A5-REGV-MATERIAL-TERMS` for the term and cost test. Use
`A6-REGV-GENERAL-TRIGGER` for provision, report causation, and the comparison.

### Output check

State each trigger element separately. Do not say only “risk-based pricing
applies.” Identify the accepted or unaccepted state, term, benchmark,
causation, and cost significance. Recommended control: retain the decision
trace and price table used for that consumer.

### Escalate when

Escalate when acceptance telemetry conflicts, funding occurred without a
clear agreement, the relevant benchmark population is unknown, the report's
causal role is uncertain, or cost significance requires product-specific
judgment.

## P3 — Select the general or credit-card comparison

### Objective

Choose the correct comparison method when the product may be a credit card
issued through an application program or solicitation.

### Facts to confirm

- Whether the product is a credit card and how the consumer applied.
- Every possible purchase annual percentage rate in that application or solicitation.
- The issued purchase rate and whether report information selected it.

### Decision process

For a non-card product, remain in the general branch. For a card, ask whether
the consumer applied through a program or solicitation with more than one
possible purchase rate. If yes, the issuer may compare the issued purchase
rate with the lowest purchase rate in that same offer. A report-based issued
rate above that floor triggers the notice unless an exception applies. If the
offer has one purchase rate, or the consumer receives its lowest rate, do not
compare the consumer with a different card offer under this method.

### Source check

Use `A5-REGV-MATERIAL-TERMS` to confirm the credit-card material term. Use
`A7-REGV-CARD-BRANCH` for offer scope, rate comparison, and examples.

### Output check

Name the exact application or solicitation, its rate set, its lowest purchase
rate, the issued rate, and the report's role. Recommended control: preserve
the exact consumer-facing offer version with the pricing decision.

### Escalate when

Escalate when the offer version is missing, a charge card or home-equity
access card may require a different term, the price changed after account
opening, or product proposes comparison with a different card offer.

## P4 — Test the section 615(a) exception without merging notices

### Objective

Decide whether provision of a section 615(a) adverse-action notice removes the
separate risk-based-pricing notice and preserve the one-way notice relationship.

### Facts to confirm

- Whether adverse action is established under controlling law.
- Whether consumer-report information caused the action in whole or part.
- Whether a complete section 615(a) notice is actually provided for the same transaction.

### Decision process

Do not classify a rejected counteroffer as adverse action from this package.
If adverse action is established and the section 615(a) notice is provided for
the transaction, apply the exception and do not require a separate Regulation
V risk-based-pricing notice. Still test every section 615(a) content item. If
the notice is absent, planned but not delivered, or tied to a different
transaction, the exception is absent. A future section 615(a) notice can
support the statutory exception only if the person then actually provides it
for the transaction. Never use a risk-based-pricing notice to replace a
required section 615(a) notice.

### Source check

Use `A2-FCRA-615A-NOTICE` for the section 615(a) trigger and base content,
`A11-FCRA-SCORE-DISCLOSURE` and `A13-FCRA-INQUIRY-FACTOR` for its
incorporated score items and inquiry-factor exception,
`A3-FCRA-RBP-STATUTE` for the statutory exception and non-substitution rule,
and `A10-REGV-EXCEPTIONS` for the Regulation V exception.

### Output check

State whether adverse action was established, what source establishes it, and
whether the section 615(a) notice was provided for this transaction. If the
exception applies, list the section 615(a) content check. Recommended control:
retain delivery proof linked to the transaction.

### Escalate when

Escalate when the adverse-action classification depends on absent Regulation B
authority, notice delivery cannot be proved, score-use data is missing, or
product seeks one generic notice without a source-by-source content check.

## P5 — Assemble and verify the Regulation V notice

### Objective

Build the required risk-based-pricing notice after the trigger and exception
analysis, with correct content for actual score use and correct delivery time.

### Facts to confirm

- Closed-end or open-end product and the approval, consummation, and first-transaction times.
- Every reporting agency whose report was used and its required contact information.
- Whether a numerical score was actually used to set terms and, if so, its metadata.

### Decision process

Start with every general content item in R5. For closed-end credit, deliver
before consummation and after approval is communicated. For open-end credit,
deliver before the first transaction and after approval is communicated. Then
inspect the decision trace. If a numerical score set the terms, add the score
explanation, score, range, adverse key factors within the stated limit, date,
and provider. If only non-score report data set the terms, omit the conditional
score-use list but keep all general content.

### Source check

Use `A8-REGV-NOTICE-CONTENT` for the full general and score-conditional lists.
Use `A9-REGV-FORM-TIMING` for clear and conspicuous form and new-credit timing.

### Output check

Check every list item individually. Confirm that all used reporting agencies
are named, the 60-day free-report statement and contact path are present, and
score fields match the decision record. Recommended control: store the exact
rendered notice, delivery event, and source data.

### Escalate when

Escalate when score use cannot be reconstructed, key-factor data are missing,
delivery occurred outside the stated window, an alternative disclosure under
§ 1022.74(d)–(f) is proposed, or a model form is needed but has not been
reviewed against its exact text.

## P6 — Test the specific-material-terms exception

### Objective

Decide whether a consumer who received the specific terms requested falls
within the exception, or whether post-request report use prevents reliance on
that exception.

### Facts to confirm

- The exact term or term set shown before the application or request.
- Whether that communication gave one specific term or a range of alternatives.
- The request time, report-access time, term-setting time, and term granted.

### Decision process

First determine whether the consumer applied for one specific material term or
specific term set and received exactly it. A range is not specific for this
exception. Then test timing. If the term was fixed before the request and the
consumer received it, the exception can remove the separate risk-based-pricing
notice. If the person used a report after the request and after obtaining the
report to specify the term, the exception does not apply. Continue to other
exceptions and the notice rules.

### Source check

Use `A3-FCRA-RBP-STATUTE` for the statutory specific-terms exception and
`A10-REGV-EXCEPTIONS` for the definition, later-set-terms limit, and example.

### Output check

State whether the consumer requested a specific term, when the person first
specified it, when the report was obtained, and whether the granted term
matched. Recommended control: preserve the dated offer and report-access log.
Do not say the exception removes duties under another law.

### Escalate when

Escalate when the consumer saw only a range, offer versioning is missing,
timestamps conflict, report selection and pricing cannot be separated, or a
prescreened solicitation or other excluded exception may govern.

## Final answer assembly

Lead with the conclusion. Then state: (1) whether credit was provided, (2) the
general or credit-card classification, (3) the report's causal role and
material term, (4) whether the section 615(a) exception applies, (5) the
notice timing and complete applicable content, and (6) the controlling
assumptions. Separate legal requirements from recommended product records or
delivery controls. Identify any excluded Regulation B issue and the exact
source and fact needed to resolve it. End with concrete product and
lawyer-review steps. Ask one focused question only when its answer can change
the result, such as: “Did the consumer accept or use the counteroffer?”

## Primary source family

- `A1-FCRA-ADVERSE-ACTION-DEFINITION`
- `A2-FCRA-615A-NOTICE`
- `A3-FCRA-RBP-STATUTE`
- `A11-FCRA-SCORE-DISCLOSURE`
- `A13-FCRA-INQUIRY-FACTOR`
- `A4-REGV-SCOPE`
- `A5-REGV-MATERIAL-TERMS`
- `A6-REGV-GENERAL-TRIGGER`
- `A7-REGV-CARD-BRANCH`
- `A8-REGV-NOTICE-CONTENT`
- `A9-REGV-FORM-TIMING`
- `A12-REGV-MULTIPLE-SCORES`
- `A10-REGV-EXCEPTIONS`
