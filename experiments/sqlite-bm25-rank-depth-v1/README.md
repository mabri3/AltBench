# SQLite BM25 rank-depth diagnostic, Version 1

This folder contains a four-question, no-model diagnostic of the complete
unchanged C0 SQLite BM25 ranking. Read `results-v1.md` first after completion.

The retrieval runner is candidate-only. The parity checker reads the prior C0
output separately. The analyzer reads private qrels only after parity passes.
