# Polaris VALL Regulation B Comparison

Status: **complete with three degraded verifier cells**

## Decision

VALL is the observed and consistent Polaris quality leader: 86.31 versus 64.36
for Raw, with 19 wins in 20 paired matters. It is not yet reliable because four
VALL answers remained below 80 and RB-10 kept a critical age-scoring error.

## Purpose

Measure whether the accepted VALL packet and two-pass flow improve the exact
Polaris raw answers on the same 20 frozen Regulation B matters.

## Standard record

Start with `results-v1.md`. The standard origin, protocol, source coverage,
freeze, run log, analysis, manual review, and results files are in this
directory. `analysis-v1.json` includes the recorded degraded-verifier integrity
correction.

## Scope boundary

This experiment changed no application code, packet default, routing, or
deployment.

