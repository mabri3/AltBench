---
name: build-legal-aids
description: Build a bounded, lawyer-usable legal-material or evaluator-only package from frozen official sources. Use when AltBench needs clean source text, exact question-specific oracle excerpts, a source-grounded Sol High reference answer, private required items and guards, evaluator source coverage, a rule summary, worked casebook, playbook, or authority and packet indexes for a defined legal issue family. Enforce source limits, artifact separation, substantive review, and independent Opus evaluator-package audit. Do not use it to claim complete coverage of an entire law.
---

# Build Legal Aids

Build materials for a stated issue family, not a complete legal code. Keep
official text, candidate aids, frozen matters, and private evaluator controls
separate.

Do not invent legal rules, citations, or facts. Treat an unsupported
proposition as a missing-source or scope finding. Do not fill a source gap from
memory.

## Required inputs

Require:

- a frozen public question set with stable question IDs, exact facts, and the
  product or legal decision requested;
- a short public build brief naming jurisdiction, user, requested artifacts,
  express constraints, and any approved context-budget change;
- a frozen raw-source pool manifest with provenance and hashes; and
- an empty output directory.

The build brief must select one mode:

- `candidate_aids`: build candidate-visible rules, examples, playbooks, and
  retrieval packets, with optional private evaluator materials; or
- `evaluator_only`: build only the closed sources, private scoring controls,
  Sol High reference answer, source coverage, and external review evidence.

A separate derived-question package may use status
`experimental_coverage_only` under the bounded process below. It is not a
third general build mode and it is never equivalent to `evaluator_ready`.

The question set is the start of the build. The source pool is only a pool. Do
not treat every supplied page, section, or branch as part of the requested
answer. Copy the public inputs without changes to `input/questions.json` and
`input/build-brief.md`. Record both hashes in `candidate/coverage-plan.json`.
Use the bundled question and build-brief templates when the caller has not
already supplied these two frozen input files. Freeze them before source work.

Require a private required-item map when creating oracle excerpts, evaluator
source coverage, or an evaluator-only package. A public-only candidate-aid
build may omit `oracle/` and `private/` when the build brief says so. Never use
private controls to author candidate aids or weaker-model calibration answers.

Before authoring, read both:

- [artifact-contract.md](references/artifact-contract.md) for schemas and file
  boundaries; and
- [reg-b-quality-standard.md](references/reg-b-quality-standard.md) for the
  required reasoning method, examples, and substantive review rubric.

Start authored aids from the templates in `assets/`. Replace every placeholder.
Each rule, example, and playbook module is one small Markdown file. Do not
combine all rules, examples, or modules into one large file.

## Evaluator-only mode

Use this mode to make a question `evaluator_ready` for judge calibration. It
does not build a candidate teaching packet and does not require the question to
be unseen.

A question is evaluator-ready only when:

1. its exact facts and requested task are frozen;
2. the closed official sources support every scored proposition and guard;
3. the correct response type is fixed: direct conclusion, qualified
   conclusion, or one focused clarification with safe interim direction;
4. private required items define correct, partial, incorrect, and not-addressed
   boundaries where reasonable judges could otherwise differ;
5. critical guards identify only material errors supported by the closed
   sources; and
6. the reference answer and evaluator package have passed source-grounded
   review.

`Answerable now` is a question property, not a packet status. A question can be
answerable now before aids exist. An evaluator-only build can also cover a
frozen clarification-detection task, but the evaluator must score the expected
clarification behavior rather than assume the missing fact.

For this mode, do the question-readiness and source-selection work in steps
1-5, then skip candidate rules, casebook, playbook, guide, relations, and
retrieval packets. Create instead:

- `private/required-items.json`;
- `private/critical-guards.json`;
- `private/source-coverage.md`;
- `private/reference-answer.md`;
- `private/evaluator-package.md`; and
- `validation/` records for source, fact, scoring-state, leakage, and external
  review checks.

### Derived-question coverage-only process

