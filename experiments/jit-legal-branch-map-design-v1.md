# Just-in-Time Legal Branch Map Design, Version 1

Status: **minimal component built; one map-only smoke test completed; not promoted**

Date: `2026-08-21`

## Thesis

AltBench should not maintain a hand-written catalog that restates each statute,
regulation, exception, and cross-reference. Given one legal question, fixed
facts, and a bounded source packet, the selected candidate model should create
a temporary legal branch map for that matter and use it to audit the answer.
The map exists only inside the run. It is evidence of the model's source
selection and legal framing, not a permanent source of law.

This changes the product hypothesis from “a small catalog tells the model what
to check” to “a small generic process helps the model discover what to check
from the supplied law.”

## Payoff moment

An observer sees Luna generate the missing legal branches from an unseen
question and its sources, then produce a better final answer without receiving
a human-written question guide or private answer key.

## What the prior work established

The clean account repair established a narrow ceiling result. When Luna was
given the correct § 1681b(a)(3)(A), § 1681b(a)(3)(F)(ii), and
§ 1681a(k)(1)(B)(iv) branch instruction, its final answer improved from the
same-call clean control `92.600` and old guide `92.100` to `94.500`. It passed
all four guards and removed the material categorical error.

That result shows the missing branch was usable when supplied. It does not show
that Luna can discover the branch, that a guide catalog transfers, or that the
method scales. Evidence:
`experiments/fcra-wave-1c-account-guide-fii-repair-v1/`.

## Core design choice

Do not organize the reasoning map as `law → statute → regulation → section`.
That is a library hierarchy, not a legal decision structure. It encourages the
system to reproduce the source corpus and does not explain which facts activate
which legal consequences.

Use three levels instead:

1. **Source envelope** — deterministic facts and source excerpts supplied by
   the host.
2. **Branch map** — temporary model-generated legal tests and interactions.
3. **Answer checks** — temporary conclusions, notice duties, controls, and
   uncertainties that the verifier must preserve.

`statute`, `regulation`, `official_interpretation`, `case`, and `guidance` are
metadata values on source records. `ECOA`, `Regulation B`, `FCRA`, and
`Regulation V` are optional grouping labels. Neither is the unit of reasoning.
The unit of reasoning is one source-supported branch.

## Structure 1 — deterministic source envelope

The host creates stable IDs mechanically. It does not classify the legal
result.

```json
{
  "question": "Current user question, preserved verbatim",
  "facts": [
    {"id": "F1", "text": "The issuer reviewed an active account."},
    {"id": "F2", "text": "A consumer report caused a line decrease."}
  ],
  "sources": [
    {
      "id": "S1",
      "law_family": "FCRA",
      "authority_type": "statute",
      "citation": "15 U.S.C. § 1681b(a)(3)(A)",
      "locator": "packet/W1C-ACCOUNT#A25",
      "text": "Exact supplied source text"
    },
    {
      "id": "S2",
      "law_family": "FCRA",
      "authority_type": "statute",
      "citation": "15 U.S.C. § 1681b(a)(3)(F)(ii)",
      "locator": "packet/W1C-ACCOUNT#A26",
      "text": "Exact supplied source text"
    },
    {
      "id": "S3",
      "law_family": "FCRA",
      "authority_type": "statute",
      "citation": "15 U.S.C. § 1681a(k)(1)(B)(iv)",
      "locator": "packet/W1C-ACCOUNT#A2",
      "text": "Exact supplied source text"
    }
  ],
  "source_boundary": "Use only S1 through S12 for this map."
}
```

Required source fields:

| Field | Purpose |
|---|---|
| `id` | Stable reference used by the map. |
| `law_family` | Display and review grouping only. It does not control reasoning. |
| `authority_type` | Identifies statute, regulation, interpretation, case, guidance, or other material. |
| `citation` | Human-verifiable legal citation or source title. |
| `locator` | Exact place in the frozen packet or source file. |
| `text` | Exact candidate-visible text. |

The source envelope is not a legal knowledge graph. It is a small, traceable
input package. Fact IDs are assigned mechanically to exact spans or frozen
fact statements. A lawyer does not write a separate fact taxonomy. In a later
product test, the model can propose fact extraction, but the original user text
must remain available and controlling.

