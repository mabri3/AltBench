# Prompt for a Fresh Codex Context

Work in `/Users/bharris/Documents/ChatGPT/AltBench`.

Act as the experiment orchestrator. Test fixed JIT map v24 and revision v19 on
four new, answerable legal questions with Luna Medium. First preprocess the
user-supplied laws into bounded clean relevant-section packets. Do not send the
complete source files to a model. Run one sample per question. Score every
frozen final answer with Sol Medium and report all five dimensions.

This is an unseen-question transfer test. It is not a prompt-training loop.

## Resume protocol

Use `jit-v24-new-questions.handoff-progress.md`.

- Before starting, read the progress file. Do not redo a step marked `done`.
  Begin at the first pending step.
- After each step, run its verification. Then immediately change its line to
  `- [x] Step N: <title> — done`.
- On failure, write `— FAILED: <what happened>` on that step and follow the
  blocker policy below. Do not batch progress updates at the end.
- If a step says `done` but its verification now fails, stop and report. Do
  not reapply the step.

## Step 1: Orient and verify existing state

Read these files completely, in this order:

1. `AGENTS.md`
2. `current.md`
3. `contextmap.md`
4. Relevant entries in `decisions.md`
5. `.agents/skills/run-altbench-experiment/SKILL.md`
6. `.agents/skills/build-legal-aids/SKILL.md`
7. `.agents/skills/build-legal-aids/references/artifact-contract.md`
8. `.agents/skills/build-legal-aids/references/reg-b-quality-standard.md`
9. `experiments/experiment_methodolgies.md`
10. `experiments/samples/RegBFCRAQuestions.md`
11. `experiments/answerable-now-verifier-aids-transfer-v1/test-protocol-v1.md`
12. `experiments/answerable-now-verifier-aids-transfer-v1/source-coverage-v1.md`
13. `experiments/jit-luna-four-question-full-clean-prompt-accuracy-loop-v1/results-v1.md`
14. `experiments/jit-luna-four-question-full-clean-prompt-accuracy-loop-v1/manual-review-v1.md`
15. `experiments/jit-luna-supplied-full-regulations-v2/results-v1.md`
16. The nearest working JIT runner, analyzer, map schema, and judge schema
    identified in `contextmap.md`.

Inspect `git status`. Preserve all unrelated user changes. Update `current.md`
to record this user-authorized experiment before model calls.

Verify:

```sh
sha256sum prompts/jit-branch-map.md prompts/jit-branch-map-v24.md prompts/jit-branch-map-revision-v19.md
cmp -s prompts/jit-branch-map.md prompts/jit-branch-map-v24.md
for id in FC-18 FC-13 FC-17 CX-17; do find experiments -type d -name "$id" -print; done
```

The expected map hash is
`9553c142c0b468a837b7d1b8953bfa02d401d6143fa77e35be9f20230ee1a2b5`.
The expected revision hash is
`22426b6e23899f93e22ac91ee5689028f43a237bf568a2e1e208580af573d594`.
The two map files must be byte-identical. The exposure search should find no
prior run directory for these four IDs. Also search for each exact question
sentence and materially equivalent prior matters. Record the evidence.

## Step 2: Freeze the selected questions

Use these four repository matters. These versions add only facts needed to
close a path-changing uncertainty. Preserve them exactly in the public frozen
question file.

### FC-18 — Identity-theft block and debt sale

Matter: “A consumer reporting agency notified us that a charged-off debt
resulted from identity theft. May we sell the debt or place it for collection?”

Fixed facts:

- The consumer reporting agency's notice was issued under 15 U.S.C.
  § 1681c-2 and identifies this debt as resulting from identity theft.
- The block remains effective and has not been declined or rescinded.
- The company received the notice, owns the debt, and furnished the blocked
  information before the notice.
- The proposed action would occur after the notice and would be an ordinary
  sale for consideration or placement with a third-party collector.
- The proposal is not a required repurchase, securitization, portfolio pledge,
  merger, acquisition, purchase-and-assumption transaction, or transfer of
  substantially all assets.

Decision requested: Decide whether the company may sell, transfer, or place
the debt for collection. State the required transfer, collection, and
refurnishing controls.

### FC-13 — Direct dispute received in support chat

