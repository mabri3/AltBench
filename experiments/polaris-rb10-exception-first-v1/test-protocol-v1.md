# Polaris RB-10 Exception-First Verifier — Test Protocol, Version 1

Status: **frozen for execution**

## Decision question

On RB-10, does one exception-first verifier instruction make Polaris VALL
apply the supplied age-scoring permissions correctly and transfer that result
to the final answer without a new required-item loss?

## Decision objective and target population

- Objective: select the better of ordinary VALL and exception-first VALL on
  this mechanism probe.
- Target: RB-10, Polaris `polaris-advisor`, three fresh repetitions per arm.
- Experimental unit: one paired repetition containing one fresh final answer
  from each arm. Repetitions measure stability, not new matter coverage.
- Observed quality leader: the arm with the higher mean absolute aggregate.
- Consistent leader: the observed leader must clear the frozen guard and loss
  gates below. This experiment cannot establish a general application default.

## Primary hypothesis

Exception-first VALL will clear the RB-10 critical guard in all three final
answers, while ordinary VALL will fail it at least once, and no paired
treatment answer will lose a required item that its ordinary answer got
correct.

## Rival hypotheses

| Rival | Different prediction | Observation that distinguishes it |
|---|---|---|
| Ordinary variation caused the prior error. | Both arms clear or breach the guard at similar rates. | The strict 3/3 versus fewer-than-3/3 guard pattern does not occur. |
| The verifier detects the permission but revision loses it. | Treatment ledgers are correct but final answers breach. | Ledger-to-final trace shows transfer failure. |
| The instruction overfits and harms other analysis. | The guard clears but another item is lost. | Any correct-to-partial, correct-to-incorrect, or correct-to-missing paired transition. |
| Polaris cannot apply this authority reliably. | Treatment ledgers or finals remain categorical despite the instruction. | One or more treatment finals breach the guard. |
| Judge variation drives the apparent difference. | Stored text conflicts with the judge's item states or guard finding. | Manual source-grounded review reverses a material judge finding. |

## Arms and causal contrast

| Arm | Candidate input and process | Changed factor |
|---|---|---|
| Ordinary VALL | Exact Raw draft; ordinary verifier; exact VALL packet; ordinary final revision. | Control. |
| Exception-first VALL | Same draft, VALL packet, verifier, and final revision, with `exception-first-instruction-v1.md` appended only to the verifier instructions. | One narrow verifier instruction. |

The two arms make the same number and type of calls. The revision prompt does
not identify the arm. Each repetition uses fresh verifier and revision calls.

## Held-constant matrix

| Factor | Frozen value |
|---|---|
| Question and fixed facts | Exact normalized RB-10 question from the completed Polaris VALL freeze. |
| Candidate authority | Exact RB-10 oracle from `oracle-five-arm-consistency-v1`. |
| Other aids | Exact RB-10 parent rules, casebook, and playbook. |
| Draft | Exact stored Polaris Raw RB-10 answer. |
| Provider, model, effort | `polaris / polaris-advisor / default`. |
| Calls | One verifier and one revision for each arm and repetition. At most two Polaris calls at one time. |
| Prompts | Exact parent core, topics, verifier, audit, and revision prompts, except for the named treatment addition. |
| Output | Existing answer-only schema; preserve any non-empty provider text. |
| Judge | One blind paired `gpt-5.6-sol / medium` call per repetition, run sequentially. |
| Rubric | Accuracy 30%; coverage 25%; usefulness 20%; source support 15%; communication 10%. |

## Source and evaluator gate

All eight scored items and the critical guard must pass
`source-coverage-v1.md`. Exact hashes must match. The candidate packet must not
contain the private checklist, critical guard, prior answers, scores, or the
specific correct RB-10 conclusion. The treatment instruction may state a
general exception-first method. It may not state the answer.

## Primary endpoint and planned analysis

Report, in order:

1. absolute aggregate and all five dimensions for both arms;
2. guard-clear count for each arm and each paired repetition;
3. all 24 paired required-item transitions;
4. paired treatment-minus-control aggregate mean, range, positive/tie/negative
   count, and descriptive 95% paired t interval when variance permits;
5. remaining headroom and fraction recovered; and
6. calls, tokens, latency, answer length, and available cost separately.

There is one planned contrast. No multiple-comparison correction applies.
With three repeated samples from one matter, uncertainty is large and the
result is only a mechanism and stability probe.

## Frozen decision gates

Keep the exception-first instruction for the next distinct-matter replication
only if all are true:

1. all three treatment final answers clear the critical guard;
2. at least one of the three ordinary VALL final answers breaches it;
3. no treatment item moves from correct in its paired ordinary answer to
   partial, incorrect, or not addressed;
4. manual review finds no new treatment-caused material legal error; and
5. the experiment passes all integrity checks.

The higher mean is still the observed quality leader even if it fails a gate.
Passing does not authorize application integration or a default.

## Evaluation

Each paired repetition is shown as neutral Candidate A and Candidate B. The
mapping is balanced as far as possible across three pairs: treatment is A in
repetitions 1 and 3 and B in repetition 2. The judge receives the exact
question, exact evaluator authority, eight private items, critical guard, and
the two final answers. It scores each independently before comparing them.
The mapping is revealed only after the output is stored. Manual review reads
all six ledgers, six final answers, three judgments, all item transitions, and
all material findings.

## Failure, retry, and replacement rules

- Usable output: any non-empty provider text, even if requested JSON fails.
- Retry: one retry only for a recorded timeout, connection, rate-limit,
  unavailable-service, empty-output, or unusable-wrapper failure.
- Weak usable output is never retried or replaced.
- If a verifier remains unavailable, its paired revision continues with the
  complete packet and an unavailable-ledger marker; the degraded cell remains
  in the primary result and is reported.
- If a revision has no usable answer, preserve it and do not invent a score.
- A judge technical failure may receive one recorded retry.
- No answer, repetition, or outlier is excluded after results are visible.

## Expected resources

| Item | Expected |
|---|---:|
| Polaris verifier calls | 6 |
| Polaris revision calls | 6 |
| Polaris stage calls | 12 |
| Sol Medium paired judgments | 3 |
| New material-review calls | 0; exact-hash reuse |
| Total successful calls | 15 |

Calls, tokens, latency, monetary cost, answer length, and review effort are
descriptive and have no legal-quality selection weight.

## Authorized scope

The user's 2026-08-20 direction authorizes this experiment's local design,
freeze, 12 Polaris stage calls, three Sol Medium judgments, retries under this
rule, analysis, manual review, results, and control-plane updates. It does not
authorize an application edit, integration, default change, routing, broader
packet tournament, commit, push, deployment, or external communication.
