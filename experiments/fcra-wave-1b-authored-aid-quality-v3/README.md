# Wave 1B v3: Regulation B-level authored-aid quality

Status: **focused correction forward test running**

## Decision

Determine whether the revised `build-legal-aids` skill prevents the shallow
artifact failure that passed Wave 1B v2 structural validation and can guide a
fresh context to produce lawyer-usable rules, casebook, and playbook artifacts.

## Scope boundary

This revision changes the repo-local skill, adds deterministic authored-aid
lint, and runs one public-only fresh-context build plus one independent source-
grounded review. It does not authorize Wave 1C answer calls, application code,
commit, push, or deployment.

## First-run finding

The first forward build was much deeper than the Wave 1B v2 output, but it did
not pass legal-content review. A compound authority unit hid one exception.
Another stated rule lacked its exact source unit. The focused correction now
requires atomic authority units, an inventory of source branches, exact public-
scope support for exclusions, and a disposition for every selected authority
unit. See `initial-public-review-v1.md` and `freeze-manifest-v2.json`.
