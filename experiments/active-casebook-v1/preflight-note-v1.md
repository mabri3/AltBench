# Active Casebook Version 1 Preflight Note

The frozen runner's first `--check-only` call stopped before any paid model
call. Its final assertion treated the appearance of an official source title
inside the casebook as proof that the official source was loaded. That test was
too broad because the casebook legitimately names legal provisions.

The candidate packet constructors were not changed. The separate read-only
`preflight_active_casebook_v1.py` verifier checks source-ID headers, complete
official source bodies, aid IDs, exact stored drafts, memo placement, live
models, specialist order, and judge-label balance. Preserve both results as the
append-only preflight history.

