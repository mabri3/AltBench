## trigger
Under 12 C.F.R. § 1022.70(a)(1) and § 1022.72(a), the general risk-based-pricing notice requirement is triggered because the creditor used a consumer report and a numerical credit score in connection with an application for consumer-purpose, closed-end credit and, based in whole or in part on that consumer report and score, granted/extended credit (via an accepted counteroffer) on material terms (specifically APR under § 1022.71(n)(2)) that are materially less favorable (cost is significantly greater under § 1022.71(o)) than the most favorable material terms available to a substantial proportion of consumers from or through the creditor (offered 28.99% APR vs. requested 14.99% APR).

## result
A Regulation V risk-based pricing notice is required under 12 C.F.R. § 1022.72(a).

## timing
Under 12 C.F.R. § 1022.73(c)(1)(i), for closed-end credit, the notice must be provided to the consumer after the decision to approve/grant credit is communicated, but before consummation of the transaction. Because consummation is scheduled for tomorrow and credit has been approved and accepted, the notice must be delivered prior to consummation tomorrow.

## content
The notice must be clear and conspicuous and provided in oral, written, or electronic form (12 C.F.R. § 1022.73(b)(1)).

Pursuant to 12 C.F.R. § 1022.73(a)(1)(i)–(viii), the general notice must contain:
1. A statement that a consumer report includes information about credit history and the type of information included;
2. A statement that terms offered (e.g., APR) were set based on information from a consumer report;
3. A statement that terms offered may be less favorable than terms offered to consumers with better credit histories;
4. A statement encouraging the consumer to verify report accuracy and explaining the right to dispute inaccurate information;
5. The identity of each consumer reporting agency (CRA) that furnished a report used in the decision;
6. A statement of the federal right to obtain a free copy of the report from the identified CRA(s) within 60 days of receiving the notice;
7. Instructions on how to obtain the report and CRA contact information (including toll-free telephone number, where applicable);
8. A statement directing the consumer to the CFPB website for more information.

Pursuant to 12 C.F.R. § 1022.73(a)(1)(ix), because a credit score was used to set material terms, the notice must also contain:
1. An explanation of what a credit score is, that it was used to set terms, and that it can change over time;
2. The specific numerical credit score used;
3. The range of possible credit scores under the scoring model;
4. All key factors adversely affecting the score, not to exceed four factors (or five if number of enquiries is one of the factors);
5. The date the score was created; and
6. The name of the CRA or entity that provided the score.

## exceptions
- 12 C.F.R. § 1022.74(a)(1) (Application for specific terms granted): Does not apply because the consumer applied for $15,000 at 14.99% APR but was offered and granted $10,000 at 28.99% APR.
- 12 C.F.R. § 1022.74(b) (Adverse action notice provided): Does not apply on current facts because no FCRA section 615(a) notice has been provided. If a compliant FCRA section 615(a) adverse action notice is actually provided, a separate risk-based pricing notice is not required.
- 12 C.F.R. § 1022.74(d), (e), (f) (Credit score disclosure exception programs): Does not apply because the creditor does not use a disclosure-exception program.

## controls
- Implement a release block in the loan origination workflow gating consummation until proof of compliant notice generation and delivery is recorded.
- Preserve the original application terms, counteroffer terms, comparator population criteria, report and score causation records, express acceptance records, approval communication timestamp, rendered notice text, delivery channel, timestamp of delivery prior to consummation, CRA contact data, score value, score range, score date, score provider name, and key factors.

## unresolved_facts
- Specific identity and contact information of the consumer reporting agency.
- Specific credit score, scoring model range, creation date, score provider name, and top 4–5 key adverse factors.
- Electronic delivery channel details and status of consumer consent if electronic delivery is used.

## authority_ids
- A11
- A12
- A13
- A14
- A15
- A16
- A17
- A18
- A19
- A20
- A21
- A27
- A28
- A29

## handoffs
- possible_regulation_b_issue
- possible_fcra_issue