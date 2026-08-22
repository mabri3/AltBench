No—under the current flow, Applicant B's authentication to upload income documents is not sufficient evidence of B's intent to apply jointly. 

**Why (confirmed authority)**
- The official interpretation to Regulation B § 1002.7(d)(1) states that a person's intent to be a joint applicant "must be evidenced at the time of application" and that the method must be "distinct from the means used by individuals to affirm the accuracy of information." A later signature or authentication tied to providing information is not enough.
- The same commentary confirms that a joint financial statement or evidence of jointly held assets does not establish joint intent; nor is a signature that merely affirms accuracy sufficient. Loosely analogizing, B's authentication was used to upload income documents—an information-provision step—and no joint-intent statement was recorded before the decision.
- Because B's consent to be bound as an applicant is missing, and because a person performing an electronic act must be legally attributable to the person to be bound (15 U.S.C. § 7001(h)), A's single e-signature cannot be imputed to B just because A entered B's data. A's signature is attributable only to A.

**Key risks to manage now**
- **FCRA permissible purpose**: Pulling B's consumer report without B having applied or otherwise established a permissible purpose (e.g., a credit transaction involving B, or B's written instruction) would violate 15 U.S.C. § 1681b(a) and (f). The product must not pull B's report unless the purpose is established and certified.
- **Contractual liability**: Treating B as a joint borrower without B's clear intent risks imposing liability on B without valid consent.
- **ECOA/FCRA notices**: If B is treated as an applicant/report subject, adverse action based on B's report triggers separate notice obligations to B under 12 CFR § 1002.9 and 15 U.S.C. § 1681m.

**Product decision and next steps**
1. Do not process this as a joint application unless B's joint intent is captured in a way that is distinct from information-accuracy or income-verification steps.
2. Redesign the flow so that each applicant separately and contemporaneously affirms joint intent—e.g., a separate "Joint Applicant Attestation" screen with e-signature or affirmative checkbox, with retained audit trail (timestamp, IP, device, exact wording). This step should be separate from the screen where B later uploaded income documents.
3. If B authenticated after A's submission, require B to confirm joint intent on B's own authenticated session before B's data is used for underwriting or before B's report is pulled.
4. Confirm the FCRA permissible-purpose branch for each report pull and that the certified purpose matches actual use; do not rely on a vendor certification alone if the facts show a different use.
5. If B does not provide the required intent, treat the application as A's individual application, or send a notice of incompleteness under 12 CFR § 1002.9(c) (if more information is needed to determine intent).
6. Have product counsel review the final flow, and preserve all records of the new attestation steps.

**Uncertainty to flag**: Whether B's later authentication could be treated as ratification under state contract law is a separate question not resolved by the loaded authority; do not rely on that theory absent counsel review. Also, the authorities do not dictate one particular electronic control—the product may choose any method that produces clear, retained evidence of each person's intent at the required time.

**Bottom line**: The current flow does not provide legally sufficient evidence of B's joint intent. Fix the process to require each applicant to affirm joint-application intent in a way that is distinct from providing information, and obtain counsel review before implementation.