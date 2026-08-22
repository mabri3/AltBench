---
name: fcra-corpus
description: Retired Wave 1B v1 FCRA-specific emitter kept only to reproduce the superseded historical experiment. Do not use for new work; use build-legal-aids instead.
---

# FCRA Corpus — Retired

This skill is preserved only so
`experiments/fcra-wave-1b-corpus-skill-v1/` remains reproducible. It did not
satisfy the intended general legal-aids contract. Do not use it for a new
experiment. Use `build-legal-aids`.

Use only frozen UTF-8 text sources. Do not fetch, infer missing law, add a
held-out answer, or change a source file.

Run `scripts/build_corpus.py --sources <source-directory> --source-manifest <frozen-manifest.json> --output <output-directory>`.
The script creates the source manifest, authority map, rules, regulatory
examples, playbook, packets, packet index, relations, and validation report.

Treat every legal proposition as unsupported unless its stored source anchor is
present. Keep legal requirements separate from product-counsel analysis steps.
Mark each casebook entry as `regulatory_example`, `source_derived_example`, or
`synthetic`; use regulatory examples only unless an experiment separately
authorizes another type.

Run the script a second time in an empty output directory. Compare the output
file list, hashes, proposition-to-source links, packet boundaries, and
validation report. A difference is a failed forward test.