Use this process only for generated near-neighbor questions in a bounded
prompt-training or mechanism probe. The original seed question must have a
frozen source package and a recorded independent review. Prefer status
`reviewed_ready`. A protocol may expressly accept an older source-reviewed
seed for a process probe, but it must record the missing Opus or lawyer review
and may not claim production legal validity.

Require the generated question set and its private derivation manifest from
`build-neighbor-question-set`. Freeze the exact changed facts, preserved legal
features, expected same-result or changed-result relationship, split, source
boundary, and generation provenance before candidate calls.

For every derived question:

1. run the readiness gate against the frozen facts;
2. reuse only seed authority that remains material, or record a source gap;
3. create atomic required items, critical guards, source coverage, and a Sol
   High source-grounded reference draft in isolated calls;
4. verify facts, authority IDs, citations, item boundaries, guard support,
   leakage, hashes, and nonempty artifacts; and
5. set status `experimental_coverage_only`.

Do not require a separate manual Opus handoff for every derived question in
this process probe. Do not label a derived question `evaluator_ready`, use it
to calibrate an evaluator, treat its model judgment as legal truth, or count it
as lawyer-reviewed. If a derived question will support promotion, production
use, or a legal-validity claim, create a new version and complete the ordinary
external package review and human legal review first.

The question generator, reference-answer builder, candidate, and judge are
separate roles. Private derivation metadata, reference answers, required
items, and guards may not enter candidate context. A prompt optimizer may use
scored failure categories, but it may not copy question-specific private
content into a candidate prompt.

### Sol High reference answer

After the facts, scored universe, and closed sources are frozen, use exactly
`chatgpt / gpt-5.6-sol / high` to draft one reference answer per question from
[sol-high-reference-answer-template.md](assets/sol-high-reference-answer-template.md).
Give it the question, fixed facts, closed sources, required items, guards, and
source boundary. Do not give it candidate answers, candidate scores, prior
judge outputs, rankings, provider identities, or treatment labels.

Freeze the resolved prompt, model, effort, raw output, usage evidence, and
hashes. The reference answer is a source-grounded draft, not legal truth and
not a candidate calibration answer. Verify every material proposition and
citation before putting it in the evaluator package. Then send the complete
private package through the Opus review process below. A material Sol High or
Opus disagreement remains unresolved until checked against the frozen sources.

## Build sequence

1. Read only the frozen public questions and build brief. For each question,
   record the decision requested, controlling stated facts, facts that could
   change the answer, legal issue hypotheses, and source needs. Do not start
   from a statute table of contents or from every file in the source pool.
2. Run a question-readiness gate before selecting sources. If an unanswered
   fact opens a different source family, notice path, duty, or exception, stop
   and ask one focused clarification. The caller may instead freeze one explicit
   assumption in a new question-set version. Do not build every mutually
   exclusive branch to compensate for a missing fact.
3. Select the smallest source set that can answer those ready questions. Include a
   definition, exception, timing rule, required-content list, or limiting
   cross-reference only when it can change or qualify an answer to a frozen
   question. Record missing controlling sources. Do not add a branch only
   because it is next to a selected branch or present in the source pool.
4. Run `scripts/prepare_clean_sources.py` on the selected source set to verify
   raw hashes and create clean text. Preserve headings, paragraph labels,
   exceptions, cross-references, provenance, retrieval time, version
   information, and both raw and clean hashes.
5. Create a public authority-selection file. Each authority unit must contain
   one material operative rule, definition, exception, procedure branch, or
   tightly coupled required-content list. Split distinct exceptions and
   branches into different units even when they are adjacent in one source
   paragraph. Follow limiting cross-references far enough to capture conditions
   and exceptions needed to state the selected rule. Then run
   `scripts/build_authority_map.py`.
6. Build `candidate/coverage-plan.json` from the questions and selected
   authority. Use schema version 3 and the bundled template. Map every question
   to only the material decisions, controlling facts, source branches, rule
   IDs, example IDs, playbook IDs, and packet IDs needed to answer it. Give
   every selected authority unit a question-linked disposition. Do not create
   examples for an unrelated legal method merely because its text is present.
   Identify each material legal regime and assign every legal decision to an
   independent analysis path. When a question has more than one material
   regime, map every result-changing cross-regime interaction to exact
   authority, an interaction rule, an integrated worked example, an
   integration playbook module, and a small interaction packet. A result under
   one regime may not decide another unless cited authority says so.
