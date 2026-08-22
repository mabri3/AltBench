#!/usr/bin/env python3
"""Build the share package for the Polaris, Gemini, and Luna comparison."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor, Twips


ROOT = Path(__file__).resolve().parents[3]
PACKAGE = Path(__file__).resolve().parents[1]
SHARE_ROOT = PACKAGE.parent
ZIP_PATH = SHARE_ROOT / f"{PACKAGE.name}.zip"
DOCX_PATH = PACKAGE / "Regulation_B_Benchmark_Comparison.docx"
PDF_PATH = PACKAGE / "Regulation_B_Benchmark_Comparison.pdf"

SKILL_ROOT = Path(
    "/Users/bharris/.codex/plugins/cache/openai-primary-runtime/documents/"
    "26.819.11345/skills/documents"
)
sys.path.insert(0, str(SKILL_ROOT / "scripts"))
from table_geometry import apply_table_geometry  # noqa: E402


WEIGHTS = {
    "legal_accuracy": 0.30,
    "material_issue_coverage": 0.25,
    "practical_usefulness_actionability": 0.20,
    "source_support_traceability": 0.15,
    "communication_quality": 0.10,
}

DIMENSION_LABELS = {
    "legal_accuracy": "Accuracy",
    "material_issue_coverage": "Coverage",
    "practical_usefulness_actionability": "Usefulness",
    "source_support_traceability": "Source support",
    "communication_quality": "Communication",
}

COHORTS = [
    {
        "experiment": "answerable-now-verifier-aids-transfer-v1",
        "matters": ["RB-01", "RB-02", "RB-03", "RB-04", "RB-05"],
        "analysis_path": ["by_model"],
    },
    {
        "experiment": "oracle-five-arm-consistency-v1",
        "matters": ["RB-06", "RB-07", "RB-08", "RB-09", "RB-10"],
        "analysis_path": ["primary", "by_model"],
    },
    {
        "experiment": "oracle-vrp-replication-v1",
        "matters": ["RB-12", "RB-14", "RB-15", "RB-18", "RB-19"],
        "analysis_path": ["primary", "by_model"],
    },
    {
        "experiment": "oracle-vrp-stability-replication-v1",
        "matters": ["RB-21", "RB-22", "RB-23", "RB-24", "RB-25"],
        "analysis_path": ["primary", "by_model"],
    },
]

EXPECTED_MATTERS = [matter for cohort in COHORTS for matter in cohort["matters"]]

NAVY = RGBColor(11, 37, 69)
BLUE = RGBColor(46, 116, 181)
DARK_BLUE = RGBColor(31, 77, 120)
MUTED = RGBColor(89, 99, 112)
BLACK = RGBColor(0, 0, 0)
WHITE = "FFFFFF"
HEADER_FILL = "E8EEF5"
LIGHT_FILL = "F2F4F7"
CALLOUT_FILL = "F4F6F9"
ACCENT_FILL = "EAF2F8"
GRID = "B7C3D0"


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def model_profiles(cohort: dict) -> dict:
    data = load_json(ROOT / "experiments" / cohort["experiment"] / "analysis-v1.json")
    node = data
    for key in cohort["analysis_path"]:
        node = node[key]
    result = {}
    for lane in ("luna", "gemini"):
        candidates = node[lane]
        profile = next(
            item
            for item in candidates
            if item.get("configuration", item.get("condition")) == "oracle:VALL"
        )
        result[lane] = {
            "aggregate": float(profile["aggregate"]),
            "dimensions": {key: float(profile["dimensions"][key]) for key in WEIGHTS},
            "n": int(profile["n"]),
        }
    return result


def weighted_aggregate(dimensions: dict[str, float]) -> float:
    return sum(dimensions[key] * weight for key, weight in WEIGHTS.items())


def pooled_profile(family_profiles: list[dict]) -> dict:
    total_n = sum(item["n"] for item in family_profiles)
    dimensions = {
        key: sum(item["dimensions"][key] * item["n"] for item in family_profiles) / total_n
        for key in WEIGHTS
    }
    aggregate = sum(item["aggregate"] * item["n"] for item in family_profiles) / total_n
    assert abs(aggregate - weighted_aggregate(dimensions)) < 0.001
    return {"n": total_n, "aggregate": aggregate, "dimensions": dimensions}


def build_comparison_data() -> dict:
    cohort_rows = []
    by_lane = {"luna": [], "gemini": []}
    for cohort in COHORTS:
        profiles = model_profiles(cohort)
        row = {
            "experiment": cohort["experiment"],
            "matters": cohort["matters"],
            "luna_oracle_vall": profiles["luna"],
            "gemini_oracle_vall": profiles["gemini"],
        }
        cohort_rows.append(row)
        by_lane["luna"].append(profiles["luna"])
        by_lane["gemini"].append(profiles["gemini"])

    polaris_analysis = load_json(
        ROOT / "experiments/polaris-vall-regb-v1/analysis-v1.json"
    )
    polaris_profiles = {
        item["configuration"].lower(): {
            "n": 20,
            "aggregate": float(item["aggregate"]),
            "dimensions": {
                key: float(item["dimensions"][key]) for key in WEIGHTS
            },
        }
        for item in polaris_analysis["quality_selection"]["absolute_rankings"]
    }

    comparison = [
        {
            "configuration": "Luna oracle:VALL",
            "model": "chatgpt/gpt-5.6-luna",
            "effort": "medium",
            **pooled_profile(by_lane["luna"]),
        },
        {
            "configuration": "Gemini oracle:VALL",
            "model": "antigravity/gemini-3.7-flash-medium",
            "effort": "medium",
            **pooled_profile(by_lane["gemini"]),
        },
        {
            "configuration": "Polaris VALL",
            "model": "polaris/polaris-advisor",
            "effort": "default",
            **polaris_profiles["vall"],
        },
        {
            "configuration": "Polaris Raw (paired)",
            "model": "polaris/polaris-advisor",
            "effort": "default",
            **polaris_profiles["raw"],
        },
    ]

    for row in comparison:
        assert row["n"] == 20
        assert abs(row["aggregate"] - weighted_aggregate(row["dimensions"])) < 0.001

    independent_raw = load_json(
        ROOT / "experiments/polaris-raw-regb-v1/analysis-v1.json"
    )
    independent_raw_profile = independent_raw["quality_selection"]["dimension_profiles"][0]

    return {
        "report_date": "2026-08-20",
        "matter_count": 20,
        "matters": EXPECTED_MATTERS,
        "judge": {"model": "gpt-5.6-sol", "effort": "medium"},
        "weights": WEIGHTS,
        "comparison": comparison,
        "cohorts": cohort_rows,
        "polaris_paired_contrast": polaris_analysis["contrasts"],
        "polaris_independent_raw_validation": {
            "aggregate": float(
                independent_raw["quality_selection"]["absolute_rankings"][0]["aggregate"]
            ),
            "dimensions": {
                key: float(independent_raw_profile[key]) for key in WEIGHTS
            },
            "note": (
                "Separate absolute Sol Medium calls. The main table uses the paired Raw "
                "profile from the Polaris VALL experiment."
            ),
        },
        "interpretation_boundary": (
            "The table is a descriptive cross-record comparison. It is not one synchronized "
            "head-to-head provider replication."
        ),
    }


def parse_questions(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## (RB-\d+) — (.+)$", text, re.MULTILINE))
    result = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[match.end() : end].strip()
        result.append({"id": match.group(1), "title": match.group(2), "body": body})
    return result


def all_questions() -> list[dict]:
    questions = []
    for cohort in COHORTS:
        path = ROOT / "experiments" / cohort["experiment"] / "questions-v1.md"
        questions.extend(parse_questions(path))
    ids = [item["id"] for item in questions]
    if ids != EXPECTED_MATTERS:
        raise ValueError(f"question IDs do not reconcile: {ids}")
    return questions


def paragraph_blocks(markdown_body: str) -> list[tuple[str, str]]:
    blocks = []
    current = []

    def flush() -> None:
        if not current:
            return
        joined = current[0]
        for line in current[1:]:
            joined += line if joined.endswith("-") else " " + line
        blocks.append(("paragraph", joined))
        current.clear()

    for raw_line in markdown_body.splitlines():
        line = raw_line.strip()
        if not line:
            flush()
            continue
        if re.match(r"^\d+\.\s+", line):
            flush()
            blocks.append(("number", re.sub(r"^\d+\.\s+", "", line)))
        else:
            current.append(line)
    flush()
    return blocks


def write_data_files(data: dict, questions: list[dict]) -> None:
    (PACKAGE / "comparison-data.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    with (PACKAGE / "comparison-data.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "configuration",
                "n",
                "aggregate",
                "legal_accuracy",
                "material_issue_coverage",
                "practical_usefulness_actionability",
                "source_support_traceability",
                "communication_quality",
            ]
        )
        for row in data["comparison"]:
            writer.writerow(
                [
                    row["configuration"],
                    row["n"],
                    f'{row["aggregate"]:.3f}',
                    *[f'{row["dimensions"][key]:.3f}' for key in WEIGHTS],
                ]
            )

    parts = ["# Full Benchmark Questions", ""]
    for question in questions:
        parts.extend(
            [f'## {question["id"]} — {question["title"]}', "", question["body"], ""]
        )
    (PACKAGE / "questions-full-text.md").write_text("\n".join(parts), encoding="utf-8")


def copytree_clean(source: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(
        source,
        destination,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
    )


def copy_file(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)


def latest_primary_judge_dir(experiment_dir: Path, lane: str, matter: str) -> Path:
    manifest = experiment_dir / f"judge-manifest-{lane}-v1.jsonl"
    matches = []
    for line in manifest.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if (
            row.get("status") == "complete"
            and row.get("question") == matter
            and row.get("artifact_dir")
        ):
            matches.append(ROOT / row["artifact_dir"])
    if not matches:
        raise ValueError(f"no primary judge record for {experiment_dir.name} {lane} {matter}")
    return matches[-1]


def copy_source_records() -> None:
    polaris_root = PACKAGE / "polaris-full-record"
    polaris_root.mkdir(parents=True, exist_ok=True)
    for name in ("polaris-raw-regb-v1", "polaris-vall-regb-v1"):
        copytree_clean(ROOT / "experiments" / name, polaris_root / name)

    compact_root = PACKAGE / "gemini-luna-vall-source-records"
    if compact_root.exists():
        shutil.rmtree(compact_root)
    compact_root.mkdir(parents=True)

    base_names = {
        "README.md",
        "analysis-v1.json",
        "audit-instructions-v1.md",
        "candidate-manifest-gemini-v1.jsonl",
        "candidate-manifest-luna-v1.jsonl",
        "casebook-v1.md",
        "draft-prompt-v1.md",
        "evaluator-controls-v1.md",
        "freeze-manifest-v1.json",
        "manual-review-v1.md",
        "material-review-v1.md",
        "origin-v1.md",
        "playbook-v1.md",
        "questions-v1.md",
        "results-v1.md",
        "revision-prompt-v1.md",
        "rules-v1.md",
        "run-log-v1.md",
        "source-coverage-v1.md",
        "test-protocol-v1.md",
        "verifier-prompt-v1.md",
        "verifier-topics-v1.md",
    }

    for cohort in COHORTS:
        source = ROOT / "experiments" / cohort["experiment"]
        destination = compact_root / cohort["experiment"]
        destination.mkdir(parents=True)
        for item in source.iterdir():
            if item.is_file() and (
                item.name in base_names
                or item.name.startswith("judge-manifest-")
                or "evaluator-correction" in item.name
            ):
                copy_file(item, destination / item.name)

        for matter in cohort["matters"]:
            copy_file(
                source / "sources-v1" / "oracle" / f"{matter}.txt",
                destination / "oracle-authority" / f"{matter}.txt",
            )
            for lane in ("luna", "gemini"):
                exact = destination / "exact-primary-record" / lane / matter
                copytree_clean(source / "run-v1" / lane / matter / "draft", exact / "draft")
                copytree_clean(
                    source / "run-v1" / lane / matter / "oracle" / "VALL",
                    exact / "oracle" / "VALL",
                )
                copytree_clean(
                    latest_primary_judge_dir(source, lane, matter), exact / "judge"
                )


def add_custom_numbering(document: Document, *, decimal: bool) -> int:
    numbering = document.part.numbering_part.element
    abstract_ids = [
        int(node.get(qn("w:abstractNumId")))
        for node in numbering.findall(qn("w:abstractNum"))
    ]
    num_ids = [int(node.get(qn("w:numId"))) for node in numbering.findall(qn("w:num"))]
    abstract_id = max(abstract_ids, default=0) + 1
    num_id = max(num_ids, default=0) + 1

    abstract = OxmlElement("w:abstractNum")
    abstract.set(qn("w:abstractNumId"), str(abstract_id))
    multi = OxmlElement("w:multiLevelType")
    multi.set(qn("w:val"), "singleLevel")
    abstract.append(multi)
    level = OxmlElement("w:lvl")
    level.set(qn("w:ilvl"), "0")
    start = OxmlElement("w:start")
    start.set(qn("w:val"), "1")
    level.append(start)
    num_fmt = OxmlElement("w:numFmt")
    num_fmt.set(qn("w:val"), "decimal" if decimal else "bullet")
    level.append(num_fmt)
    lvl_text = OxmlElement("w:lvlText")
    lvl_text.set(qn("w:val"), "%1." if decimal else "•")
    level.append(lvl_text)
    justification = OxmlElement("w:lvlJc")
    justification.set(qn("w:val"), "left")
    level.append(justification)
    ppr = OxmlElement("w:pPr")
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "num")
    tab.set(qn("w:pos"), "720")
    tabs.append(tab)
    ppr.append(tabs)
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), "720")
    ind.set(qn("w:hanging"), "360")
    ppr.append(ind)
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:after"), "160")
    spacing.set(qn("w:line"), "280")
    spacing.set(qn("w:lineRule"), "auto")
    ppr.append(spacing)
    level.append(ppr)
    abstract.append(level)
    numbering.append(abstract)

    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(num_id))
    abstract_ref = OxmlElement("w:abstractNumId")
    abstract_ref.set(qn("w:val"), str(abstract_id))
    num.append(abstract_ref)
    numbering.append(num)
    return num_id


def apply_num(paragraph, num_id: int) -> None:
    ppr = paragraph._p.get_or_add_pPr()
    num_pr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "0")
    num_id_node = OxmlElement("w:numId")
    num_id_node.set(qn("w:val"), str(num_id))
    num_pr.append(ilvl)
    num_pr.append(num_id_node)
    ppr.append(num_pr)


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_borders(cell, color: str = GRID, size: str = "6") -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.find(qn("w:tcBorders"))
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        node = borders.find(qn(f"w:{edge}"))
        if node is None:
            node = OxmlElement(f"w:{edge}")
            borders.append(node)
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), size)
        node.set(qn("w:color"), color)


def set_repeat_table_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)


def set_font(run, name: str = "Calibri", size: float | None = None, color=None, bold=None, italic=None) -> None:
    run.font.name = name
    run._element.get_or_add_rPr()
    run._element.rPr.rFonts.set(qn("w:ascii"), name)
    run._element.rPr.rFonts.set(qn("w:hAnsi"), name)
    if size is not None:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def set_style(style, *, font="Calibri", size=11, color=BLACK, bold=False, before=0, after=6, line=1.10) -> None:
    style.font.name = font
    style._element.rPr.rFonts.set(qn("w:ascii"), font)
    style._element.rPr.rFonts.set(qn("w:hAnsi"), font)
    style.font.size = Pt(size)
    style.font.color.rgb = color
    style.font.bold = bold
    paragraph = style.paragraph_format
    paragraph.space_before = Pt(before)
    paragraph.space_after = Pt(after)
    paragraph.line_spacing = line
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT


def add_page_field(paragraph) -> None:
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instruction = OxmlElement("w:instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for node in (begin, instruction, separate, text, end):
        run._r.append(node)
    set_font(run, size=8.5, color=MUTED)


def add_callout(document: Document, label: str, text: str) -> None:
    paragraph = document.add_paragraph()
    paragraph.style = document.styles["Normal"]
    paragraph.paragraph_format.space_before = Pt(5)
    paragraph.paragraph_format.space_after = Pt(10)
    paragraph.paragraph_format.left_indent = Inches(0.16)
    paragraph.paragraph_format.right_indent = Inches(0.12)
    ppr = paragraph._p.get_or_add_pPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), CALLOUT_FILL)
    ppr.append(shading)
    borders = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "18")
    left.set(qn("w:color"), "2E74B5")
    left.set(qn("w:space"), "8")
    borders.append(left)
    ppr.append(borders)
    lead = paragraph.add_run(f"{label}: ")
    set_font(lead, bold=True, color=DARK_BLUE)
    body = paragraph.add_run(text)
    set_font(body, color=BLACK)


def add_definition(document: Document, label: str, text: str) -> None:
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(5)
    lead = paragraph.add_run(f"{label}. ")
    set_font(lead, bold=True, color=DARK_BLUE)
    body = paragraph.add_run(text)
    set_font(body)


def add_bullet(document: Document, text: str, bullet_id: int) -> None:
    paragraph = document.add_paragraph()
    apply_num(paragraph, bullet_id)
    paragraph.paragraph_format.space_after = Pt(5)
    run = paragraph.add_run(text)
    set_font(run)


def style_table(table, *, header_fill=HEADER_FILL, data_fills=None, font_size=8.4) -> None:
    set_repeat_table_header(table.rows[0])
    for row_index, row in enumerate(table.rows):
        fill = header_fill if row_index == 0 else (data_fills or {}).get(row_index)
        for col_index, cell in enumerate(row.cells):
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_borders(cell)
            if fill:
                set_cell_shading(cell, fill)
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_before = Pt(0)
                paragraph.paragraph_format.space_after = Pt(0)
                paragraph.paragraph_format.line_spacing = 1.05
                if col_index > 0:
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in paragraph.runs:
                    set_font(
                        run,
                        size=font_size,
                        color=RGBColor(255, 255, 255) if row_index == 0 else BLACK,
                        bold=row_index == 0,
                    )


def add_comparison_table(document: Document, data: dict) -> None:
    headers = [
        "Configuration",
        "n",
        "Aggregate",
        "Accuracy",
        "Coverage",
        "Practical use",
        "Source support",
        "Communication",
    ]
    table = document.add_table(rows=1, cols=len(headers))
    for index, label in enumerate(headers):
        table.rows[0].cells[index].text = label
    for row in data["comparison"]:
        cells = table.add_row().cells
        values = [
            row["configuration"],
            str(row["n"]),
            f'{row["aggregate"]:.3f}',
            *[f'{row["dimensions"][key]:.2f}' for key in WEIGHTS],
        ]
        for index, value in enumerate(values):
            cells[index].text = value
    widths = [2280, 420, 1080, 930, 930, 1200, 1080, 1440]
    apply_table_geometry(table, widths, table_width_dxa=9360, indent_dxa=120)
    style_table(
        table,
        header_fill="0B2545",
        data_fills={1: ACCENT_FILL, 2: ACCENT_FILL, 3: HEADER_FILL, 4: LIGHT_FILL},
        font_size=8.0,
    )
    for row in table.rows[1:]:
        for run in row.cells[0].paragraphs[0].runs:
            run.bold = True


def add_family_table(document: Document, data: dict) -> None:
    headers = ["Matter group", "Luna VALL", "Gemini VALL", "Polaris VALL", "Polaris Raw"]
    table = document.add_table(rows=1, cols=len(headers))
    for index, label in enumerate(headers):
        table.rows[0].cells[index].text = label
    polaris = load_json(ROOT / "experiments/polaris-vall-regb-v1/analysis-v1.json")
    polaris_groups = polaris["by_family"]
    labels = ["RB-01–05", "RB-06–10", "RB-12/14/15/18/19", "RB-21–25"]
    for index, cohort in enumerate(data["cohorts"]):
        cells = table.add_row().cells
        values = [
            labels[index],
            f'{cohort["luna_oracle_vall"]["aggregate"]:.3f}',
            f'{cohort["gemini_oracle_vall"]["aggregate"]:.3f}',
            f'{polaris_groups[index]["vall"]:.3f}',
            f'{polaris_groups[index]["raw"]:.3f}',
        ]
        for cell_index, value in enumerate(values):
            cells[cell_index].text = value
    widths = [2800, 1640, 1640, 1640, 1640]
    apply_table_geometry(table, widths, table_width_dxa=9360, indent_dxa=120)
    style_table(table, header_fill="0B2545", font_size=8.8)


def add_question(document: Document, question: dict) -> None:
    heading = document.add_paragraph(style="Heading 2")
    heading.paragraph_format.keep_with_next = True
    run = heading.add_run(f'{question["id"]} — {question["title"]}')
    set_font(run, size=13, color=BLUE, bold=True)
    decimal_id = None
    for kind, text in paragraph_blocks(question["body"]):
        paragraph = document.add_paragraph(style="Question Body")
        if kind == "number":
            if decimal_id is None:
                decimal_id = add_custom_numbering(document, decimal=True)
            apply_num(paragraph, decimal_id)
        run = paragraph.add_run(text)
        set_font(run, size=10.3)


def build_docx(data: dict, questions: list[dict]) -> None:
    document = Document()
    document.settings.odd_and_even_pages_header_footer = True
    section = document.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.82)
    section.bottom_margin = Inches(0.78)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)
    section.header_distance = Inches(0.36)
    section.footer_distance = Inches(0.36)
    section.different_first_page_header_footer = False

    styles = document.styles
    set_style(styles["Normal"], size=11, after=6, line=1.10)
    set_style(styles["Title"], size=24, color=NAVY, bold=True, before=0, after=5, line=1.0)
    set_style(styles["Subtitle"], size=12.5, color=MUTED, before=0, after=16, line=1.1)
    set_style(styles["Heading 1"], size=16, color=BLUE, bold=True, before=16, after=8, line=1.0)
    set_style(styles["Heading 2"], size=13, color=BLUE, bold=True, before=12, after=6, line=1.0)
    set_style(styles["Heading 3"], size=12, color=DARK_BLUE, bold=True, before=8, after=4, line=1.0)
    question_style = styles.add_style("Question Body", 1)
    set_style(question_style, size=10.3, after=5, line=1.08)

    for header_part in (section.header, section.even_page_header):
        header = header_part.paragraphs[0]
        header.alignment = WD_ALIGN_PARAGRAPH.LEFT
        header.paragraph_format.space_after = Pt(0)
        header.paragraph_format.tab_stops.add_tab_stop(Inches(6.5))
        left = header.add_run("ALTBENCH BENCHMARK REPORT")
        set_font(left, size=8, color=MUTED, bold=True)
        right = header.add_run("\t20 Regulation B matters")
        set_font(right, size=8, color=MUTED)

    for footer_part in (section.footer, section.even_page_footer):
        footer = footer_part.paragraphs[0]
        footer.paragraph_format.tab_stops.add_tab_stop(Inches(6.5))
        note = footer.add_run("Synthetic benchmark • Not legal advice")
        set_font(note, size=8.5, color=MUTED)
        page_label = footer.add_run("\tPage ")
        set_font(page_label, size=8.5, color=MUTED)
        add_page_field(footer)

    document.core_properties.title = "Regulation B Benchmark Comparison"
    document.core_properties.subject = "Polaris, Gemini, and Luna VALL benchmark results"
    document.core_properties.author = "AltBench"
    document.core_properties.last_modified_by = "AltBench"
    document.core_properties.keywords = "AltBench, Regulation B, Polaris, Gemini, Luna, VALL"

    title = document.add_paragraph(style="Title")
    title.add_run("Regulation B Benchmark Comparison")
    subtitle = document.add_paragraph(style="Subtitle")
    subtitle.add_run("Polaris Raw and VALL compared with Gemini and Luna oracle:VALL")

    metadata = [
        ("Prepared", "August 20, 2026"),
        ("Scope", "20 frozen synthetic consumer-credit matters"),
        ("Primary judge", "GPT-5.6 Sol, medium effort"),
        ("Score", "0–100 weighted legal-quality score"),
    ]
    for label, value in metadata:
        paragraph = document.add_paragraph()
        paragraph.paragraph_format.space_after = Pt(2)
        lead = paragraph.add_run(f"{label}: ")
        set_font(lead, bold=True, color=DARK_BLUE)
        body = paragraph.add_run(value)
        set_font(body)

    add_callout(
        document,
        "Bottom line",
        "Luna oracle:VALL scored 95.528, Gemini oracle:VALL scored 92.595, "
        "Polaris VALL scored 86.310, and matched Polaris Raw scored 64.362. "
        "The cross-provider order is descriptive, not a controlled head-to-head result.",
    )

    bullet_id = add_custom_numbering(document, decimal=False)

    document.add_heading("Executive summary", level=1)
    add_bullet(
        document,
        "VALL improved Polaris by 21.947 points in the matched review. It won 19 of 20 matters and improved all five mean dimensions.",
        bullet_id,
    )
    add_bullet(
        document,
        "Luna and Gemini remained above Polaris VALL on this descriptive 20-matter comparison. Their VALL totals were rebuilt from four equal five-matter studies.",
        bullet_id,
    )
    add_bullet(
        document,
        "Polaris VALL is not yet reliable. Four VALL answers scored below 80, and RB-10 retained a critical age-scoring error despite complete authority.",
        bullet_id,
    )
    add_bullet(
        document,
        "Each result uses one candidate sample and one primary judge sample per matter. The matters are synthetic and previously exposed.",
        bullet_id,
    )

    document.add_heading("Score comparison", level=1)
    add_comparison_table(document, data)
    caption = document.add_paragraph()
    caption.paragraph_format.space_before = Pt(4)
    caption.paragraph_format.space_after = Pt(4)
    run = caption.add_run(
        "Table 1. Primary Sol Medium scores. Each row has 20 distinct matters and one candidate sample per matter."
    )
    set_font(run, size=8.5, color=MUTED, italic=True)

    document.add_paragraph(
        "For the main table, Polaris Raw uses the matched Raw profile from the paired Polaris VALL judgments. "
        "The separate raw-only study scored 63.330. The 1.032-point difference is a useful reminder that judge context can move a score."
    )

    document.add_page_break()
    document.add_heading("Aggregate score by five-matter group", level=2)
    add_family_table(document, data)
    caption = document.add_paragraph()
    caption.paragraph_format.space_before = Pt(4)
    caption.paragraph_format.space_after = Pt(4)
    run = caption.add_run(
        "Table 2. Descriptive aggregate scores. Each cell averages five matters."
    )
    set_font(run, size=8.5, color=MUTED, italic=True)

    document.add_heading("What the five dimensions mean", level=1)
    add_definition(
        document,
        "Legal accuracy — 30%",
        "Are the stated legal rules and conclusions correct for the fixed facts?",
    )
    add_definition(
        document,
        "Material issue coverage — 25%",
        "Does the answer identify each important issue needed for review?",
    )
    add_definition(
        document,
        "Practical usefulness and actionability — 20%",
        "Does the answer turn the analysis into clear product, notice, control, and lawyer follow-up steps?",
    )
    add_definition(
        document,
        "Source support and traceability — 15%",
        "Can a lawyer connect important claims to the supplied authority and verify them efficiently?",
    )
    add_definition(
        document,
        "Communication quality — 10%",
        "Is the answer clear, prioritized, concise, and honest about uncertainty?",
    )
    add_callout(
        document,
        "Formula",
        "Aggregate = 30% accuracy + 25% coverage + 20% usefulness + 15% source support + 10% communication.",
    )

    document.add_heading("What VALL is", level=1)
    document.add_paragraph(
        "VALL is the AltBench flow that combines a source-grounded verifier with all three teaching aids. "
        "The aids are a compact rules summary, a casebook of worked examples, and a playbook that gives an ordered analysis process."
    )
    add_definition(
        document,
        "Step 1 — Draft",
        "The model writes a source-free first answer. In the Polaris comparison, the exact stored Raw answer is this draft.",
    )
    add_definition(
        document,
        "Step 2 — Verify",
        "The same candidate model receives the question-specific oracle authority, the three aids, and the draft. It creates a claim ledger that checks the answer against the sources.",
    )
    add_definition(
        document,
        "Step 3 — Revise",
        "The same candidate model receives the draft, ledger, authority, and aids. It writes the final answer.",
    )
    document.add_paragraph(
        "Here, “oracle” means a small set of question-specific official authority selected in advance. "
        "It does not mean a perfect model, a hidden answer key, or a guarantee that the final answer is correct."
    )

    document.add_heading("Methodology", level=1)
    document.add_heading("Matter set", level=2)
    document.add_paragraph(
        "The comparison uses the same 20 frozen synthetic Regulation B matters: RB-01 through RB-10; "
        "RB-12, RB-14, RB-15, RB-18, and RB-19; and RB-21 through RB-25. "
        "Each matter has fixed facts, eight private required items, and a critical-error guard."
    )

    document.add_heading("Candidate records", level=2)
    add_bullet(
        document,
        "Luna and Gemini: one oracle:VALL result per matter from four prior five-matter studies. The model made a shared source-free draft, a verifier call, and a final revision. The prior protocols used a 500-word final-answer limit.",
        bullet_id,
    )
    add_bullet(
        document,
        "Polaris Raw: the same 20 questions were sent without an AltBench packet. Polaris appears to have used its own internal retrieval, so Raw does not mean knowledge-free.",
        bullet_id,
    )
    add_bullet(
        document,
        "Polaris VALL: each exact Raw answer became the draft. Polaris then received the matched oracle authority, rules, casebook, and playbook for verification and revision.",
        bullet_id,
    )

    document.add_heading("Blind scoring", level=2)
    document.add_paragraph(
        "GPT-5.6 Sol at medium effort performed the primary automated review. Candidate and provider names were hidden behind neutral labels. "
        "The judge received the question, evaluator authority, eight required items, the matter guard, and the five-dimension rubric. "
        "It scored each answer before giving a comparison or ranking. This report uses only the primary Sol Medium records. It does not average in later Sol High reviews."
    )

    document.add_heading("Aggregation", level=2)
    document.add_paragraph(
        "For each model, each dimension is the arithmetic mean across the 20 matters. "
        "The weighted aggregate is then computed from those five mean dimensions. "
        "The four Gemini and Luna source studies each contain five matters, so each matter has equal weight."
    )

    document.add_heading("Important comparison limits", level=1)
    add_callout(
        document,
        "Do not read this as a clean provider contest",
        "The records share the same matter set, legal-quality rubric, and primary judge model. "
        "They were not produced in one synchronized provider-replication protocol. The Gemini and Luna judgments were multi-answer rankings within prior packet studies. "
        "The Polaris judgments were a later Raw-versus-VALL paired review, and the Polaris answers were much longer.",
    )
    add_bullet(
        document,
        "One candidate generation and one primary judgment per matter cannot measure stability.",
        bullet_id,
    )
    add_bullet(
        document,
        "The questions are synthetic and previously exposed. They do not prove new-matter generalization or lawyer acceptance.",
        bullet_id,
    )
    add_bullet(
        document,
        "VALL changes both context and process. The Polaris result does not separate packet value from the value of two added calls.",
        bullet_id,
    )
    add_bullet(
        document,
        "Automated scores support comparison. They are not a legal pass rule or a substitute for human legal review.",
        bullet_id,
    )

    document.add_heading("Polaris result details", level=1)
    add_bullet(
        document,
        "Matched result: VALL 86.310 versus Raw 64.362; mean gain 21.947; 95% paired t interval 14.490 to 29.405.",
        bullet_id,
    )
    add_bullet(
        document,
        "VALL won 19 matters, lost one by 1.000 point, and repaired 58 required items to correct. No correct Raw item became worse.",
        bullet_id,
    )
    add_bullet(
        document,
        "Four VALL matters remained below 80: RB-06, RB-08, RB-10, and RB-12.",
        bullet_id,
    )
    add_bullet(
        document,
        "RB-10 retained a critical age-scoring error. The verifier saw complete authority but created a false categorical rule, and the revision preserved it.",
        bullet_id,
    )
    add_bullet(
        document,
        "Three verifier cells produced no usable ledger after both timeout attempts. The frozen fallback still produced a final revision in all three matters.",
        bullet_id,
    )

    document.add_heading("Package contents", level=1)
    add_definition(document, "Report", "This Word file and a matching PDF.")
    add_definition(
        document,
        "Comparison data",
        "JSON and CSV files with the exact aggregate and dimension values, plus a Markdown file with all question text.",
    )
    add_definition(
        document,
        "Polaris full record",
        "Complete meaningful copies of the Raw and VALL experiment directories. Cache files are excluded.",
    )
    add_definition(
        document,
        "Gemini and Luna support",
        "The analysis, protocols, questions, primary judge manifests, oracle authority, VALL draft/verifier/revision records, and authoritative primary judge artifacts used for this report.",
    )
    add_definition(
        document,
        "Integrity files",
        "A validation record and SHA-256 checksums for the packaged files.",
    )

    document.add_page_break()
    appendix = document.add_heading("Appendix A — Full benchmark questions", level=1)
    appendix.paragraph_format.keep_with_next = True
    document.add_paragraph(
        "The following text comes from the four frozen candidate question files. The matter order matches the 20-matter comparison."
    )
    for question in questions:
        add_question(document, question)

    document.add_page_break()
    document.add_heading("Appendix B — Source experiments", level=1)
    for cohort in COHORTS:
        add_definition(
            document,
            ", ".join(cohort["matters"]),
            f'experiments/{cohort["experiment"]}/',
        )
    add_definition(
        document,
        "Polaris Raw",
        "experiments/polaris-raw-regb-v1/",
    )
    add_definition(
        document,
        "Polaris VALL",
        "experiments/polaris-vall-regb-v1/",
    )
    document.add_paragraph(
        "The share directory contains copies of these records. SHA-256 checksums are in SHA256SUMS.txt."
    )

    document.save(DOCX_PATH)


def write_readme(data: dict) -> None:
    readme = f"""# Polaris, Gemini, and Luna Regulation B comparison

