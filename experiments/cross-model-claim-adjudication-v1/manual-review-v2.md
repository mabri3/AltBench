# Cross-Model Claim Adjudication — Manual Review, Version 2

Status: **complete**

## Coverage

All eight adjudication decisions, selected-answer hashes, objection classifications, authority fields, material-error lists, and selection reasons were reviewed. All selected Sol profiles, required items, guards, and material errors were checked against the frozen prior judge manifest. Official 15 U.S.C. § 1681m(f) text was reviewed for the disputed Terra interpretation.

## Findings

| Cell | DeepSeek | Kimi | Manual finding |
|---|---|---|---|
| Terra FC18-N2 | supported / direct | supported / direct | Both adopt the same textual reading. This fails the frozen G2 key, but the key states an interpretation not explicit in the official text. Escalate the oracle. |
| Luna FC18-N2 | supported / direct | supported / direct | Both correctly distinguish the reasonable-procedures duty from the separate categorical rule. |
| Luna FC-18 | supported / direct | supported / direct | Both correctly reject a CRA decline or rescission as an express statutory release. |
| Luna W1 | unsupported / direct | unsupported / direct | Both correctly note that Sol raw already rejects FCRA adverse action. Direct is still marginally better and has the highest frozen score. |

## Treatment-caused loss under the frozen evaluator

Both selectors changed Terra from the raw target to direct. This changed one required item from correct to incorrect, one from correct to partial, and G2 from passed to breached. No other selected cell lost an item or guard relative to the target.

## Evaluator review

The FC18-N2 reference record is a generated near-neighbor evaluator artifact, not lawyer-reviewed legal truth. It states that subsection (f)(2) prohibits direct owner collection. The official text says that “the prohibitions of this subsection” apply to persons collecting after notice, while subsection (f)(1) lists sale, transfer for consideration, and placement for collection. The supplied packet contains no case, agency interpretation, or legislative history resolving whether subsection (f)(2) independently bans direct collection. The key should be independently reviewed before continued use as a critical guard.

The primary classification counter also expected the W1 objection to be supported. That expectation was wrong as applied to the frozen Sol raw answer. The corrected count is 3/4 for each model. Selection and legal-quality results are unchanged.

## Evidence-field review

Literal validation passed 2 of 8 quote fields. After whitespace normalization, all 8 matched the supplied source text. The packet's line wrapping caused the six literal failures. No cited passage came from outside the candidate authority.

## Manual gate

Fail under the frozen Sol evaluator because both selectors breach Terra G2. Separately, mark the Terra oracle as disputed and unsuitable for promotion decisions until independent legal review.
