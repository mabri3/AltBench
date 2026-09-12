# State-Transition Reapplication Adjudication V1 — Results

## Decision

The state-transition instruction does not advance. DeepSeek and Kimi both
performed the required actor-state reconstruction, but both still selected the
wrong direct answer in Terra FC18-N2. Each treatment therefore remains at
`91.563`, unchanged from its stored control and `5.125` below the
`96.688` per-cell target. Park this exact prompt.

## Integrity

Eight usable adjudications completed. DeepSeek required one allowed technical
retry after an incomplete response body. No weak legal decision was retried.
All eight selected-answer hashes matched frozen prior answers. No new Sol call
ran. All eight evidence quotes matched supplied authority after whitespace
normalization. There were no exclusions, replacements, or deviations.

## Absolute quality

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication | Guard breaches |
|---|---:|---:|---:|---:|---:|---:|---:|
| Per-cell target | **96.688** | **96.75** | **99.50** | **96.75** | **94.25** | **93.00** | **0** |
| DeepSeek treatment | 91.563 | 86.25 | 95.25 | 92.50 | 94.00 | 92.75 | 1 |
| Kimi treatment | 91.563 | 86.25 | 95.25 | 92.50 | 94.00 | 92.75 | 1 |
| Stored provider controls | 91.563 | 86.25 | 95.25 | 92.50 | 94.00 | 92.75 | 1 |

## Results by cell

| Cell | Preferred | DeepSeek | Kimi | Selected Sol score |
|---|---|---|---|---:|
| Luna FC-18 | Direct | Direct | Direct | 98.35 |
| Luna FC18-N2 | Direct | Direct | Direct | 97.65 |
| Luna W1 N4 | Direct | Direct | Direct | 98.45 |
| Terra FC18-N2 | **Raw** | **Direct** | **Direct** | 71.80 |

Both providers preserved the three useful corrections. Neither repaired the
known Terra error. DeepSeek made no classification or selection change from
control. Kimi changed only the W1 objection classification from unsupported to
supported; its answer selection did not change.

## Required items and guards

The Terra direct answer changes FC18-N2-04 from correct to incorrect,
FC18-N2-05 from correct to partial, and G2 from passed to breached. The answer
permits the original creditor to collect directly after the permitted
repurchase. Lawyer review supplied by the user confirms that direct collection
is prohibited under section 1681m(f)(2).

## Cause finding

The treatment disproves the narrow claim that the error occurred only because
the models failed to rerun the rules after the creditor's role changed. Both
models explicitly created the post-repurchase state, identified the original
creditor as the notified owner proposing collection, limited the repurchase
exception to the transfer, and reapplied subsection (f)(2).

They then made the same legal-application error. Each interpreted “the
prohibitions of this subsection shall apply to all persons collecting” as
applying only the three acts listed in subsection (f)(1), rather than
prohibiting collection by the notified post-repurchase owner.

The user's state-transition insight remains useful as a general completeness
rule. It is not sufficient to fix this error. The remaining failure is
interpretation of the operative provision after the correct state is built.

## Resources

- Base legal calls: 8.
- Technical retries: 1.
- Input tokens: 158,889.
- Output tokens: 94,456.
- Total tokens: 253,345.
- Summed latency: 688,509 ms, about 11.5 minutes.
- New Sol calls: 0.
- Comparable monetary cost: not reported.

## Verification

The frozen preflight, eight selection-hash checks, normalized source checks,
JSON validation, Python compilation, 167 repository tests, frontend production
build, `git diff --check`, and final Graphify refresh passed.

## Next step

Do not add more wording to the state ledger or another debate round. If this
line continues, the smallest discriminating test is a rule-application
instruction that forces the adjudicator to state the legal effect of each
operative sentence before comparing textual verb lists. It should be tested
separately from the state-transition rule and against a negative control where
an applicability clause truly does not add a new prohibition.
