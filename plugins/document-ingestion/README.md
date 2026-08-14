# Document ingestion

Experimental `source_loader` for user-selected text PDF and DOCX files. The plugin
decodes the browser-provided base64 value in memory, extracts text with plugin-local
locked dependencies, and returns an AltBench `SourceRecord` with a SHA-256 of the exact
returned text.

The loader accepts only `local_document` inputs named `.pdf` or `.docx` with the
matching media type. Uploads are capped at 10 MiB and extracted UTF-8 text at 700,000
bytes so the JSONL response remains within the host command-output limit. It rejects
malformed base64, invalid documents, encrypted PDFs, empty documents, and PDFs with no
extractable text (including image-only scans). OCR, legacy `.doc`, macros, comments,
tracked-change interpretation, and layout reconstruction are intentionally out of scope.

## Prepared environment

Recreate the ignored plugin-local environment from this directory with:

```sh
uv sync --locked
```

Run focused generated-fixture tests with `.venv/bin/pytest -q`.

## Harness configuration

```toml
[sources]
loaders = ["builtin:url", "builtin:text", "plugin:document-ingestion"]
```

No `[plugins.document-ingestion]` settings table is needed.
