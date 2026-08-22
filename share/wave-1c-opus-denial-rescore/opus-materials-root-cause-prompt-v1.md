# Opus prompt — Wave 1C W1C-DENIAL materials and model-separation audit

You are continuing your completed independent review of the four
`W1C-DENIAL` answers. Your blind scores are final. Do not rescore, revise, or
replace them. This is a separate post-unblind root-cause audit.

## Decision question

Determine whether the exact candidate materials or flow instructions help
explain why the closure treatment materially improved Luna but slightly
reduced Gemini's score. Identify the first point where each material answer
difference appeared. Distinguish what the stored record proves from what is
only a plausible model-behavior hypothesis.

Use clear English. Lead with a short, direct conclusion.

## Fixed mapping and prior blind result

- Candidate A: Gemini closure treatment — `92.200`
- Candidate B: Luna stored current answer — `77.600`
- Candidate C: Gemini stored current answer — `94.550`
- Candidate D: Luna closure treatment — `90.100`

Paired changes from your frozen scores:

- Luna closure minus current: `+12.500`
- Gemini closure minus current: `-2.350`

All four candidates passed all four critical guards.

## Closed scope

Review only `W1C-DENIAL` and only the paths listed below. Do not inspect other
Wave 1C questions, unrelated experiments, application code, or outside law.
Do not browse the web. Treat official authority in the candidate packets as
the legal source. Treat rules, casebooks, and playbooks as teaching aids, not
authority.

### Common candidate materials

- `experiments/fcra-wave-1c-original-single-law-transfer-v1/questions-v1.json`
- `experiments/fcra-wave-1c-original-single-law-transfer-v1/config-v1.json`
- `experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/regulation_b.md`
- `experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/fcra.md`
- `experiments/fcra-wave-1c-original-single-law-transfer-v1/packets/W1C-DENIAL/interaction.md`

### Current Luna and Gemini records

Read only `messages.json`, `answer.md`, and `field-gate.json` files below:

- `experiments/fcra-wave-1c-original-single-law-transfer-v1/run-v1/luna/W1C-DENIAL/`
- `experiments/fcra-wave-1c-original-single-law-transfer-v1/run-v1/gemini/W1C-DENIAL/`

### Luna closure record

- `experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/config-v1.json`
- `experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/freeze-manifest-v1.json`
- `experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/run-log-v1.md`
- `experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/run-v1/luna/W1C-DENIAL/`

Within the run folder, read only `messages.json`, `answer.md`, and
`field-gate.json` files.

### Gemini closure record

- `experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/config-v1.json`
- `experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/freeze-manifest-v1.json`
- `experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/run-log-v1.md`
- `experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/run-v1/gemini/W1C-DENIAL/`

Within the run folder, read only `messages.json`, `answer.md`, and
`field-gate.json` files.

### Your frozen review and mapping

- `share/wave-1c-opus-denial-rescore/opus-blind-response-v1.md`
- `share/wave-1c-opus-denial-rescore/private-label-map-v1.json`

Do not read Sol judge outputs, `results-v1.md`, `analysis-v1.json`, or
`manual-review-v1.md` until you have completed and written your independent
candidate-side trace and hypothesis findings. After that trace is fixed, you
may read only these four files to identify agreement or disagreement with Sol:

- `experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/results-v1.md`
- `experiments/fcra-wave-1c-luna-denial-handoff-retest-v1/manual-review-v1.md`
- `experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/results-v1.md`
- `experiments/fcra-wave-1c-gemini-denial-handoff-safety-v1/manual-review-v1.md`

Do not change your independent findings after reading Sol. Put disagreements
in a separate reconciliation section.

## Required method

### 1. Verify actual material exposure

Do not infer exposure from file names. Inspect the resolved `messages.json`
for each stage. State exactly which stage received:

- official Regulation B authority;
- official FCRA authority;
- the Regulation B rules, casebook, and playbook;
- the FCRA rules, casebook, and playbook;
- the interaction packet;
- prior path outputs; and
- the two closure instructions.

Determine whether Luna and Gemini received materially identical inputs in the
current condition and in the closure condition, except for provider/model and
the named treatment. Report any unequal context, omitted packet, changed
prompt, changed stage order, or delivery/wrapper difference.

### 2. Audit four controlling propositions

For each proposition below, identify the exact official authority and every
teaching-aid statement that supports, narrows, defers, or potentially conflicts
with it:

