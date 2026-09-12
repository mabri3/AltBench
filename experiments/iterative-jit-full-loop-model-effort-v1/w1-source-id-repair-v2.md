# W1 Source-ID Repair V2

V1 exposed the full counteroffer packet under wrapper ID `W1C-PACKET`.
Candidate maps and one verifier instead used packet/question labels such as
`W1CCOUNTEROFFER-N4`. The host therefore recorded unknown-source warnings and,
in one cell, discarded a material verifier finding only because its otherwise
traceable source label was not the wrapper ID. This makes all three V1 W1
full-loop treatments invalid for the completion-gate test.

Preserve V1. Reuse its exact frozen one-pass answers and maps. Rerun only the
three W1 full-loop treatments in a separate run root. For validation, expose
the same exact packet text under the wrapper ID, the observed question-label
aliases, and the frozen evaluator authority-unit labels. This changes no legal
text, candidate prompt, one-pass output, model, effort, loop bound, or judge.
Use V2 W1 full-loop outputs in final and trajectory judging.
