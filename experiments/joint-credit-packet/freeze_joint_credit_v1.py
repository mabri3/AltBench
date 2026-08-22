"""Freeze the reviewed primary sources and all inputs for Joint Credit v1."""

from __future__ import annotations

import hashlib
import json
import random
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from altbench.sources import _visible_text


ROOT = Path(__file__).resolve().parents[2]
PACKET_DIR = ROOT / "experiments" / "joint-credit-packet"
FREEZE_DIR = PACKET_DIR / "frozen-sources-v1"
MANIFEST_PATH = PACKET_DIR / "freeze-manifest-v1.json"
TITLE_API = "https://www.ecfr.gov/api/versioner/v1/titles.json"
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
)

PACKET_FILES = (
    "README.md",
    "authority-manifest-v1.md",
    "matched-rule-summary-v1.md",
    "casebook-v1.md",
    "playbook-v1.md",
    "audit-instructions-v1.md",
    "evaluator-controls-v1.md",
    "test-protocol-v1.md",
)
RUN_FILES = (
    "freeze_joint_credit_v1.py",
    "run_joint_credit_v1.py",
    "analyze_joint_credit_v1.py",
)

SOURCE_SPECS: tuple[dict[str, Any], ...] = (
    {
        "id": "A1",
        "name": "CFPB Regulation B § 1002.2",
        "kind": "html",
        "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/2/",
        "slug": "1002.2",
        "markers": ("Adverse action", "Applicant", "Business credit"),
    },
    {
        "id": "A2",
        "name": "CFPB Regulation B § 1002.7",
        "kind": "html",
        "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/7/",
        "slug": "1002.7",
        "markers": ("Evidence of joint application", "Spousal guarantees"),
    },
    {
        "id": "A3",
        "name": "CFPB Regulation B § 1002.9",
        "kind": "html",
        "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/",
        "slug": "1002.9",
        "markers": ("Notification to business credit applicants", "Multiple applicants"),
    },
    {
        "id": "A4",
        "name": "15 U.S.C. § 1681a",
        "kind": "html",
        "url": "https://uscode.house.gov/quicksearch/get.plx?section=1681a&title=15",
        "slug": "1681a",
        "markers": ("Adverse action", "consumer report", "Credit and Debit Related Terms"),
    },
    {
        "id": "A5",
        "name": "15 U.S.C. § 1681b",
        "kind": "html",
        "url": "https://uscode.house.gov/quicksearch/get.plx?section=1681b&title=15",
        "slug": "1681b",
        "markers": ("Permissible purposes of consumer reports", "written instructions"),
    },
    {
        "id": "A6",
        "name": "15 U.S.C. § 1681e",
        "kind": "html",
        "url": "https://uscode.house.gov/quicksearch/get.plx?section=1681e&title=15",
        "slug": "1681e",
        "markers": ("Compliance procedures", "prospective users"),
    },
    {
        "id": "A7",
        "name": "15 U.S.C. § 1681g",
        "kind": "html",
        "url": "https://uscode.house.gov/quicksearch/get.plx?section=1681g&title=15",
        "slug": "1681g",
        "markers": ("Disclosure of credit scores", "certain mortgage lenders", "key factor"),
    },
    {
        "id": "A8",
        "name": "15 U.S.C. § 1681m",
        "kind": "html",
        "url": "https://uscode.house.gov/quicksearch/get.plx?section=1681m&title=15",
        "slug": "1681m",
        "markers": ("Duties of users taking adverse actions", "consumer reporting agency"),
    },
    {
        "id": "A9",
        "name": "12 C.F.R. § 1022.71",
        "kind": "ecfr",
        "section": "1022.71",
        "slug": "1022.71",
        "markers": ("Material terms", "Materially less favorable", "Credit score"),
    },
    {
        "id": "A10",
        "name": "12 C.F.R. § 1022.72",
        "kind": "ecfr",
        "section": "1022.72",
        "slug": "1022.72",
        "markers": ("In general", "risk-based pricing notice", "materially less favorable"),
    },
    {
        "id": "A11",
        "name": "12 C.F.R. § 1022.73",
        "kind": "ecfr",
        "section": "1022.73",
        "slug": "1022.73",
        "markers": ("Content of the notice", "Form of the notice", "Timing"),
    },
    {
        "id": "A12",
        "name": "12 C.F.R. § 1022.74",
        "kind": "ecfr",
        "section": "1022.74",
        "slug": "1022.74",
        "markers": ("Adverse action notice", "residential real property", "Other extensions of credit"),
    },
    {
        "id": "A13",
        "name": "12 C.F.R. § 1022.75",
        "kind": "ecfr",
        "section": "1022.75",
        "slug": "1022.75",
        "markers": ("Multiple consumers", "separate notice", "credit score"),
    },
    {
        "id": "A14",
        "name": "15 U.S.C. § 7001",
        "kind": "html",
        "url": "https://uscode.house.gov/quicksearch/get.plx?section=7001&title=15",
        "slug": "7001",
        "markers": ("Consumer disclosures", "affirmatively consented", "hardware and software"),
    },
)

