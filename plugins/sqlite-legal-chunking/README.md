# SQLite legal chunking retriever

Status: ready for explicit experiments and disabled by default.

This command plugin keeps the frozen SQLite FTS5 BM25 query and ranking path
and makes only the chunk boundary rule selectable.

```toml
retrievers = ["plugin:sqlite-legal-chunking"]

[plugins.settings.sqlite-legal-chunking]
max_results = 10
max_chunk_chars = 1800
chunk_mode = "legal_paragraph"
```

Supported modes are `current_1800`, `legal_paragraph`, and
`legal_subparagraph`. The plugin has no dependency, model, network, file, or
environment access. It is not present in the starter Harness.
