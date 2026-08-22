### Source-Grounded Claim Check: Regulation B Draft Evaluation

| Item | Field | Details |
|---|---|---|
| **1** | **claim** | The product is not required to run the unused credit bureau stage after failing the automated cash-flow stage. |
| | **source** | 12 C.F.R. § 1002.9(b)(2), Supp. I, Comment 9(b)(2)-7 ("the reasons for the denial must come from the component of the system that the applicant failed."); Comment 9(b)(2)-2 ("The specific reasons disclosed under §§ 1002.9(a)(2) and (b)(2) must relate to and accurately describe the factors actually considered or scored by a creditor."). |
| | **status** | `supported` |
| | **correction** | Retain conclusion. Confirm that when an applicant fails an automated threshold/cash-flow component, reasons derive exclusively from that failed component, and downstream stages (e.g., credit bureau pulls) need not be executed. |

---

| Item | Field | Details |
|---|---|---|
| **2** | **claim** | The adverse action notice must state the specific principal reasons actually evaluated and relied upon (recurring negative month-end balances and recent NSF events). |
| | **source** | 12 C.F.R. § 1002.9(a)(2)(i); 12 C.F.R. § 1002.9(b)(2) ("The statement of reasons for adverse action... must be specific and indicate the principal reason(s) for the adverse action."); Supp. I, Comment 9(b)(2)-2; Comment 9(b)(2)-4 ("the reasons disclosed must relate only to those factors actually scored in the system. Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure."). |
| | **status** | `supported` |
| | **correction** | Retain. The notice must disclose the specific cash-flow factors that caused the denial (e.g., recurring negative month-end balances and recent nonsufficient-funds events) and need not describe how/why the factor adversely affected the applicant (Comment 9(b)(2)-3). |

---

| Item | Field | Details |
|---|---|---|
| **3** | **claim** | Guardrail: The notice must not include reasons or placeholders relating to unreached stages (e.g., credit score, bureau inquiries) or passed stages (e.g., fraud). |
| | **source** | 12 C.F.R. § 1002.9(b)(2), Supp. I, Comment 9(b)(2)-2; Comment 9(b)(2)-4 ("reasons disclosed must relate only to those factors actually scored in the system"); Comment 9(b)(2)-7 ("reasons for the denial must come from the component of the system that the applicant failed"). |
| | **status** | `supported` |
| | **correction** | Retain guardrail. Prohibit citing unreached bureau factors, general policy failure statements, or passed fraud verification stages. |

---

| Item | Field | Details |
|---|---|---|
| **4** | **claim** | Adverse action notice must be sent within 30 days of receiving the completed application. |
| | **source** | 12 C.F.R. § 1002.9(a)(1)(i) ("30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application;"); Supp. I, Comment 9(a)(1)-1 ("Once a creditor has obtained all the information it normally considers in making a credit decision, the application is complete and the creditor has 30 days in which to notify the applicant of the credit decision."). |
| | **status** | `supported` |
| | **correction** | Retain 30-day timeline requirement under § 1002.9(a)(1)(i) and Comment 9(a)(1)-1. |

---

| Item | Field | Details |
|---|---|---|
| **5** | **claim** | Written adverse action notice must include creditor identification, ECOA notice statement, and regulatory agency contact info. |
| | **source** | 12 C.F.R. § 1002.9(a)(2) ("shall be in writing and shall contain a statement of the action taken; the name and address of the creditor; a statement of the provisions of section 701(a) of the Act; the name and address of the Federal agency that administers compliance..."); 12 C.F.R. § 1002.9(b)(1). |
| | **status** | `supported` |
| | **correction** | Retain mandatory statutory disclosures pursuant to § 1002.9(a)(2) and § 1002.9(b)(1). |

---

| Item | Field | Details |
|---|---|---|
| **6** | **claim** | Under 12 C.F.R. § 1002.12(b), the product must retain applications, data, logs, and notices for at least 25 months. |
| | **source** | None in supplied authority (RB-02.txt contains only 12 C.F.R. § 1002.9(a), (b) and Supplement I interpretations for § 1002.9; § 1002.12 is omitted from the official authority). |
| | **status** | `missing` |
| | **correction** | Remove citation to 12 C.F.R. § 1002.12(b) and the specific 25-month retention rule as unconfirmed under the supplied excerpts. Frame recordkeeping (logging stage failure codes, input snapshots, and notice copies) as standard substantiation for § 1002.9 notice compliance. |

---

| Item | Field | Details |
|---|---|---|
| **7** | **claim** | Legal review must ensure electronic delivery complies with ESIGN requirements. |
| | **source** | None in supplied authority (ESIGN Act and electronic delivery rules are omitted from RB-02.txt and outside the fixed scope). |
| | **status** | `missing` |
| | **correction** | Remove ESIGN analysis or clarify that electronic contracting/delivery statutes are outside the evaluated Regulation B authority set. |