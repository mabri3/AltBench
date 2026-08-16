from __future__ import annotations

import base64
import binascii
import hashlib
from datetime import UTC, datetime
from io import BytesIO
from pathlib import PurePath
from typing import Any, Mapping


PROTOCOL_VERSION = 1
MAX_DOCUMENT_BYTES = 10 * 1024 * 1024
MAX_EXTRACTED_TEXT_BYTES = 700_000
MAX_NAME_CHARS = 255
PDF_MEDIA_TYPE = "application/pdf"
DOCX_MEDIA_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"


def _utc_now() -> str:
    return datetime.now(UTC).isoformat().replace("+00:00", "Z")


def _source_id(kind: str, origin: str, digest: str) -> str:
    identity = "\0".join((kind, origin, "", digest))
    return "source-" + hashlib.sha256(identity.encode("utf-8")).hexdigest()[:20]


def _validated_name(value: Any) -> tuple[str, str]:
    if not isinstance(value, str):
        raise ValueError("document name must be text")
    name = value.strip()
    if (
        not name
        or len(name) > MAX_NAME_CHARS
        or name != PurePath(name).name
        or "/" in name
        or "\\" in name
        or any(ord(character) < 32 for character in name)
    ):
        raise ValueError("document name must be a plain filename of at most 255 characters")
    suffix = PurePath(name).suffix.casefold()
    if suffix not in {".pdf", ".docx"}:
        raise ValueError("document name must end in .pdf or .docx")
    return name, suffix


def _decode_document(value: Any) -> bytes:
    if not isinstance(value, str):
        raise ValueError("document value must be base64 text")
    if not value:
        raise ValueError("document is empty")
    maximum_encoded = ((MAX_DOCUMENT_BYTES + 2) // 3) * 4
    if len(value) > maximum_encoded:
        raise ValueError("document exceeds 10 MiB size limit")
    try:
        raw = base64.b64decode(value, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("document value is not valid base64") from exc
    if not raw:
        raise ValueError("document is empty")
    if len(raw) > MAX_DOCUMENT_BYTES:
        raise ValueError("document exceeds 10 MiB size limit")
    return raw


def _extract_pdf(raw: bytes) -> str:
    from pypdf import PdfReader

    try:
        reader = PdfReader(BytesIO(raw), strict=True)
    except Exception as exc:
        raise ValueError("PDF is invalid or unreadable") from exc
    if reader.is_encrypted:
        raise ValueError("encrypted PDFs are not supported")
    if not reader.pages:
        raise ValueError("PDF contains no pages")
    pages: list[str] = []
    try:
        for page in reader.pages:
            pages.append((page.extract_text() or "").strip())
    except Exception as exc:
        raise ValueError("PDF text extraction failed") from exc
    text = "\n\n".join(page for page in pages if page)
    if not text.strip():
        raise ValueError("PDF has no extractable text; it may be empty or image-only")
    return text


def _cell_text(cell: Any) -> str:
    parts = [paragraph.text.strip() for paragraph in cell.paragraphs if paragraph.text.strip()]
    for table in cell.tables:
        for row in table.rows:
            cells = [_cell_text(nested_cell) for nested_cell in row.cells]
            if any(cells):
                parts.append("\t".join(cells).rstrip())
    return "\n".join(parts)


def _extract_docx(raw: bytes) -> str:
    from docx import Document
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    try:
        document = Document(BytesIO(raw))
    except Exception as exc:
        raise ValueError("DOCX is invalid or unreadable") from exc
    blocks: list[str] = []
    try:
        for item in document.iter_inner_content():
            if isinstance(item, Paragraph):
                text = item.text.strip()
                if text:
                    blocks.append(text)
            elif isinstance(item, Table):
                for row in item.rows:
                    cells = [_cell_text(cell) for cell in row.cells]
                    if any(cells):
                        blocks.append("\t".join(cells).rstrip())
    except Exception as exc:
        raise ValueError("DOCX text extraction failed") from exc
    text = "\n".join(blocks)
    if not text.strip():
        raise ValueError("DOCX has no extractable text")
    return text


def _bounded_text(text: str) -> str:
    if len(text.encode("utf-8")) > MAX_EXTRACTED_TEXT_BYTES:
        raise ValueError("extracted text exceeds 700,000-byte output limit")
    return text


def load_source(source: Any) -> dict[str, Any]:
    if not isinstance(source, dict):
        raise ValueError("source must be an object")
    if source.get("kind") != "local_document":
        raise ValueError("source kind must be local_document")
    name, suffix = _validated_name(source.get("name"))
    media_type = source.get("media_type")
    expected_media_type = PDF_MEDIA_TYPE if suffix == ".pdf" else DOCX_MEDIA_TYPE
    if media_type != expected_media_type:
        raise ValueError(f"{suffix[1:].upper()} media_type must be {expected_media_type}")
    raw = _decode_document(source.get("value"))
    text = _bounded_text(_extract_pdf(raw) if suffix == ".pdf" else _extract_docx(raw))
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    origin = f"local:{name}"
    return {
        "id": _source_id("local_document", origin, digest),
        "kind": "local_document",
        "name": name,
        "origin": origin,
        "final_url": None,
        "text": text,
        "sha256": digest,
        "loaded_at": _utc_now(),
    }


def handle_request(request: Any) -> dict[str, Any]:
    request_id = request.get("id") if isinstance(request, dict) else None
    response: dict[str, Any] = {"protocol_version": PROTOCOL_VERSION, "id": request_id}
    try:
        if not isinstance(request, dict) or request.get("protocol_version") != PROTOCOL_VERSION:
            raise ValueError("unsupported protocol_version")
        if not isinstance(request_id, str) or not request_id:
            raise ValueError("request id must be non-empty text")
        if request.get("operation") != "load":
            raise ValueError("unsupported operation")
        settings = request.get("settings", {})
        payload = request.get("payload", {})
        if settings != {}:
            raise ValueError("document-ingestion accepts no settings")
        if not isinstance(payload, Mapping):
            raise ValueError("payload must be an object")
        result = load_source(payload.get("source"))
        response.update(
            {"ok": True, "result": result, "metrics": {"tokens": 0, "cost": 0}}
        )
    except ValueError as exc:
        response.update({"ok": False, "error": str(exc), "metrics": {"tokens": 0, "cost": 0}})
    return response
