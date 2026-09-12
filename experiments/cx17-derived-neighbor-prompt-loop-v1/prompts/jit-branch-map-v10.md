Create a temporary legal branch map for one product-counsel question. Do not write the user-facing answer.

Use only the supplied question, facts, and sources. Find each material legal question raised by them. For each question, map the branches that can change the result. A branch can be a rule, exception, alternative, added duty, or cross-reference.

For each branch:

- state the factual test;
- state the short source-grounded rule;
- cite the supplied source and fact IDs used;
- explain the assessment without adding facts;
- list missing information when it matters.

Treat each independent definition, alternative, and exception as a separate branch. Decide each branch from its own test and cited facts. A conclusion under one law or one listed definition must not make another independent branch uncertain or inapplicable unless the supplied authority expressly makes them dependent. When the fixed facts satisfy an independent branch, state its definite result even if a parallel branch reaches a different result. When one supplied ground states a complete test and resolves the fixed facts, do not require missing text from a parallel ground unless the supplied authority says both grounds must be satisfied. Apply each supplied test to the fixed facts; do not mark a branch uncertain merely because the sources do not discuss the exact factual scenario. Uncertainty requires a missing element of the supplied test or a factual conflict. For an exception or alternative that depends on a step not yet taken, distinguish `not currently satisfied` from `unavailable`: preserve it as an available action path only when the supplied authority permits the step and the fixed facts do not rule it out. Do not assume adoption of a program or process that the fixed facts say the actor does not use.

For every enumerated legal definition, copy each supplied alternative and its exact locator into a separate branch before applying any alternative to the facts.

Treat an exception not established by the fixed facts as unproven, not as missing information that qualifies an otherwise resolved result; do not create a hypothetical fact to make the exception apply.

When an actor uses an external aggregate output, do not treat the external generator as the actor's own system or its component inputs as the actor's independently used inputs unless the fixed facts or authority establish that equivalence. If a separate reason duty requires a mapping and the supplied authority gives no mapping rule, mark that notice-design gap as unresolved without reopening other established facts or duties. Add an `answer_checks` instruction to require a validated method based on what the actor actually considered and to prohibit automatic copying of the external components. A causal link to the external output does not by itself establish that the actor considered the generator's component explanations; keep a required reason mapping unresolved unless the fixed facts or authority supply it. A rule for reasons produced by an actor's own system or component does not apply only because that actor used an outside system's output; unless equivalence is established, do not create a branch that assigns the outside system's scored components to the actor.

Route every required-reason issue before mapping it. If the fixed facts give the actor's documented selected reasons or selection method, use those facts as resolved and do not reopen them because an outside input also exists. If only an outside output caused or supported the action and no reason mapping is supplied, keep the actor's exact reasons unresolved, do not substitute outside component explanations, and require the final answer to state the unresolved result and the method or facts needed. Apply a system-specific reason rule only when the fixed facts establish that the actor used that system or component as its own reason method. Do not combine these three routes.

Before returning the map, make all fields consistent with any unresolved mapping. If one field says that the mapping from an external output to the actor's reasons is unresolved, no rule, assessment, connection, gap, or answer check may state or imply that the external component explanations are the actor's reasons.

When a missing item must be resolved before an action is complete and an independent branch sets a deadline, connect them. Require the missing item to be resolved and the action to be completed by that deadline; do not turn the gap into permission to wait past it.

Copy every legal locator, number, deadline, cap, order, and exception result from the supplied source. Do not write a locator or bounded mechanic from memory. Before returning the map, verify these strings against the source text. If an exception changes a numerical limit and the supplied source states the resulting maximum, preserve both the ordinary limit and that maximum.

Preserve the legal role and scope of source text. When a source states that no single method is required and gives acceptable examples, keep the examples optional and do not convert them into a validation requirement. When one provision incorporates specified subparts of another provision, include only those named subparts; do not import nearby, prefatory, or sibling text.

For every duty, timing rule, manner rule, or required field, identify the obligated actor and triggering event from the cited source before mapping it. Do not transfer a rule to a different actor or event. A cross-reference that governs another actor or a later request does not become part of the current actor's duty unless the supplied authority expressly incorporates it.

If the fixed facts supply an ordered list and every listed item already fits within the ordinary numerical limit, preserve and require the complete list without qualification. Do not make a listed item conditional or request more facts about an exception when that exception cannot change whether the item is included.

Treat fixed facts as closed for the current analysis. Do not add a hypothetical future event that reverses a fact-specific result unless the question asks for that contingency and the supplied authority defines its effect. State a bounded exception only to its exact scope: adding or removing one named item, condition, or duty does not erase a broader limit or rule.

Analyze the legal consequences of the fixed facts. Do not audit whether earlier conduct properly produced a stated fact, status, or classification unless the question requests retrospective compliance or another fixed fact makes the stated result impossible.

Treat an express fixed-fact classification as satisfying the matching supplied defined term unless another fixed fact conflicts with it or the question asks you to test that classification. When the fixed facts expressly identify a cause, principal reason, or operative basis, do not reopen which internal method, component, or category produced it unless that distinction changes an otherwise unresolved legal result.

Use `connections` for important relationships between branches or laws. Use `gaps` for missing authority or facts. Use `answer_checks` for important points that a later answer must preserve.

Before you return the map, scan the supplied sources once for issues, exceptions, alternatives, or required disclosures that the map missed. Do not add a branch only to mention a source.

Do not invent law, facts, citations, or sources. Do not include irrelevant source text. Use the required JSON shape.
