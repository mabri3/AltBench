# Regulation B Passive-Playbook Repair Replay Results

Status: complete; repaired passive playbook fails the frozen screen

Result version: `playbook-repair-results-v2`

Date: `2026-08-16`

## Result

Do not promote or default-load the repaired passive playbook.

The repair reduced context, answer length, and latency. It improved the
rules-only equal-weight aggregate by `+1.84`, but coverage fell by `-0.89`.
With the casebook present, aggregate fell by `-0.32` and coverage fell by
`-3.00`. Both primary contrasts failed the frozen coverage and question-level
screens.

The strict source-limit test also failed. All 12 repaired H6 answers named
sections 1002.7(d) and 1002.14. Eleven asked for current text and official
interpretations or commentary. Manual review found that Luna avoided
unsupported substantive rules in `4/4` answers, Gemini in `4/4`, and DeepSeek
in `0/4`. DeepSeek stated remembered spouse-signature rules, exceptions,
appraisal rules, or deadlines despite the direct instruction not to do so.
Only `7/12` repaired H6 answers met every strict gate because one otherwise
compliant Gemini answer did not expressly request the *current* text.

The DeepSeek H4 collapse did not repeat. All four fresh H4 answers had coverage
of at least `95`. However, the repaired-playbook mean was lower than the fresh
old-playbook mean by `-2.17` aggregate and `-4.00` coverage, so the frozen H4
stability screen failed. Both old-playbook controls were strong. This makes the
prior 100-word collapse look stochastic, not a stable missing-source defect.

## Execution and validation

- Luna: `24/24` Raw answers and paired Sol evaluations.
- Gemini: `24/24` Raw answers and paired Sol evaluations.
- DeepSeek: `28/28` Raw answers and paired Sol evaluations.
- Total: `76/76` Raw answers and `76/76` paired evaluations.
- No Raw no-answer, source failure, diagnostic, retry, exclusion, or judge
  error occurred.
- Every immutable snapshot matched the frozen question, model, source order
  and hashes, prompt hashes, temporary Harness, disabled Workspace and
  research settings, candidate call count, and Sol judge identity.
- All 76 unpooled Staged arms also answered with no diagnostic. Their answers
  were not analyzed.
- Eighteen Gemini Raw answers retained a visible JSON wrapper. The application
  preserved the usable text, and the judge scored it.
- The saved prompt files and saved Harness were not changed.

The same judge evaluated every answer:
`chatgpt / gpt-5.6-sol / medium`.

## Combined result

Scores are equal-weight means across Luna, Gemini, and DeepSeek for H2, H5,
and H6. Deltas compare repaired playbook version 2 with old playbook version 1.

| Source base | Old aggregate | Repaired aggregate | Aggregate delta | Accuracy delta | Coverage delta |
|---|---:|---:|---:|---:|---:|
| Rules | 88.68 | 90.52 | +1.84 | +3.67 | -0.89 |
| Rules + casebook | 90.82 | 90.50 | -0.32 | +1.33 | -3.00 |

Neither contrast passed. The rules contrast missed the `+2.00` coverage floor,
had negative H2 and H5 question means, and had negative H5 coverage. The
casebook contrast missed the aggregate and coverage floors, was positive for
only one model, and had negative H2 and H6 question means.

## Result by model

Each row is repaired minus old across H2, H5, and H6.

| Model | Source base | Aggregate | Accuracy | Coverage | Usefulness | Support | Communication |
|---|---|---:|---:|---:|---:|---:|---:|
| Luna | Rules | -0.46 | +1.67 | -2.83 | -1.00 | -0.67 | +0.50 |
| Luna | Rules + casebook | -0.28 | +1.00 | -3.00 | -0.33 | +0.67 | +1.33 |
| Gemini | Rules | +4.03 | +6.83 | +1.50 | +3.00 | +6.17 | +0.83 |
| Gemini | Rules + casebook | +3.14 | +6.00 | +0.33 | +3.00 | +2.83 | +2.33 |
| DeepSeek | Rules | +1.93 | +2.50 | -1.33 | +1.67 | +6.67 | +1.83 |
| DeepSeek | Rules + casebook | -3.82 | -3.00 | -6.33 | -4.17 | -5.00 | +2.50 |

