# Wave 1B v4: Question-first indexed legal aids

Status: **completed failed question-first forward test**

## Decision

The fresh build started from one frozen public question and avoided unrelated
source-pool branches. It produced small indexed files, but failed independent
legal review. The failure showed that the skill also needed a question-
readiness gate before source selection.

The frozen one-packet requirement is preserved in the protocol. The user later
clarified that 4,000 words limits each retrieval packet, not the repository or
all material needed for one question. The result record separates that
superseded size assumption from the remaining legal and routing failures.

## Scope boundary

The source-first Wave 1B v3 runs are preserved as negative evidence. This is a
new question-first hypothesis. It does not authorize Wave 1C answer calls,
application code, commit, push, deployment, embeddings, or a retrieval service.

## Standard record

| Artifact | Purpose |
|---|---|
| `questions-v1.json` | Exact frozen public question and facts. |
| `build-brief-v1.md` | Public role, purpose, outputs, and bounds. |
| `origin-v1.md` | Observed weakness and reason for the correction. |
| `test-protocol-v1.md` | Frozen hypothesis, isolation, endpoints, and failure rule. |
| `source-coverage-v1.md` | Public source-pool and leakage gate. |
| `freeze-manifest-v1.json` | Exact skill, input, and source-pool hashes. |
| `run-log-v1.md` | Append-only execution record. |
| `analysis-v1.json`, `manual-review-v1.md`, `results-v1.md` | Final evidence and conclusion. |
