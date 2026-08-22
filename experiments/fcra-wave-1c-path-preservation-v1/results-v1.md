# Wave 1C path-preservation repair — Results

Status: **complete; does not advance**

## Decision

Direction is mixed. Luna's repaired denial won by **+0.500**. Gemini's repaired
counteroffer lost by **-1.400**. The mean direction was **-0.450** across two
cells. Do not advance this prompt-only bundle.

| Cell | Prior | Repaired | Delta | Blind Sol preference |
|---|---:|---:|---:|---|
| Luna denial | 93.000 | **93.500** | +0.500 | Repaired |
| Gemini counteroffer | **86.100** | 84.700 | -1.400 | Prior |

The Luna repair worked as intended: it removed the unsupported cross-law
branch. The Gemini preservation record also worked as a detector. It contained
the missing specific-terms exception and full standard Regulation V content,
and the audit told the final pass to restore them. The final prose ignored that
instruction. Prompt-only preservation therefore did not solve the join.

Both repaired outputs were normal prose. Neither exposed JSON or internal
field labels. All 16 candidate calls and 2 blind Sol Medium judgments completed
on the first attempt. This is one run per affected model and one score per run.

The next change, if authorized, should be a very small mechanical completeness
gate between audit and final display. It should check required preservation
field IDs, not generate legal conclusions. Do not rerun the full experiment.
