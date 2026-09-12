# Two-View Authority Reconciliation V1

This experiment reuses each model's frozen full-history and clean current-
state answers, then adds one same-model authority-first reconciliation pass.
It tests the lawyer-confirmed FC18 issue and a closed-text permitted-activity
control across four models.

Result: reconciliation repaired zero errors and caused one regression from the
full-history baseline. The exact prompt is parked. See `results-v1.md`.
