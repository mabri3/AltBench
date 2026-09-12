# SQLite Adaptive Packet Selection Sol High V1 — Origin

Status: **frozen before treatment calls**

## Decision at stake

Did Luna Medium fail because final packet selection needs greater model
capability, or because the unchanged free-form selection method is inadequate?

## Prior evidence

The matched packet-selection experiment proved that adequate 8,000-character
packets exist for all four questions. Stored A1 led at `0.583333`; Luna
selection L1 scored `0.497222`. L1 recovered `RB-02:RB-STAGED-SYSTEM` but caused
material losses. This experiment changes only selector model and effort.

## Unresolved question

Can one fresh `chatgpt / gpt-5.6-sol / high` call per question preserve A1 and
repair the transfer failure when it receives the exact Luna-visible input?

## Limits

This is four model calls on previously tested questions. It is a capability
diagnostic. It is not stability, answer-quality, or production evidence.
