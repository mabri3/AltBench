# Browser search

Experimental browser-backed `research_transport` for AltBench. It launches the
plugin-local Playwright Chromium build for one bounded DuckDuckGo HTML search and
returns title, final target URL, and snippet for at most the configured number of
results. It is intended as an ordered fallback, not the default search path.

## Prepared environment

The committed lock file and ignored `.venv` keep the browser dependency separate from
AltBench. Recreate the prepared environment from this directory with:

```sh
uv sync --locked
PLAYWRIGHT_BROWSERS_PATH=.venv/browsers .venv/bin/playwright install chromium
```

The plugin accepts `max_results` from 1 to 10 (default 5) and `timeout_seconds` from
1 to 20 (default 15). Queries are limited to 500 characters. Each invocation performs
at most one browser navigation and emits one protocol-v1 JSON line. Search blocking,
navigation failure, or an empty result page returns an honest empty `hits` list plus
bounded `errors` diagnostics; it never fabricates a result.

## Harness configuration

```toml
[research]
transports = ["builtin:official_federal", "plugin:browser-search"]
mode = "fallback"

[plugins.browser-search]
max_results = 5
timeout_seconds = 15
```

Run focused tests with `.venv/bin/pytest -q`.
