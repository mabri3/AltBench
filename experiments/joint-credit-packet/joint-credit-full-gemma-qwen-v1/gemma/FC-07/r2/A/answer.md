No. You may not place both consumers' credit scores and score factors in a shared email or dashboard.

**Material Legal Issues**
*   **Regulation V (12 C.F.R. § 1022.75(c)):** In transactions involving two or more consumers, any risk-based pricing notice or credit score disclosure notice that includes a credit score must be provided separately to each consumer. Specifically, each separate notice must contain only the credit scores of the consumer to whom the notice is provided and *cannot* include the credit scores of the other consumer. 
*   **Regulation B vs. Regulation V:** While Regulation B § 1002.9(f) allows a single notification of action taken to be sent to one of multiple applicants, this rule does not override the specific Regulation V requirements regarding the disclosure of individual credit scores.
*   **Authorization:** The fact that consumers applied jointly does not constitute authorization to disclose one consumer's private credit score and factors to the other consumer.

**Confirmed Authority vs. Inference**
*   **Confirmed Authority:** 12 C.F.R. § 1022.75(c)(1)-(2) explicitly prohibits including another consumer's score in a notice intended for a different consumer, regardless of whether they share an address or applied jointly.
*   **Inference:** It is inferred that the shared dashboard and shared email satisfy the definition of a "notice" or "disclosure" under Regulation V; therefore, placing both scores in these shared spaces violates the requirement for separate, individual disclosures.

**Next Steps**
*   **Product Requirement:** Update the dashboard architecture to ensure that a logged-in user can only view their own credit score and factors. Implement a logic gate to prevent the display of "Applicant B's" score to "Applicant A."
*   **Notice Design:** Create two distinct email templates. Each email must be sent to the individual consumer's respective email address and contain only their specific score and related factors.
*   **Lawyer Review:** Counsel should review the final implementation to ensure the "separatist" requirement of § 1022.75(c) is met and verify that no other a-priori authorizations (such as general privacy agreements) were signed that might affect this specific regulatory mandate.