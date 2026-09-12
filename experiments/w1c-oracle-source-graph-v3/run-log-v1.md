# Wave 1C Oracle Source Graph Applicability Probe — Resumable Audit-Driven Repair Loop — Run Log, Version 1

Status: **not run**

Append entries. Do not delete failed attempts.

| Time | Cell or call ID | Attempt | Event | Outcome | Retry allowed? | Artifact or error | Deviation? |
|---|---|---:|---|---|---|---|---|
| | | | | | | | |

## Deviations from frozen protocol

[Record who authorized each deviation, when, why, and its effect on validity.]


{"key": "graph:W1C-DENIAL:v1:build", "status": "complete", "attempt": 1, "latency_ms": 234046.47, "metrics": {"latency_ms": 234006.893}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-DENIAL__v1__build/attempt-1"}

{"key": null, "status": "schema_invalid", "reason": "invalid node anchor", "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-DENIAL__v1__build/attempt-1"}

{"key": "graph:W1C-DENIAL:v1:build", "status": "complete", "attempt": 2, "latency_ms": 250697.84, "metrics": {"latency_ms": 250665.852}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-DENIAL__v1__build/attempt-2"}

{"key": "graph:W1C-DENIAL:v1:audit", "status": "complete", "attempt": 1, "latency_ms": 243115.0, "metrics": {"latency_ms": 243111.039}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-DENIAL__v1__audit/attempt-1"}

{"key": "graph:W1C-DENIAL:v2:build", "status": "complete", "attempt": 1, "latency_ms": 228569.18, "metrics": {"latency_ms": 228565.744}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-DENIAL__v2__build/attempt-1"}

{"key": "graph:W1C-DENIAL:v2:audit", "status": "complete", "attempt": 1, "latency_ms": 241095.94, "metrics": {"latency_ms": 241093.4}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-DENIAL__v2__audit/attempt-1"}

{"key": "graph:W1C-DENIAL:v3:build", "status": "complete", "attempt": 1, "latency_ms": 233313.68, "metrics": {"latency_ms": 233310.68}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-DENIAL__v3__build/attempt-1"}

{"key": "graph:W1C-DENIAL:v3:audit", "status": "complete", "attempt": 1, "latency_ms": 187933.17, "metrics": {"latency_ms": 187929.595}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-DENIAL__v3__audit/attempt-1"}
## DENIAL Version 3 audit terminal record — 2026-08-24

- Graph: 26 nodes, 25 edges.
- Reviews: nodes 25 supported / 1 revise / 0 reject; edges 23 supported / 2 revise / 0 reject.
- Required additions: none.
- Defect set: 3 findings, compared with 2 in Version 2; not reduced.
- Supported preservation: failed. `FCRA_DUTY_ADVERSE_ACTION_DISCLOSURES` changed after Version 2 support.
- Disposition: stopped under the frozen repair rule. No candidate or judge call ran.
- Next corrections: narrow `RB_REASON_STANDARD`; add A3 to `E_FCRA_DEF_TRIGGER`; add A7 to `E_FCRA_KEY_FACTORS`.
- The runner terminated while enforcing this preservation check. The raw graph and audit attempts remain in `run-v3/`.

{"key": "graph:W1C-COUNTEROFFER:v1:build", "status": "complete", "attempt": 1, "latency_ms": 340972.02, "metrics": {"latency_ms": 340926.271}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-COUNTEROFFER__v1__build/attempt-1"}

{"key": "graph:W1C-COUNTEROFFER:v1:audit", "status": "complete", "attempt": 1, "latency_ms": 272881.58, "metrics": {"latency_ms": 272878.904}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-COUNTEROFFER__v1__audit/attempt-1"}

{"stage": "audit_report", "question": "W1C-COUNTEROFFER", "version": 1, "nodes": 36, "edges": 34, "supported_nodes": 34, "revise_nodes": 2, "reject_nodes": 0, "supported_edges": 32, "revise_edges": 0, "reject_edges": 2, "required_additions": ["N_ECOA_1691D6_ADVERSE_ACTION_DEFINITION"], "changed_ids": [], "supported_preserved": true, "defect_set_decreased": true, "disposition": "revise", "next_corrections": ["NODE_N30_INCOMPLETE_SPECIFIC_TERMS_DEFINITION", "NODE_N33_CONTENT_SUMMARY_TOO_VAGUE", "EDGE_E12_WRONG_CROSS_REFERENCE_TARGET", "EDGE_E34_NO_LEGAL_CROSS_REFERENCE"]}

{"key": "graph:W1C-COUNTEROFFER:v2:build", "status": "complete", "attempt": 1, "latency_ms": 297321.31, "metrics": {"latency_ms": 297317.477}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-COUNTEROFFER__v2__build/attempt-1"}

{"key": "graph:W1C-COUNTEROFFER:v2:audit", "status": "error", "error": "RuntimeError: provider call failed: ProviderError: chatgpt_codex/gpt-5.6-sol: Codex App Server failed after turn start; not retried: turn 01a035b3-d207-7702-9d7a-8cff5c644382 timed out after 600 seconds", "attempt": 1}

{"key": "graph:W1C-COUNTEROFFER:v2:audit", "status": "complete", "attempt": 2, "latency_ms": 443520.65, "metrics": {"latency_ms": 443514.653}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-COUNTEROFFER__v2__audit/attempt-2"}

{"stage": "audit_report", "question": "W1C-COUNTEROFFER", "version": 2, "nodes": 36, "edges": 32, "supported_nodes": 36, "revise_nodes": 0, "reject_nodes": 0, "supported_edges": 32, "revise_edges": 0, "reject_edges": 0, "required_additions": ["E12_REQUESTED_TERMS_ACTIVATES_COMPLETED_APPLICATION_NOTICE"], "changed_ids": ["N30_RBP_SPECIFIC_TERMS_EXCEPTION", "N33_ALTERNATIVE_SCORE_NOTICE_CONTENT"], "supported_preserved": true, "defect_set_decreased": true, "disposition": "revise", "next_corrections": []}

{"key": "graph:W1C-COUNTEROFFER:v3:build", "status": "complete", "attempt": 1, "latency_ms": 303714.66, "metrics": {"latency_ms": 303709.135}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-COUNTEROFFER__v3__build/attempt-1"}

{"key": "graph:W1C-COUNTEROFFER:v3:audit", "status": "complete", "attempt": 1, "latency_ms": 298669.03, "metrics": {"latency_ms": 298665.417}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-COUNTEROFFER__v3__audit/attempt-1"}

{"stage": "audit_report", "question": "W1C-COUNTEROFFER", "version": 3, "nodes": 36, "edges": 33, "supported_nodes": 35, "revise_nodes": 1, "reject_nodes": 0, "supported_edges": 33, "revise_edges": 0, "reject_edges": 0, "required_additions": [], "changed_ids": ["E12_REQUESTED_TERMS_ACTIVATES_COMPLETED_APPLICATION_NOTICE"], "supported_preserved": true, "defect_set_decreased": false, "disposition": "revise", "next_corrections": ["NODE-N15-FORM-AND-ANCHOR-SCOPE"]}

{"key": "graph:W1C-COUNTEROFFER:v4:build", "status": "complete", "attempt": 1, "latency_ms": 310515.99, "metrics": {"latency_ms": 310512.201}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-COUNTEROFFER__v4__build/attempt-1"}

{"key": "graph:W1C-COUNTEROFFER:v4:audit", "status": "error", "error": "RuntimeError: provider call failed: ProviderError: chatgpt_codex/gpt-5.6-sol: Codex App Server failed after turn start; not retried: {\"additionalDetails\": null, \"codexErrorInfo\": \"other\", \"message\": \"stream disconnected before completion: error sending request for url (https://chatgpt.com/backend-api/codex/responses)\"}", "attempt": 1}

{"key": "graph:W1C-COUNTEROFFER:v4:audit", "status": "error", "error": "RuntimeError: provider call failed: ProviderError: chatgpt_codex/gpt-5.6-sol: Codex App Server failed after turn start; not retried: turn 01a035d5-8a75-7321-8fae-117dcc4baeb9 timed out after 600 seconds", "attempt": 2}

{"key": "graph:W1C-COUNTEROFFER:v4:audit", "status": "complete", "attempt": 3, "latency_ms": 230066.73, "metrics": {"latency_ms": 230061.794}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-COUNTEROFFER__v4__audit/attempt-3"}

{"stage": "audit_report", "question": "W1C-COUNTEROFFER", "version": 4, "nodes": 36, "edges": 33, "supported_nodes": 36, "revise_nodes": 0, "reject_nodes": 0, "supported_edges": 33, "revise_edges": 0, "reject_edges": 0, "required_additions": [], "changed_ids": ["N15_FCRA_ADVERSE_ACTION_NOTICE_DUTY"], "supported_preserved": true, "defect_set_decreased": true, "disposition": "supported", "next_corrections": []}

{"key": "answer:W1C-COUNTEROFFER:control:analysis", "status": "complete", "attempt": 1, "latency_ms": 108911.02, "metrics": {"latency_ms": 108908.78}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/answer__W1C-COUNTEROFFER__control__analysis/attempt-1"}

{"key": "answer:W1C-COUNTEROFFER:treatment:ledger", "status": "complete", "attempt": 1, "latency_ms": 199906.72, "metrics": {"latency_ms": 199904.062}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/answer__W1C-COUNTEROFFER__treatment__ledger/attempt-1"}

{"key": "answer:W1C-COUNTEROFFER:control:final", "status": "complete", "attempt": 1, "latency_ms": 64868.85, "metrics": {"latency_ms": 64865.042}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/answer__W1C-COUNTEROFFER__control__final/attempt-1"}

{"key": "answer:W1C-COUNTEROFFER:treatment:final", "status": "complete", "attempt": 1, "latency_ms": 73091.39, "metrics": {"latency_ms": 73088.81}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/answer__W1C-COUNTEROFFER__treatment__final/attempt-1"}

{"key": "judge:W1C-COUNTEROFFER", "status": "complete", "attempt": 1, "latency_ms": 83150.26, "metrics": {"latency_ms": 83147.813}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/judge__W1C-COUNTEROFFER/attempt-1"}

{"key": "graph:W1C-ACCOUNT:v1:build", "status": "complete", "attempt": 1, "latency_ms": 363947.17, "metrics": {"latency_ms": 363939.938}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v1__build/attempt-1"}

{"key": "graph:W1C-ACCOUNT:v1:audit", "status": "complete", "attempt": 1, "latency_ms": 305446.69, "metrics": {"latency_ms": 305442.727}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v1__audit/attempt-1"}

{"stage": "audit_report", "question": "W1C-ACCOUNT", "version": 1, "nodes": 36, "edges": 36, "supported_nodes": 34, "revise_nodes": 2, "reject_nodes": 0, "supported_edges": 35, "revise_edges": 1, "reject_edges": 0, "required_additions": ["e_rb_refusal_increase_activates_notice", "e_rb_increase_qualifies_transaction_exception"], "changed_ids": [], "supported_preserved": true, "defect_set_decreased": true, "disposition": "revise", "next_corrections": ["N018", "N022", "E036"]}

{"key": "graph:W1C-ACCOUNT:v2:build", "status": "complete", "attempt": 1, "latency_ms": 297569.52, "metrics": {"latency_ms": 297566.012}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v2__build/attempt-1"}

{"key": "graph:W1C-ACCOUNT:v2:audit", "status": "complete", "attempt": 1, "latency_ms": 271926.46, "metrics": {"latency_ms": 271921.503}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v2__audit/attempt-1"}

{"stage": "audit_report", "question": "W1C-ACCOUNT", "version": 2, "nodes": 36, "edges": 38, "supported_nodes": 36, "revise_nodes": 0, "reject_nodes": 0, "supported_edges": 37, "revise_edges": 1, "reject_edges": 0, "required_additions": [], "changed_ids": ["n_fcra_adverse_definition_incorporated", "n_fcra_credit_score_disclosure", "e_regv_exception_crossref_fcra", "e_rb_refusal_increase_activates_notice", "e_rb_increase_qualifies_transaction_exception"], "supported_preserved": true, "defect_set_decreased": true, "disposition": "revise", "next_corrections": ["F-E036"]}

{"key": "graph:W1C-ACCOUNT:v3:build", "status": "error", "error": "RuntimeError: provider call failed: ProviderError: chatgpt_codex/gpt-5.6-sol: Codex App Server failed after turn start; not retried: turn 01a035fd-5780-7c60-9b59-f0781c0b31c0 timed out after 600 seconds", "attempt": 1}

{"key": "graph:W1C-ACCOUNT:v3:build", "status": "complete", "attempt": 2, "latency_ms": 286184.68, "metrics": {"latency_ms": 286176.157}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v3__build/attempt-2"}

{"key": "graph:W1C-ACCOUNT:v3:audit", "status": "complete", "attempt": 1, "latency_ms": 278266.63, "metrics": {"latency_ms": 278262.44}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v3__audit/attempt-1"}

{"stage": "audit_report", "question": "W1C-ACCOUNT", "version": 3, "nodes": 36, "edges": 38, "supported_nodes": 35, "revise_nodes": 1, "reject_nodes": 0, "supported_edges": 36, "revise_edges": 2, "reject_edges": 0, "required_additions": [], "changed_ids": ["e_regv_exception_crossref_fcra"], "supported_preserved": true, "defect_set_decreased": false, "disposition": "revise", "next_corrections": ["N029", "E001", "E036"]}

{"key": "graph:W1C-ACCOUNT:v4:build", "status": "complete", "attempt": 2, "latency_ms": 290196.18, "metrics": {"latency_ms": 290149.69}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v4__build/attempt-2"}

{"key": "graph:W1C-ACCOUNT:v4:audit", "status": "complete", "attempt": 1, "latency_ms": 217842.28, "metrics": {"latency_ms": 217839.967}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v4__audit/attempt-1"}

{"key": "graph:W1C-ACCOUNT:v4:audit", "status": "complete", "attempt": 2, "latency_ms": 309530.89, "metrics": {"latency_ms": 309487.949}, "diagnostics": [], "artifact_dir": "experiments/w1c-oracle-source-graph-v3/run-v3/graph__W1C-ACCOUNT__v4__audit/attempt-2"}

{"stage": "audit_report", "question": "W1C-ACCOUNT", "version": 4, "nodes": 36, "edges": 38, "supported_nodes": 33, "revise_nodes": 3, "reject_nodes": 0, "supported_edges": 37, "revise_edges": 1, "reject_edges": 0, "required_additions": [], "changed_ids": [], "supported_preserved": true, "defect_set_decreased": true, "disposition": "revise", "next_corrections": ["N020", "N022", "N033", "E032"]}
