# Wave 1C Near-Neighbor Oracle VALL Luna Max Comparison — Run Log, Version 1

Status: **failed execution; superseded by V2**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-24 | design | 1 | Create matched Luna Max protocol from completed Medium run | Complete | n/a | Exact Medium inputs and finals selected as control; only candidate effort changes | no |
| 2026-08-24 | model preflight | 1 | Construct Luna Max through the standard AltBench model selector | Failed before freeze and before calls | yes, after bounded experiment-runner correction | The local model catalog supports Max, but `supported_efforts("chatgpt")` stops at `xhigh`; `build_model_client` rejected `max` | no model call; setup attempt preserved in this log |
| 2026-08-24 | model preflight | 2 | Construct Luna Max through the same PlayMaker ChatGPT adapter with the reasoning value passed directly | Passed | n/a | Experiment-local runner only; no application selector change | no |
| 2026-08-24 | freeze and check | 1 | Hash 195 artifacts and run exact preflight | Passed | n/a | 30 new successful calls expected; labels balanced 5/5 | no |
| 2026-08-24 | candidate verifier wave | 1 | Run ten Max verifiers at concurrency five | Failed execution | no under the defective runner | Denial N4 answered; denial N1, N2, N3, and N5 timed out at 600 seconds; five later calls were cancelled and reported closed app-server output | fatal to V1 completion |
| 2026-08-24 | stop | 1 | Stop invalid V1 before revisions or judgments | Complete | n/a | All V1 attempts preserved; no quality analysis | no pooling with V2 |

## Deviations from frozen protocol

The run was stopped after the retry implementation failed to apply the frozen
timeout rule. No protocol deviation was used to create a result. V2 corrects
the runner and starts all calls again.
