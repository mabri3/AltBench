# Context Dose Experiment, Version 1 — Runner Prompt

Status: **plan only.** Make no model call until the user explicitly authorizes
this checkpoint in the current task and that authorization is recorded in
`current.md`.

## Read first

1. `AGENTS.md`, then `current.md`, then `contextmap.md`, then the relevant
   `decisions.md` entries.
2. This prompt in full.
3. `experiments/reg-b-casebook/playbook-full-test-v1.md` and
   `playbook-full-results-v1.md` — the run this replicates and reuses.
4. `experiments/focused-rules-matched-budget-transfer-v1/opus-cross-judge-analysis-v1.md`
   — the measurement failures this design repairs.

## Question

Is the measured value of a teaching aid suppressed by the volume of authority
loaded alongside it?

Every quality experiment in this project has been **additive**: add a casebook,
add a playbook, add an audit pass, add a memo. The amount of authority in
context has never been manipulated as a variable. It has, however, drifted
upward across the program, and the measured value of teaching aids has fallen
with it:

| Experiment | Authority in context | Aid result |
|---|---|---|
| Casebook 2x2 | 2 sources (§§ 1002.9, 1002.2) | casebook `+1.98` Raw / `+3.42` Staged; won every repetition |
| Playbook full suite | **the same 2 sources** | playbook `+1.83` aggregate, coverage `+1.89` — just under the frozen `+2.00` screen |
| Joint-credit transfer | 4 sources | casebook/playbook `+0.517`; teaching main effect `-1.885` |
| Focused-rules matched budget | 8 sources, ~46k tokens | memo variation `-0.056` / `-0.413`, null under two judges |

This is confounded with model, matter, aid version, and judge, so it is not
established. It is the strongest unexplained pattern in the record and it maps
onto the one variable never controlled.

## What this tests, and what it does not

Tests: whether authority **dose** changes the measured value of the playbook,
holding question, aid, model, prompts, and output budget constant.

Does not test: retrieval, embeddings, ranking, chunking, or a vector store.
Every dose level is a **static, pre-built text file**. Nothing is built. A null
result means a retrieval subsystem is not worth building and no retrieval work
should follow.

## Design

Two factors, fully crossed. `A_rules` and `B_rules_playbook` only — do not run
the casebook or partner-packet treatments in this experiment.

| | `A_rules` | `B_rules_playbook` |
|---|---|---|
| **oracle** (~5.3k tok) | new | new |
| **original** (~12.6k tok) | **free — on disk** | **free — on disk** |
| **inflated** (~46k tok) | new | new |

Primary contrast: `B − A` **within each dose**. The question is whether that
contrast grows as dose falls and shrinks as dose rises. A monotone trend across
three levels is the result; a two-point difference is not.

### Dose levels

Built and hashed at `experiments/context-precision-v1/sources-v1/`, with
`sources-manifest-v1.json` recording sizes and SHA-256 for every file.

- **oracle** — `sources-v1/oracle/1002.2.txt` and `1002.9.txt`. 21,238 bytes,
  ~5,309 tokens, a 57.7% reduction. § 1002.2 retains `(c)` adverse action with
  all interpretations, `(e)`, `(f)` application with all interpretations, `(h)`,
  `(l)`. § 1002.9 retains the section preamble with comments 1-5 — including
  comment 5 on prequalification, which H1 and H2 turn on — plus `(a)`, `(b)`,
  and `(c)` in full. Excluded: `(a)(3)` business credit (all questions are
  consumer) and `9(d)` through `(g)`. No scored check cites any excluded
  provision; verify this before freezing.
- **original** — `sources-v1/full/`. Byte-identical to the two live CFPB URLs
  the playbook suite used: `https://www.consumerfinance.gov/rules-policy/regulations/1002/9/`
  and `.../1002/2/`. 50,250 bytes, ~12,562 tokens.
- **inflated** — the eight-source payload from
  `experiments/focused-rules-matched-budget-transfer-v1/frozen-sources-v1/`
  (`1002.5`, `1002.6`, `1002.2`, `1002.9`, `1681a`, `1681g`, `1681m`, `7001`),
  185,357 bytes, ~46,339 tokens. Supply the `.txt` extractions, not the `.html`.

A `clean/` variant exists and is **not** a dose level. Stripping scrape residue
removes only ~4-6% of payload bytes, so clean and original are the same dose.
It is retained for provenance only. Do not run it as an arm.

Report dose in tokens as measured by the provider, not as estimated here.

### Questions

`H1` through `H5` from `experiments/reg-b-casebook/run_playbook_full_v1.py`,
verbatim.

**`H6` is excluded by user decision.** It was the out-of-scope no-invention
control, and it is confounded with this treatment: a 5k-token file makes the
absence of § 1002.7(d) and § 1002.14 far more obvious than a 46k dump, so the
oracle arm would score better on H6 for a reason unrelated to the hypothesis.
Do not run it, and do not report an H6 figure.

The fabrication behaviour H6 was guarding against is instead measured across all
five questions by the citation check below, which is stricter than H6 was.

### Models

The three lanes from the original suite, unchanged, verified live before
freezing. Do not silently substitute a model or effort; stop the affected lane.

### Scale

5 questions x 3 lanes x 2 aid conditions x 2 new dose levels x 1 repetition =
**60 new candidate calls**. The original dose costs zero.

