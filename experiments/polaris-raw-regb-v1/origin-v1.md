# Polaris Raw Regulation B Baseline — Origin

Status: **prepared; waiting for credentialed probe**

## Decision at stake

Establish Polaris's raw legal-answer quality before deciding whether it merits
a later VALL packet test. This is a provider baseline, not an application
default decision.

## Discussion summary

On 2026-08-19, the user asked for a simple test that sends each question to
Polaris sequentially without the packet and then scores each output. Polaris
had just been added as `polaris / polaris-advisor / default`. The chosen set is
the 20 frozen Regulation B matters with existing question-specific evaluator
authority and eight-item controls. The unreviewed 60-question idea bank is not
used.

## Prior evidence

| Evidence | Observation | Strength | Limit |
|---|---|---|---|
| `current.md` Polaris integration | Provider is registered but needs `POLARIS_API_KEY` in PlayMaker's external `.env`. | Verified integration state. | No real Polaris answer yet. |
| `experiments/sol-light-raw-baseline-v1/` | A no-packet raw condition can be scored when evaluator-only authority is disclosed and candidate access is not inferred. | Exact method precedent. | Four joint-credit matters, not this model or population. |
| Four oracle Regulation B suites | 20 matters have frozen questions, oracle authority, and eight-item controls. | Complete reusable evaluator record. | Questions were previously used by other models. |

## Unresolved question

How well does Polaris answer the 20 frozen Regulation B matters from model
knowledge alone, with no source or teaching packet?

## Alternatives considered

| Alternative | Why not this test now? |
|---|---|
| All 60 corpus matters | Most lack frozen evaluator controls and reviewed authority. |
| Polaris with VALL | It would not establish the requested raw baseline. |
| Parallel calls | The user expressly requested sequential calls, and sequential execution avoids provider contention. |
