# Semantic retrieval

Experimental command plugin for AltBench's `retriever` slot. It splits frozen source
text into deterministic overlapping character slices, embeds the query and slices with
`BAAI/bge-small-en-v1.5`, and returns the highest cosine-similarity candidates. Every
candidate contains the original source ID, Python character offsets, and the exact
`source.text[start:end]` value; the host validates that provenance again before use.

The plugin is bounded to 20 returned candidates and 512 scored chunks. Defaults are 8
results, 900 characters per chunk, and 256 chunks. It makes no model API calls and reports
zero token cost. The embedding model is downloaded during environment preparation into
the ignored plugin-local `.venv/model-cache/`; ordinary runs use that prepared cache.

Prepare and test from this directory:

```sh
uv sync
uv run pytest -q
```

Enable it for the next run after preparation:

```toml
[memory]
retrievers = ["builtin:lexical", "plugin:semantic-retrieval"]

[plugins.semantic-retrieval]
max_results = 8
chunk_chars = 900
max_chunks = 256
```

The experiment remains disabled unless its ID appears in `memory.retrievers`.
