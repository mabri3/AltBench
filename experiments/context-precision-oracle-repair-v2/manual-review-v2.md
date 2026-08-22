# Corrected-Oracle Playbook Probe v2 — Manual Review

## Review completion

All `30` candidate answers were read in full after the blinded Sol judgments
completed. No candidate answer was replaced, retried, or excluded.

## Source-integrity result

The repaired source packet contains the complete scored units of:

- § 1002.2(c), (e), and (f), including the operative counteroffer definition;
- § 1002.9 general comments and subsections (a), (b), and (c); and
- the official interpretations within those selected units.

The freeze script asserted the exact operative text for every known version 1
source omission. The corrected packet is a verbatim extraction from the full
version 1 CFPB text.

## Manual findings

### Shared failures despite correct supplied rules

- H1: all six answers omitted at least one part of the optional
  right-to-request procedure. The common omissions were the oral-reasons
  written-confirmation rule, the written-request condition, or its 30-day
  response period.
- H4: only the Luna playbook answer expressly said that the 90-day period does
  not require the offer to remain open. Sol gave checklist credit to one other
  answer based on an authority reference, but the literal explanation was not
  present.
- H5: both Luna answers omitted the distinct rule for a denial based on another
  actual reason when the creditor already has enough information.

Each missed rule is present in `matched-rule-summary-v2.md`. The playbook also
directs the model to check these items. Adding more passive rule text is
unlikely to fix this failure mode.

### Treatment-specific defects

- DeepSeek H3 B cited nonexistent `§ 1002.9(a)(1)(vi)`. It also suggested
  sending a combined counteroffer/adverse-action notice after the applicant had
  accepted and used the offer. That conflicts with its correct main conclusion
  and could confuse the applicant. This was the largest negative pair at
  `-6.900`.
- Gemini H3 B preserved a nested JSON object as the visible answer. The legal
  content was usable, but the wrapper incorrectly marked it as schema-valid.
  This is a transport-normalization defect, not a legal-rule defect.
- Gemini H5 B called the written but defective email an oral or informal
  request and was less precise than A about whether the original 30-day period
  had expired.
- Several playbook answers added firm E-SIGN statements without supplied
  authority. Similar additions appeared in some rules-only answers, so this is
  not isolated to the treatment, but the longer playbook answers created more
  chances for unsupported side advice.

### Important evaluator gap

All H3 required-issue checks were marked correct in both arms. The checklist
did not contain a negative check for a nonexistent citation or for advice to
send a combined notice after acceptance or use. Sol's accuracy, support, and
usefulness dimensions caught the errors, but the issue-count metric did not.

Future H3 evaluation should add those two negative checks. Future H4
evaluation should also reject treating a provisional non-CRA disclosure as a
substitute for the CRA notice if the source is later found to be a CRA.

## Manual advancement gate

No treatment-caused material legal error repeated across two cells. The manual
repeat-error gate therefore does not independently block advancement.

Advancement is still blocked because the aggregate effect was only `0.438 SD`,
below the frozen `0.723 SD` detectable-effect screen. The small benefit does
not justify the added tokens, answer length, latency, and maintenance burden.

## Final assessment

The corrected oracle confirms a narrow playbook benefit in coverage and
operational completeness, mainly on H4. It also confirms that the remaining
failures are not repaired by more passive instructions. The next test should
move the existing rules to the point of action through a compact final
verification card or a separately measured post-draft check.

