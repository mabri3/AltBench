# CX-17 JIT plus verifier paired experiment — Test Protocol, Version 1

Status: **frozen before calls**

## Decision question

Across CX-17 and its five frozen near neighbors, does a Luna Medium verifier
built from the fresh JIT map improve the same Luna Medium JIT answer under a
blind paired Sol Medium judgment?

## Hypothesis and rivals

- Primary: the verifier finds source or transfer defects and its final revision
  raises legal quality without causing a new material error or guard breach.
- Rival 1: the JIT answer is already near the ceiling, so the extra stages add
  cost but no dependable quality.
- Rival 2: the verifier repeats or amplifies a JIT-map error.
- Rival 3: the ledger is correct, but the final revision does not preserve it.

## Experimental unit and arms

The unit is one question with a shared fresh map and initial JIT answer.

| Arm | Scored output |
|---|---|
| JIT only | Fresh v10 map followed by revision v24 over the frozen draft. |
| JIT plus verifier | The exact JIT-only answer, map, facts, and authority go to a verifier ledger; a separate Luna call writes the final answer from that ledger. |

## Frozen factors

- Questions: `CX-17`, `CX17-N1`, `CX17-N2`, `CX17-N3`, `CX17-N4`, `CX17-N5`.
- Processor: `chatgpt / gpt-5.6-luna / medium` for all four stages.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Prompts: CX-17 map v10, revision v24, experiment verifier v1, and final
  revision v1.
- Inputs: the exact existing source packet, stored source-free draft per
  question, required items, guards, and reference answer records.
- One sample per question. No adaptive prompt change.

## Evaluation

Each Sol call receives both answers under neutral labels. Label order is
balanced across the six questions. Sol must score each answer independently
on the five standard dimensions before comparing them. Mapping is revealed
only after the judgment is stored.

Primary endpoint: mean within-question weighted aggregate change, verifier
minus JIT-only. Secondary endpoints: dimension changes, question wins,
required-item state changes, guard breaches, material errors, omissions,
answer length, calls, and latency.

The observed leader is the arm with the higher mean aggregate. The verifier
advances only if it has a positive mean change, improves at least four of six
questions, causes no new guard breach or material legal error, and causes no
net loss of correct required items. These are experiment gates, not a product
default rule.

## Failure rules

Preserve all attempts. Retry up to twice only for an empty or retryable
technical failure. Never replace a weak usable answer. If one treatment stage
has no usable output after retries, preserve the JIT answer but mark that unit
incomplete for the paired primary analysis. No post-result exclusions.

## Expected calls

- 6 Luna maps.
- 6 Luna JIT revisions.
- 6 Luna verifier ledgers.
- 6 Luna verifier-guided revisions.
- 6 paired Sol judgments.
- Total: 30 successful calls.