## Structure 2 — generated branch map

The candidate model creates this object from only the question, facts, and
source envelope.

```json
{
  "schema_version": "jit_branch_map.v2",
  "issues": [
    {
      "legal_question": "Did the account review have an FCRA permissible purpose?",
      "branches": [
        {
          "test": "Was the report used in a credit transaction involving review of an account?",
          "rule": "Section 1681b(a)(3)(A) permits that account review.",
          "source_ids": ["S1"],
          "fact_ids": ["F1", "F2"],
          "assessment": "The fixed facts satisfy the stated review condition.",
          "missing_information": []
        },
        {
          "test": "Was the review used to decide whether the consumer continued to meet account terms?",
          "rule": "Section 1681b(a)(3)(F)(ii) supplies a separate account-review branch.",
          "source_ids": ["S2"],
          "fact_ids": ["F1"],
          "assessment": "The facts do not state the documented purpose.",
          "missing_information": ["The issuer's documented purpose for the review."]
        }
      ]
    }
  ],
  "connections": [
    {
      "description": "Analyze both supported paths; do not reject one only because the other applies.",
      "source_ids": ["S1", "S2", "S3"]
    }
  ],
  "gaps": [
    {
      "description": "The documented purpose of the account review is not explicit.",
      "source_ids": ["S1", "S2"]
    }
  ],
  "answer_checks": [
    "State the supported permissible-purpose path and preserve any material uncertainty.",
    "Require a record of the purpose for future report access."
  ]
}
```

## Branch-map field rules

| Field | Rule |
|---|---|
| `legal_question` | A concrete decision needed for this matter, not a statute heading. |
| `test` | A factual condition that selects a legal path. |
| `rule` | A short proposition derived from supplied authority. It is not stored for reuse. |
| `source_ids` | Supplied sources used for the branch. |
| `fact_ids` | Only fixed facts used to apply the test. |
| `assessment` | Source-to-fact application in ordinary text. It must not add facts. |
| `missing_information` | Facts or authority needed to resolve the branch. |
| `connections` | Important relationships in ordinary text, with source IDs. |
| `answer_checks` | Matter-specific items the next stage must preserve. They are not a private answer key. |

The schema does not force branch IDs, relationship types, status enums, exact
quotes, or a legal ontology. Those fields made the first prototype larger and
caused useful output to fail validation without proving legal quality.

## Why these structures are sufficient

The map must answer five questions:

1. What legal question must be decided?
2. What source-supported branches could control it?
3. Which fixed facts activate or defeat each branch?
4. How do separate branches or laws interact?
5. What must the final answer preserve, and what remains uncertain?

A statute hierarchy answers none of those questions by itself. The branch map
uses exact authority references while keeping the reasoning centered on facts
and consequences.

## Generation rules

The generic map prompt should tell the model to:

- use only the supplied sources;
- identify all material paths raised by the facts and question;
- keep separate laws independent until an authority connects them;
- follow definitions, exceptions, and express cross-references;
- state uncertainty in the assessment when facts do not select a branch;
- identify material source gaps rather than inventing a rule;
- scan the supplied sources once for a missed material issue, exception,
  alternative, or required disclosure, without adding source-summary branches;
- produce no user-facing answer;
- avoid copying irrelevant sections merely because they are in the packet.

The prompt must not mention FCRA, Regulation B, account review, adverse action,
or any benchmark-specific citation. One prompt must work across the test set.

## Mechanical validation

Code validates only the boundaries needed for safe downstream use:

- The output is a JSON object with at least one issue.
- Every fact and authority reference exists.
- The output contains no source ID outside the frozen envelope.

Code must not decide which law applies, whether a rule is correct, whether a
branch is complete, or whether the answer may be shown. Those remain model and
human-review questions.

If the map is malformed, preserve the raw output and diagnostics and continue
to a best-effort answer using the ordinary verifier. Do not let map structure
become a completeness gate.

## Minimal component boundary