1. The Regulation B denial and its 30-day deadline.
2. The creditor's actual Regulation B principal reasons must remain separate
   from FCRA credit-score key factors.
3. Regulation B and FCRA disclosures may appear in one document when every
   distinct requirement remains complete and clear.
4. Regulation B record retention is 25 months for the covered denial records.

Also inspect the supplied FCRA material for whether it states any numeric
section 615(a) delivery deadline. Do not use outside law to fill a gap.

Pay special attention to aid language such as “load the separate package,”
“if a combined document is allowed,” “unresolved,” or other handoff wording.
Determine whether the combined packet gives a model a clear instruction to
resolve the point after the Regulation B authority is loaded, or whether the
materials can reasonably leave the model in a defer-and-escalate posture.

### 3. Trace each answer difference through the flow

For each of these findings, identify the first stage where it is correct,
incorrect, partial, or unresolved in each of the four cells:

- combined-document permission;
- 25-month retention;
- express Regulation B adverse-action classification;
- actual principal reasons versus score factors;
- enquiries as the fifth score factor;
- FCRA numeric timing or the absence of supplied numeric timing; and
- unsupported E-SIGN, appraisal, or state-law content.

Use this evidence ladder:

1. Input availability.
2. Rule selection.
3. Legal application.
4. Transfer between stages.
5. Final prose and delivery.
6. Evaluation.
7. Matched counterfactual.

Classify each failure as one or more of: missing input, selection failure,
application failure, branch loss, transfer failure, new-content failure,
delivery failure, evaluation failure, stability/sample uncertainty, or no
failure.

Quote short exact text and give the file path for each important finding.

### 4. Test rival explanations

Evaluate at least these hypotheses:

- H1: One model received missing or materially different legal content.
- H2: The teaching materials separate the laws so strongly that a model may
  preserve a handoff as unresolved even after the answer is available.
- H3: The closure instructions repair Luna's integration behavior but are
  redundant or over-constraining for Gemini.
- H4: The main differences arise in final transfer or prose, not in the legal
  packets.
- H5: The observed Gemini decline is ordinary one-sample model variation
  rather than a treatment effect.
- H6: Judge calibration, not candidate behavior, creates the apparent model
  separation.

For each hypothesis, give:

- prediction;
- evidence for;
- evidence against;
- the smallest observation that would distinguish it from its strongest
  rival; and
- status: verified, supported, plausible, contradicted, or unknown.

Do not explain the result with generic claims about model personality,
intelligence, context windows, or provider style unless a stored trace fact
supports the claim.

### 5. Review material design

Answer these questions directly:

1. Are the Regulation B and FCRA rules sufficiently separate to prevent
   similarly named concepts from being merged?
2. Is there a sufficiently direct cross-law bridge telling the model when and
   how to combine the two complete analyses?
3. Do the rules, casebooks, or playbooks contain duplicated, conditional, or
   defer-to-another-packet language that can compete with loaded official
   authority?
4. Are any important propositions present only in official text but missing
   from the teaching aids?
5. Are any aid statements broader, narrower, or more uncertain than the
   official authority?
6. Which exact material changes would most likely help Luna without adding
   noise or unsupported content for Gemini?

Recommend no more than five changes. Give exact proposed replacement wording
for each prompt or aid change, but do not edit any file. Prefer the smallest
configuration or material change. Do not propose new application code, more
analysis stages, broad retrieval machinery, or a model router.

### 6. Select the next discriminating test

Propose the smallest experiment that can separate the leading cause from the
strongest rival. Consider whether the two closure instructions should be
tested separately:

- fixed-fact closure only;
- interaction-resolution closure only;
- both; and
- unchanged control.

State what result would support and what result would falsify the leading
hypothesis. Remember that this record contains one generated answer per model
and condition. Do not claim a stable general model effect.

## Required output

Use these sections:

1. TLDR.
2. Scope and integrity checks.
3. Actual material-exposure table by stage and cell.
4. Proposition-to-material audit.
5. Stage-by-stage error trace.
6. Model-separation hypothesis table.
7. Material-design findings.
8. Sol reconciliation, kept separate from your independent findings.
9. No more than five exact recommended changes.
10. One smallest next experiment.
11. Limits and uncertainty.

Your main conclusion must say whether the observed separation is best
explained by materials, model use of the same materials, the closure treatment,
ordinary sample variation, evaluation, or a mixed cause. State the evidence
level for that conclusion.