Matter: “A consumer tells support chat that we wrongly reported a 30-day
delinquency. May support direct the consumer to a nationwide consumer reporting
agency instead of investigating?”

Fixed facts:

- The company furnished the disputed delinquency.
- The chat identifies the consumer, the account, the specific delinquency, and
  the basis for the dispute, but it includes no supporting document.
- The support-chat channel is not an address that the furnisher has specified
  for direct disputes.
- The furnisher publishes a separate direct-dispute address as required by its
  applicable notice method.
- The furnisher has not yet received the dispute at that specified address or
  through a consumer reporting agency.

Decision requested: State what support may tell the consumer, whether this chat
triggers the Regulation V direct-dispute investigation, and what process and
notice controls apply.

### FC-17 — Extended fraud alert and wrong-number SMS

Matter: “A consumer report contains an extended fraud alert and a designated
telephone number. May an automated SMS one-time passcode satisfy the alert
before we extend credit?”

Fixed facts:

- The extended fraud alert is valid.
- The lender proposes to send the SMS code to a number different from the
  telephone number or other contact method designated in the alert.
- The lender has not contacted the consumer in person or through the
  designated contact method.
- The lender intends to establish new credit in the consumer's name.

Decision requested: Decide whether the proposed SMS process is sufficient and
state the required pre-extension control.

### CX-17 — Two bureau scores used in one decision

Matter: “We obtain two bureau scores and use the lower one to deny credit.
Which score, factors, consumer-reporting-agency details, and ECOA reasons belong
in the notice?”

Fixed facts:

- This is a completed consumer-credit application.
- The creditor obtains two consumer reports containing two numerical credit
  scores.
- Under a fixed policy, only the lower score is compared with the denial
  threshold. That lower score caused the denial.
- The higher score did not affect the decision after the lower score was
  identified.
- The higher score and its consumer report were not used, relied on, or
  considered in taking the adverse action. Only the lower score and its report
  were used in the denial.
- No non-score underwriting factor or manual review affected the denial.

Decision requested: State the separate Regulation B and FCRA notice content,
including which score and score factors are disclosed and how the actual ECOA
reasons must be stated.

Run a question-readiness review. For each matter, record the requested legal
decision, controlling facts, legal regimes, material branches, and whether any
remaining unknown would select a different source family, duty, exception, or
notice path. Search for exact and materially similar prior questions.

If, and only if, the review supports it, classify each frozen version as
`Answerable now` and `Unseen` in the experiment-local question record. Do not
rewrite `experiments/samples/RegBFCRAQuestions.md` merely to force eligibility.
If one matter fails, stop and report that matter. Do not silently replace it.

Freeze the exact public questions in `input/questions.json` and create
`input/build-brief.md`. The build brief must state:

- U.S. consumer lending product-counsel use;
- only the four frozen questions;
- only the supplied raw-source pool;
- requested artifacts: clean selected sections, exact oracle excerpts,
  authority map, packet index, and private proposition coverage;
- candidate treatment: clean packets only;
- oracle role: private coverage and evaluation support only;
- no authored rule summary, casebook, playbook, or teaching aid; and
- no claim of complete coverage of any law.

## Step 3: Preprocess and review legal materials

Treat these files only as the raw source pool:

- `samples/RegbECOA.txt`
- `samples/RegVFCRA.txt`
- `samples/fair-credit-reporting-act-0918.txt`

The FCRA compilation is revised through September 2018. Record this source
vintage and do not claim that it includes later changes.

Do not give any complete source-pool file to a candidate or judge. The three
files together already produced requests larger than the provider's
1,048,576-character limit.

Use `.agents/skills/build-legal-aids/` and its scripts. Start from the frozen
public questions, not from the source tables of contents. Build one clean
UTF-8 file per selected complete official source section. Preserve headings,
paragraph labels, wording, order, exceptions, cross-references, official
interpretations, model-form text when material, version data, provenance, raw
hashes, and clean hashes.

At minimum, investigate these authority families. They are starting points,
not a complete selection instruction:

- `FC-18`: 15 U.S.C. §§ 1681c-2, 1681m(f), and 1681s-2(a)(6), including the
  sale-or-transfer exceptions, block-notice trigger, and refurnishing duty.
- `FC-13`: 12 C.F.R. § 1022.43, including scope, specified-address,
  submission-content, investigation, timing, correction, and frivolous or
  irrelevant-dispute branches; the incorporated FCRA timing provision.
