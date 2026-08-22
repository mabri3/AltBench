# Wave 1B v2 — Results

Status: **complete**

## Decision

The general `build-legal-aids` skill replaces the FCRA-specific Wave 1B v1
emitter. The main bounded FCRA and Regulation V package passes after correction.
The skill creates clean and oracle text as well as authority, rules, casebook,
playbook, packets, relations, and validation records. Wave 1C is not authorized.

## Frozen gates

| Gate | Observed | Result |
|---|---|---|
| Exact clean and oracle provenance | Main complete-profile validation: zero errors | Pass |
| Selected Appendix H only | 5,268 clean characters versus 272,782 raw XML characters | Pass |
| Candidate/evaluator separation | No private IDs, checklist text, guards, or held-out conclusions in candidate aids | Pass |
| Fresh-context use | Independent existing-account package built and public-profile validation passed | Pass after one instruction correction |
| Source-grounded legal review | Nine findings corrected; focused rereview left one wording issue, then corrected | Pass |
| Bounded claim | Skill and package expressly reject full-law-corpus claims | Pass |

## What the first attempt taught us

The first attempt encoded a fixed list of FCRA propositions in Python. That
made one deterministic emitter, not a general legal-aids skill. It also passed
the complete part XML through as “clean” Appendix H text. The replacement uses
law-neutral exact-span builders and separates mechanical source products from
authored aids and private evaluator controls.

## Limits

- This test covers one FCRA and Regulation V transfer package and one smaller
  fresh-context existing-account build.
- It does not test another law family yet.
- It makes no claim about final answer quality, model portability, or routing.
- Structural validation cannot prove legal completeness or accuracy.
- A lawyer must review the materials before live product or notice use.

## Next step

If the user authorizes Wave 1C, use the bounded package beside the existing
Regulation B materials for three distinct held-out VALL answers. Do not rerun
the retired v1 emitter and do not treat this build result as an answer-quality
result.
