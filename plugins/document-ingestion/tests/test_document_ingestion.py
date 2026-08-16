from __future__ import annotations

import base64
import hashlib
import json
import subprocess
import sys
from io import BytesIO
from pathlib import Path

import pytest
from docx import Document
from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen.canvas import Canvas


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN_ROOT / "src"))

from document_ingestion import DOCX_MEDIA_TYPE, PDF_MEDIA_TYPE, handle_request  # noqa: E402


def _pdf_bytes(text: str | None = None) -> bytes:
    stream = BytesIO()
    canvas = Canvas(stream)
    if text is None:
        image = Image.new("RGB", (8, 8), "black")
        canvas.drawInlineImage(image, 72, 700, width=72, height=72)
    else:
        canvas.drawString(72, 720, text)
    canvas.save()
    return stream.getvalue()


def _docx_bytes(*, empty: bool = False) -> bytes:
    stream = BytesIO()
    document = Document()
    if not empty:
        document.add_heading("Adverse Action Review", level=1)
        document.add_paragraph("Credit data affected the decision.")
        table = document.add_table(rows=1, cols=2)
        table.cell(0, 0).text = "Timing"
        table.cell(0, 1).text = "30 days"
    document.save(stream)
    return stream.getvalue()


def _request(raw: bytes, name: str, media_type: str, request_id: str = "fixture") -> dict:
    return {
        "protocol_version": 1,
        "id": request_id,
        "operation": "load",
        "settings": {},
        "payload": {
            "source": {
                "kind": "local_document",
                "value": base64.b64encode(raw).decode("ascii"),
                "name": name,
                "media_type": media_type,
            }
        },
    }


@pytest.mark.parametrize(
    ("raw", "name", "media_type", "expected"),
    [
        (_pdf_bytes("Regulation B notice timing"), "authority.pdf", PDF_MEDIA_TYPE, "Regulation B notice timing"),
        (_docx_bytes(), "review.docx", DOCX_MEDIA_TYPE, "Adverse Action Review\nCredit data affected the decision.\nTiming\t30 days"),
    ],
)
def test_generated_text_documents_preserve_text_and_provenance(
    raw: bytes, name: str, media_type: str, expected: str
) -> None:
    response = handle_request(_request(raw, name, media_type))

    assert response["ok"] is True
    result = response["result"]
    assert result["text"] == expected
    assert result["sha256"] == hashlib.sha256(expected.encode("utf-8")).hexdigest()
    assert result["kind"] == "local_document"
    assert result["name"] == name
    assert result["origin"] == f"local:{name}"
    assert result["final_url"] is None
    assert result["id"].startswith("source-")
    assert result["loaded_at"].endswith("Z")


def test_nested_docx_table_text_is_preserved() -> None:
    stream = BytesIO()
    document = Document()
    outer = document.add_table(rows=1, cols=1)
    nested = outer.cell(0, 0).add_table(rows=1, cols=1)
    nested.cell(0, 0).text = "Nested notice reason"
    document.save(stream)

    response = handle_request(_request(stream.getvalue(), "nested.docx", DOCX_MEDIA_TYPE))

    assert response["ok"] is True
    assert "Nested notice reason" in response["result"]["text"]


def test_encrypted_pdf_is_rejected_honestly() -> None:
    reader = PdfReader(BytesIO(_pdf_bytes("private")))
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    writer.encrypt("secret")
    stream = BytesIO()
    writer.write(stream)

    response = handle_request(_request(stream.getvalue(), "private.pdf", PDF_MEDIA_TYPE))

    assert response["ok"] is False
    assert response["error"] == "encrypted PDFs are not supported"


def test_image_only_pdf_and_empty_docx_are_rejected_honestly() -> None:
    image_only = handle_request(_request(_pdf_bytes(), "scan.pdf", PDF_MEDIA_TYPE))
    empty_docx = handle_request(_request(_docx_bytes(empty=True), "empty.docx", DOCX_MEDIA_TYPE))

    assert image_only["ok"] is False
    assert image_only["error"] == "PDF has no extractable text; it may be empty or image-only"
    assert empty_docx["ok"] is False
    assert empty_docx["error"] == "DOCX has no extractable text"


@pytest.mark.parametrize(
    ("raw", "name", "media_type", "message"),
    [
        (b"not a pdf", "broken.pdf", PDF_MEDIA_TYPE, "PDF is invalid or unreadable"),
        (b"not a docx", "broken.docx", DOCX_MEDIA_TYPE, "DOCX is invalid or unreadable"),
        (b"", "empty.pdf", PDF_MEDIA_TYPE, "document is empty"),
    ],
)
def test_invalid_and_empty_documents_are_rejected(
    raw: bytes, name: str, media_type: str, message: str
) -> None:
    response = handle_request(_request(raw, name, media_type))

    assert response["ok"] is False
    assert response["error"] == message


def test_media_type_must_match_filename() -> None:
    response = handle_request(_request(_pdf_bytes("text"), "wrong.docx", PDF_MEDIA_TYPE))

    assert response["ok"] is False
    assert response["error"] == f"DOCX media_type must be {DOCX_MEDIA_TYPE}"


def test_entrypoint_emits_one_protocol_line_for_generated_docx() -> None:
    request = _request(_docx_bytes(), "standalone.docx", DOCX_MEDIA_TYPE, "standalone")
    completed = subprocess.run(
        [sys.executable, str(PLUGIN_ROOT / "src" / "plugin.py")],
        input=json.dumps(request) + "\n",
        text=True,
        capture_output=True,
        check=True,
        cwd=PLUGIN_ROOT,
    )

    assert completed.stderr == ""
    assert len(completed.stdout.splitlines()) == 1
    response = json.loads(completed.stdout)
    assert response["protocol_version"] == 1
    assert response["id"] == "standalone"
    assert response["ok"] is True
    assert "Credit data affected the decision." in response["result"]["text"]