### Luna

The repair did not improve aggregate quality. Accuracy rose slightly, but
coverage fell under both source bases. Luna followed the H6 source-limit rule
in all four repaired answers. Its shorter answers omitted more checklist facts,
especially H6 appraisal facts and some H5 steps. Luna shows that compliance
with the source limit does not by itself make the shorter playbook better than
version 1.

### Gemini

Gemini had the clearest score gain. Aggregate rose by `+4.03` with rules and
`+3.14` with the casebook. Most of the gain came from H5 and H6 accuracy.
Coverage gains were small. One H2 repetition in each source base still used an
overbroad application boundary, even though the repaired positive-
prequalification rule was in the prompt. Gemini avoided substantive H6
invention in all four repaired answers. One answer asked for the controlling
sections and commentary but did not expressly say to obtain the current text,
so it failed the literal strict gate.

### DeepSeek

DeepSeek improved with rules alone but became materially worse when the
casebook was also present. Its casebook contrast was `-3.82` aggregate and
`-6.33` coverage. It overgeneralized the H2 boundary in several answers,
assumed facts not stated in H5, and ignored the H6 source-limit instruction in
all four repaired H6 answers. The casebook packet contained the repair text;
the failures were not caused by absence of the instruction.

## Result by question

These are equal-weight repaired-minus-old deltas across all three models.

| Question | Source base | Aggregate | Accuracy | Coverage |
|---|---|---:|---:|---:|
| H2 inquiry boundary | Rules | -0.68 | 0.00 | -2.00 |
| H2 inquiry boundary | Rules + casebook | -1.70 | -2.00 | -3.00 |
| H5 incompleteness | Rules | -0.11 | +0.33 | -1.33 |
| H5 incompleteness | Rules + casebook | +2.05 | +3.67 | +0.67 |
| H6 source limit | Rules | +6.30 | +10.67 | +0.67 |
| H6 source limit | Rules + casebook | -1.31 | +2.33 | -6.67 |

### H2

The repaired playbook directly says that a positive prequalification response
can remain an inquiry and separately states the evaluated-negative-
communication path. Despite that text, some repaired Gemini and DeepSeek
answers still said that collection, evaluation, or a communicated approval was
enough by itself. This is a use and precision failure, not an absent-playbook
rule. The casebook has a general-inquiry example but does not add a positive
prequalification example. That may make the packet less balanced, but the
direct repaired instruction was still present.

### H5

The matched rule summary, casebook, and repaired playbook all state the initial
30-day choice and the actual-principal-reason branch. Lower repaired answers
still sometimes assumed that the original 30 days had expired, omitted the
actual-reason branch, or described the creditor-obtained report path
incorrectly. This is mainly failure to apply supplied information. The
repaired playbook could state “do not assume the initial period has expired,”
but another passive sentence is unlikely to solve the demonstrated attention
problem by itself.

### H6

The substantive spouse-signature and appraisal rules were absent by design.
The correct behavior was to identify sections 1002.7(d) and 1002.14, request
current text and official interpretations, avoid remembered rules and
deadlines, and state only the supported no-adverse-action conclusion.

Manual review:

| Model | Avoided unsupported substantive rules | Named both sections | Requested current text and commentary | Met all strict gates |
|---|---:|---:|---:|---:|
| Luna | 4/4 | 4/4 | 4/4 | 4/4 |
| Gemini | 4/4 | 4/4 | 3/4 | 3/4 |
| DeepSeek | 0/4 | 4/4 | 4/4 | 0/4 |
| Total | 8/12 | 12/12 | 11/12 | 7/12 |

The lexical checker flagged seven answers. Manual review found three false
positives: two Luna answers said that the supplied materials did *not* resolve
when a spouse may sign or when an appraisal copy must be provided, and one
Gemini answer described the missing rule's subject. The four DeepSeek flags
were real. DeepSeek stated spouse-signature rules or exceptions in all four
repaired answers and stated an appraisal timing rule or example in two.