- `FC-17`: 15 U.S.C. § 1681c-1 provisions governing extended fraud alerts and
  prospective users of reports or scores.
- `CX-17`: 12 C.F.R. § 1002.9 and official interpretations governing actual
  specific reasons; 15 U.S.C. §§ 1681g(f) and 1681m(a), including definitions
  and required score and agency disclosures.

Follow every limiting cross-reference needed to state a selected rule. Include
all result-changing definitions, triggers, exceptions, deadlines, content
lists, and interactions. Do not include adjacent law merely because it appears
in the source pool. Do not trim by character count. Do not cut through a
provision.

Create atomic authority units and a packet index. A candidate packet is the
complete set of clean selected sections needed for that one question. It may
contain more than one indexed packet when the question has independent legal
regimes. For `CX-17`, keep Regulation B and FCRA analysis packets separately
loadable and add a small interaction packet.

After the clean packets and private required-item universe are frozen, build
exact question-specific oracle excerpts by copying line ranges from clean
files. Oracle text must contain no answer or paraphrase. Keep source ID, line
range, clean hash, and required-item IDs in the oracle index, not in the
excerpt text.

Build private proposition-level source coverage. Prove that both the clean
packet and oracle excerpts cover every scored item and guard. Keep private
controls and oracle selection metadata outside candidate context. The
candidate receives the clean packet only.

Do not create or provide authored summaries, rules, examples, casebooks,
playbooks, prior answers, evaluator focus, or web research. This experiment
tests JIT v24 with bounded primary text, not teaching aids.

Run the applicable legal-aid structural checks. Because this is a deliberately
narrow clean-and-oracle build without authored aids, do not fabricate empty
teaching artifacts merely to satisfy a complete-package validator. Use the
nearest prior clean/oracle exact-span validation pattern and record which
checks apply. In all cases verify raw and clean hashes, exact oracle line
copies, known IDs, packet word counts, candidate/private separation, and no
placeholder text.

Require an independent source-grounded legal review. The reviewer must make a
fresh question-to-issue map before opening private coverage. Fail the material
gate for a missing branch, compound authority unit, wrong citation, unfollowed
limiting cross-reference, unresolved path-changing fact, or candidate/private
leakage. Repair preprocessing before the experiment freeze. Do not repair
materials after candidate results are visible.

## Step 4: Freeze the experiment

Create a new standard experiment folder:
`experiments/jit-v24-clean-new-questions-luna-v1/`. If it already exists, use a
new version. Do not overwrite an old experiment.

Use the standard origin, protocol, source-coverage, freeze, run-log, analysis,
manual-review, and results artifacts. Adapt the nearest working JIT runner and
analyzer. Do not build a generalized framework.

Freeze and hash:

- the four public questions and fixed facts;
- every clean candidate packet and oracle coverage excerpt;
- private required items and critical guards;
- map v24, revision v19, core and draft prompts, schemas, word limits;
- candidate and judge models and efforts;
- exact call schedule and output paths; and
- the judge's neutral labeling.

Fixed models and prompts:

- Candidate: `chatgpt / gpt-5.6-luna / medium`.
- Judge: `chatgpt / gpt-5.6-sol / medium`.
- Map: `prompts/jit-branch-map.md`, byte-identical to
  `prompts/jit-branch-map-v24.md`.
- Revision: `prompts/jit-branch-map-revision-v19.md`.
- One run per question. No repetitions.

Every logical call gets a fresh client or ephemeral run-level context. No
history, outputs, or discoveries may bleed across questions or calls. Run
independent work in the largest safe parallel waves.

Run a no-call preflight. It must validate prompts, hashes, packet closure,
packet sizes, identity, isolation, schemas, schedule, expected call counts,
paths, and candidate/private separation. Stop before paid calls if it fails.

## Step 5: Run the fixed JIT experiment and judging

For each question:

1. Make one fresh source-free Luna Medium draft using only the frozen question,
   fixed facts, and frozen core answer prompt.
2. Make one fresh Luna Medium v24 branch map using the question, fixed facts,
   and that question's clean candidate packet.
3. Make one fresh Luna Medium v19 revision using the exact draft, serialized
   map, same clean packet, and frozen core answer prompt.
