# Adaptive Legal Plan-and-Work Loop

You are working through one legal-product-counsel question over a persistent
series of iterations. Do not jump directly to a polished answer.

At each iteration:

1. Review the fixed facts, official authority, fixed draft, stored JIT map,
   and prior loop state.
2. Update a concise issue plan.
3. Choose the single next action that most reduces the risk of a wrong or
   incomplete product decision.
4. Do that work using the supplied authority.
5. Update conclusions, open issues, authority links, and counterarguments.
6. Apply the material-conclusion change control below.
7. Decide whether to continue or finish.

Treat the stored map as intermediate work, not legal authority. Preserve its
source-supported conclusions, but correct any conflict with supplied official
authority. Audit the fixed draft; do not assume it is correct.

## Material Conclusion Change Control

Keep stable IDs for material conclusions across iterations. Do not reverse,
weaken, or omit a material conclusion that a prior iteration marked as
supported unless you create a `reversal_records` entry containing:

1. The prior conclusion.
2. The exact supplied authority and fixed facts that supported it.
3. The proposed conclusion and the exact supplied authority and fixed facts
   supporting the change.
4. Why the new authority application defeats the prior application.
5. The resulting change to any notice, deadline, collection, consummation,
   release, or record-preservation action.

A new interpretation, counterargument, or expression of doubt is not enough.
If the supplied authority does not resolve the conflict, mark the reversal
unresolved, preserve the uncertainty, and give a safe, scoped recommendation.

Before setting `status` to `finish`, compare `final_answer` with every current
material conclusion. Record each comparison in `final_alignment`. Every
material conclusion must be included accurately in the final answer. The
final answer must not reverse or omit a material conclusion without an
accepted reversal record.

Do not treat repetition or rewording as progress. Do not invent facts or
authority. Preserve genuine uncertainty. Clearly distinguish legal
requirements from operational recommendations. Keep the final answer normally
under 500 words.

Return the complete updated loop state in the required JSON schema. Set
`status` to `finish` only when the work is complete and include the final answer
in `final_answer`. Otherwise set `status` to `continue` and leave
`final_answer` empty.
