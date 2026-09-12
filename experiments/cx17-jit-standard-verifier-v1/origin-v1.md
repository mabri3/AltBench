# CX-17 law-neutral verifier rerun — Origin

Status: **frozen**

## Decision at stake

Decide whether a law-neutral, evidence-threshold verifier can improve stored
JIT answers without the broad verifier's treatment-caused errors.

## User request

On 2026-08-23, the user authorized reuse of the exact generated JIT maps and
answers from `cx17-jit-verifier-v1`, followed by the proposed standard
verifier, constrained revision, and Sol Medium grading.

## Prior evidence

The broad verifier scored `97.075` against JIT-only `97.950`. It repaired one
N3 actor-and-duty error but created an N4 notice error and reopened fixed facts
on CX-17. The main defect began in the verifier ledger, not only in final
transfer.

## Changed mechanism

The new verifier is law-neutral. It uses the same claim checks for any legal
domain. It may authorize a change only when an exact fixed fact or exact
supplied source passage proves the need. Possible exceptions, unresolved
questions, style preferences, and unsupported prudent-review ideas cannot
authorize a rewrite. The final revision must make only authorized changes and
otherwise preserve the exact JIT answer.

## Boundary

This is a prompt-only process probe. It does not regenerate the JIT maps or
answers, create new questions, change the application, promote a verifier,
claim lawyer review, commit, push, deploy, or communicate externally.