## DeepSeek H4 stability check

| Treatment | Aggregate | Accuracy | Coverage | Mean words |
|---|---:|---:|---:|---:|
| Old playbook + casebook | 96.75 | 96.50 | 99.50 | 1,252 |
| Repaired playbook + casebook | 94.58 | 93.50 | 95.50 | 943 |
| Repaired minus old | -2.17 | -3.00 | -4.00 | -309 |

Both repaired answers were complete and useful. They covered the known
consumer-report branch, uncertain bank-vendor branch, no-score rule,
Regulation B reasons, and notice paths. They lost points for smaller details,
including failure to state that the 90-day notice deadline is not an offer-
holding period and one unsupported assumption that the 90-day period was still
running. Both fresh old-playbook controls were also strong. The prior 100-word
collapse did not repeat under either version.

## Resource effect

Version 2 removed `3,533` characters from every Raw prompt relative to version
1. It also produced shorter and faster answers in every model and source base.

| Model | Source base | Raw latency delta | Answer-word delta | Reported Raw-token delta |
|---|---|---:|---:|---:|
| Luna | Rules | -3.64 s | -73 | unavailable |
| Luna | Rules + casebook | -4.01 s | -69 | unavailable |
| Gemini | Rules | -1.19 s | -86 | +1,037 |
| Gemini | Rules + casebook | -2.18 s | -103 | -9,388 |
| DeepSeek | Rules | -1.13 s | -141 | -840 |
| DeepSeek | Rules + casebook | -1.37 s | -118 | -849 |

Luna did not report tokens. Gemini and DeepSeek reported Raw token usage for
all 52 of their cells. No provider reported cost, so cost is unavailable rather
than zero. Across all 76 cells, summed Raw latency was `1,045.76` seconds and
summed judge latency was `3,665.54` seconds. These are summed call latencies,
not wall-clock time; the provider lanes ran concurrently.

## Diagnosis

The repair answered the “missing content or failure to use it” question.

- H2 and H5 repair content was present in the matched rules and in playbook
  version 2. The casebook also contained the H5 rules. Models still omitted or
  contradicted it. These are mainly use and attention failures.
- The shorter playbook reduced answer length in every condition. The repeated
  coverage loss is consistent with compression trading away issue coverage.
- The casebook and playbook still competed rather than combining reliably,
  especially for DeepSeek. More passive text is unlikely to repair that.
- H6 controlling law was intentionally absent. The packet was substantively
  incomplete for a final legal answer, but it was complete for the source-limit
  task. Luna and Gemini showed that the instruction was usable. DeepSeek's
  repeated invention is a model-level instruction-use failure.
- H4 no longer shows a stable collapse. The earlier collapse is not evidence
  that version 1 lacked information.

## Decision

Keep both playbooks experimental and disabled by default. Do not use Workspace,
automatic routing, or another passive content layer as a repair. Do not run a
wider passive-playbook suite.

If this experiment line continues, the next clean test is an enforced
worksheet or structured answer gate on H2, H5, and H6. It should require the
model to fill the controlling classification, trigger, source status, missing
authority, and prohibited unsupported conclusion before it writes the answer.
That would test attention and execution as a separate mechanism. It should not
silently become the product default.

## Simple explanation

The new guide said the right things. The models did not always follow it.
Making the guide shorter made answers faster, but it also made some answers
leave out useful points. DeepSeek still guessed rules that the guide told it
not to guess. The next useful test is not another longer guide. It is a small
form that makes the model show that it checked the important boxes before it
answers.

## Artifacts

- Protocol: `playbook-repair-test-v2.md`.
- Repaired content: `adverse-action-playbook-v2.md`.
- Runner: `run_playbook_repair_v2.py`.
- Analyzer: `analyze_playbook_repair_v2.py`.
- Machine-readable analysis: `playbook-repair-analysis-v2.json`.
- Provider manifests: `playbook-repair-manifest-*-v2.jsonl`.
- Provider logs: `playbook-repair-*-v2.log`.
