# Wave 1C: Combined Regulation B and FCRA VALL readiness smoke — Origin

Status: **failed setup; no hypothesis result**

## Decision at stake

Whether the bounded combined Regulation B and FCRA materials are ready for a
three-question VALL smoke and, if they are, whether the result justifies a
routing-only test.

## Discussion summary

The user authorized implementation of Wave 1C on `2026-08-20` by citing
`experiments/fcra-rapid-experiment-waves-v1.md`. Wave 1A retained the existing
source loader. Replacement Wave 1B created a bounded three-family package, but
a later question-first quality revision changed the required aid contract. Its
fresh v4 forward test failed legal review. The plan states that Wave 1C starts
only after every scored item maps to exact candidate-visible authority and the
aids pass lint. This gate has priority over answer calls because a failed
packet would confound corpus quality with VALL behavior.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| Wave 1A extraction screen | Existing loader preserved `35/35` marked units. | Direct frozen comparison | Does not review authored aids. |
| Wave 1B v2 package | Old structural check and focused legal rereview passed after correction. | Bounded source-grounded review | Predates the current question-first coverage-plan contract. |
| Wave 1B v4 forward test | Current validator and independent review fail. | Fresh forward test under the revised method | One question; no answer calls. |

## Unresolved question

Can a current, question-ready package pass the no-call gate needed to support
three combined-law VALL answers?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| Use the retired FCRA emitter | It is superseded and expressly barred from Wave 1C. |
| Use v2 despite current lint | It would bypass the accepted question-first contract. |
| Repair v4 inside Wave 1C | A repaired aid package is a new Wave 1B version and needs a separate authorization and review. |
| Make answer calls after a failed gate | The experiment method requires a failed setup to stop without a mechanism result. |
