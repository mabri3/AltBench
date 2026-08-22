# Legal-Aids Artifact Contract

## Data classes

Keep these classes in separate directories:

1. Official source material: raw snapshots, clean text, and provenance.
2. Candidate aids: coverage plan, authority map, rules, casebook, playbook,
   packet index, and relations.
3. Experiment controls: held-out matters, required items, guards, and oracle
   selections.
4. Validation: mechanical checks and human legal review.

## Question-first boundary

Store the exact public question set at `input/questions.json` and the exact
public build brief at `input/build-brief.md`. The question set requires stable
IDs, exact question text, stated facts, and the decision requested. Hash both
files in the coverage plan.

The questions define the work. A raw-source manifest may be broader than the
questions. Source-pool presence does not make a rule, exception, example, or
procedure part of the candidate package. Select a source branch only when it
supports, limits, or can change an answer to a frozen question.

Before source selection, each question must pass a readiness gate. Resolve any
missing fact that would select a different legal source family, notice path,
duty, or exception. Ask one focused clarification or freeze an explicit
assumption in a new question-set version. The candidate builder may not cover
every mutually exclusive path as a substitute for a ready question.

## Clean text

Create one UTF-8 file per selected official source unit. Remove web chrome and
markup. Preserve legal wording, headings, paragraph identifiers, order,
exceptions, cross-references, model-form text, and version information.

## Oracle text

Create one directory per frozen matter. Each excerpt file must equal an exact
line range from one clean file. Put source ID, line range, clean hash, and
required-item IDs in the oracle index, not in the excerpt text. Oracle text is
authority, not an answer key.

## Authority map

Use JSON with `schema_version` and `units`. Each unit requires:

- `id`, `citation`, `issue`, and `source_id`;
- inclusive `start_line` and `end_line` in clean text;
- `quote`, copied exactly from that range; and
- `kind`: `definition`, `rule`, `exception`, `procedure`, `example`, or
  `model_form`.

An authority unit is atomic. It contains one material operative proposition or
one tightly coupled required-content list. Separate definitions, triggers,
exceptions, and procedure branches into different units. Do not place two
independently applicable exceptions in one unit merely because they are next
to each other in the source.

## Coverage plan

Use `candidate/coverage-plan.json` with `schema_version: 3`. Start from the
bundled JSON template. It requires:

- hashes for `input/questions.json` and `input/build-brief.md`;
- fixed context budgets;
- one coverage record for every frozen public question;
- only the source branches material to those questions;
- one question-linked disposition for every selected authority unit; and
- stable rule, example, module, and packet IDs.

The plan also requires a top-level list of material legal regimes. Each
question record requires `legal_regime_ids`, `analysis_paths`, and
`cross_regime_interactions`. An analysis path owns one bounded legal decision
and maps it to one regime, rule IDs, and packet IDs. A question with more than
one regime requires at least two independent paths and at least one
cross-regime interaction. Each interaction maps the participating path IDs,
the legal relationship, exact authority units, rule IDs, integrated example
IDs, integration playbook IDs, and interaction packet IDs.

Do not use the first path's result as an input to another analysis path. All
paths start from the same frozen facts. Only the later integration step may see
verified path outputs. If a path needs a limiting cross-reference from another
regime, include that narrow authority in the path packet and record why.

Each analysis path requires an `authority_allowlist`, an `aid_allowlist`, and
typed `handoff_labels`. Its packet contains only those allowlisted items. Do
not include substantive rules, examples, or playbook text owned by a different
regime. Permit a foreign limiting cross-reference only when the plan names the
exact unit and explains why the path cannot state its result without it.

Each question record requires its exact question ID, material decisions,
controlling facts, facts that resolve alternative legal paths, no remaining
path-changing unknown, rule IDs, a matched example pair
for each material boundary, playbook module IDs, and packet IDs. The question
IDs in the plan must exactly equal the IDs in `input/questions.json`.

Each source-branch record requires `id`, `question_ids`, `citation`, `branch`,
`materiality`, and `disposition`. Use:

- `covered` with authority-unit and rule IDs;
- `missing_source` with the missing authority and exact escalation action; or
- `excluded` with a reason tied to the question or public build brief.

Do not inventory a branch only because it is in the source pool. Every selected
authority unit must appear in exactly one covered disposition and must map to
one or more frozen question IDs and rule IDs.

## Candidate guide

Use `candidate/guide.md` and the bundled template. Keep it short. It names the
question set, explains index-first loading, gives the source-limit gate, and
states the final-answer assembly order. It is not a second rule summary.

## Rule files

Create one file per rule at `candidate/rules/R*.md`. Use the bundled template.
Give each rule a stable ID and question IDs. Include `Applicability`, `Rule`,
`Branches and exceptions`, `Required action or content`, `Uncertainty and
source boundary`, and `Authority units`. Do not turn product advice into a
legal duty.

## Casebook

Create one file per example at `candidate/casebook/C*.md`. Use the bundled
template. Use synthetic examples unless the source itself supplies a
regulatory example. Give each entry a stable `C*` ID and label it
`regulatory_example`, `source_derived_example`, or `synthetic`. Include
`Question`, `Partner answer`, `Controlling facts`, `Why`, `Analogous when`,
`Not analogous when`, `Assumptions and source limits`, `Authority units`, and
a review date. Use at least two analogous and two distinguishing facts. Never
copy a held-out matter or answer.

## Playbook

Create one file per module at `candidate/playbook/P*.md`. Use the bundled
template and stable `P*` IDs. Each module requires `Objective`, `Facts to
confirm`, `Decision process`, `Source check`, `Output check`, and `Escalate
when`. Keep the global source-limit gate and final-answer assembly in
`candidate/guide.md`. Keep declarative law in rule files. Label product and
lawyer-review steps as recommendations.

## Packet index and relations

Each packet needs a stable ID, question IDs, legal-regime IDs, a packet role
of `analysis` or `interaction`, issue labels, search terms, a
selection rationale, short scope and exclusions, authority unit IDs, exact
rule/example/module file paths, and its computed word count. `guide.md` plus
the packet's files and authority quotes must stay within the packet budget.
The index is the only selection mechanism in this skill. Load it first and
then start with the smallest sufficient packet named for the current question
or issue. Add other named packets when the question needs them. Relations may
use `defines`, `exception_to`, `implements`, `example_of`, and `procedure_for`.

Default hard limits are:

- rule file: 450 words;
- example file: 500 words;
- playbook module: 350 words;
- guide: 700 words; and
- one packet, including guide and authority quotes: 4,000 words.

These are file and retrieval-packet controls, not quality scores or repository
size limits. The packet index must state each packet count. Start with the
smallest sufficient packet. Load more indexed packets when the question needs
them. If every indexed file is material, the answering system may load every
file. Record why the wider load was necessary. Do not force a needed legal
issue out of the package merely to keep the repository or complete question
under one packet limit.

An interaction packet must be smaller than the complete combined load. It
contains only the authority and aids needed to reconcile verified analysis
paths. It must not duplicate every path packet.

Integration uses an internal preservation record with stable fields:
`trigger`, `result`, `timing`, `content`, `exceptions`, `controls`,
`unresolved_facts`, `authority_ids`, and `handoffs`. This is workflow state,
not the default user-facing format. Final assembly converts it to normal prose.

The final audit receives the frozen facts and exact authority/citation
allowlists. It identifies every new fact, citation, or unsupported proposition
and every verified field lost during prose assembly. Prompt review is an
experimental control, not deterministic proof of absence.

## Validation boundary

`validate_legal_aids.py` may prove hashes, exact copies, known IDs, required
files, and directory separation. `validate_authored_aids.py` may prove question
hashes, readiness fields, question-to-aid mappings, indexed file paths, file
and packet context budgets, IDs, contrasts, required reasoning surfaces, and
minimum substantive structure.
Only a source-grounded human or independent legal review using
`reg-b-quality-standard.md` may conclude that question coverage is sufficient,
a proposition is faithful, an example supports transfer, or two propositions
do not conflict.
