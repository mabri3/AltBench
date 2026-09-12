# Role and goal

Work in `/Users/bharris/Documents/ChatGPT/AltBench`.

Fix the W1C Oracle source-graph experiment in a new Version 2 and run the
corrected bounded experiment. Version 1 failed because its three nominal graph
versions were independent resamples from identical builder messages. The
runner never passed the preceding graph or audit findings to the next build.
Version 2 must implement a real audit-driven repair loop, use graph-closed
authority packets, and enforce a strict graph schema before any paid model
call.

You are authorized to design, scaffold, freeze, and run this one corrected
experiment after all no-call gates pass. Do not request another confirmation
after a successful preflight. Do not change application code, repository-wide
prompts, or completed experiment artifacts. Do not commit, push, deploy, or
contact an outside reviewer.

## Resume protocol

Use `/Users/bharris/Documents/ChatGPT/AltBench/w1c-oracle-source-graph-v2.handoff-progress.md`.

- Before starting, read the progress file. Begin at the first pending step.
- After each step, run its verification and immediately mark only that step
  done.
- If a verification fails, write the failure on that step and follow the
  blocker policy below.
- If a completed step no longer passes its verification, stop and report it.
- Do not redo a completed step or batch progress updates at the end.

## Required repository process

Read these files before planning or editing:

- `AGENTS.md`
- `current.md`
- `contextmap.md`
- relevant entries in `decisions.md`
- `experiments/experiment_methodolgies.md`
- `.agents/skills/run-altbench-experiment/SKILL.md` and its required references
- `.agents/skills/build-legal-aids/SKILL.md` and its required references

Treat this as a corrected new experiment, not a repair of frozen history.
Create:

`experiments/w1c-oracle-source-graph-v2/`

Use the standard AltBench experiment scaffold. Preserve
`experiments/w1c-oracle-source-graph-v1/` byte-for-byte.

## Verified Version 1 defect

Read:

- `experiments/w1c-oracle-source-graph-v1/results-v1.md`
- `experiments/w1c-oracle-source-graph-v1/manual-review-v1.md`
- `experiments/w1c-oracle-source-graph-v1/run-log-v1.md`
- `experiments/w1c-oracle-source-graph-v1/run_experiment_v1.py`
- all nine graph and audit artifacts under its `run-v1/` directory

The relevant Version 1 code is:

```python
def graph_build(qid, version=1):
    payload = {
        "source_hierarchy": hierarchy(qid),
        "oracle_authority": authority(qid),
        "graph_schema": graph_schema(),
    }
```

The function does not accept or include a previous graph or audit. The outer
loop changes only the call key. For each question, the Version 1, 2, and 3
builder messages have identical SHA-256 hashes.

Record this exact failure in the Version 2 origin and in a no-call regression
fixture. Do not use a Version 1 graph as a candidate graph. Version 1 graphs and
audits may be used only as diagnostic fixtures.

## Experiment decision

Test whether a source-only graph can pass exact source audit after a true
repair loop and, only then, whether the graph-plus-applicability-ledger path
improves Luna Medium answers over a matched source-grounded Sol High analysis.

Use exactly:

- `W1C-DENIAL`
- `W1C-COUNTEROFFER`
- `W1C-ACCOUNT`

Use the same frozen questions, facts, evaluator controls, models, efforts,
answer schema, blind label balance, and quality weights as Version 1 unless a
change below expressly replaces a defective Version 1 component.

Do not pool Version 1 and Version 2.

## Step 1 — Record the failure before changing anything

Run read-only checks that recompute the three builder-message hashes for each
question and show that each question's hashes are identical across nominal
versions. Record the command and output in the Version 2 origin or preflight
record.

Also record that `graph_build()` did not receive prior graph or audit data.

Verification: the record must name all three questions and show one repeated
hash per question. This is the fail-before evidence for the repair-loop fix.

## Step 2 — Create the Version 2 scaffold

Initialize a new standard experiment directory. Complete the origin and draft
protocol before implementation. State the primary hypothesis and these rival
causes separately:

- Oracle source excerpts are not structurally closed for graph construction.
- The graph schema permits unstable output shapes.
- The edge vocabulary cannot represent common statutory structures.
- Sol High cannot reliably repair even when given exact audit findings.
- The all-supported audit gate is too brittle despite substantively adequate
  graphs.

The last rival does not authorize weakening the gate. It is an interpretation
question only.

Verification: the new folder contains the standard origin, protocol,
source-coverage, freeze, run-log, analysis, manual-review, and results roles.

## Step 3 — Create graph-closed authority packets

Start from the exact reviewed Oracle files:

- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-DENIAL.md`
- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-COUNTEROFFER.md`
- `experiments/fcra-wave-1c-combined-vall-v3/packets/oracle/W1C-ACCOUNT.md`

Also read:

- `experiments/fcra-wave-1c-isolated-paths-v1/path-config-v1.json`
- `experiments/fcra-wave-1c-isolated-paths-v1/source-coverage-v1.md`
- `experiments/fcra-wave-1c-isolated-paths-v1/validation/legal-review-v2.md`
- the clean official sources named by the Oracle locators

Build a new experiment-local graph-authority packet for each question. These
are new derived source-selection artifacts. Do not edit the old Oracle files.

For each packet:

1. Keep only authority material to the question's scored legal paths and
   product controls.
2. Remove unrelated units. In particular, do not retain A26 in denial or
   counteroffer merely because it was present in a combined packet. Retain a
   permissible-purpose unit only where the question or scored control needs it.
3. When a child paragraph depends on a statutory or regulatory chapeau, add
   the exact chapeau.
4. When an exception is retained, include the exact underlying duty it
   modifies.
5. When a cross-reference changes the answer, follow it far enough to state
   the controlling condition or limit.
6. Preserve exact text. Do not paraphrase inside source artifacts.
7. Record source file, citation, locator, raw and clean hashes, and the reason
   each unit is included.

Create a public disposition table mapping every retained unit to a named legal
path and every removed unit to `not material to this frozen question`.

Run an isolated source-selection audit before graph calls. The reviewer must
check structural closure, not only phrase presence. Stop if any retained
fragment lacks a required parent, underlying rule, exception, or limiting
cross-reference.

Verification: each graph-authority packet has a passing structural-closure
audit and exact-text hash check. This verification must occur before freeze.

## Step 4 — Enforce a strict graph contract

Replace Version 1's permissive schema. Do not use unrestricted node or edge
objects.

Every node must require exactly:

- `id`
- `node_type`
- `actor`
- `trigger_conditions`
- `regulated_action`
- `object`
- `legal_result`
- `timing`
- `delivery_form`
- `required_content`
- `exceptions`
- `authority_anchors`
- `support_type`

Use `additionalProperties: false`. Use one stable field name throughout.
`authority_anchors` must be an array so a node can cite both a chapeau and a
child paragraph. Each anchor must require citation, source locator, and exact
quotation.

Use these node types:

- `definition`
- `trigger`
- `duty`
- `timing`
- `content_group`
- `content_item`
- `alternative_group`
- `exception`
- `scope`

Every edge must require exactly:

- `id`
- `edge_type`
- `from_node_id`
- `to_node_id`
- `authority_anchors`
- `justification`
- `support_type`

Use `additionalProperties: false` and an enum for edge types. Use:

- `ACTIVATES`: common trigger or chapeau to duty
- `HAS_COMPONENT`: composite duty or content group to component
- `ALTERNATIVE_TO`: one legally alternative path to the other
- `DEFINES`: definition to the rule using the defined term
- `QUALIFIES`: qualifier to the rule it limits
- `EXCEPTION_TO`: exception to the exact duty it modifies
- `CROSS_REFERENCES`: referencing node to referenced node
- `INDEPENDENT_OF`: lower stable node ID to the other independent rule

Do not use Version 1's `REQUIRES` relation between parallel statutory duties.
Parallel duties must share an `ACTIVATES` parent. Alternatives must not be
modeled as two mandatory components.

Add schema checks for unique IDs, valid edge endpoints, enum values, and exact
authority-anchor fields.

Verification:

- a valid small fixture passes;
- a node with a missing key fails;
- a node with an extra key fails;
- an unknown edge type fails;
- an edge to a missing node fails.

## Step 5 — Implement a real repair loop

Use separate functions for initial build and repair, or use this exact logical
contract:

```python
def graph_build(qid, version, previous_graph=None, previous_audit=None):
    if version == 1:
        assert previous_graph is None and previous_audit is None
        # send graph-authority packet and strict schema
    else:
        assert previous_graph is not None and previous_audit is not None
        # send graph-authority packet, strict schema, complete prior graph,
        # and only the prior reviews marked revise or reject
```

For every repair version, instruct Sol High to return the complete graph while:

- preserving every supported node and edge byte-for-byte;
- changing only items marked revise or reject;
- keeping stable IDs;
- removing a rejected item when removal is the stated correction;
- adding an item only when an audit finding expressly requires the missing
  parent, target, alternative group, or component; and
- listing the IDs changed in a separate repair manifest outside the candidate
  graph.

Before auditing a repaired graph, compare it with the previous graph. Stop if
any supported item changed without express audit authorization.

The resolved repair message must contain:

- the prior graph hash;
- the complete prior graph;
- the prior audit hash; and
- every revise or reject finding.

Verification before model calls:

1. Build a Version 1 message from a fixture.
2. Build a Version 2 message from the fixture graph and audit.
3. Prove the message hashes differ.
4. Prove Version 2 contains the prior graph hash and audit finding IDs.
5. Prove a missing prior graph or audit raises an error.

## Step 6 — Test hostile output and the assembled lifecycle

Add focused experiment-local tests. Do not add a general graph framework.

Test:

- malformed builder JSON;
- missing required node field;
- extra node field;
- unknown audit status;
- audit review for a nonexistent ID;
- duplicate node ID;
- invalid edge endpoint;
- repair that silently changes a supported node; and
- initial build → failed audit → repair message → repaired graph diff → second
  audit using fake model outputs.

The assembled fake lifecycle must fail under Version 1 behavior and pass under
Version 2 behavior.

Verification: run the focused tests and preserve their exact output in
preflight. Do not start paid calls if any test fails.

## Step 7 — Freeze and preflight

Freeze exact source packets, prompts, schemas, runner, schedules, models,
efforts, and expected calls only after source closure and lifecycle tests pass.

Use:

- graph builder and repair: `chatgpt / gpt-5.6-sol / high`
- isolated graph auditor: `chatgpt / gpt-5.6-sol / high`
- control analysis: `chatgpt / gpt-5.6-sol / high`
- treatment applicability ledger: `chatgpt / gpt-5.6-sol / high`
- final answer: `chatgpt / gpt-5.6-luna / medium`
- blind judge: `chatgpt / gpt-5.6-sol / medium`

Keep candidate and evaluator materials separate. No question, facts, required
items, guards, answer, score, or expected result may enter graph construction
or audit.

Verification: all hashes reconcile and preflight says source closure, schema,
repair lifecycle, separation, model, schedule, and evaluator gates pass.

## Step 8 — Run the bounded graph loop

For each question, allow one initial build plus at most three actual repairs.
Preserve every graph, audit, diff, message, hash, and attempt.

After every audit, immediately report:

- question ID;
- graph version;
- node and edge counts;
- supported, revise, and reject counts for nodes and edges;
- IDs changed from the prior version;
- whether all prior supported items were preserved;
- audit disposition; and
- exact next corrections.

Do not give graph quality a numeric score.

Stop a question early if:

- two consecutive repairs do not reduce the combined revise/reject set;
- a repair changes an unsupported item without authority;
- a repair changes a supported item; or
- source closure fails.

Only `supported` with every node and edge supported passes.

## Step 9 — Run candidate answers only for passing graphs

Use the same matched contrast as Version 1:

- Control: question and facts + exact graph-authority packet + fresh Sol High
  structured analysis → Luna Medium final.
- Treatment: same inputs + passing graph + fresh Sol High applicability ledger
  → Luna Medium final.

Hold the Luna final prompt, answer schema, source text, question, facts, output
limits, and judge constant. Only the intermediate method differs.

Blind arm identity. After each completed question pair, immediately report:

- legal accuracy;
- material issue coverage;
- practical usefulness and actionability;
- source support and traceability;
- communication quality;
- weighted aggregate;
- required-item and guard states;
- material errors;
- graph-to-ledger adherence;
- intermediate-to-final adherence; and
- calls, tokens, latency, and answer length.

If a graph fails, make no candidate or judge calls for that question. Do not
score no-answer as zero.

## Step 10 — Analyze and document

Use the standard AltBench evidence ladder. Separate:

- verified observations;
- supported causes;
- plausible causes;
- contradicted causes; and
- unknowns.

Do not treat graph audit success as answer-quality success. Do not treat one
passing matter as stability. Do not reuse, promote, or pool Version 1 graphs.

Complete results, analysis, manual review, and run log. Update `current.md`,
`contextmap.md`, and append `decisions.md` only with the completed durable
finding. Do not change application code or production prompts.

## Blocker policy

Continue through safe, reversible uncertainty by reading the named artifacts
and choosing the smallest source-grounded implementation. Stop and report if:

- a required official source or frozen artifact is missing;
- graph-closed selection requires a legal rule not in the reviewed source
  pool;
- instructions conflict materially;
- a no-call verification still fails after focused diagnosis;
- a model or effort is unavailable; or
- proceeding requires an irreversible action or a user decision.

Do not stop for unrelated dirty-worktree changes, warnings, or old failed
experiments. Preserve unrelated user work.

## Do not

- Do not edit Version 1.
- Do not call three independent resamples “repairs.”
- Do not use private evaluator material to select or build graph nodes.
- Do not broaden back to complete statutory sections.
- Do not weaken the all-supported source-audit gate.
- Do not create a generalized GraphRAG service, embeddings, vector database,
  router, plugin, or application feature.
- Do not run generated neighbors in this experiment.
- Do not commit, push, deploy, or contact an outside reviewer.

## End-to-end acceptance

The task is complete only when:

1. the no-call fixture proves Version 1-style messages are identical and the
   Version 2 repair message differs and contains the prior graph and audit;
2. strict-schema hostile-output tests pass;
3. all three graph-authority packets pass structural-closure review;
4. each question either produces a source-audit-supported graph or stops under
   the frozen repair rule;
5. eligible answer pairs are judged and reported by all five dimensions; and
6. the complete experiment record and control-plane files agree.

Work through the steps in order. Run each verification before marking its
progress line done. If a named file or function differs materially from this
prompt, stop and report the difference instead of adapting around it.