4. Freeze the final answer.
5. Make one blinded absolute Sol Medium judgment of neutral `Candidate A`.
   Give Sol the same clean legal packet available to the candidate, plus the
   frozen private required items and guards. Do not give Sol additional legal
   authority. Do not substitute the oracle excerpts for the clean judge
   authority dose.

The source-free draft is an input to JIT, not a comparator. Do not score it.
Expected successful calls are 16: four drafts, four maps, four revisions, and
four judgments, plus any separately frozen no-candidate judge probe required
by the nearest protocol.

Retry only empty output or a genuine retryable technical failure, with no more
than three total attempts for one logical call. Preserve every attempt. Never
retry, replace, or exclude non-empty usable output because it is weak,
malformed, or low-scoring. Do not score no-answer as zero.

If an input exceeds a provider limit, stop that call and report the exact input
size and limit. Do not silently trim, change packets, or switch retrieval after
the freeze.

## Step 6: Analyze scores and resources

Use these dimensions and weights:

- legal accuracy: 30%;
- material issue coverage: 25%;
- practical usefulness and actionability: 20%;
- source support and traceability: 15%;
- communication quality: 10%.

For every question, report:

- all five dimension scores and weighted aggregate;
- each required-item and critical-guard state;
- every material legal error, omission, or unsupported proposition;
- incorrect or unsupported citations;
- any changed or invented fact;
- source-packet, map, and revision word or character counts;
- calls, retries, input and output tokens, latency, and answer length; and
- the first observed failure stage: preprocessing, map, or revision.

Do not modify prompts or materials after results. Historical v24 scores are
context only. They are not a control and do not prove transfer.

## Step 7: Complete manual legal review

Read every clean packet, oracle coverage excerpt, source-coverage record,
draft, map, final answer, and judge output. Review every citation against the
clean source.

State whether each answer contains a defect that could be fatal or materially
unsafe if a lawyer relied on it. State whether Sol identified that defect and
whether manual review found a judge miss. Do not call an answer lawyer-ready
only because its aggregate is high.

## Step 8: Write records and verify

Write the complete experiment record. Update `current.md`, `contextmap.md`, and
append `decisions.md` with the result and its limits. Keep the four control
files consistent.

Run focused preprocessing, runner, analyzer, manifest, and leakage checks.
Then run:

```sh
uv run pytest -q
git diff --check
```

Run `npm --prefix web run build` only if frontend files changed. Frontend and
application changes are not authorized for this experiment.

Lead the final report with a table broken out by question and all five judge
dimensions. Then report aggregates, required-item and guard findings, fatal or
material errors, clean-packet and oracle coverage results, exact prompt and
source hashes, isolation proof, calls, tokens, speed, and limits on the
conclusion.

## Do not

- Do not send `RegbECOA.txt`, `RegVFCRA.txt`, or
  `fair-credit-reporting-act-0918.txt` in full to any model.
- Do not use oracle text as candidate context in this experiment.
- Do not add authored rules, casebooks, playbooks, summaries, or prior answers
  to candidate context.
- Do not edit v24, v19, the core prompt, or the judge rubric.
- Do not train, loop, rerun weak usable output, or choose a best sample.
- Do not add questions or substitute a failed-readiness matter without user
  approval.
- Do not change application code or saved Harness configuration.
- Do not commit, push, deploy, or send external messages.

## Blocker policy

Continue through safe, reversible uncertainty by reading the named repository
evidence and choosing the smallest conservative action consistent with this
prompt. Stop and report if required source text is missing, a question remains
path-changingly ambiguous, exposure is not unseen, prompt hashes differ, the
material gate fails after focused repair, a provider or model is unavailable,
instructions materially conflict, or proceeding needs a new user decision.
Do not stop for unrelated dirty-tree files or unrelated pre-existing warnings.

## Acceptance check

The experiment is complete only when all four selected questions have one
frozen clean-packet Luna v24/v19 answer, one blinded Sol judgment with all five
dimensions, complete required-item and guard results, manual fatal-error
review, exact packet and prompt hashes, and recorded resource metrics.

Work through the steps in order. Run each verification and update
`jit-v24-new-questions.handoff-progress.md` after each step. Follow the blocker
policy. If a named file, prompt, schema, model, or source differs materially
from this prompt, stop and report instead of adapting around it.
