## trigger
FCRA adverse-action duties apply. The denial was adverse, arose from a consumer application, and was based in part on the Experian report and numerical score. See A1–A4.

The application-linked credit purpose is also supported by A24–A25, assuming the report was obtained for the extension-of-credit decision.

## result
Send an FCRA adverse-action notice. The selected FCRA authority does not provide a numeric delivery deadline. Do not rely on July 31 as an FCRA deadline. Obtain the separate Regulation B timing rule before release.

## timing
No notice has been sent. The packet states no numeric FCRA deadline in the selected text. The product team should escalate the overdue-release risk and obtain the Regulation B deadline and any applicable timing rule before sending.

## content
The FCRA notice must include:

- The adverse action.
- Experian's name, address, and telephone number, including its toll-free number if applicable. See A5.
- A statement that Experian did not make the decision and cannot provide the specific reasons for it. See A5.
- The consumer's right to obtain a free Experian report, including the applicable 60-day period.
- The consumer's right to dispute the report's accuracy or completeness. See A6.
- The numerical score used in the decision.
- The score's possible range.
- All required adverse key factors, in importance order.
- The score creation date.
- The person or entity that provided the score or credit file. See A4 and A7–A9.

Because enquiries were the fifth key factor, include them despite the normal four-factor limit. See A10.

The four overdrafts and 48 percent debt-to-income ratio are the creditor's actual denial reasons. They must remain in a separate Regulation B field. The score factors, including enquiries, are score explanations and must not be presented as the creditor's denial reasons under this FCRA analysis.

## exceptions
The four-factor limit applies to ordinary score factors. Enquiries have a specific exception when they are a key factor. See A7 and A10.

The packet does not establish whether FCRA and Regulation B information may appear in one document. Treat combined-document use as unresolved and send it to the Regulation B handoff and counsel review.

## controls
Before release, record and preserve:

- The report's contribution to the denial and the decision trace.
- The application-linked permissible purpose.
- The exact score used, score range, creation date, provider, model version, and ranked key factors.
- The inclusion of enquiries as the fifth factor.
- Experian's current required contact details.
- Separate data fields for creditor denial reasons and score factors.
- The final rendered notice, version, delivery method, delivery timestamp, and evidence of delivery.

Block release if report contribution, score metadata, factor order, or Experian contact information cannot be verified.

## unresolved_facts
- The packet does not supply Experian's required address, telephone number, or toll-free number.
- The exact score, range, creation date, provider, model, and complete ranked factors are not supplied.
- The packet does not provide the Regulation B deadline, principal-reasons rule, or document-combination rule.
- The packet does not establish whether the report was obtained under the application-linked purpose, although the fixed facts support that assumption.

## authority_ids
A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A24, A25.

## handoffs
- **Regulation B:** Obtain the separate package for the deadline, required principal denial reasons, and whether the FCRA and Regulation B information may appear in one document.
- **Counsel:** Review the final combined or separate notice, timing, exact score disclosures, Experian contact details, and release controls.
- **Foreign regimes:** No foreign-law analysis is assigned; provide only a typed handoff if needed.