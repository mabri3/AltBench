# Five unseen FCRA pair selections with Sol Medium ranking — Test Protocol, Version 1

Status: **frozen**

## Decision question

On five previously unrun FCRA matters, does a Luna Medium reviewer select the
packet-supported answer over the no-packet answer, and does an independent Sol
Medium rank agree with that selection?

## Decision objective and target population

- Objective: select the configuration that produces the best legal answer,
  unless another objective is stated explicitly.
- Target matters: FC-01 through FC-05 from the frozen corpus.
- Target models: fresh Luna Medium answers and selector; Sol Medium ranking.
- Observed quality-leader rule: descriptive only; Sol's highest-ranked answer
  is not legal truth.
- Consistent quality-leader rule: not applicable to this bounded probe.

## Primary hypothesis

The packet answer will be selected by Luna and ranked first by Sol Medium in
most matters because it contains relevant source text.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Label/position bias | Same label wins despite content | Balanced labels and answer hashes |
| Packet overreach | No-packet answer ranks higher where packet adds unsupported material | Sol rationale identifies source-boundary defects |
| Shared packet anchoring | Luna and Sol agree without independent support | Agreement lacks item-level source review |

## Experimental unit and eligibility

One distinct question per unit: FC-01 through FC-05. These are unused in prior
scored runs. One no-packet and one packet Luna answer are generated per matter,
followed by one blinded Luna selection and one blinded Sol ranking. No
repetition or sample replacement.

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| No packet | Luna receives question and fixed facts only | Candidate authority absent |
| Packet | Luna receives question, fixed facts, and its narrow FCRA packet | Candidate authority present |

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact frozen FC-01–FC-05 input |
| Candidate authority | Exact Sol Light-built packet for that matter |
| Other aids | None; no private controls or prior answers |
| Draft or history | Fresh isolated answer call per arm |
| Provider, model, effort | Luna Medium answers/selector; Sol Medium judge |
| Calls and output budget | 10 answer, 5 selector, 5 judge calls |
| Judge and rubric | Sol scores five dimensions and ranks one first |

## Source and evaluator gate

All scored items and critical guards must pass `source-coverage-v1.md`. The
candidate packet must not contain private evaluator controls or held-out
answers. Stop before calls if this gate fails.

## Primary endpoint and planned analysis

- Absolute aggregate ranking: Sol's aggregate for both answers per matter.
- Absolute dimension ranking: five Sol dimensions for both answers.
- Required-item and material-error review: Sol rationale and packet-boundary
  findings; no claim of an external answer key.
- Primary paired contrast for causal interpretation: packet versus no-packet
  answer, plus Luna/Sol agreement.
- Ceiling and remaining-headroom report: descriptive only.
- Planned model and matter slices: Luna selector and Sol judge by five matter.
- Planned uncertainty or effect-size report: exact counts; no stability claim.
- Multiple-contrast rule: no post-hoc exclusions or target changes.

## Evaluation

Packet is Candidate A in FC-02 and FC-04, and Candidate B in FC-01, FC-03,
and FC-05. Luna and Sol are blind to arm names and each other's output. Both
must return valid structured JSON. Manual review checks source boundaries and
any material legal error against the supplied packet.

## Failure, retry, and replacement rules

- Usable answer: non-empty answer text; valid label and reasoning for selectors;
  valid profiles and rank for Sol.
- Unusable answer: empty output or invalid required structured fields.
- Provider failure: preserve the attempt and classify it.
- Retry rule: retry only empty output or retryable provider error, at most three
  attempts; never retry a usable answer for quality.
- Malformed but usable output: preserve non-empty text and record wrapper error.
- No-answer rule: report incomplete; do not assign a legal-quality zero.
- Replacement rule: no replacement.
- Exclusion rule: no post-result exclusion.

## Expected resources

Resource measures are reported separately from legal quality. They have no
selection weight unless this protocol defines their unit and a validated
tradeoff rule.

| Item | Expected |
|---|---:|
| Candidate calls | 10 Luna answers + 5 Luna selector calls |
| Judge calls | 5 Sol Medium ranking calls |
| Independent reviews | Packet source-boundary review and manual result review |
| Input tokens | Provider-reported if available |
| Output tokens | Provider-reported if available |
| Latency | Per call and total |
| Cost | Provider-reported if available |
| Artifact-development effort | Experiment-local records and runner |

## Quality selection and stopping rule

Report Sol's absolute aggregate and five-dimension profiles for both answers,
then matter-level Luna/Sol choices and packet-boundary findings. Five matters
and one judge do not establish consistency or promotion. A failed setup or
incomplete cell produces no hypothesis result for that cell.

## Authorized scope

Authorized: packet build, preflight, ten Luna answer calls, five Luna selector
calls, five Sol Medium judge calls, analysis, manual review, and control-plane
updates. Excluded: application changes, prompt promotion, replication, web
research, commit, push, deployment, or external legal advice.

## Freeze checklist

- [x] Origin record complete.
- [x] Matters and exposure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate/evaluator separation verified.
- [x] Models and efforts verified.
- [x] Candidate and judge schemas dry-probed locally.
- [x] Schedules and blind labels balanced.
- [x] Expected call counts reconcile.
- [x] Exact inputs and paths selected for hashing.
- [x] `freeze-manifest-v1.json` status set to `frozen`.
