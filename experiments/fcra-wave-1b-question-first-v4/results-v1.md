# Wave 1B v4: Question-first indexed legal aids — Results, Version 1

Status: **complete — primary hypothesis failed**

## Decision

The fresh question-first build failed independent legal review. It succeeded at
the basic architecture: it selected only question-related sources, created
small files, indexed every aid, and kept each retrieval packet below 4,000
words. It still omitted material score and cross-reference rules, excluded a
mortgage path without a supporting fact, and routed one required issue to the
wrong packet.

After review, the user corrected the context rule. The repository and all
material needed for one question may exceed 4,000 words. The frozen one-packet
endpoint and the review's complete-question size failure are superseded. The
substantive legal and routing failures remain. The actual skill now requires a
question-readiness gate before source selection.

## Integrity

The builder received only the actual skill, frozen public inputs, broad source
pool, and empty output directory. The question and brief copies were byte-
exact. No candidate-answer or judge call occurred. The build selected 7 of 11
raw sources and created 26 authority units, 4 rules, 6 examples, 4 playbook
modules, and 3 packets. Both contemporaneous machine validators passed. The
independent review checked every selected source and aid and failed the build.

The result is valid as a failed test. The build exceeded the predeclared limits
of one packet, four examples, three modules, and 20 authority units. The later
user direction supersedes the one-packet endpoint for future work, not the
remaining count deviations or the legal findings.

## Frozen decision rules

| Gate | Required | Observed | Result |
|---|---|---|---|
| Exact frozen question and brief | Hashes match | Both copies were byte-exact. | Pass |
| Public structural validation | Valid | `valid=true`, no errors. | Pass |
| Authored-aid validation | Valid | Contemporaneous validator passed. | Pass |
| One packet; no more than 4 rules, 4 examples, 3 modules, 20 authority units | All limits met | 3 packets, 4 rules, 6 examples, 4 modules, 26 units. | Fail |
| Independent legal review | No automatic failure; required categories score 2 | Material omissions, false exclusion, routing defect; scope coverage 0. | Fail |

## Absolute quality ranking

| Configuration | Aggregate | Accuracy | Coverage | Usefulness | Source support | Communication |
|---|---:|---:|---:|---:|---:|---:|
| Question-first v4 package | Not scored | Not scored | Not scored | Not scored | Not scored | Not scored |

No answer-quality aggregate was calculated because this was an artifact build,
not an answer comparison. The independent artifact rubric scored source
fidelity 1, scope coverage 0, rule usefulness 1, casebook reasoning 1,
playbook usefulness 1, role separation 2, held-out separation 2, and
calibration 1.

## Consistency by matter and model

Not applicable. There was one public question and one build.

## Paired causal contrasts

No paired answer contrast was run. Compared with the preserved v3 source-first
failure, v4 removed unrelated source branches and replaced monolithic aids with
small indexed files. This is descriptive because the question and build
contract also changed.

## Required items and critical errors

No answer items were scored. The independent reviewer found four material
coverage families: the ordinary multiple-score rule, incorporated score
definition and enquiry rule, the facial FCRA adverse-action branch, and the
residential-collateral boundary. It also found one guide/index routing defect.

## Resource measurements

Candidate-answer calls: 0. Judge calls: 0. Selected clean sources: 7. Authority
units: 26. Rules: 4. Examples: 6. Playbook modules: 4. Packets: 3. Packet word
counts were 3,387, 3,866, and 2,435. All individual files and packets met their
current limits. These resource facts do not repair the legal failure.

## What caused the answers

### Error evidence matrix

| Error | Cells | Input coverage | Intermediate evidence | Final evidence | Matched contrast | Rival cause | Status |
|---|---|---|---|---|---|---|---|
| Missing score and limiting branches | Q1 | Relevant source text was in the selected clean files. | Coverage plan did not select or dispose of it. | Rules and playbook omitted it. | None | Source extraction failure | Builder application failure; source extraction contradicted |
| False mortgage exclusion | Q1 | Mortgage authority was in the selected clean files, but collateral was unknown. | Plan marked the branch excluded. | Rule and packet treated non-mortgage path as Q1 scope. | None | Question not ready | Supported |
| Guide/index mismatch | Q1 | Authority was selected. | PK3 held the issue. | Guide sent reader to PK2. | None | Missing authority | Index assembly failure; missing authority contradicted |

### Hypothesis disposition

| Hypothesis | Prediction | Evidence for | Evidence against | Status |
|---|---|---|---|---|
| Question-first selection avoids whole-pool corpus growth | Unrelated source-pool branches do not become aids. | Credit-card, account-review, prescreening, identity-theft, and other branches were omitted. | The build still selected too many unresolved alternative paths. | Partly supported |
| Small indexed files retain Regulation B-level quality | Machine checks and independent review pass. | Files were small, structured, and fully indexed. | Independent review found material omissions and scope error. | Falsified |
| One packet is enough for Q1 | One packet within 4,000 words covers Q1. | Every individual packet was within 4,000 words. | The build used three packets. | Superseded by later user direction |

Separate verified observations, supported causes, plausible causes, contradicted
causes, and unknowns.

## Where the method went wrong

The skill tried to solve a question before resolving facts that selected
different legal paths. It compensated by building multiple alternative notice
paths, yet still missed material branches. The machine validator checked
structure but did not require the plan to state that all path-changing facts
were resolved. The independent review correctly exposed this gap.

The frozen protocol also confused one retrieval-packet limit with a repository
or complete-question limit. The user corrected that interpretation after the
review. Future work must not omit needed law or fail a build only because all
material packets together exceed 4,000 words.

## Limits

This is one FCRA and Regulation V question, one fresh build, and one independent
public-source review. No answer model or judge was tested. The result does not
prove that the corrected skill will pass on another question or law. It does
prove that structure-only validation was insufficient and that the preserved
v4 legal package is not acceptable without correction.

## Next step

The actual skill now stops before source selection when a missing fact changes
the legal path. A future forward test should use a question whose collateral,
score-use, offer status, and other path facts are stated or explicitly assumed.
It should pass the revised readiness lint, use the index to start narrowly,
load every additional material packet when needed, and repeat independent
source review. Do not repeat source-first corpus generation. Do not add a total
repository or per-question word cap. Wave 1C remains unapproved.
