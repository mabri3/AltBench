# JIT revision prompt legal-accuracy loop — Results, Version 1

Status: **complete**

## Decision

Stop at completed iteration 13. Revision prompt v16 scored `96` for legal
accuracy, above the predeclared target of `95`. Its weighted aggregate was
`92.550`. Do not run another iteration under this protocol.

## Integrity

- Two setup preflights failed before any model call. Both failures are
  preserved in iterations 001 and 002 and in the run log.
- Thirteen completed iterations made 13 Luna revision calls and 13 Sol score
  calls. All produced usable schema-valid output on attempt 1.
- No map, comparator, other question, other model, retry, replacement, or
  application call ran.
- Every completed iteration reused map SHA-256
  `51cbde357d26433390faa2da3eb8db65d66320e812011d089455e69d9d2efdf7`.
- The winning revision prompt SHA-256 is
  `1d73650c289dbbb892562d9a72364e975d44c7944e8a2b529b05dcd580fc959f`.
- The winning answer SHA-256 is
  `9f88acfa1d0971bff109eae21affd9ed33f9370f77d85a7c68981be77e1a9583`.

## Scores

| Completed iteration | Prompt | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | v4 | 88.600 | 90 | 88 | 82 | 92 | 94 |
| 2 | v5 | 90.150 | 93 | 89 | 82 | 94 | 95 |
| 3 | v6 | 89.450 | 92 | 88 | 84 | 91 | 94 |
| 4 | v7 | 86.900 | 89 | 87 | 78 | 91 | 92 |
| 5 | v8 | 90.350 | 92 | 91 | 82 | 94 | 95 |
| 6 | v9 | 90.800 | 92 | 89 | 86 | 95 | 95 |
| 7 | v10 | 87.000 | 89 | 86 | 78 | 92 | 94 |
| 8 | v11 | 86.700 | 92 | 84 | 76 | 90 | 94 |
| 9 | v12 | 86.100 | 90 | 84 | 76 | 90 | 94 |
| 10 | v13 | 91.350 | 94 | 91 | 82 | 96 | 96 |
| 11 | v14 | 91.750 | 94 | 93 | 84 | 94 | 94 |
| 12 | v15 | 87.500 | 92 | 86 | 76 | 94 | 91 |
| 13 | v16 | **92.550** | **96** | **92** | **84** | **97** | **94** |

## Cause analysis

The original low score was not a JIT map-selection failure. The frozen map
correctly concluded that the facts fit the supported account-review branch.
The loss occurred during map-to-final transfer.

Verified causes:

1. The revision merged a supported branch with an uncertain separate branch.
   It changed an affirmative conclusion into “confirm” or “verify.”
2. The 500-word cap competed with complete map coverage. At 480 words, prompt
   v12 moved the sixth and last map issue into a compressed next-step clause.
   Raising the limit to 650 words let the answer state that issue as analysis.
3. The revision compressed bounded legal mechanics. It sometimes broadened a
   narrow exception or omitted fields from an enumerated content rule.

Supported but not proved cause:

- The generated draft appears to anchor the revision. Several answers kept the
  draft's omission or moved the added issue into recommendations despite direct
  map-following instructions. The single-sample design cannot isolate this
  effect from model variability.

## What improved the winner

Prompt v16 uses generic rules only. It:

- treats branches separately;
- gives each map legal question its own short analysis paragraph;
- separates `assessment` from `missing_information`;
- preserves exact limits, exceptions, ordering rules, and required fields;
- allows up to 650 words when complete coverage needs the space.

The winner correctly stated that the facts fit the supplied permissible-purpose
branch. It also supplied the full FCRA content list. Sol reported no material
legal error.

## Remaining issues

The winning answer still did not expressly say that permissible purpose is a
prerequisite before report access. It also lacked direct, testable controls for
immediate notice delivery, report-access authorization, delivery tracking, and
failure handling. Required items 1 and 6 remained partial. Four of four
critical guards passed.

## Limits

This is one matter, one frozen map, one Luna sample per prompt, and one Sol
score per answer. Scores are not paired causal estimates. The non-monotonic
series shows model and judge variability. Prompt v16 is the observed leader,
not a proven stable leader or an application default.

## Next step

Do not add another rule under this stopped protocol. If promotion is later
considered, repeat v16 without prompt changes across the target matters and
multiple samples. Keep the frozen v6 map contrast separate from a full JIT run
that generates a new map.
