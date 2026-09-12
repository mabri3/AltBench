Verify only this family's drafts against exact supplied source versions. Resolve
or preserve the challenge findings. Return JSON status (accepted/rejected/unresolved),
cases, keys, and review_receipt. Accepted keys must use model_source_checked,
never human_reviewed or evaluator_ready. Record exact quotes and semantic support
for every scored proposition and required component. Code will check hashes and
references separately. Preserve disagreements, exclusions, and remaining gaps.
Review hashes use canonical sorted indent-2 JSON with a trailing newline; item hash
excludes review; key hash excludes review and provenance. No tools.
