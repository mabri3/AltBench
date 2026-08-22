# Origin — Version 1

## Product decision

Which verifier configuration produces the best legal answer across different
Regulation B notice problems when the needed law is supplied?

The tested conditions are verifier alone (`V`), verifier plus rules (`VR`),
verifier plus casebook (`VC`), verifier plus playbook (`VP`), and verifier plus
all three (`VALL`). Each is tested with a clean relevant-section authority dose
and a question-specific oracle dose.

## Prior evidence

The prior H1/H2/H3/H5 factorial completed 252 candidate calls across Luna,
Gemini, and DeepSeek. After replacing repository-visible judgments with neutral
judgments, the all-model aid means were V `93.515`, VR `94.315`, VC `90.550`,
VP `90.986`, and VALL `93.413`. For Luna and Gemini only, VALL had the highest
pooled absolute score at `96.453`, while the per-model leaders differed: Luna
favored VALL and Gemini favored V.

That evidence does not establish a stable overall winner. The old questions
were repeated benchmark families, one source packet had previously lacked law
for another excluded question, and casebook/playbook treatments reopened fixed
facts in some cells. The user therefore asked for a new pass on additional
answerable-now questions, with all five conditions retained.

## User direction and disagreement resolved

The user rejected a VALL-only confirmation test. Any of the five conditions may
prove best across new matters and in combination with the prior Luna/Gemini
result. The user also required a material gate before the run: create and check
all authority and teaching materials for rule coverage, accuracy, conflict,
sloppiness, and missing facts.

The user separately clarified the selection objective. Legal-answer quality is
primary. Calls, tokens, latency, cost, and artifact effort are reported
separately; no undefined cost-quality gate can erase the quality leader.

## Why this test has priority

This is the smallest direct transfer test that can distinguish these rival
explanations:

- VALL is the most reliable all-around configuration for Luna and Gemini.
- V or VR is better because the verifier already extracts most useful signal.
- Casebook or playbook helps on matching matters but causes fixed-fact branch
  expansion elsewhere.
- The best aid differs by model or authority dose.
- The prior ranking was question-specific and does not transfer.

## Boundaries

- New experiment-local questions, sources, aids, prompts, runners, model calls,
  judgments, analysis, and control-plane records are authorized.
- Luna Medium and Gemini Flash Medium are the candidate population. DeepSeek is
  prospectively excluded because the user is considering removing it; its prior
  artifacts are preserved.
- No application code, application default, shared prompt change, commit, push,
  deployment, or Opus call is authorized.
