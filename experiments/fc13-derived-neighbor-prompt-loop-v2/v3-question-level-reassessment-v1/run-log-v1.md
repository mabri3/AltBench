# FC-13 Question-Level Stability Reassessment — Run Log

Status: complete.

- Audited stored exact-prompt histories before fresh calls.
- Fresh adaptive run 1 retested map-v17. The window of stored runs 24 and 25
  plus fresh run 1 contained no Red results and satisfied the new gate.
- Fresh adaptive run 2 retested map-v12 and stopped it on an N2 Red.
- Fresh adaptive run 3 retested map-v9 and stopped it on an N2 Red.
- Froze map-v17 and ran N4 and N5 once. Both held-outs were Red. The held-out
  result did not reopen adaptive training.
- Adaptive resources: 36 logical calls; candidate latency 1,387,823.584 ms;
  judge latency 488,593.885 ms.
- Held-out resources: 6 logical calls; candidate latency 229,819.274 ms; judge
  latency 75,768.315 ms.
- Provider manifests did not expose token or monetary-cost values.
