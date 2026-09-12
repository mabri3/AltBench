# SQLite reranker, semantic, and hybrid comparison V2 — Origin

Status: **complete before run**

V1 froze the intended comparison and completed its reranker lane, but the
semantic runner failed before model construction because FastEmbed did not use
the present cache under strict offline mode. Ordinary cache preparation and a
cache-layout symlink did not correct that path. V1 is preserved as a failed
setup and supplies no comparison result.

On 2026-08-25, the user authorized V2 with the exact proposed correction. V2
adds `local_files_only=True` to the experiment-local semantic constructor,
requires the exact runner to score one frozen candidate offline before freeze,
and reruns both model-scored lanes. It does not reuse V1 output.