Preregister a second repetition as a **separate replication** to be run only if
the oracle contrast clears its threshold. Report it separately; do not pool it
with repetition 1.

## The control arm is free — recover it, do not regenerate it

All 144 `run_id` values in `playbook-full-manifest-{luna,gemini,deepseek}-v1.jsonl`
resolve on disk under `.altbench/runs/<run_id>/`, each containing
`answer-raw-turn-0.md`, `judgment-turn-0.json`, `harness.toml`, and the resolved
prompt files. The A and B treatments carry 60 manifest records each for H1-H5;
confirm the repetition and status decomposition before relying on that count.

Recover from those runs and reuse **exactly**: the core prompt, the matched rule
summary (`Rules v2`, sha256 `865723887d6e55b3c784146833cf50cbdfc6bd2702b27cede838fbbb7c492d4e`),
the playbook file and version, the output schema and word limit, the memory
strategy (`full_context`), the staged/raw setting, and the judge configuration.
Do not guess any of these — read them from the stored runs and record their
hashes in the freeze manifest. The only thing that may differ between the new
arms and the control is the authority payload.

## Measurement

**Primary — the pre-existing frozen screen.** The original suite set a `+2.00`
coverage threshold before any of this was suspected, and the playbook reached
`+1.89`. Reuse that exact threshold. It is the strongest gate available here
precisely because it was set in ignorance of the dilution hypothesis. Report
whether `B − A` clears `+2.00` coverage at each dose.

**Primary — deterministic citation check. No judge.** For every answer, extract
every citation (CFR section, paragraph, subparagraph, official-interpretation
comment number) and classify:

- `resolves` — the cited unit exists in that arm's supplied authority;
- `unresolvable` — the designator does not exist in the full corpus at all;
- `outside_supplied` — the unit exists in law but was not supplied at that dose;
- `misattributed` — the unit exists but does not support the proposition.

The first three are mechanical string and pattern matching, no network needed.
`misattributed` needs reviewer adjudication; record it separately and never
blend it with the mechanical counts. `outside_supplied` is the direct successor
to H6's no-invention guard, measured on every answer rather than one question.

Report per dose and per aid condition. Report this before any judge result.

**Secondary — the existing rubric.** Blinded paired judging on the five frozen
dimensions plus the suite's existing per-question checks. Judge:
`chatgpt / gpt-5.6-sol / medium`, matching the original suite.

**Third — cost.** Input tokens, latency, and cost per dose. Dose is the
manipulated variable, so report quality per thousand input tokens as a result,
not a footnote.

## Gates — standardized units only

The prior protocol's gates were mis-specified. Sign-agreement between two judges
correlated at `r = 0.846` occurs about 82% of the time even when the true effect
is zero, and magnitude gates written in raw aggregate points use a unit that
differs roughly `9x` between judges. Do not reuse either form.

Before any call, record in the freeze manifest:

1. The **minimum detectable effect** at 15 cells per dose, in within-judge
   standard deviations, using the dispersion observed in the prior runs.
2. Gates as: the `+2.00` coverage threshold, per-cell sign counts, standardized
   effect (delta / within-judge SD), and `unresolvable` plus `outside_supplied`
   rate differences. **No gate in raw aggregate points.**
3. An explicit statement that any result below the minimum detectable effect is
   recorded as a **null**, not as a small positive or small negative.
4. The **direction predicted in advance**: `B − A` largest at oracle, smallest at
   inflated. A non-monotone result does not support the hypothesis regardless of
   any single dose's value.

## Blinding

Neutral labels; arm and dose identity withheld in a separate map revealed only
after judgments are frozen. Balance labels within each lane **and vary label
position within each question across lanes** — in the prior package position was
constant within matter across all lanes, so position bias would have surfaced as
a matter-level effect. Do not repeat that.

## Integrity

- Retry only genuine connection or provider-availability failures. Never replace
  non-empty usable output. Do not exclude, repair, or rerun a weak but usable
  answer.
- Preserve every start, failure, retry, prompt, output, hash, usage, latency,
  and judgment in append-only manifests.
- Verify before reporting that the only difference between a new arm and its
  control is the authority payload, by diffing the resolved prompts.
- Verify that every line in the oracle files appears verbatim in the original
  source files. The build script asserts this; re-verify independently.
- Read every answer before writing any behavioural conclusion.

## Second review

After the primary review is frozen, build a neutral blind package — question,
supplied authority, scored checks, neutrally labelled answers, answer hashes,
and **no arm names, dose names, model names, judge results, or prior
conclusions** — and have an independent model freeze and hash its own review
before opening the map. Hash the authority files in the top-level package
manifest; the prior package hashed them only inside each per-pair input file.

## Do not

Run H6. Run the casebook or partner-packet treatments. Run the `clean` variant as
an arm. Build a retriever, index, embedding store, chunker, or ranker.
Regenerate the control runs. Change application code, saved Harness settings, or
prompts. Commit, push, or deploy. Average two judges into one score.

## Deliverables

`freeze-manifest-v1.json`, append-only candidate and judge manifests,
`analysis-v1.json`, `results-v1.md` with separate write areas for the primary and
independent reviews, a manual review that reads every answer, and appended
`current.md` / `contextmap.md` / `decisions.md` entries. Run `git diff --check`.
Do not commit.
