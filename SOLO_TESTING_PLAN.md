# Solo Testing Plan

Status: **synthetic-first plan accepted; each new run or implementation still
needs its own approval**

## About 250 words: what I want to do

We will use synthetic legal matters until AltBench is a working local system.
We will not pay an outside lawyer now. You are both the owner and the lawyer,
but your review time must stay small.

The packet repeat test is complete. It found no stable packet winner. You chose
`oracle:VALL` as the operating packet so we can stop packet tournaments and
move forward.

The next goal is to make that selected flow work in the actual browser app.
Today, VALL exists in the experiment runner. It is not the browser's Staged
workflow. For the first demo, we will prepare the legal packet by hand. We will
not build automatic packet creation, routing, or a legal compiler.

Then we will run a small synthetic acceptance test in the browser. Raw and
Staged will receive the same matter and starting sources. Staged will use the
selected VALL flow. The app must return both answers, accept one follow-up,
run the blind evaluation, and preserve a clean trace.

Codex and its agents will prepare the matters, sources, calls, review files,
and result summary. The automated judge will score every answer. You will read
only a short red-flag report: wrong rules, missing material issues, unsafe
advice, and close calls.

If Staged wins without material harm, we will confirm it on fresh synthetic
matters. If it fails, we will test one observed cause. After two good tests
fail, we will park that approach. Outside-user testing remains important, but
it waits until the local system passes this synthetic working-system gate.

## Thesis

The selected VALL flow can run in the local browser app and produce better
legal work than Raw on fresh synthetic product-counsel matters.

## Payoff moment

You click **Run** on a new matter and receive Raw and VALL-Staged answers, a
working follow-up, a blind evaluation, and a clean trace.

## Demo script

1. Start AltBench with the existing `altbench` command.
2. Select one model and enter one fresh synthetic consumer-lending matter.
3. Attach a manually prepared, reviewed VALL packet.
4. Run Raw and Staged from the same frozen starting snapshot.
5. Confirm that Staged performs draft, verification, and revision.
6. Send one normal follow-up to both arms.
7. Click **Evaluate** and inspect the blind scores and trace.

## Build: five small checkpoints

### Checkpoint 1 — Plan the smallest browser bridge

- Map the proven experiment flow to the current browser stage system.
- Reuse the existing provider, source, prompt, trace, and evaluation contracts.
- Keep packet preparation manual.
- Stop with an implementation plan and a literal demo script. Do not edit the
  application without separate approval.

### Checkpoint 2 — Build the browser proof

- Add only the stages and configuration needed for draft, verifier, and
  revision.
- Keep the candidate disabled until selected for a run.
- Preserve Raw, follow-ups, evaluation isolation, and append-only trace.
- Stop when the literal demo works once with one model and one matter.

### Checkpoint 3 — Run the synthetic working-system gate

- Use five fresh synthetic matters from different Regulation B rule families.
- Use one fixed model first.
- Compare Raw with VALL-Staged using the existing five quality dimensions.
- Require usable answers in all cells, no critical breach, and no repeated
  treatment-caused material error.
- Report the observed quality leader and all dimensions. Do not hide a mixed
  result behind one average.

### Checkpoint 4 — Fix one repeated failure

- Select the largest failure that repeats in at least two matters.
- Test one small change against the unchanged browser baseline.
- Keep the model, matters, sources, and evaluator fixed.
- Park the change after two valid tests fail to support it.

### Checkpoint 5 — Confirm and call it a working beta

- Test the winning setup on fresh matters and the second target model.
- Require complete browser behavior, usable answers, no critical breach, no
  repeated material harm, and an observed Staged quality lead.
- Freeze the configuration if it passes.
- If it fails, keep the app experimental and report the exact blocker.

## Your job

At each checkpoint, you do only three things:

1. Approve or reject the proposed work.
2. Read the short result and its red flags.
3. Decide whether the evidence is good enough to continue.

You do not need to manage scripts, model calls, traces, or statistics. You do
not need to read every answer.

## Parked backlog

- **Paid or outside-lawyer testing:** revisit after the synthetic
  working-system gate passes and a usable local beta exists.
- **Automatic packet creation:** revisit only after manual packet preparation
  blocks repeated use.
- **Packet or model routing:** reopen only after a new, repeated material
  failure shows that one operating setup is insufficient.
- **More packet tournaments:** reopen only for a new legal-work population or
  a specific observed failure.
- **More models and judges:** add only when transfer or evaluator variation is
  the named decision question.
- **Deployment and team features:** revisit only after the local beta is worth
  using.

## Simple explanation

We will use practice exams before we open the school. You will check only the
questions that look wrong. First, make the whole lesson work from start to
finish. Then improve the part that fails most often.
