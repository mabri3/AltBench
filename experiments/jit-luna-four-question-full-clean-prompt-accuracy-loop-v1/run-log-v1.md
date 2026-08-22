# Luna four-question full-clean-context JIT prompt accuracy loop — Run Log, Version 1

Status: **preflight pending**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| 2026-08-22 | setup | 1 | Protocol created | Full clean context fixed; only branch-map prompt editable; strict `>95` stop; 100 maximum | N/A | `origin-v1.md`; `test-protocol-v1.md`; `source-coverage-v1.md` | No |
| 2026-08-22 | iteration 1 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `98/97/89/97`; stop failed | No score retry | `iterations/001/` | No |
| 2026-08-22 | map v9 | 1 | Prompt version created from v8 | Added one general closed-status rule after verified RB-only map reopening | N/A | `prompts/jit-branch-map-v9.md` | No |
| 2026-08-22 | iteration 2 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `98/72/88/97`; stop failed; v9 did not become leader | No score retry | `iterations/002/` | No |
| 2026-08-22 | map v10 | 1 | Prompt version created from leader v8 | Added one general outcome-relevance gate for branches, gaps, and follow-up questions | N/A | `prompts/jit-branch-map-v10.md` | No |
| 2026-08-22 | iteration 3 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `97/76/88/87`; stop failed; v10 did not become leader | No score retry | `iterations/003/` | No |
| 2026-08-22 | map v11 | 1 | Prompt version created from leader v8 | Added one general rule preventing a fixed defined status from becoming a separate process or diligence issue | N/A | `prompts/jit-branch-map-v11.md` | No |
| 2026-08-22 | iteration 4 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `96/82/94/98`; stop failed; v11 did not become aggregate leader | No score retry | `iterations/004/` | No |
| 2026-08-22 | map v12 | 1 | Prompt version created from leader v8 | Added one general prospective-consequence rule that excludes unrequested audits of how fixed facts arose | N/A | `prompts/jit-branch-map-v12.md` | No |
| 2026-08-22 | iteration 5 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `95/90/98/99`; stop failed; v12 became aggregate leader | No score retry | `iterations/005/` | No |
| 2026-08-22 | map v13 | 1 | Prompt version created from leader v12 | Added one general obligated-actor and triggering-event rule | N/A | `prompts/jit-branch-map-v13.md` | No |
| 2026-08-22 | iteration 6 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `97/62/90/99`; stop failed; v13 did not become leader | No score retry | `iterations/006/` | No |
| 2026-08-22 | map v14 | 1 | Prompt version created from leader v12 | Added one general exact-source support check for actor, trigger, and result | N/A | `prompts/jit-branch-map-v14.md` | No |
| 2026-08-22 | iteration 7 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `98/78/97/96`; stop failed; v14 did not become leader | No score retry | `iterations/007/` | No |
| 2026-08-22 | map v15 | 1 | Prompt version created from leader v12 | Added one general rule that an exception or substitute affects only the expressly named duty | N/A | `prompts/jit-branch-map-v15.md` | No |
| 2026-08-22 | iteration 8 candidate wave | 1 | Four maps and four revisions | Complete on first attempt; the visible host session detached while the original process continued | No model retry | `iterations/008/run-v1/luna/`; candidate manifest | Host-session display only |
| 2026-08-22 | iteration 8 candidate command | diagnostic rerun | Check candidate completion after detached session | Command made no model call; it read completed maps and stopped on existing revision folders | N/A | Existing first-attempt artifacts remained authoritative | Yes; no experimental output changed |
| 2026-08-22 | iteration 8 judges | 1 | Four judgments | Complete; accuracy `99/66/98/97`; stop failed; v15 did not become leader | No score retry | `iterations/008/analysis-v1.json` | No |
| 2026-08-22 | map v16 | 1 | Prompt version created from leader v12 | Added one general rule for independently sufficient alternatives joined by `or` | N/A | `prompts/jit-branch-map-v16.md` | No |
| 2026-08-22 | iteration 9 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `90/74/98/98`; stop failed; v16 did not become leader | No score retry | `iterations/009/` | No |
| 2026-08-22 | map v17 | 1 | Prompt version created from leader v12 | Added one general structural rule requiring material connection, gap, and answer-check topics to have tested issue branches | N/A | `prompts/jit-branch-map-v17.md` | No |
| 2026-08-22 | iteration 10 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `96/88/97/96`; stop failed; v17 did not become leader | No score retry | `iterations/010/` | No |
| 2026-08-22 | map v18 | 1 | Prompt version created from leader v12 | Added one general rule to copy exact legal locators from supplied source text | N/A | `prompts/jit-branch-map-v18.md` | No |
| 2026-08-22 | iteration 11 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `99/84/87/98`; stop failed; v18 did not become leader | No score retry | `iterations/011/` | No |
| 2026-08-22 | map v19 | 1 | Prompt version created from leader v12 | Added one general completeness rule for recommended paths across independently triggered duties | N/A | `prompts/jit-branch-map-v19.md` | No |
| 2026-08-22 | iteration 12 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `99/94/94/96`; stop failed; v19 did not become leader | No score retry | `iterations/012/` | No |
| 2026-08-22 | map v20 | 1 | Prompt version created from leader v12 | Added one general rule to test each supplied exception that could change the result | N/A | `prompts/jit-branch-map-v20.md` | No |
| 2026-08-22 | iteration 13 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `96/84/98/97`; stop failed; v20 did not become leader | No score retry | `iterations/013/` | No |
| 2026-08-22 | map v21 | 1 | Prompt version created from iteration 12 v19 | Added one general rule preventing ruled-out facts or programs from becoming current paths or reconfirmation questions | N/A | `prompts/jit-branch-map-v21.md` | No |
| 2026-08-22 | iteration 14 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `98/76/92/98`; stop failed; v21 did not become leader | No score retry | `iterations/014/` | No |
| 2026-08-22 | map v22 | 1 | Prompt version created from iteration 14 v21 | Added one general final consistency check between answer checks and mandatory resolved duties | N/A | `prompts/jit-branch-map-v22.md` | No |
| 2026-08-22 | iteration 15 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `98/67/98/97`; stop failed; v22 did not become leader | No score retry | `iterations/015/` | No |
| 2026-08-22 | map v23 | 1 | Prompt version created from iteration 15 v22 | Added one general rule to inventory each supplied alternative within a defined term before application | N/A | `prompts/jit-branch-map-v23.md` | No |
| 2026-08-22 | iteration 16 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `96/55/95/99`; stop failed; v23 did not become leader | No score retry | `iterations/016/` | No |
| 2026-08-22 | map v24 | 1 | Prompt version created from leader v12 | Added one general operation to copy each enumerated definition alternative and exact locator before application | N/A | `prompts/jit-branch-map-v24.md` | No |
| 2026-08-22 | iteration 17 | 1 | Four maps, four revisions, four judgments | Complete; accuracy `96/96/98/98`; strict stop rule met | No score retry | `iterations/017/` | No |
| 2026-08-22 | manual review | 1 | Reviewed all four winning maps, answers, judgments, items, guards, and stop-relevant authority | Pass; no fatal or material wrong conclusion; one Sol-missed FCRA locator defect recorded | N/A | `manual-review-v1.md` | No |

## Deviations from frozen protocol

- The iteration 8 host session detached while the original candidate process continued. All four maps and all four revisions completed on their first provider attempt. A later diagnostic invocation made no model call and stopped on existing revision folders. No score retry occurred.
