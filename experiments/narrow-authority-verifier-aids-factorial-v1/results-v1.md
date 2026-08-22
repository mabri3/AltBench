# Clean-versus-Oracle Verifier and Teaching-Aids Factorial — Results, Version 1

Status: **complete; no aid advances**

## Decision

Do not add the rules, casebook, playbook, or combined packet to the verifier as
a general default. Under the valid neutral judgments, the combined packet was
flat: `-0.102` points, positive in `13/24` cells with one tie, and `-3` net
satisfied items. It failed every frozen quality gate and caused material losses.

Rules alone was directionally positive at `+0.800`, but it was positive in only
`12/24` cells and had zero net item gain. Casebook was `-2.965`. Playbook was
`-2.529`.

Oracle was `+0.531` over clean across `60` matched cells. It also failed its
gate. Its useful signal was narrow: H3 improved `+5.613` and was positive in
`12/15` cells. This supports a focused unseen-counteroffer test at most.

## Judge correction and integrity

The first 12 judgments were invalid. They ran from the repository and their
traces show reads of repository files. They did not meet the blind-environment
requirement. They are preserved but excluded from every result in this report.

The judgments were rerun from empty temporary directories. Only the frozen
blind prompt and schema were present. The valid attempt-4 traces show no reads
of the repository. All `12` replacement judgments have
`blind_environment: neutral_temp`.

- Both clean and oracle covered all `32/32` scored items before candidate calls.
- H4 and FCRA authority were excluded as directed.
- One fresh source-free draft was shared across ten conditions in each of the
  `12` model-question cells.
- All `252` candidate outputs completed: 12 drafts, 120 ledgers, and 120 finals.
- Ten failed candidate attempts were preserved and recovered.
- The 12 original judgments and 24 neutral-run setup failures were preserved.
- No Opus call occurred. No application or shared prompt code changed.

## Frozen gates

| Gate | Required | Observed | Result |
|---|---:|---:|---|
| VALL mean gain | `≥ +2.0` | `-0.102` | Fail |
| VALL positive cells | `≥ 16/24` | `13/24` plus one tie | Fail |
| VALL net satisfied items | `≥ +8` | `-3` | Fail |
| VALL repeated material treatment loss | None | Seven direct losses | Fail |
| Oracle mean gain | `≥ +2.0` | `+0.531` | Fail |
| Oracle positive cells | `≥ 40/60` | `34/60` | Fail |

The exploratory 95% interval for VALL-V was `[-2.742, +2.538]`. Its paired
standardized effect was `-0.015 SD`. Oracle-clean was `[-1.739, +2.801]` and
`0.059 SD`.

## Aid results

| Aid contrast, pooled over doses | Mean | Positive / tie / negative | Net satisfied items | Decision |
|---|---:|---:|---:|---|
| VR − V | `+0.800` | `12 / 1 / 11` | `0` | Does not advance |
| VC − V | `-2.965` | `13 / 0 / 11` | `-13` | Reject unchanged |
| VP − V | `-2.529` | `10 / 0 / 14` | `-3` | Reject unchanged |
| VALL − V | `-0.102` | `13 / 1 / 10` | `-3` | Reject unchanged |

Absolute pooled means were: V `93.515`, VR `94.315`, VC `90.550`, VP
`90.986`, and VALL `93.413`. Under oracle, VALL was `+1.388` over V, but that
subgroup had only 12 cells and still had zero net item gain.

## Results by model

| Model | VALL − V | Positive / tie / negative | Oracle − clean |
|---|---:|---:|---:|
| Luna | `+1.512` | `5 / 1 / 2` | `+0.872` |
| Gemini | `-0.600` | `3 / 0 / 5` | `+0.455` |
| DeepSeek | `-1.219` | `5 / 0 / 3` | `+0.265` |

## Results by matter

| Matter | VALL − V | Oracle − clean | Main observation |
|---|---:|---:|---|
| H1 | `+1.533` | `-2.550` | The oracle loss was dominated by one DeepSeek oracle-VC collapse. |
| H2 | `-0.467` | `-0.273` | All required-item statuses were correct or not applicable. |
| H3 | `-3.100` | `+5.613` | Oracle reduced fixed-fact reopening; casebook and playbook caused severe errors. |
| H5 | `+1.625` | `-0.667` | Answers often omitted the independent actual-reason branch. |

The VALL interaction was `+2.979`, positive in `7/12` cells, with a wide 95%
interval of `[-2.651, +8.610]`. This is not stable evidence of a combined gain.

## Required items and critical errors

The valid judge marked `89` items incorrect or missing. Counts were VC `27`,
VALL `17`, VP `17`, V `14`, and VR `14`. DeepSeek accounted for `48`, Luna
`22`, and Gemini `19`.

There were `37` direct correct-to-noncorrect losses against V: VC `14`, VP
`10`, VALL `7`, and VR `6`. The main categories were:

- H3 fixed-fact acceptance, use, and later-notice logic: 17 direct losses;
- H5 actual-principal-reason branch: 19 incorrect or missing statuses;
- H1 optional reasons-request procedure: 20 incorrect or missing statuses;
- H5 timing branches: 12 incorrect or missing statuses; and
- unsupported FCRA expansion despite a Regulation B-only authority packet.

## Resource cost

| Model | Successful calls | Failed attempts | Success latency | Mean ledger words | Mean final words | Reported input/output tokens |
|---|---:|---:|---:|---:|---:|---:|
| Luna | `84` | `0` | `2,013.1 s` | `855.8` | `343.2` | Not reported |
| Gemini | `84` | `9` | `1,693.4 s` | `828.5` | `452.2` | `3,006,686 / 345,139` |
| DeepSeek | `84` | `1` | `895.8 s` | `874.1` | `449.8` | `1,095,322 / 79,008` |

Candidate failed attempts added `166.7` seconds. The 12 valid replacement
judgments added `1,314.9` seconds. `113/120` ledgers exceeded 500 words. Twelve
DeepSeek ledgers lacked both requested `status` and `correction` fields.

## Causal findings

| Finding | Evidence | Status |
|---|---|---|
| Casebook caused H3 branch expansion | DeepSeek clean-VC invented an unauthorized or different-agreement branch despite fixed facts. | Verified |
| Playbook caused internal conflict | DeepSeek found that the draw was use, then still directed adverse-action notice and called the counteroffer unaccepted. | Verified |
| Final compression lost found rules | Luna clean-VR and Gemini clean-VALL ledgers found H5's actual-reason branch; their finals omitted it. | Verified in named cells |
| Oracle improved H3 focus | Oracle won `12/15` H3 dose pairs and reduced collateral factual branches. | Supported, matter-specific |
| Oracle broadly improves answers | Overall gain was only `+0.531` and failed both gates. | Not supported |
| All aids add useful quality | VALL was `-0.102`, lost three net items, and caused material losses. | Contradicted |

## Method limits

H1 has a wording ambiguity about whether the creditor received the report or
only received permission to obtain it. H1 item 3 is weak evidence for narrow
causal claims. Ten-way judging also places a high review load on one judge.
These limits do not explain the observed casebook and playbook harms.

## Next step

Do not repeat the full factorial. If another test is approved, use unseen
counteroffer and acceptance matters in a small 2×2: clean versus oracle, and V
versus VR. Exclude casebook and playbook.
