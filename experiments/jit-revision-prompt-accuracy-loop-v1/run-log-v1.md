# JIT revision prompt legal-accuracy loop — Run Log, Version 1

Status: **complete**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| | | | | | | | |
| 2026-08-22 | preflight-001 | 1 | No-call generic-prompt gate | Failed before calls because the gate scanned frozen v3 text, not only new v4 text. | No model retry; repair gate and freeze a new iteration. | `iterations/001/freeze-manifest-v1.json` | Setup correction only. |
| 2026-08-22 | preflight-002 | 1 | No-call message assembly gate | Failed before calls because the loop wrapper used one extra module nesting level. | No model retry; repair wrapper and freeze a new iteration. | `iterations/002/freeze-manifest-v1.json` | Setup correction only. |
| 2026-08-22 | prompt-loop-003 | 1 | Luna revision and Sol score | Usable answer; accuracy 90; aggregate 88.600. | No | `iterations/003/` | No |
| 2026-08-22 | prompt-loop-004 | 1 | Luna revision and Sol score | Usable answer; accuracy 93; aggregate 90.150. | No | `iterations/004/` | No |
| 2026-08-22 | prompt-loop-005 | 1 | Luna revision and Sol score | Usable answer; accuracy 92; aggregate 89.450. | No | `iterations/005/` | No |
| 2026-08-22 | prompt-loop-006 | 1 | Luna revision and Sol score | Usable answer; accuracy 89; aggregate 86.900. | No | `iterations/006/` | No |
| 2026-08-22 | prompt-loop-007 | 1 | Luna revision and Sol score | Usable answer; accuracy 92; aggregate 90.350. | No | `iterations/007/` | No |
| 2026-08-22 | prompt-loop-008 | 1 | Luna revision and Sol score | Usable answer; accuracy 92; aggregate 90.800. | No | `iterations/008/` | No |
| 2026-08-22 | prompt-loop-009 | 1 | Luna revision and Sol score | Usable answer; accuracy 89; aggregate 87.000. | No | `iterations/009/` | No |
| 2026-08-22 | prompt-loop-010 | 1 | Luna revision and Sol score | Usable answer; accuracy 92; aggregate 86.700. | No | `iterations/010/` | No |
| 2026-08-22 | prompt-loop-011 | 1 | Luna revision and Sol score | Usable answer; accuracy 90; aggregate 86.100. | No | `iterations/011/` | No |
| 2026-08-22 | prompt-loop-012 | 1 | Luna revision and Sol score | Usable answer; accuracy 94; aggregate 91.350. | No | `iterations/012/` | No |
| 2026-08-22 | prompt-loop-013 | 1 | Luna revision and Sol score | Usable answer; accuracy 94; aggregate 91.750. | No | `iterations/013/` | No |
| 2026-08-22 | prompt-loop-014 | 1 | Luna revision and Sol score | Usable answer; accuracy 92; aggregate 87.500. | No | `iterations/014/` | No |
| 2026-08-22 | prompt-loop-015 | 1 | Luna revision and Sol score | Usable answer; accuracy 96; aggregate 92.550; stop rule met. | No | `iterations/015/` | No |

## Deviations from frozen protocol

The two setup corrections happened before model calls. They do not change any
candidate or judge cell. No post-call deviation occurred.
