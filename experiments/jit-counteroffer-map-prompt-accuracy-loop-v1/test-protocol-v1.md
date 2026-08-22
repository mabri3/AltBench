# JIT counteroffer map-prompt legal-accuracy loop — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

What is the first small generic JIT prompt change, if any within 100 completed
iterations, that gives the exact counteroffer matter a Luna answer with Sol
legal accuracy of at least `95`?

## Decision objective and target population

- Objective: meet the user-specified legal-accuracy stop rule while reporting
  aggregate and all five dimensions after every iteration.
- Target: one previously tested `W1C-COUNTEROFFER` matter, Luna Medium, one
  fresh JIT map and v16 revision per iteration.
- This is a mechanism probe. It cannot establish cross-matter stability or an
  application default.

## Primary hypothesis and rivals

Primary hypothesis: the map prompt lacks an explicit rule for separately
deciding independent legal definitions and alternatives. Adding that generic
rule will make the map apply the fixed facts to each independent branch and
remove the FCRA uncertainty from the final answer.

| Rival | Different prediction | Distinguishing observation |
|---|---|---|
| Luna application variability | A compliant prompt still produces an uncertain or wrong map. | Read each fresh map before changing another prompt. |
| Revision overrides a correct map | The map closes FCRA, but the final makes it uncertain again. | Trace map assessment to final. |
| Another legal item controls accuracy | FCRA is repaired, but another material error keeps accuracy below 95. | Review every required item and guard after each score. |
| Judge variation | Sol penalizes a legally correct answer inconsistently with the packet and checks. | Manual review of each judgment. |

## Experimental unit and contrast

One completed iteration is one fresh Luna map, one fresh Luna revision, and
one fresh absolute Sol score. The prior v16 Luna result is historical baseline
evidence. It is not regenerated. Iterations are sequential because each new
prompt rule depends on the prior judgment.

Only the versioned generic prompt text may change between iterations. The
first candidate changes the map prompt. Later candidates may change a map or
revision prompt only when the immediately prior trace identifies that prompt
as the failure point.

## Held constants

| Factor | Frozen value |
|---|---|
| Question and facts | Exact `W1C-COUNTEROFFER` object from isolated-guide v2. |
| Authority | Exact packet SHA-256 `cecbfd53...e7e1ac`. |
| Draft | Exact stored Luna draft SHA-256 `bf87e496...cba16d`. |
| JIT mechanics | Existing v3 component and branch-map schema. |
| Revision and answer policy | Revision v16, `core.md`, existing answer schema, 650 words. |
| Candidate | `chatgpt / gpt-5.6-luna / medium`. |
| Judge | `chatgpt / gpt-5.6-sol / medium`; exact six items and four guards. |
| Context | Fresh client, messages, output path, and ephemeral judge context for every logical call. |

## Evaluation and endpoints

Sol sees one neutral `Candidate A`, the exact question, facts, packet, six
private required items, and four private guards. Candidate calls never see the
private controls. Sol returns all five 0–100 dimensions, required-item states,
guard states, errors, omissions, citation findings, changed facts, and an
overall rationale.

The weighted aggregate is accuracy 30%, coverage 25%, usefulness 20%, source
support 15%, and communication 10%. Legal accuracy is the stop endpoint.
Aggregate, all dimensions, item states, guards, answer length, calls, latency,
tokens, and reported cost are recorded separately after every loop.

## Failure and retry rules

- Preserve any non-empty usable map or answer. Do not retry weak output.
- An invalid but non-empty map uses the current best-effort handoff.
- Retry only empty output or a retryable technical failure, with at most three
  attempts for one logical call. Preserve every attempt.
- Do not score a no-answer as zero. Stop and record the incomplete iteration.
- Do not exclude or replace a completed iteration after seeing its score.
- A failed preflight makes no model call and yields no hypothesis result.

## Prompt-change and stopping rules

After each completed loop, report all five dimensions. Stop immediately when
legal accuracy is at least `95` or after 100 completed iterations. If accuracy
is below `95`, inspect source, map, final, and judgment before creating one
small next prompt version. Added text must be generic and must not contain the
question ID, counteroffer facts, named statutes, regulations, citations,
amounts, rates, or the private evaluation language. Do not change more than
one main prompt behavior per iteration.

## Expected resources

At most 300 successful calls: 100 maps, 100 revisions, and 100 judgments.
Technical retries are additional and bounded by the rule above. Resources do
not affect the legal-accuracy stop rule.

## Authorized scope

Allowed: versioned generic prompt files, this experiment folder and scripts,
fresh Luna map and revision calls, Sol scores, bounded technical retries,
manual review, and control-plane updates. Excluded: other questions, models,
efforts, drafts, research, comparator calls, component or schema edits,
application edits, browser tests, promotion, defaults, commit, push,
deployment, and external communication.

## Freeze checklist

- [x] Origin and prior failure reviewed.
- [x] Source-to-score coverage complete.
- [x] Candidate and evaluator inputs separated.
- [x] Exact models and efforts fixed.
- [x] Schemas validated locally.
- [x] Fresh run-level contexts and unique paths required.
- [x] Maximum calls and stopping rule reconcile.
- [x] Per-iteration exact hashes required before calls.
