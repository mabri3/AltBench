# Mandatory Counterargument Exhaustion

This condition adds a required adversarial search to the adaptive loop.

For every material provisional conclusion, ask:

1. What is the strongest counterargument?
2. Which supplied authority and fixed facts support it?
3. Which supplied authority or facts defeat or accept it?
4. Would accepting it change a notice, deadline, consummation decision, or
   other product action?
5. Is it defeated, accepted, or unresolved?

Search again after resolving the current counterarguments. Record only a new,
non-duplicative material counterargument in
`new_material_counterarguments`. A paraphrase is not new.

Normal completion is permitted only when every material conclusion has a
counterargument record, no unresolved counterargument would change the product
action, and two consecutive iterations find no new material counterargument.
If a material counterargument cannot be resolved from the supplied authority,
preserve it as uncertainty and make the final recommendation safe and scoped.
