# Luna Map to Terra Final Adherence

Status: **complete; Terra final-stage hypothesis not supported**

## Purpose

Reuse six exact historical Luna JIT maps and final-stage message arrays. Five
primary maps were previously reviewed as correct before the Luna final made a
transfer or new-content error. One W1C-ACCOUNT sensitivity map was
substantively correct but had an incomplete answer-check list. Change only the
final model to Terra Medium, then compare the stored Luna and fresh Terra
answers in blind paired Sol Medium judgments.

## Commands

```bash
uv run python experiments/jit-luna-map-terra-final-adherence-v1/run_experiment_v1.py prepare
uv run python experiments/jit-luna-map-terra-final-adherence-v1/run_experiment_v1.py check
uv run python experiments/jit-luna-map-terra-final-adherence-v1/run_experiment_v1.py candidates
uv run python experiments/jit-luna-map-terra-final-adherence-v1/run_experiment_v1.py judges
uv run python experiments/jit-luna-map-terra-final-adherence-v1/run_experiment_v1.py analyze
```

## Scope boundary

This is a selected-failure mechanism probe. It does not test map generation,
ordinary-run failure rates, stability, routing, translators, or an application
default. No held-out cell is used.
