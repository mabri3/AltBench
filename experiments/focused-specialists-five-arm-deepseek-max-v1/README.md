# Focused Specialists DeepSeek Max Extension, Version 1

This one-lane extension replaces the blocked OpenCode Go attempt with the
official DeepSeek API. It repeats S0, S1, S2, P, and C on the same four matters
and exact stored DeepSeek first drafts.

The experiment uses `deepseek-v4-flash` with thinking enabled and
`reasoning_effort: max`. The transport is local to this experiment because the
current AltBench provider catalog does not yet expose DeepSeek's documented
effort control. No application code changes.
