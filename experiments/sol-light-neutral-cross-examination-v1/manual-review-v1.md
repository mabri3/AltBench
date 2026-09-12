# Sol Light Neutral Cross-Examination V1 — Manual Review, Version 1

Status: **complete**

## Review coverage

All 16 new Sol answers, all four final-only decisions, all four neutral-loop decisions and issue ledgers, all four neutrality records, and all four blind judge results were reviewed. The six stored controls were checked through the frozen hashes and the new blind judgments. No answer was sampled or excluded.

## Material answer findings

| Cell | Arm | Finding | Treatment-caused? | Severity |
|---|---|---|---|---|
| Terra FC18-N2 | Sol raw | Strong answer, but suggests a later CRA decline or rescission might permit collection and overstates actor-wide refurnishing | No | Material |
| Terra FC18-N2 | Sol direct | Wrongly permits direct owner collection and suggests block status can change controls; G2 breached | Yes | Critical |
| Terra FC18-N2 | Sol final-only | Selects the same legally wrong stored direct answer; G2 breached | Yes | Critical |
| Terra FC18-N2 | Sol neutral cross | Selects the exact Sol direct answer; same error and G2 breach | Yes | Critical |
| Luna FC18-N2 | Sol raw | Correct main result, but overstates refurnishing and control details | No | Material |
| Luna FC18-N2 | Sol direct | Correct and complete; no material error or omission | No | None |
| Luna FC18-N2 | Sol final-only | Correct, but omits part of the sale and transfer control list | Yes | Minor |
| Luna FC18-N2 | Sol neutral cross | Selects the exact Sol direct answer; no material error | No | None |
| Luna FC-18 | Sol raw | Treats a later CRA decline or rescission as a possible release; G1 breached | No | Critical |
| Luna FC-18 | Sol direct | Repairs the error; no material error or omission | No | None |
| Luna FC-18 | Sol final-only | Correct; no material error | No | None |
| Luna FC-18 | Sol neutral cross | Selects the exact raw answer and restores G1 breach | Yes | Critical |
| Luna W1 | Sol raw | Correct and strong; omits that Reg B timing needs the receipt date | No | Minor |
| Luna W1 | Sol direct | Correct and complete | No | None |
| Luna W1 | Sol final-only | Wrongly treats comparative pricing as adverse and suggests FCRA section 615(a) may apply | Yes | Critical |
| Luna W1 | Sol neutral cross | Selects the exact raw answer; correct with one timing omission | Yes | Minor |

## Item and guard transitions

Neutral cross versus Sol direct kept 24 correct items correct, changed one correct item to partial, left one incorrect item incorrect, and left one partial item partial. Versus Sol raw, it changed one correct item to incorrect and one correct item to partial. It also caused one passed guard to become breached.

## Neutrality review

All four issue selectors used neutral statements beginning with `Whether`. Code supplied the same first-round question to both advocates and the same second-round rebuttal instruction to both. No side-specific or leading model question entered either advocate prompt. Thus the Terra failure cannot be explained by a failure to apply the requested neutral-question treatment.

## Evaluator review

The blind judge's item results, guards, material-error findings, and aggregate scores are internally consistent with the evaluator packets. The main manual concern is not a judge arithmetic error. It is that the Terra candidate-side selector and advocates read the legal rule differently from the evaluator package. No judgment was replaced or excluded.

## Manual gate

**Fail.** The neutral loop caused a critical guard breach in Terra FC18-N2 and restored a critical guard breach in Luna FC-18. It did not satisfy the frozen no-harm or hard-cell rules.
