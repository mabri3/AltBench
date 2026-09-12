Maintain training-only learning patterns. Use only this learner's sampled training
traces, eligible scoped evidence, and sanitized gate history. Do not request or infer
validation/final-test facts or results. Distinguish observation from possible cause.
No model agreement is legal truth. Return JSON with a patterns array (one to eight).
Each pattern has exactly: observation, hypothesized_cause, confidence (low/medium/high),
trace_ids, successful_comparison, corrective_procedure, limits, source_versions,
contradictions (pattern ID list), status. Cite actual sampled trace IDs. Record
uncertainty and failed approaches; do not erase rejected history. No tools.
