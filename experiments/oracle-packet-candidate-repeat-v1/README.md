# Oracle Packet Candidate Repeat Stability

Status: **complete**

## Result

The packet-by-rule-pattern hypothesis failed its registered repeat rule. The
fresh pooled leader is VC at `95.200`, but V wins R2 and VALL wins R3. None of
the four prior stable matter winners stayed first or within `0.5` in both new
repetitions. No generic arm is top two in both repetitions and both models.

Across R1-R3, VALL, VC, and VRP form a `0.080`-point top cluster. This supports
a high-quality cluster, not a packet default or routing rule.

Subsequent user decision: use `oracle:VALL` as the operating packet because it
is in that top cluster and keeps the rules, casebook, and playbook available.
This is a simplification choice, not a claim that VALL is statistically better.
Stop separate packet tournaments unless a new material failure justifies one.

## Fixed boundary

The run used Luna Medium, Gemini 3.7 Flash Medium, and one blind Sol Medium
judge. It did not use a second judge, Sol High, Opus, DeepSeek, application
code, routing, or a default change.

## Main artifacts

| Artifact | Purpose |
|---|---|
| `origin-v1.md` | User direction, prior evidence, and decision. |
| `test-protocol-v1.md` | Frozen repetitions, hypotheses, calls, judge, and stopping rule. |
| `source-coverage-v1.md` | Exact 40-item and five-guard inherited coverage. |
| `freeze-manifest-v1.json` | Hashes, schedules, models, paths, and call counts. |
| `run-log-v1.md` | Attempts, wrappers, retries, and one analysis-process deviation. |
| `analysis-v1.json` | Machine-readable stability result. |
| `manual-review-v1.md` | Complete review of 120 answers, 20 judgments, and item losses. |
| `results-v1.md` | Quality ranking, repeatability decision, causes, limits, and next step. |
