# Wave 1B: Offline FCRA corpus skill — Test Protocol, Version 1

Status: **frozen**

## Decision question

Whether to retain the offline FCRA corpus artifact for Wave 1C preparation.

## Decision objective and target population

- Objective: create a deterministic source artifact; no legal-answer ranking.
- Target matters: the three frozen Wave 1C issue families.
- Target models: none.
- Observed quality-leader rule: not applicable.
- Consistent quality-leader rule: both builds must pass all corpus gates.

## Primary hypothesis

The skill produces the same valid source-anchored corpus in the main and a fresh context from the same frozen sources.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Incomplete source set | A rule, packet, or anchor is missing. | Validation or manual coverage fails. |
| Hidden context dependency | Fresh build differs from main build. | Output hashes or packet/source comparisons differ. |

## Experimental unit and eligibility

One frozen source set and two independently invoked offline builds. Both write to new empty directories. No candidate answer, model call, judge, or held-out answer is eligible.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Main | Invoke the frozen skill script from frozen sources. | Main context. |
| Fresh | Invoke the identical script from frozen sources. | Fresh context only. |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Sources and manifest | 11 frozen files and `source-manifest-v1.json` |
| Corpus script and instructions | `.agents/skills/fcra-corpus/` at freeze hash |
| Output contract | Same required files, JSON schema, anchors, and packet IDs |
| Network and models | No network after source freeze; no model or judge calls |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Primary endpoint: both builds are valid and their recursive file hashes match.
- Required-item review: 12 anchored rules, 3 packets, all required artifacts, and no unsupported proposition, contradiction, or held-out-answer leak.
- Primary contrast: main build versus fresh-context build.

## Evaluation

Review anchor presence, source-manifest fidelity, packet membership, casebook labels, legal/product separation, and output hashes. Blind labels and automated legal judging are not applicable.

## Failure, retry, and replacement rules

- Valid build: validator reports valid and all expected files exist.
- Failed build: a source hash, anchor, schema, required output, or comparison differs.
- Retry rule: no retry after a valid frozen build; setup failures remain in the log.
- Exclusion rule: no legal-quality inference is allowed.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 0 |
| Judge calls | 0 |
| Independent reviews | 1 fresh-context build |
| Input tokens | 0 |
| Output tokens | 0 |
| Latency | Offline script runtime only |
| Cost | $0 external service cost after source freeze |
| Artifact-development effort | Reported descriptively |

## Quality selection and stopping rule

Pass only if both builds meet every corpus gate and are byte-identical. A pass authorizes only retention for Wave 1C preparation, not legal or product promotion. A failed setup has no hypothesis result.

## Authorized scope

Allowed: source freeze, repo-local skill, two output directories, validation, and record updates. Excluded: changes outside the experiment and skill, model or judge calls, Wave 1C, app work, commit, push, and deployment.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified as not applicable.
- [x] Schemas verified by the offline build.
- [x] Schedules and blind labels verified as not applicable.
- [x] Expected call counts reconcile at zero.
- [x] Exact inputs and paths hashed.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
