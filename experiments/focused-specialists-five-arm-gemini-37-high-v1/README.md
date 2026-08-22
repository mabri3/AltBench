# Gemini 3.7 Flash High Five-Arm Correction, Version 1

This directory corrects the model-selection error in the higher-deliberation
five-arm experiment. It runs only:

`antigravity / gemini-3.7-flash-high / high`

The run reuses the exact frozen questions, stored Gemini repetition-two
drafts, authority, rules, casebook, playbook, prompts, word limits, schedules,
and Sol Medium judge from the prior experiment.

The new answers are compared with:

1. the intended same-version baseline, `gemini-3.7-flash-medium / medium`; and
2. the mistaken correction lane, `gemini-3.6-flash-high / high`.

No application code or configuration changes are part of this experiment.
