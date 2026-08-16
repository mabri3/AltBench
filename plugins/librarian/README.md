# Librarian

Librarian is a bounded, repository-local AltBench research-transport plugin. It
searches a fixed local catalog of 17 Regulation B, ECOA, FCRA, and Regulation V
authorities. It returns official-source URLs and short routing notes without a
network call or model call. Historical records are retained for provenance. A
withdrawn record is excluded from ordinary topical discovery and is returned only
for an exact citation request with a withdrawal warning.

This catalog is not complete. Its summaries and nine issue cards are unreviewed
routing help. They are not legal authority or legal conclusions. Read the
fetched official source before analysis.

## Search-layer boundary

Librarian performs discovery first. It returns a likely official URL. AltBench's
existing source loader then fetches the exact source and records its final URL,
text, hash, and provenance. Only after loading does Memory decide what later
model calls see:

- `full_context` supplies all loaded source text.
- `lexical_tools` lists, searches, and reads bounded slices of loaded text.
- `plugin:semantic-retrieval`, if separately enabled, embeds and ranks chunks
  from already loaded sources. It does not search Librarian's catalog.

## Prepare and test

From this directory:

```sh
uv lock --project .
uv sync --project .
uv run --project . pytest -q
```

The plugin has no runtime dependency. Its locked development environment adds
only Pytest and its test dependencies.

## Protocol

Send one JSON line on standard input:

```json
{"protocol_version":1,"id":"request-id","operation":"search","settings":{"max_results":5},"payload":{"query":"credit report adverse action notice"}}
```

A successful response is one JSON line:

```json
{"protocol_version":1,"id":"request-id","ok":true,"result":{"hits":[{"title":"15 U.S.C. 1681m — Requirements on users of consumer reports","url":"https://www.govinfo.gov/link/uscode/15/1681m?link-type=html","snippet":"FCRA · statute · Unreviewed routing help only; read the fetched official source before analyzing adverse-action notice questions."}],"external_calls":0,"errors":[]},"metrics":{"tokens":0,"cost":0}}
```

Direct example:

```sh
printf '%s\n' '{"protocol_version":1,"id":"example","operation":"search","settings":{"max_results":5},"payload":{"query":"15 USC 1681m"}}' | .venv/bin/python src/plugin.py
```

Unsupported queries return a successful response with no hits, zero external
calls, and a short message to continue with available evidence. Invalid input
returns one bounded protocol error.

## Run-only Harness example

Use this only as an unsaved Harness editor change for an experimental run:

```toml
[research]
transports = ["plugin:librarian", "builtin:official_federal"]
mode = "fallback"
selection = "first_fetchable"

[plugins.librarian]
max_results = 5
```

The checked-in `config/harness.toml` remains unchanged and does not enable
Librarian. A ready plugin is still experimental. Readiness is not promotion.
