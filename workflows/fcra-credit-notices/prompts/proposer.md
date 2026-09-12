Propose one small reusable procedural change to this exact skill and learner.
Read the same-lane patterns and rejected gate history. Do not request validation or
private-test evidence. Do not add case IDs, expected answers, or question-specific
facts to the skill. Do not change legal rules in an execution adapter.

Return exactly these JSON fields: id (the supplied proposal_id), skill_id,
learner_lane_id, parent_hash, target (one allowed file), old (one unique exact
substring), new (replacement), purpose (provenance of this same change), pattern_ids,
rationale, expected_improvement, regression_risks, source_versions (unchanged).
Use at most 6000 changed characters. Do not change sources, evaluator, several
skills, or runtime calls. If no admissible hypothesis remains, return an empty
change with a rationale; it will be preserved and stop the loop. No tools.
