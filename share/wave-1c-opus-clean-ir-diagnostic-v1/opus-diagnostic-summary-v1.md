# Diagnostic Summary — Wave 1C IR-Only Clean Replication

**Step 2 diagnostic. NOT blind** — I authored the v1 review earlier in this conversation and had already read Sol's judgments and the repository analysis. Frozen Step 1 scores unchanged; all three Step 1 hashes verified.

---

## The one-paragraph answer

The experiment is causally clean and its direction survives this audit. Luna's poor control performance is caused by a **circular cross-law handoff** — the Regulation B path routes the combined-document question to FCRA, FCRA routes it back, and neither can resolve it because the deciding authority (Comment 9(b)(2)-9) only becomes visible at integration. Luna forms this deadlock in 3 of 3 replicates and clears it in only 1 of 3 controls; the instruction clears it in 3 of 3. Gemini never forms it. **The material was present in both arms** — this is a handoff failure between good analyses, not missing law.

---

## The five findings that matter

**1. `prose` is the pipeline's blind spot, and it was never examined.**
Chain order is `integration → integration_verification → prose → final_accounting`. The treatment hits stages 1, 2 and 4 — **skipping prose**. Prose has **zero authority in its prompt** and enforces the 700-word squeeze. Source-limit statements drop from integration_verification to prose in **11 of 12 cells, both arms, both models**. The treatment doesn't reinforce three times; it brackets an untreated bottleneck.

**2. I got gemini replicate 3 wrong in v1.**
My v1 review said the treated stages preserved the FCRA source boundary and only prose lost it. Wrong. The treated `integration_verification` had already fused an affirmative claim onto it:
> treatment: *"…does not specify an independent numeric deadline, **delivering the integrated notice within the Regulation B 30-day statutory window (by July 31) satisfies timing requirements**."*
> matched control: *"…do not specify a separate numeric deadline, **so timing is governed by the 30-day Regulation B requirement**."*

The overclosure **starts at a treated stage**. `manual-review-v1.md` was closer to right than I was.

**3. The "delete unresolved items" clause is largely exonerated for gemini.**
Limit statements in the integration record: luna **6→4, 5→4, 11→7** (real pruning). Gemini **1→1, 1→1, 2→2** — *exactly zero effect*. Gemini had nothing to delete. Whatever harmed gemini, it wasn't that clause.

**4. A systematic defect both I and the repository missed: the 25-month retention trigger.**
**6 of 6** luna answers state the clock runs from notification. **1 of 6** gemini answers does. Opus v1 scored required item 7 *correct* for all twelve. **Sol caught it. On this item Sol was more accurate than I was.**

**5. The models differ measurably *before* integration.**
Luna carries **4–11** source-limit statements into synthesis; gemini carries **1–2**. That ratio, visible in the stage record without reference to any score, explains both characteristic failures: luna under-closes, gemini over-closes.

---

## Answers to the fifteen questions

| # | Question | Answer |
|---|---|---|
| 1 | Causally clean? | **Yes** |
| 2 | Control/treatment matched? | **Yes, exactly** — one insertion, zero deletions, zero replacements, all six pairs |
| 3 | All law present somewhere? | **Yes** |
| 4 | All law visible where needed? | **No** — A5, A6, § 1002.12(b)(1) invisible from integration on; prose and final_accounting see none |
| 5 | Circular handoff? | **Yes — luna 3/3, gemini 0/3** |
| 6 | Luna's low control caused by it? | **Yes** — the two lowest answers are the two cells that carried it to the client |
| 7 | Why not gemini? | It never raised the question as an open handoff; 1–2 vs 4–11 limit statements |
| 8 | Treatment repaired luna? | **Yes on the target item** (3/3 vs 1/3), but it introduced leakage in 2/3 treatment finals |
| 9 | Treatment harmed gemini? | **Mildly — less than the record implies.** 2 of 4 gemini overclosures are in *control* cells |
| 10 | Did 3× repetition cause overclosure? | **Not established — the framing is wrong.** ON-ON-OFF-ON; the untreated prose gap is the better suspect |
| 11 | Wrappers caused score differences? | **Partly** — luna IR r1 drove most of Opus's negative luna comms delta. No directional bias |
| 12 | Did Sol err? | **No material legal-review error.** Consistent two-tier standards throughout. Compressed level, under-penalises wrapper defects — calibration, not error |
| 13 | Stable enough to act on? | The handoff (both directions), the stage-time gaps, the prose bottleneck, the retention asymmetry, zero guard breaches |
| 14 | Needs another experiment? | Whether the aggregate deltas are real; whether materials alone reproduce the benefit; whether "close" or content drives gemini's overclosure; transfer |
| 15 | Default now? | **Neither shared nor model-specific.** Opposite directions under both judges; one question |

---

## Opus versus Sol

| | Opus (frozen) | Sol |
|---|---:|---:|
| Luna mean Δ | **+5.183** | **+4.950** |
| Gemini mean Δ | **−1.450** | **−1.667** |
| Guard breaches | 0 | 0 |
| Ranking ρ | 0.943 luna · 0.371 gemini | |

**Classification: directionally supported but differently sized.**

Five disagreements preserved. **Sol is better supported on two of them** — gemini IR r1's item 7, and required item 7 across all twelve. Both corrections would deepen Opus's gemini negative, moving me toward Sol rather than away.

---

## Next test

**Four arms, five replicates, one question, configuration only.** A = control; B = current IR string; C = **materials fix, no instruction**; D = **bounded instruction**.

- If **C alone matches B for luna** → the cause is the missing interaction rule, and the prompt instruction should be retired as a workaround.
- If **D removes gemini's overclosure while keeping luna's repair** → the cause is unbounded closure scope.
- If **A and B still cross signs over five replicates** → the aggregate effect is noise and only item-6 status is real.

**Cheaper alternative:** arm C alone, luna only, five replicates — 65 candidate calls plus one judge call. Answers *"is the instruction fixing a model or fixing a broken teaching aid?"* before anything is spent on promotion.

---

## What to leave alone

Matched-pair construction, shared upstream artifacts, counterbalanced order, hash freezing, preservation of malformed output, separate judge calls per model, the no-averaging rule, and the deliberate retention of the R7/C1/P4 defect until the materials fix is tested.

---

## Honest limits

- **Not blind**, and the frozen scores this rests on are my own.
- **My v1 review contained at least two errors found here** — item 7 scored correct for all twelve despite a systematic omission, and a wrong stage attribution for gemini r3. Both corrections move me toward Sol and the repository record. The frozen v1 scores should be read as somewhat optimistic for the treatment in the gemini lane.
- **Delta SD exceeds |mean| in both lanes**, with a sign reversal in each. The mechanism replicates; the magnitude does not.
- **The control arm is not a neutral baseline** — it holds a deliberately retained defect. "Treatment improves things" means "treatment works around a known defect."
- One question. Two judges. Three replicates.