MODELS = {
    "luna": {"provider": "chatgpt", "model": "gpt-5.6-luna", "effort": "medium"},
    "gemini": {
        "provider": "antigravity",
        "model": "gemini-3.7-flash-medium",
        "effort": "medium",
    },
    "deepseek": {
        "provider": "neuralwatt",
        "model": "deepseek-ai/DeepSeek-V4-Flash",
        "effort": "default",
    },
}


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_path(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def fetch(url: str) -> tuple[bytes, str, str]:
    marker = b"\n__ALTBENCH_SOURCE_METADATA__\n"
    completed = subprocess.run(
        [
            "curl", "-fsSL", "--max-time", "90", "--user-agent", USER_AGENT,
            "--write-out", "\n__ALTBENCH_SOURCE_METADATA__\n%{url_effective}\n%{content_type}",
            url,
        ],
        capture_output=True,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            f"Official source fetch failed for {url}: "
            f"{completed.stderr.decode('utf-8', errors='replace').strip()}"
        )
    raw, separator, metadata = completed.stdout.rpartition(marker)
    if not separator:
        raise RuntimeError(f"Official source metadata is missing: {url}")
    metadata_lines = metadata.decode("utf-8").splitlines()
    if len(metadata_lines) != 2:
        raise RuntimeError(f"Official source metadata is invalid: {url}")
    final_url, content_type = metadata_lines
    media_type = content_type.split(";", 1)[0].strip().casefold()
    if not raw:
        raise RuntimeError(f"Official source returned no bytes: {url}")
    return raw, final_url, media_type


def normalize_lines(value: str) -> str:
    return "\n".join(
        " ".join(line.split()) for line in value.splitlines() if line.split()
    ).strip() + "\n"


def xml_text(raw: bytes) -> str:
    root = ET.fromstring(raw)
    lines: list[str] = []
    for element in root.iter():
        tag = element.tag.rsplit("}", 1)[-1].upper()
        if tag not in {"SECTNO", "SUBJECT", "HD", "P", "FP"}:
            continue
        text = " ".join("".join(element.itertext()).split())
        if text and (not lines or text != lines[-1]):
            lines.append(text)
    return "\n".join(lines).strip() + "\n"


def numbered_items(block: str) -> list[str]:
    return [
        " ".join(match.group(2).split())
        for match in re.finditer(
            r"(?ms)^(\d+)\.\s+(.*?)(?=^\d+\.\s+|\Z)", block.strip()
        )
    ]


def bullet_items(block: str) -> list[str]:
    return [
        " ".join(match.group(1).split())
        for match in re.finditer(r"(?ms)^-\s+(.*?)(?=^-\s+|\Z)", block.strip())
    ]


def parse_matters(text: str) -> dict[str, dict[str, Any]]:
    headings = list(re.finditer(r"(?m)^## ((?:RB|FC|CX)-\d+): (.+)$", text))
    matters: dict[str, dict[str, Any]] = {}
    for index, heading in enumerate(headings):
        matter_id, title = heading.group(1), heading.group(2).strip()
        end = headings[index + 1].start() if index + 1 < len(headings) else text.find(
            "\n## Proposition coverage matrix", heading.end()
        )
        section = text[heading.end():end]
        match = re.search(
            r"(?ms)^### Candidate-facing matter\s+(.+?)\s+^Fixed facts:\s*(.+?)\s+"
            r"^### Required issue checks\s+(.+?)\s+^### Error guards\s+(.+)$",
            section,
        )
        if not match:
            raise RuntimeError(f"Could not parse evaluator matter {matter_id}")
        matter_text = " ".join(match.group(1).split()).strip("“”\"")
        fixed_facts = " ".join(match.group(2).split())
        checks = numbered_items(match.group(3))
        guards = bullet_items(match.group(4))
        matters[matter_id] = {
            "title": title,
            "question": f"{matter_text}\n\nFixed facts: {fixed_facts}",
            "required_issue_checks": checks,
            "error_guards": guards,
        }
    expected = {"RB-16": 8, "RB-17": 6, "FC-07": 10, "CX-12": 12}
    actual = {key: len(value["required_issue_checks"]) for key, value in matters.items()}
    if actual != expected or any(not value["error_guards"] for value in matters.values()):
        raise RuntimeError(f"Evaluator matter parse mismatch: {actual}")
    return matters


def build_schedule() -> dict[str, Any]:
    rng = random.Random("joint-credit-full-v1")
    blocks = [(matter, repetition) for matter in ("RB-16", "RB-17", "FC-07", "CX-12") for repetition in (1, 2)]
    rng.shuffle(blocks)
    candidate_blocks: list[dict[str, Any]] = []
    for matter, repetition in blocks:
        direct = ["A", "B"]
        revisions = ["C", "D"]
        rng.shuffle(direct)
        rng.shuffle(revisions)
        candidate_blocks.append({
            "matter_id": matter,
            "repetition": repetition,
            "direct_order": direct,
            "revision_order": revisions,
        })
    contrasts = (("B-A", "B", "A"), ("C-A", "C", "A"), ("D-B", "D", "B"), ("D-C", "D", "C"), ("D-A", "D", "A"))
    judge_pairs: dict[str, dict[str, str]] = {}
    for lane in MODELS:
        for block in candidate_blocks:
            matter = block["matter_id"]
            repetition = block["repetition"]
            for contrast, numerator, denominator in contrasts:
                conditions = [numerator, denominator]
                rng.shuffle(conditions)
                judge_pairs[f"{lane}:{matter}:r{repetition}:{contrast}"] = {
                    "candidate_a": conditions[0],
                    "candidate_b": conditions[1],
                }
    return {"candidate_blocks": candidate_blocks, "judge_pairs": judge_pairs}


def main() -> None:
    if FREEZE_DIR.exists() or MANIFEST_PATH.exists():
        raise RuntimeError("Joint Credit v1 is already frozen; refusing to overwrite it")

    evaluator_path = PACKET_DIR / "evaluator-controls-v1.md"
    evaluator_text = evaluator_path.read_text(encoding="utf-8")
    matters = parse_matters(evaluator_text)
    candidate_paths = [
        PACKET_DIR / name
        for name in (
            "authority-manifest-v1.md",
            "matched-rule-summary-v1.md",
            "casebook-v1.md",
            "playbook-v1.md",
        )
    ]
    candidate_text = "\n".join(path.read_text(encoding="utf-8") for path in candidate_paths)
    forbidden = tuple(matters) + tuple(value["question"].split("\n", 1)[0] for value in matters.values())
    leaks = [term for term in forbidden if term in candidate_text]
    if leaks:
        raise RuntimeError(f"Candidate packet contains held-out material: {leaks}")

    title_raw, _, _ = fetch(TITLE_API)
    title_payload = json.loads(title_raw)
    title_12 = next(item for item in title_payload["titles"] if item["number"] == 12)
    issue_date = title_12["latest_issue_date"]
    frozen_at = datetime.now(UTC).isoformat().replace("+00:00", "Z")
    sources: list[dict[str, Any]] = []

    with tempfile.TemporaryDirectory(prefix="joint-credit-freeze-", dir=PACKET_DIR) as temp_name:
        temp_dir = Path(temp_name)
        for spec in SOURCE_SPECS:
            if spec["kind"] == "ecfr":
                url = (
                    f"https://www.ecfr.gov/api/versioner/v1/full/{issue_date}/title-12.xml"
                    f"?part=1022&section={spec['section']}"
                )
            else:
                url = spec["url"]
            raw, final_url, media_type = fetch(url)
            suffix = "xml" if spec["kind"] == "ecfr" else "html"
            raw_name = f"{spec['id']}-{spec['slug']}.{suffix}"
            text_name = f"{spec['id']}-{spec['slug']}.txt"
            raw_path = temp_dir / raw_name
            text_path = temp_dir / text_name
            raw_path.write_bytes(raw)
            if spec["kind"] == "ecfr":
                text = xml_text(raw)
            else:
                decoded = raw.decode("utf-8")
                text = normalize_lines(_visible_text(decoded, media_type))
            missing = [marker for marker in spec["markers"] if marker.casefold() not in text.casefold()]
            if missing:
                raise RuntimeError(f"{spec['id']} is missing required markers: {missing}")
            text_path.write_text(text, encoding="utf-8")
            sources.append({
                "id": spec["id"],
                "kind": "url",
                "name": spec["name"],
                "origin": url,
                "final_url": final_url,
                "raw_path": str((FREEZE_DIR / raw_name).relative_to(ROOT)),
                "raw_sha256": sha256_bytes(raw),
                "text_path": str((FREEZE_DIR / text_name).relative_to(ROOT)),
                "sha256": sha256_bytes(text.encode("utf-8")),
                "loaded_at": frozen_at,
                "word_count": len(text.split()),
            })
        temp_dir.rename(FREEZE_DIR)

    artifact_paths = [PACKET_DIR / name for name in PACKET_FILES + RUN_FILES]
    artifact_paths.extend((ROOT / "prompts" / name) for name in ("core.md", "judge.md"))
    artifact_paths.append(ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json")
    missing_artifacts = [str(path) for path in artifact_paths if not path.is_file()]
    if missing_artifacts:
        raise RuntimeError(f"Freeze artifacts are missing: {missing_artifacts}")
    artifacts = {
        str(path.relative_to(ROOT)): sha256_path(path)
        for path in artifact_paths
    }
    manifest = {
        "version": "joint-credit-full-v1",
        "frozen_at": frozen_at,
        "title_12_issue_date": issue_date,
        "title_12_up_to_date_as_of": title_12["up_to_date_as_of"],
        "models": MODELS,
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "sources": sources,
        "artifacts": artifacts,
        "matters": matters,
        "schedule": build_schedule(),
        "expected_candidate_calls": 96,
        "expected_judge_calls": 120,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest": str(MANIFEST_PATH.relative_to(ROOT)),
        "sources": len(sources),
        "source_words": sum(source["word_count"] for source in sources),
        "title_12_issue_date": issue_date,
        "artifacts": len(artifacts),
        "candidate_calls": manifest["expected_candidate_calls"],
        "judge_calls": manifest["expected_judge_calls"],
    }, indent=2))


if __name__ == "__main__":
    main()
