# Manual Review V1

- Confirmed all 12 matched pairs and 24 final answers exist.
- Confirmed all 17 valid full-loop snapshots exist and have judgments.
- Confirmed candidate prompts contain no private item, guard, reference-answer,
  score, or judge material.
- Confirmed every valid full-loop map is structurally valid.
- Confirmed V1 W1 source-label mismatch and preserved all affected calls.
- Confirmed V2 changed only W1 source-ID aliases over the same packet hash and
  reran only the three W1 treatments.
- Confirmed final W1 judging uses V2 treatment outputs and the original exact
  one-pass outputs.
- Read the Terra Medium FC18-N2 verifier, both loop states, and final judgment.
  The critic, not retrieval, introduced the direct-collection error.
- Read the Terra Medium W1 state and final judgment. The main reconsideration
  corrected the FCRA adverse-action branch before verifier acceptance.
- Confirmed three full-loop final profiles contain a critical guard breach.
- Confirmed identical-answer repeat judgments vary by up to 5.10 points.
- Decision: do not promote. Test an evidence-first disputed-branch gate next.
