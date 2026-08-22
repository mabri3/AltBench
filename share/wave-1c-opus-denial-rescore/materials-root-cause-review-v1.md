# Review of Opus Wave 1C materials root-cause audit

Status: verified diagnostic finding; prior causal interpretation superseded

## Result

Opus found a material setup confound that changes the interpretation of both
closure experiments. The Luna and Gemini score differences remain valid
descriptions of the two complete configurations that ran. They do not isolate
the two declared closure rules.

The closure runners changed the first instruction for all nine stages. They
did not merely append the fixed-fact and interaction-resolution rules to the
unchanged control scaffold. Verified deletions include:

- `Use only the assigned packet.` from both law-analysis stages;
- the detailed preservation list, including authority IDs and typed handoffs,
  from both law-verification stages;
- `Resolve only interactions supported by the interaction packet.` from
  integration;
- unresolved-fact and resolved-handoff preservation from integration review;
  and
- `Compare the draft prose with the corrected record.` plus explicit source-
  boundary restoration from final accounting.

The closure experiment manifests froze the core prompt and packet hashes but
did not freeze these resolved stage instructions. The run logs therefore could
not detect the drift.

## Verified material defects

1. The Regulation B path packet stops at Comment 9(b)(2)-8. Comment
   9(b)(2)-9, which supplies the combined ECOA/FCRA document bridge, appears
   only in the interaction packet.
2. The `R7`, `C1`, and `P4` teaching aids tell the model to load a separate
   Regulation B combination rule. The separate Regulation B packet does not
   contain that rule. This can create an unsatisfiable defer-and-escalate loop.
3. Exact § 1002.12 official text is absent from every candidate packet. The
   25-month rule appears only in a teaching aid that says not to cite it.
4. The Gemini judge received a § 1002.12 evaluator supplement. The Luna judge
   did not. Absolute closure scores are therefore not directly comparable
   across those two experiments.

## Verified stage traces

- Luna current received Comment 9(b)(2)-9 at integration but still carried the
  combined-document question as unresolved. This is a selection/application
  failure influenced by conflicting handoff material, not missing authority at
  integration.
- Luna closure explicitly marked the same handoff resolved after receiving the
  interaction-resolution wording. This strongly supports that the wording
  helped. Because the rest of the scaffold also changed, it is not an isolated
  causal estimate of that wording.
- Gemini closure correctly stated at FCRA verification that the supplied FCRA
  text had no numeric deadline. Integration replaced that limit with an
  unsupported harmonization statement. This is a transfer and new-content
  failure.
- Gemini's source-free draft included E-SIGN content. The control Regulation B
  analysis removed it under `Use only the assigned packet.` The closure
  analysis retained it after that sentence was removed. This supports, but
  does not prove from one sample, a link between the scaffold rewrite and the
  Gemini regression.
- Luna closure expressly classified Regulation B adverse action in prose, then
  lost the classification during final accounting. This is a late compression
  or delivery loss.

## Correction to the prior decision

The earlier statement that the two-rule closure bundle causally repaired Luna
and slightly harmed Gemini is too strong. The verified statement is:

- the whole closure configuration improved one stored Luna generation;
- the whole closure configuration slightly reduced one stored Gemini
  generation;
- the interaction-resolution wording is a supported cause of Luna's central
  repair; and
- the wider prompt rewrite is a supported leading cause of Gemini's small
  regression.

The named two-rule effect remains unknown until a clean test holds every other
stage instruction constant.

Opus's phrase `genuine treatment effect` is acceptable only if `treatment`
means the entire changed configuration. It is not established for the two
named closure sentences alone.

## Recommendations accepted

Accept the direction of Opus recommendations C1 through C5:

1. Repair the unsatisfiable `R7` handoff and make the loaded cross-law bridge
   affirmative.
2. Restore the original source and preservation clauses. Add treatments rather
   than rewriting the scaffold.
3. Supply exact § 1002.12 candidate authority whenever retention is scored.
4. Make the source-boundary evidence field prove a real source limit rather
   than accept an outside-law recommendation.
5. Freeze and hash every resolved stage instruction before a new run.

These are recommendations only. No material, skill, runner, or application
file was changed by this review.

## Correction to Opus's proposed experiment

Do not reuse the one stored control answer in the next causal test. Opus also
requires adding § 1002.12 candidate authority before that test. That changes
the candidate context, so the stored control no longer shares the same frozen
input. A single stored control also cannot estimate ordinary candidate
variation.

The clean next probe is fresh control versus interaction-resolution-only, with
the original control scaffold restored and all stage instructions frozen. Run
both arms in the same execution window for both models. Use three generations
per model and arm if the purpose is to distinguish prompt effect from ordinary
variation. That is 12 candidate flows and two blind, within-model judge calls.
Defer the fixed-fact-only and combined arms until this confound is cleared.

Do not apply the `R7` material rewrite as an untracked extra variable in that
specific prompt-effect probe. If the decision is instead whether the artifact
repair removes the need for the prompt rule, pre-register a separate material-
repair arm.

## Evidence level

- High: stage instructions changed; packet and authority gaps; evaluator
  asymmetry; locations where propositions were lost or restored.
- Supported: interaction-resolution wording caused Luna's repair; scaffold
  deletions caused Gemini's regressions.
- Unknown: stable effect magnitude and whether either behavior repeats on a
  fresh generation or a different cross-law question.