7. In `candidate_aids` mode, create `candidate/guide.md`. Then create one file per item under
   `candidate/rules/`, `candidate/casebook/`, and `candidate/playbook/`. Follow
   the Regulation B-level method. Use a matched contrast pair for each fact or
   boundary that can materially change a frozen answer. Keep legal
   requirements, analogy, and product recommendations separate.
8. In `candidate_aids` mode, create `packet-index.json` from the bundled template and create
   `relations.json`. A packet is the smallest
   sufficient set for one question or one independently loadable issue in that
   question. The index must list question IDs, search terms, exact file paths,
   authority units, selection rationale, and actual word count. Load the index
   first. Start with the smallest sufficient named packet and add other named
   packets when the question needs them. The packet budget applies to each
   retrieval packet. It does not cap the repository or all material needed for
   one question. If every indexed file is material, load every file and record
   why. Do not add embeddings, a vector database, or a retrieval service.
   For a multi-regime question, keep each analysis-path packet independently
   loadable. Put only the authority and aids needed to reconcile verified path
   outputs in the interaction packet. Do not reproduce every full path there.
   Make each analysis packet authority-closed: allowlist its authority-unit
   and aid IDs, and exclude substantive teaching from every other regime. A
   possible issue owned by another regime becomes only a typed handoff label.
9. If oracle text is requested, create a private line-selection file after the
   matters and required-item universe are frozen. Run
   `scripts/build_oracle_sources.py`. Oracle text must be exact clean-source
   excerpts and must contain no answer or paraphrased law.
10. When evaluator coverage is requested, create `source-coverage.md` as
   evaluator-only material. Map every scored proposition and guard to
   candidate-visible clean or oracle authority.
11. In `candidate_aids` mode, run `scripts/validate_legal_aids.py --profile complete` when oracle and
   evaluator controls are in scope. Use `--profile public` only for a scope
   that expressly omits them. Treat its result as structural and
   provenance validation only. It cannot certify legal completeness,
   contradiction absence, or substantive accuracy. Then run
   `scripts/validate_authored_aids.py`. Do not continue while either validator
   reports an error. In `evaluator_only` mode, do not fabricate omitted
   candidate artifacts merely to satisfy those profiles; run focused source,
   control-index, state-vocabulary, reference-answer, and leakage checks.
12. For `candidate_aids`, give an independent reviewer the public question set, build brief, clean
    sources, authority
    map, candidate aids, and the rubric in `reg-b-quality-standard.md`. Require
    the reviewer to make a fresh question-to-issue map before
    reading the candidate coverage plan. Require concrete findings with
    artifact and authority locations. The reviewer must fail a compound
    authority unit, a silent source-branch omission, a false scope exclusion,
    or an unfollowed limiting cross-reference. Open private
    coverage only after the reviewer records an independent issue inventory.
    Correct every automatic failure and repeat focused review. Store the final
   review from `assets/authored-aids-review-template.md` under `validation/`.
   For `evaluator_only`, use the external evaluator-package review below.

## External evaluator-package review

Keep this review separate from candidate-aid review. Use it when a private
evaluator package, required-item map, guard set, or reference answer needs an
independent model-family audit before freeze.

The original seed package uses this review. The bounded derived-question
coverage-only process above is the only exception. That exception changes the
claim and status, not the source, fact, leakage, or provenance checks.

### Prepare the handoff

Run from the repository root:

```bash
uv run python .agents/skills/build-legal-aids/scripts/external_review.py prepare \
  --questions <questions.json> \
  --packages-dir <draft-evaluator-packages> \
  --source <resolved-sources.json> \
  --coverage <source-coverage.md> \
  --output-dir <new-review-handoff-dir>
```

