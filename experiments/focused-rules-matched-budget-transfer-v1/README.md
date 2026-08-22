# Focused Rules Matched-Budget Transfer, Version 1

This folder is a handoff package for the next experiment. It does not contain
completed candidate or judge results yet.

## Purpose

Test whether the prior focused-rules benefit came from the focused decision
instruction or merely from spending one extra model call.

The experiment compares two equal-budget memo treatments on four new,
answerable-now matters:

- `G`: generic independent second-opinion memo, then final audit.
- `R`: focused rules decision memo, then final audit.

The application is not changed. The experiment runs through direct repo-local
scripts and preserves all artifacts.

## Handoff files

- `run-experiment-prompt-v1.md`: give this to a new Codex context.
- `test-protocol-v1.md`: frozen-design requirements the new context must
  complete before calls.
- `results-v1.md`: shared result page. The runner and Opus own separate
  sections and must not overwrite each other.
- `opus-independent-review-prompt-v1.md`: give this to Opus only after the
  runner reports that the blind review package is complete.

## Independence rule

Opus must write and hash its independent review artifact before it reads the
Sol judge results, the G/R mapping, or the existing result conclusions. This
prevents the primary score from shaping the second review.