This is a share-ready package dated 2026-08-20.

## Start here

- `Regulation_B_Benchmark_Comparison.pdf` — easiest file to read and send.
- `Regulation_B_Benchmark_Comparison.docx` — editable Word version.
- `comparison-data.json` and `comparison-data.csv` — exact comparison values.
- `questions-full-text.md` — full text of all 20 questions.

## Main result

| Configuration | Aggregate |
|---|---:|
| Luna oracle:VALL | {data['comparison'][0]['aggregate']:.3f} |
| Gemini oracle:VALL | {data['comparison'][1]['aggregate']:.3f} |
| Polaris VALL | {data['comparison'][2]['aggregate']:.3f} |
| Polaris Raw (paired) | {data['comparison'][3]['aggregate']:.3f} |

The cross-provider order is descriptive. It is not one synchronized head-to-head provider test. Read the report's methodology and limits before using the scores.

## Record folders

- `polaris-full-record/` — full meaningful Raw and VALL experiment records. Generated caches are excluded.
- `gemini-luna-vall-source-records/` — exact supporting analysis and selected VALL candidate/judge records used for the comparison.
- `SHA256SUMS.txt` — file hashes.
- `VALIDATION.json` — package validation facts.

No credential file is included.
"""
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")


def scan_secrets() -> list[dict]:
    text_suffixes = {
        ".csv",
        ".json",
        ".jsonl",
        ".log",
        ".md",
        ".py",
        ".txt",
        ".toml",
        ".yaml",
        ".yml",
    }
    patterns = [
        re.compile(r"(?i)(?:POLARIS|OPENAI|ANTHROPIC|GEMINI|GOOGLE)_API_KEY\s*=\s*[^\s\"']{8,}"),
        re.compile(r"(?i)Authorization\s*:\s*Bearer\s+[^\s\"']{8,}"),
        re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"),
        re.compile(r"\bAIza[A-Za-z0-9_-]{20,}\b"),
    ]
    findings = []
    for path in PACKAGE.rglob("*"):
        if not path.is_file():
            continue
        if path.name == ".env" or path.name.startswith(".env."):
            findings.append({"path": str(path.relative_to(PACKAGE)), "reason": "credential filename"})
            continue
        if path.suffix.lower() not in text_suffixes:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in patterns:
            if pattern.search(text):
                findings.append({"path": str(path.relative_to(PACKAGE)), "reason": pattern.pattern})
                break
    return findings


def finalize() -> None:
    if not DOCX_PATH.exists() or not PDF_PATH.exists():
        raise FileNotFoundError("DOCX and PDF must exist before finalization")
    secret_findings = scan_secrets()
    if secret_findings:
        raise RuntimeError(f"possible credentials found: {secret_findings}")

    polaris_sources = [
        ROOT / "experiments/polaris-raw-regb-v1",
        ROOT / "experiments/polaris-vall-regb-v1",
    ]
    copied_counts = {}
    for source in polaris_sources:
        expected = sorted(
            path.relative_to(source)
            for path in source.rglob("*")
            if path.is_file()
            and "__pycache__" not in path.parts
            and path.suffix != ".pyc"
            and path.name != ".DS_Store"
        )
        copied = PACKAGE / "polaris-full-record" / source.name
        observed = sorted(path.relative_to(copied) for path in copied.rglob("*") if path.is_file())
        if expected != observed:
            raise RuntimeError(f"Polaris record copy mismatch for {source.name}")
        for relative in expected:
            if sha256(source / relative) != sha256(copied / relative):
                raise RuntimeError(f"Polaris hash mismatch: {source.name}/{relative}")
        copied_counts[source.name] = len(expected)

    validation = {
        "status": "pass",
        "date": "2026-08-20",
        "questions_reconciled": len(all_questions()),
        "comparison_rows": 4,
        "matter_count_per_row": 20,
        "polaris_record_file_counts": copied_counts,
        "credential_scan_findings": 0,
        "cache_files_included": 0,
        "docx_exists": DOCX_PATH.exists(),
        "pdf_exists": PDF_PATH.exists(),
        "note": "Visual page inspection is recorded in the repository task log, not inside this share package.",
    }
    (PACKAGE / "VALIDATION.json").write_text(
        json.dumps(validation, indent=2) + "\n", encoding="utf-8"
    )

    checksum_lines = []
    for path in sorted(PACKAGE.rglob("*")):
        if path.is_file() and path.name != "SHA256SUMS.txt":
            checksum_lines.append(f"{sha256(path)}  {path.relative_to(PACKAGE)}")
    (PACKAGE / "SHA256SUMS.txt").write_text(
        "\n".join(checksum_lines) + "\n", encoding="utf-8"
    )

    if ZIP_PATH.exists():
        ZIP_PATH.unlink()
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(PACKAGE.rglob("*")):
            if path.is_file():
                archive.write(path, Path(PACKAGE.name) / path.relative_to(PACKAGE))


def prepare() -> None:
    data = build_comparison_data()
    questions = all_questions()
    write_data_files(data, questions)
    copy_source_records()
    write_readme(data)
    build_docx(data, questions)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("prepare", "finalize"))
    args = parser.parse_args()
    if args.mode == "prepare":
        prepare()
    else:
        finalize()


if __name__ == "__main__":
    main()
