### Assessment: Can We Use This Process?
**No, not in its current untested state.** Under 12 C.F.R. § 1002.9(b)(2) and Official Interpretations 9(b)(2)-2 and 9(b)(2)-4, an adverse action notice must state the specific principal reasons for denial, relating only to factors actually scored in the scoring system, with no principal factor omitted. Merely selecting the closest identifiable reason or collapsing distinct variables into broad categories is insufficient (Appendix C, Comment 4). Automating untested TreeSHAP outputs and reason mappings risks disclosing factors that do not accurately reflect the XGBoost model's actual scoring drivers.

---

### Required Notice Contents & Timing
Under 12 C.F.R. § 1002.9(a)(1)(i), written notification must be given within **30 days after receiving a completed application**. Under § 1002.9(a)(2) and § 1002.9(b)(1), the written notice must contain:
1. **Statement of Action Taken:** Clear statement that credit was denied.
2. **Creditor Identification:** The name and address of the creditor.
3. **ECOA Notice:** The prescribed statutory nondiscrimination statement along with the name and address of the applicable federal agency that administers compliance.
4. **Either Specific Reasons or Complete Right-to-Request Disclosure:**
   - *Direct Reasons:* Specific principal reasons for the denial (Comment 9(b)(2)-1 notes disclosing more than four is generally not helpful); **or**
   - *Right to Request:* A disclosure of the applicant’s right to request reasons within 60 days, the name, address, and telephone number of the office providing reasons, the creditor's duty to provide reasons within 30 days of request, and the right to written confirmation if reasons are given orally (§ 1002.9(a)(2)(ii)).

---

### Required Controls Before Automation

#### 1. Technical Explainability Validation
- **Algorithm Benchmarking:** Validate TreeSHAP against actual scoring outputs (including testing correlated and interaction features) to confirm it reliably identifies factors for which the applicant's score fell furthest below benchmark scores, or uses another method producing substantially similar results (Comment 9(b)(2)-5).
- **Mapping Dictionary Precision:** Verify that consumer-facing translations accurately describe the underlying scored features rather than generic approximations (Appendix C, Comment 4). The notice need only name the factor (e.g., "length of residence") rather than explaining how or why it negatively affected the applicant (Comment 9(b)(2)-3).
- **Anomaly Routing:** Build pipeline guards to detect attribution anomalies, near-zero scores, or unmapped features and route them to secondary review instead of dispatching unverified notices.

#### 2. Audit Trail & Logging Controls
- Log and maintain complete records linking the specific model version, input features, TreeSHAP scores, mapped reason codes, and dispatched notices to substantiate regulatory compliance.

#### 3. Legal and Compliance Sign-Off
- Legal and compliance must formally review and approve the feature-to-reason dictionary, notice templates, and validation test results prior to deployment, backed by ongoing periodic audits of automated denial batches.