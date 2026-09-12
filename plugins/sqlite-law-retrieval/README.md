# SQLite law retrieval

This disabled-by-default experiment plugin uses SQLite FTS5 over the exact
`SourceRecord` values supplied by AltBench. It creates one in-memory index for
each invocation. It does not select laws or sources.

The plugin becomes active only when a run explicitly selects it. An optional
Harness configuration is:

```toml
[memory]
retrievers = ["plugin:sqlite-law-retrieval"]

[plugins.sqlite-law-retrieval]
max_results = 10
max_chunk_chars = 1800
```

This example is not present in the starter Harness.
