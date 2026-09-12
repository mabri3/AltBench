# SQLite reranker, semantic, and hybrid comparison — Protocol, Version 2

Status: **frozen after exact offline preflight; before treatment scoring**

## Decision and design

Select the observed required-authority retrieval leader among:

- C0: stored BM25 top ten;
- R1: pinned cross-encoder over BM25 ranks 1–128, returning ten;
- S1: pinned semantic model over every exact shared chunk, returning ten;
- H1: reciprocal-rank fusion of full BM25 and semantic orders, with `k=60`,
  returning ten.

Four questions by four arms give 16 analyzed cells. C0 is reused. R1 and S1
produce eight fresh model-scored cells concurrently. H1 derives four fresh
cells after S1. No V1 candidate output is used.

## V2 correction and gates

The sole V1 correction is `local_files_only=True` in the FastEmbed
constructor. Before freeze, the exact V2 runner must load the pinned snapshot
under `HF_HUB_OFFLINE=1`, embed the first frozen question and candidate, and
produce a finite cosine score with two 384-dimension vectors. This gate passed.

The shared pool must contain 444 unique current 1,800-character chunks. Stored
C0 parity must pass. Candidate runners cannot read qrels, evaluator packages,
answers, labels, or prior analysis. All outputs freeze before qrel access.

## Held constant and endpoints

Hold questions, supplied known-law subsets, sources, exact chunks, provenance,
qrels, ten results, and the 8,000-character budget fixed.

Primary endpoint: mean per-question qrel recall within 8,000 returned
characters. Secondary endpoint: recall across ten complete candidates. Report
all absolute arms, question results, qrel gains and losses, the three named
split units, returned characters, local runtime, and provenance.

## Frozen decision rule

Rank arms by primary recall, then recall at ten, then C0/R1/S1/H1 order. Always
name the observed leader.

A treatment advances to a separately authorized answer-quality test only if
its mean primary recall improves by at least `+0.10`, at least three questions
improve, no question worsens, and at least one non-split qrel is newly
recovered. Otherwise stop the exact methods. No result selects an application
default.

## Failure and scope

No automatic retry, replacement, exclusion, or V1 pooling is allowed. A
missing cell, model failure, pool mismatch, or provenance error stops V2.
There are no model API or paid calls. Do not change plugins, app code, Harness,
sources, qrels, chunking, queries, dependencies, or prior experiments. Do not
commit, push, or deploy.
