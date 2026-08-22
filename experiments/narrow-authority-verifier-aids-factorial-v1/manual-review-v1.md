# Clean-versus-Oracle Verifier and Teaching-Aids Factorial — Manual Review, Version 1

Status: **complete**

## Review coverage

The review covered all `12` drafts, `120` ledgers, `120` finals, and `12` valid
neutral judgments. It traced all `37` correct-to-noncorrect losses and checked
all `89` incorrect or missing statuses. The original 12 repository-visible
judgments were invalid and were excluded.

Both authority doses covered `32/32` scored items. `not_applicable` counts as
satisfied for H1 item 6 when an answer gives the reasons directly.

## Material findings

| Pattern | Evidence | Cause status |
|---|---|---|
| H3 fixed facts reopened | DeepSeek clean-VC invented an unauthorized or different-agreement branch. Clean-VP found use, then still directed notice. | Treatment-caused |
| H5 actual-reason branch omitted | `19` incorrect or missing statuses. Luna clean-VR and Gemini clean-VALL found it in the ledger but lost it in the final. | Final compression verified in named cells |
| H5 deadline branches merged | H5 items 2 and 6 had `12` incorrect or missing statuses. | Mixed baseline and treatment weakness |
| H1 optional procedure incomplete | H1 item 6 had `20` incorrect or missing statuses. | Repeated weakness |
| Unsupported FCRA expansion | Aid arms added FCRA claims although the active official authority was Regulation B. | Treatment-caused in several cells |
| Ledger format failure | `12` DeepSeek ledgers lacked both requested fields. | Model execution failure |

## Item transitions against V

| Arm | Correct→correct | Correct→incorrect | Correct→missing | Other changes | Net satisfied items |
|---|---:|---:|---:|---|---:|
| VR | `171` | `3` | `2` | 2 incorrect→correct; 2 missing→correct; one N/A→correct; one correct→N/A | `0` |
| VC | `163` | `7` | `7` | 1 incorrect→correct; 1 missing→correct; one N/A→incorrect | `-13` |
| VP | `167` | `8` | `1` | 2 incorrect→correct; 3 missing→correct; one N/A→incorrect; three N/A transitions | `-3` |
| VALL | `170` | `4` | `3` | 1 incorrect→correct; 3 missing→correct; one N/A→correct | `-3` |

## Error categories

| Category | Count of incorrect or missing statuses |
|---|---:|
| H3 required items | `31` |
| H5 actual-principal-reason branch, item 8 | `19` |
| H1 optional reasons procedure, item 6 | `20` |
| H5 timing items 2 and 6 | `12` |
| Other H1 items | `7` |

By model: DeepSeek `48`, Luna `22`, Gemini `19`. By arm: VC `27`, VALL `17`,
VP `17`, V `14`, and VR `14`. H2 had no incorrect or missing statuses.

## Evaluator review

- The first 12 judgments were invalid because their traces show repository
  reads. They are preserved only as failed experiment records.
- The 12 replacements ran from empty temporary directories. Their traces show
  no repository reads. All contain every neutral candidate label once.
- The judge used `not_applicable` for some H1 item 6 findings. The analysis
  correctly treats that status as satisfied.
- H1 item 3 remains ambiguous because permission to obtain a report is not
  necessarily receipt of the report.

## Manual gate

**Fail.** VALL caused seven direct item losses and lost three net satisfied
items. VC and VP caused more direct losses. No aid meets the no-harm rule.
