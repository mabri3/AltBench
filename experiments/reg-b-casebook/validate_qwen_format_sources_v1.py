"""Validate proposition identity across the three Qwen format-probe sources."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CURRENT_PATH = ROOT / "adverse-action-playbook-v2.md"
SCHEMA_MD_PATH = ROOT / "adverse-action-playbook-schema-md-v1.md"
SCHEMA_XML_PATH = ROOT / "adverse-action-playbook-schema-xml-v1.md"

ALLOWED_FIELDS = {
    "scope",
    "source_limit",
    "trigger",
    "facts_to_check",
    "rule",
    "exception",
    "must_state",
    "must_not_state",
    "answer_action",
    "authority_reference",
    "document_status",
    "section_title",
}

MD_RECORD = re.compile(
    r"### Record (R\d{3})\n\n"
    r"\*\*Field:\*\* `([a-z_]+)`\n\n"
    r"\*\*Text:\*\*\n\n"
    r"(.*?)(?=\n\n### Record R\d{3}\n|\s*\Z)",
    re.DOTALL,
)
XML_RECORD = re.compile(
    r'<record id="(R\d{3})" field="([a-z_]+)">\n'
    r"<text>\n(.*?)\n</text>\n</record>"
    r"(?=\n\n<record id=|\s*\Z)",
    re.DOTALL,
)


def current_units(text: str) -> list[str]:
    units: list[str] = []
    current: list[str] = []

    def flush() -> None:
        if current:
            units.append("\n".join(current))
            current.clear()

    for line in text.splitlines():
        if not line.strip():
            flush()
            continue
        starts_record = (
            line.startswith(("# ", "## ", "- "))
            or (len(line) > 2 and line[0].isdigit() and line[1:3] == ". ")
        )
        if starts_record:
            flush()
        current.append(line)
    flush()
    return units


def records(path: Path, pattern: re.Pattern[str]) -> list[tuple[str, str, str]]:
    text = path.read_text()
    matches = list(pattern.finditer(text))
    if not matches:
        raise RuntimeError(f"{path.name}: no records found")
    gaps = pattern.sub("", text).strip()
    if gaps:
        raise RuntimeError(f"{path.name}: unparsed content remains: {gaps[:80]!r}")
    return [match.groups() for match in matches]


def validate_records(
    label: str,
    parsed: list[tuple[str, str, str]],
    expected_units: list[str],
) -> None:
    expected_ids = [f"R{index:03d}" for index in range(1, len(expected_units) + 1)]
    ids = [record_id for record_id, _, _ in parsed]
    fields = [field for _, field, _ in parsed]
    units = [text for _, _, text in parsed]
    if ids != expected_ids:
        raise RuntimeError(f"{label}: record IDs or order differ: {ids}")
    unknown = sorted(set(fields) - ALLOWED_FIELDS)
    if unknown:
        raise RuntimeError(f"{label}: fields outside the closed list: {unknown}")
    if units != expected_units:
        for index, (actual, expected) in enumerate(zip(units, expected_units), start=1):
            if actual != expected:
                raise RuntimeError(
                    f"{label}: R{index:03d} text differs; "
                    f"expected {expected!r}, got {actual!r}"
                )
        raise RuntimeError(
            f"{label}: record count differs: {len(units)} != {len(expected_units)}"
        )


def main() -> None:
    expected_units = current_units(CURRENT_PATH.read_text())
    markdown = records(SCHEMA_MD_PATH, MD_RECORD)
    xml = records(SCHEMA_XML_PATH, XML_RECORD)
    validate_records("schema Markdown", markdown, expected_units)
    validate_records("schema XML", xml, expected_units)
    markdown_schema = [(record_id, field) for record_id, field, _ in markdown]
    xml_schema = [(record_id, field) for record_id, field, _ in xml]
    if markdown_schema != xml_schema:
        raise RuntimeError("schema Markdown and XML IDs or fields differ")
    print(f"Validated {len(expected_units)} ordered semantic records")
    print("PASS: source treatments are proposition-identical")


if __name__ == "__main__":
    main()
