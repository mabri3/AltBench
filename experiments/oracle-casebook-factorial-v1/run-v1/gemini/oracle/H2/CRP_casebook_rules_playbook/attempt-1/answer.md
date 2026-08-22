### Legal & Product Analysis: Public Rate & Criteria Display under Regulation B

#### 1. Classification: Inquiry vs. Application
* **Conclusion:** This interaction is an **inquiry**, not an **application** (12 C.F.R. § 1002.2(f)).
* **Authority:** Under 12 C.F.R. § 1002.2(f) and Official Interpretation (Supplement I to Part 1002) comments 2(f)-3 and 2(f)-4, providing general loan terms, published rate ranges, or basic lending policies without evaluating individual qualifications constitutes an inquiry. An inquiry only converts into an application if the creditor evaluates information about the consumer, makes a decision to decline, and communicates that decision to the consumer (comment 2(f)-3; see also comment 9-5).
* **Application to Facts:** Because the site only captures loan purpose and ZIP code, displays generic geographic rate ranges and standard criteria shown to all visitors, makes no evaluation of the visitor’s creditworthiness, and provides no qualification assessment, the visitor has not submitted an application.

---

#### 2. Adverse Action & Notification Duties
* **Conclusion:** There is **no adverse action**, and **no Regulation B notice is required**.
* **Authority:** 
  * Under 12 C.F.R. § 1002.2(c), adverse action requires a refusal to grant credit requested in an application, account termination, or unfavorable account change. 
  * Under 12 C.F.R. § 1002.9(a), notice obligations apply to actions taken on applications. 
* **Application to Facts:** Since no credit application exists and no negative individualized determination was made or communicated, § 1002.9 notice requirements (including adverse action or incompleteness notices) are not triggered. FCRA adverse action disclosures (15 U.S.C. § 1681m) are likewise inapplicable because no consumer report was obtained or used.

---

#### 3. Product Boundaries Counsel Must Preserve
To prevent this informational inquiry tool from inadvertently crossing the boundary into an application or unnotified adverse action, product counsel should enforce the following guardrails:

1. **No Individualized Eligibility Determinations:**
   * Do not introduce logic (such as unstated ZIP code exclusions or back-end knock-out rules) that tells a specific user they do not qualify based on entered data.
2. **Neutral, Non-Commitment Copy & UI Disclaimers:**
   * Keep rate tables and criteria explicitly framed as general, illustrative information.
   * State clearly that the displayed ranges are not a formal credit offer, prequalification, or approval, and that a formal credit decision requires submitting a full application.
   * Avoid personalized messaging such as *"You pre-qualify for..."* or *"You are ineligible for..."*.
3. **Data Collection Boundary:**
   * Maintain the separation between this public top-of-funnel calculator/display and any downstream flow that collects applicant identity, income, debts, or authorizes a credit pull.

---

#### 4. Concrete Next Steps
* **Product / Engineering:**
  * Verify that the front-end and back-end logic for the ZIP/purpose form merely fetches static or regional matrix data without running credit/triage models on the user.
  * Confirm that standard disclaimer text is clearly visible near the displayed rate ranges.
* **Counsel Review:**
  * Review any planned product roadmap items involving "instant checks," "soft pulls," or custom rate quotes to ensure § 1002.9 and FCRA workflows are integrated before launch.

---
*Note: This analysis is provided for internal product counsel guidance and does not constitute formal legal advice to an end user.*