```text
BranchMapInput(question, facts, sources, source boundary)
                  |
           one model call
                  |
        BranchMapResult(map, raw output,
          reference errors, diagnostics, metrics)
```

An opt-in stage adapter can place this component before analysis, research,
answer, or verification. It is not in the default stage registry. The
component does not add a permanent library, retrieval system, routing system,
or application feature.

Every logical model call receives a fresh client and explicit messages. The
map generator receives no draft, prior candidate output, human guide, private
required items, guards, judge prompt, or known-error description. The revision
receives the exact shared draft and only its own arm's intermediate record.

## Completed first test: map compilation only

The first authorized test compiled only the known W1C-ACCOUNT question with one
fresh Luna Medium call. It did not create or judge an answer. This separated
map generation from answer transfer.

The model produced a useful map for Regulation B adverse action, section
615(a), Regulation V, combined notice content, and product controls. It omitted
the separate permissible-purpose issue under A24-A26 and did not preserve the
60-day report right in an answer check. The strict version 1 schema also
rejected two useful paraphrases because they were not exact source substrings.

Result: the mapping hypothesis is not yet established. The live component was
simplified to version 2 after the run. It keeps reference checks and removes
the exact-quote and ontology-like gates. No second model call was made.

## Next authorized experiment, if any

Use three known questions and compare the JIT treatment to their stored clean
results. Do not retest both arms concurrently. Start only after the simplified
version 2 map receives a new one-call smoke authorization and finds the known
account branches.

1. one existing-account review matter;
2. one counteroffer matter;
3. one report-caused denial matter.

Each question gets a fresh context. Do not add repetition, routing, VALL,
Gemini, or application integration.

### Evidence that supports the hypothesis

- JIT is the observed aggregate leader.
- JIT improves or preserves the material branch items across all three
  questions.
- JIT creates no material unsupported rule, changed fact, or branch closure.
- The generated maps identify the important branches without benchmark-
  specific prompt text.
- Correct map content reaches the final answer.

### Evidence that falsifies or parks the hypothesis

- Maps omit the same important branches as the generic verifier.
- Maps add unsupported or irrelevant branches that degrade the answer.
- Correct maps do not survive revision.
- Gains occur only on the account pattern used to motivate the design.
- JIT loses overall legal quality or causes any material treatment error.

The first result is a transfer probe, not an application-default test. A
positive result would authorize a separate replication decision. It would not
authorize automatic source selection.

## Demo script

1. Select one frozen unseen question and its complete bounded source packet.
2. Display the question, facts, and exact source IDs available to both arms.
3. Run the generic verifier and JIT map generator from isolated contexts.
4. Display the JIT branch map with each branch linked to source and fact IDs.
5. Run the unchanged revisions from the exact shared draft.
6. Blind and judge both final answers.
7. Show whether branches found in the map survived into the final answer and
   whether the JIT answer gained or lost required items.

The payoff is visible only if the map discovers a branch that matters and the
final answer preserves it.

## Implemented build

The repository now has one standalone component, one generic Markdown prompt,
one thin opt-in stage adapter, and focused tests. The adapter is not in the
default registry. The web application, Harness TOML, and default workflow did
not change.

## Parked backlog

| Item | Build only after this evidence |
|---|---|
| Automatic source retrieval or routing | The generated map improves answers when the correct source packet is already present. |
| Persistent map catalog | Several later runs show repeated useful map content that is expensive to regenerate and safe to reuse. |
| Legal ontology or knowledge graph | Simple issue, branch, interaction, and source references cannot represent an observed required relationship. |
| Cross-matter memory | A lawyer demonstrates that fresh maps lose valuable matter history that ordinary conversation history cannot preserve. |
| Multiple candidate models | Luna shows a useful map effect that needs provider replication. |
| Automatic map approval or answer gating | A lawyer-usable demo exists and observed malformed maps cannot be handled by best-effort fallback. |
| Application integration | The experiment transfers across unseen questions without material harm. |

## Explicit exclusions

This record does not authorize another model call, question creation,
legal-source work, application edits, routing, VALL, Gemini, repetitions, a
permanent guide catalog, a legal compiler, or a general workflow engine.
