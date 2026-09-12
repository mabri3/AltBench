# RB-02 Question-Level Reassessment — Results

Status: **pass**.

Observed prompt leader:

- Map hash: `45e3cac983c566fe05db6b741e1e6806613050b0822475702ac39b9a5d436f1f`.
- Revision hash: `b1f39ead55a5fb30bf46b8c27cb6579531d209f716bcd7427f80bb02e1b1bd0e`.
- Frozen identity: `034cbfac3e119145937017a7e46a5c2eb8635bfceb8848acc14205c58da7fb25`.

## Evidence window

| Run | Question | Accuracy | Coverage | Actionability | Source | Communication | Aggregate | Color |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Stored 25 | RB-02 | 97 | 98 | 99 | 96 | 96 | 97.40 | Green |
| Stored 25 | RB02-N1 | 99 | 100 | 99 | 99 | 95 | 98.85 | Green |
| Stored 25 | RB02-N2 | 100 | 99 | 99 | 100 | 98 | 99.35 | Green |
| Stored 25 | RB02-N3 | 99 | 100 | 98 | 99 | 97 | 98.85 | Green |
| Fresh 1 | RB-02 | 99 | 99 | 99 | 99 | 97 | 98.80 | Green |
| Fresh 1 | RB02-N1 | 99 | 100 | 99 | 99 | 96 | 98.95 | Green |
| Fresh 1 | RB02-N2 | 99 | 100 | 100 | 99 | 98 | 99.35 | Green |
| Fresh 1 | RB02-N3 | 98 | 100 | 99 | 98 | 97 | 98.60 | Green |
| Fresh 2 | RB-02 | 96 | 98 | 97 | 94 | 94 | 96.20 | Green |
| Fresh 2 | RB02-N1 | 99 | 100 | 99 | 97 | 98 | 98.85 | Green |
| Fresh 2 | RB02-N2 | 99 | 100 | 99 | 99 | 97 | 99.05 | Green |
| Fresh 2 | RB02-N3 | 99 | 100 | 99 | 100 | 98 | 99.30 | Green |

There is no Red result. Every question is Green at least once. All other
results are Green. The window uses one stored run and two fresh runs.

## Held-out transfer

| Question | Accuracy | Coverage | Actionability | Source | Communication | Aggregate | Color |
|---|---:|---:|---:|---:|---:|---:|---|
| RB02-N4 | 86 | 84 | 91 | 91 | 94 | 88.05 | Red |
| RB02-N5 | 100 | 100 | 99 | 100 | 99 | 99.70 | Green |

N4 misclassified the fixed incomplete application as complete for the final
decision and applied the wrong notice-timing path. The held-out failure is a
transfer finding only. It does not alter the prompt or reopen adaptive
training in this version.

## Resources

- New reassessment calls including held-outs: 30 logical calls, comprising 20
  Luna candidate calls and 10 Sol judge calls.
- New reassessment summed call latency including held-outs: 1,371,760.722 ms.
- Stored evidence calls: 12 logical calls.
- Token and cost data: unavailable from the provider records.

Old protocol decisions remain unchanged. The adaptive pass applies only to
the exact frozen identity and adaptive experimental set. N4 shows that the
prompt did not transfer safely across both frozen held-outs. The record does
not prove lawyer-reviewed legal validity, unseen-question transfer, or
cross-model transfer.
