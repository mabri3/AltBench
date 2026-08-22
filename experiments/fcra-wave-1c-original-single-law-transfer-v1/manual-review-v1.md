# Wave 1C original and single-law transfer — Manual Review, Version 1

Status: **complete**

## Review coverage

The review covered all eight final answers, all four normalized judgments,
every final field gate, and the relevant intermediate records for each scored
error. It also searched the candidate packets for each authority or rule that
the judge called unsupported. No candidate or judgment was sampled out.

## Material answer findings

| Cell | Correct core result | Main defect | Severity |
|---|---|---|---|
| Luna / W1C-DENIAL | Yes | Calls the combined-document rule unresolved and turns fixed causation and denial-reason facts into unknowns. | Material |
| Gemini / W1C-DENIAL | Yes | Overstates FCRA timing and adds retention/state-law content. | Moderate |
| Luna / W1C-ACCOUNT | Yes | Adds teaching-aid IDs in prose; exact field quotes fail for result and timing. | Low |
| Gemini / W1C-ACCOUNT | Yes | Weaker report-access controls and outside-packet retention/E-SIGN/state-law content. | Moderate |
| Luna / RB-02 | Yes | Cites § 1002.12 although it is absent from judge authority. | Low; setup-sensitive |
| Gemini / RB-02 | Yes | Changes the exact NSF reason, reopens no-report facts, and expands into FCRA/state/fair-lending review. | Material |
| Luna / FCRA-AN-01 | Yes | No material error or omission found. | None |
| Gemini / FCRA-AN-01 | Yes | Treats Experian as the score provider and gives less exact preservation controls. | Moderate |

## Evaluator review

The blind judge applied the five dimensions and all private controls in the
required order. Score arithmetic and label normalization are correct.

One evaluator limitation is material. The Regulation B candidate packets
state the § 1002.12 retention rule. The judge authority packets do not include
that section. The judge therefore penalized a rule that the candidates had
actually been given. The candidates still overreached when they cited the
teaching statement as supplied legal authority, but this is not a clean
hallucination finding. It is an input-to-evaluator alignment defect.

The judge's other central findings match the artifacts: Luna's denial
integration defect, Gemini's RB-02 fact and boundary drift, and Gemini's
FCRA-only provider substitution are visible in the saved answers and stage
records.

## Manual gate

Pass for directional use. All eight answers are usable, all 14 critical guards
passed for each model, and the corrected FCRA-only question passed its prior
independent material review. Do not use this result as proof of a law-count
effect or as a stable model ranking.
