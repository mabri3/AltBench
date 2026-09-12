---
name: build-neighbor-question-set
description: Generate and freeze a small source-bounded set of legal near-neighbor questions from one reviewed seed evaluator package for an AltBench prompt-training process probe. Use when an experiment needs training variants, changed-result negative controls, and held-out variants that preserve a named reasoning pattern. Do not treat generated questions or model reference answers as lawyer-reviewed legal truth.
---

# Build a Neighbor Question Set

Build the smallest question family that can show whether a candidate prompt
learned a reasoning pattern instead of one answer. Use `build-legal-aids` for
source coverage and evaluator materials and `prompt-training-loop` for adaptive
prompt testing.

## Required inputs

Require:

- one frozen seed question and its source package;
- the seed required items, guards, source coverage, and review status;
- a one-sentence reasoning-pattern hypothesis;
- a question-generator provider, model, and effort; and
- an empty versioned output directory.

Prior prompt history is not an input to this skill. Prompt history belongs to
the later training loop and is optional there.

Prefer a seed with status `reviewed_ready`. A protocol may use a historically
source-reviewed seed for a bounded process probe only when it records every
missing Opus or lawyer-review step and forbids a production legal-validity
claim.

## Generate a minimum family

Default to five derived questions unless the protocol freezes another small
count:

- two training neighbors that preserve the controlling reasoning pattern;
- one negative control that changes one controlling fact and changes a legal
  branch or required result; and
- two held-out neighbors that are not used during adaptive prompt changes.

Change material facts, roles, timing, causal use, or legal interaction. A noun,
number, company, or formatting substitution is not a near-neighbor test.

For each derived question, record privately:

- the seed ID;
- exact preserved features;
- exact changed facts;
- `same_result`, `changed_result`, or `boundary_shift` relationship;
- expected authority-unit IDs;
- split: `train`, `negative_control`, or `holdout`;
- generator identity and prompt/output hashes; and
- review status `experimental_coverage_only`.

The public question file contains only the question, facts, assumptions,
decision requested, and question ID. It must not contain the derivation,
expected result, answer, items, guards, or split.

## Keep roles separate

The question generator proposes questions. It does not establish legal truth.
After generation, apply the `build-legal-aids` derived-question coverage-only
process. Use isolated Sol High calls to draft question-specific reference
answers and scoring controls from the frozen sources. Do not expose private
outputs to the candidate.

Only the original seed receives the ordinary manual Opus package review in
this process probe. Derived questions remain experimental even after source,
fact, structure, leakage, and hash checks pass. They may not enter evaluator
calibration, production claims, or lawyer-reviewed corpora without a new
version and full review.

## Freeze before candidate calls

Create:

- `input/questions.json` for public questions;
- `private/derivation-manifest.json` for relationships and splits;
- one source-coverage, item, guard, reference-answer, and evaluator-package
  record per derived question through `build-legal-aids`;
- `validation/neighbor-set-check.json`; and
- a freeze manifest with every file hash and model identity.

Run:

```bash
uv run python .agents/skills/build-neighbor-question-set/scripts/validate_neighbor_set.py \
  --questions <input/questions.json> \
  --derivations <private/derivation-manifest.json>
```

Stop before candidate calls if IDs differ, a split is absent, a derived
question has no material fact change, authority IDs do not resolve, private
metadata leaked into the public questions, or any question is not answerable
under the frozen source boundary.

## Handoff to prompt training

Give `prompt-training-loop`:

- the frozen family package directory;
- optional prior prompt history;
- one or more base prompt files;
- the candidate graph/compiler provider, model, and effort;
- the separate grading provider, model, and effort; and
- a structured stop rule.

The default stop rule is every scheduled adaptive question at legal accuracy
`>= 95`, with at most 100 completed iterations. A protocol may choose another
measure or add frozen constraints. Run held-out questions only after the
adaptive prompt freezes. A held-out failure is a generalization result, not
permission to continue the same loop.