The output directory must be new or empty. Give the operator the generated
`opus-review-prompt.md` and the exact files listed in
`review-input-manifest.json`. Stop with status `awaiting_external_review`.
Do not call an external reviewer automatically.

Do not include candidate answers, scores, rankings, model identities, run
results, or treatment labels. The reviewer audits the question, facts, closed
sources, evaluator key, item boundaries, guards, and internal consistency.

### Record the returned review

When the operator returns the complete response, run:

```bash
uv run python .agents/skills/build-legal-aids/scripts/external_review.py record \
  --handoff-dir <review-handoff-dir> \
  --response <returned-review.txt> \
  --output-dir <new-review-receipt-dir>
```

The script verifies that every reviewed input still matches its recorded hash,
preserves the response byte for byte, and creates an unresolved disposition
record. Review every finding against the frozen facts and sources. Set each
finding to `accepted`, `modified`, `rejected`, or `source_gap`, with exact
authority and package locations. Never accept a proposed edit only because the
reviewer is stronger or different.

Create corrected evaluator packages in a new versioned directory. Never edit a
frozen predecessor. Re-run source coverage, package-index, source-ID, fact,
state-vocabulary, and leakage checks. Leave the package unready while any
material finding or source gap is unresolved.

Use `assets/external-review-disposition-template.json` when the returned text
contains no machine-detectable finding IDs. The operator's raw response and the
final disposition are both durable review evidence.

## Artifact boundaries

- `clean/`: complete normalized text for the bounded selected sections.
- `oracle/`: exact question-specific excerpts copied from `clean/`.
- `candidate/`: guide, question-led coverage plan, authority map, small rule,
  casebook, and playbook files, packet index, and relations. No private
  checklist or evaluator focus.
- `input/`: the exact frozen public questions and build brief.
- `private/`: frozen matters, oracle selections, source coverage, and review.
- `validation/`: machine checks and human review status.

## Multi-regime boundary

When one question materially implicates two or more legal regimes, produce
configuration-ready isolated paths. Each path owns one legal decision,
receives the same frozen facts, and maps to its smallest sufficient packet.
Cross-references may add narrow authority from another regime when needed;
isolation is by decision, not by statute label.

Also produce a small interaction path that states where verified regime
results diverge, condition, replace, or supplement one another. Require final
assembly to preserve every verified path and identify a conflict rather than
silently choose between inconsistent blocks. Do not solve this by adding
reciprocal reminders throughout every rule or loading each complete regime.

Before prose assembly, require each verified path to supply the same internal
fields: `trigger`, `result`, `timing`, `content`, `exceptions`, `controls`,
`unresolved_facts`, `authority_ids`, and `handoffs`. Keep this preservation
record inside the workflow. The final user-facing answer must be ordinary prose
unless the user asks for structured data.

Give integration and final audit the frozen fact list, verified path records,
and exact citation and authority-ID allowlists. Remove or flag every new fact,
citation, or legal proposition outside those inputs, and report every verified
field omitted from the prose. A prompt-only audit is an experimental check,
not a mechanical guarantee.

The `public` validation profile proves only official-source and candidate-aid
structure. Authored-aid lint proves required reasoning surfaces and planned
coverage exist. Neither proves legal quality. Only the independent source-
grounded review can pass the substantive rubric, and that review is still not
legal advice.

Do not require two valid skill runs to use identical prose. Compare source
support, required-branch coverage, artifact separation, schema, and material
legal findings. Byte identity is required only for mechanical clean extraction
and oracle assembly from identical frozen inputs.

## Forward test

Give a fresh agent only this skill, frozen public questions and build brief,
the raw-source pool, and an empty output directory. Do not expose prior
generated aids or private expected answers. Require both validators. Confirm
that unrelated source-pool branches were not turned into aids and that each
indexed packet fits its packet budget. Confirm that the index starts with the
smallest sufficient selection and can expand to additional packets when the
question needs them. Compare substance with the Regulation B-level rubric,
not total repository length. Review against a separately held private coverage
map only after the independent public review is recorded.
