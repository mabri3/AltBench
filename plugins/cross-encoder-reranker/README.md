# Cross-encoder reranker

Experimental AltBench `reranker` command plugin. It scores lexical, semantic, or
combined retrieval candidates with the fixed
`Xenova/ms-marco-MiniLM-L-6-v2` ONNX cross-encoder and returns at most
`max_results` candidates in descending model-score order. Equal scores retain
their input order. Every returned candidate keeps its exact source ID, character
bounds, and text; AltBench validates those fields against the frozen source.

The model revision is pinned in `src/plugin.py`. Runtime inference is local-only.
If the prepared model is absent or cannot load, the command returns an explicit
error envelope and no candidate scores. The host can then continue with the
unreranked candidates.

## Prepare and verify

```sh
uv sync
.venv/bin/python src/prepare_model.py
uv run pytest -q
```

Standalone invocation:

```sh
printf '%s\n' '{"protocol_version":1,"id":"demo","operation":"rerank","settings":{"max_results":1},"payload":{"query":"What notice must a creditor provide after adverse action?","candidates":[{"source_id":"reg-b","start":0,"end":41,"text":"A creditor must provide specific reasons.","score":0.2,"retriever":"lexical"},{"source_id":"other","start":0,"end":25,"text":"The office opens at nine.","score":0.8,"retriever":"semantic"}]}}' | .venv/bin/python src/plugin.py
```

## Harness TOML

```toml
[memory]
retrievers = ["builtin:lexical", "plugin:semantic-retrieval"]
reranker = "plugin:cross-encoder-reranker"
assembler = "builtin:bounded"
max_context_chars = 18000

[plugins.cross-encoder-reranker]
max_results = 8
```

The plugin is experimental and disabled unless referenced in Harness TOML.
