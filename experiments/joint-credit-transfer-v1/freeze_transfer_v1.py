"""Freeze the bounded roles-and-permissions Stage 2 transfer test."""

from __future__ import annotations

import hashlib
import json
import random
import re
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
TRANSFER_DIR = ROOT / "experiments" / "joint-credit-transfer-v1"
BASE_DIR = ROOT / "experiments" / "joint-credit-packet"
BASE_FREEZE = BASE_DIR / "freeze-manifest-v1.json"
MATERIALIZED_DIR = TRANSFER_DIR / "frozen-packet-v1"
MANIFEST_PATH = TRANSFER_DIR / "freeze-manifest-v1.json"
PREFIX = "joint-credit-transfer-v1"
MATTER_IDS = ("JR-01", "JR-02", "JR-03", "JR-04")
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
RULE_HEADINGS = (
    "## 1. Identify each person's legal role",
    "## 2. Establish joint intent at the time of application",
    "## 3. Assess the requested applicant before demanding another signature",
    "## 4. Apply the same spouse rule to a guarantor",
    "## 5. Separate personal liability from access to property",
    "## 6. Find a permissible purpose before obtaining a consumer report",
    "## 13. Give a product decision, not only a rule recital",
    "## Source boundary",
)
CASEBOOK_HEADINGS = (
    "## Example 1: Corporate officers, but not their spouses, guarantee a loan",
    "## Example 2: An unqualified individual applicant chooses a non-spouse cosigner",
    "## Example 3: A spouse signs a security instrument without personal liability",
    "## Example 4: Separate joint-credit confirmation establishes intent",
    "## Example 5: A financial statement does not create joint-credit intent",
    "## Example 7: A prospective guarantor authorizes a report after choosing the role",
    "## Casebook stop rule",
)
PLAYBOOK_HEADINGS = (
    "## Step 1: State the requested decision",
    "## Step 2: Make a person-and-role table",
    "## Step 3: Test joint intent before treating anyone as a joint applicant",
    "## Step 4: Apply qualification in the correct order",
    "## Step 5: Analyze property separately from personal liability",
    "## Step 6: Establish report purpose before the pull",
    "## Step 9: Check the source boundary",
    "## Step 10: Give operational advice",
    "## Final check",
)


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_path(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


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
    headings = list(re.finditer(r"(?m)^## (JR-\d+): (.+)$", text))
    matters: dict[str, dict[str, Any]] = {}
    for index, heading in enumerate(headings):
        matter_id, title = heading.group(1), heading.group(2).strip()
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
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
        if not checks or not guards:
            raise RuntimeError(f"Matter lacks checks or guards: {matter_id}")
        matters[matter_id] = {
            "title": title,
            "question": f"{matter_text}\n\nFixed facts: {fixed_facts}",
            "required_issue_checks": checks,
            "error_guards": guards,
            "readiness": "answerable_now",
            "exposure": "unseen",
        }
    if tuple(matters) != MATTER_IDS:
        raise RuntimeError(f"Matter IDs or order changed: {tuple(matters)}")
    return matters


def select_heading_blocks(text: str, headings: tuple[str, ...], title: str) -> str:
    matches = list(re.finditer(r"(?m)^## .+$", text))
    positions = {match.group(0): (match.start(), index) for index, match in enumerate(matches)}
    blocks: list[str] = []
    for heading in headings:
        if heading not in positions:
            raise RuntimeError(f"Selected heading is missing: {heading}")
        start, index = positions[heading]
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        blocks.append(text[start:end].strip())
    return f"# {title}\n\n" + "\n\n".join(blocks) + "\n"


def materialize_packet() -> dict[str, Path]:
    if MATERIALIZED_DIR.exists():
        raise RuntimeError("Transfer packet is already materialized; refusing overwrite")
    MATERIALIZED_DIR.mkdir()
    specs = {
        "roles-rules-v1.md": (
            BASE_DIR / "matched-rule-summary-v1.md",
            RULE_HEADINGS,
            "Selected Roles-and-Permissions Rule Summary",
        ),
        "roles-casebook-v1.md": (
            BASE_DIR / "casebook-v1.md",
            CASEBOOK_HEADINGS,
            "Selected Roles-and-Permissions Casebook",
        ),
        "roles-playbook-v1.md": (
            BASE_DIR / "playbook-v1.md",
            PLAYBOOK_HEADINGS,
            "Selected Roles-and-Permissions Playbook",
        ),
    }
    output: dict[str, Path] = {}
    for name, (source, headings, title) in specs.items():
        path = MATERIALIZED_DIR / name
        path.write_text(
            select_heading_blocks(source.read_text(encoding="utf-8"), headings, title),
            encoding="utf-8",
        )
        output[name] = path
    return output


def build_schedule() -> dict[str, Any]:
    rng = random.Random(PREFIX)
    blocks = [(matter, repetition) for matter in MATTER_IDS for repetition in (1, 2)]
    rng.shuffle(blocks)
    candidate_blocks: list[dict[str, Any]] = []
    for matter, repetition in blocks:
        direct_order = ["A", "B"]
        revision_order = ["C", "D"]
        rng.shuffle(direct_order)
        rng.shuffle(revision_order)
        candidate_blocks.append({
            "matter_id": matter,
            "repetition": repetition,
            "direct_order": direct_order,
            "revision_order": revision_order,
        })
    contrasts = (
        ("B-A", "B", "A"), ("C-A", "C", "A"), ("D-B", "D", "B"),
        ("D-C", "D", "C"), ("D-A", "D", "A"),
    )
    judge_pairs: dict[str, dict[str, str]] = {}
    for lane in MODELS:
        for block in candidate_blocks:
            for contrast, numerator, denominator in contrasts:
                conditions = [numerator, denominator]
                rng.shuffle(conditions)
                key = f"{lane}:{block['matter_id']}:r{block['repetition']}:{contrast}"
                judge_pairs[key] = {
                    "candidate_a": conditions[0],
                    "candidate_b": conditions[1],
                }
    return {"candidate_blocks": candidate_blocks, "judge_pairs": judge_pairs}


def main() -> None:
    if MANIFEST_PATH.exists():
        raise RuntimeError("Transfer v1 is already frozen; refusing overwrite")
    base = json.loads(BASE_FREEZE.read_text(encoding="utf-8"))
    sources = [source for source in base["sources"] if source["id"] in {"A1", "A2", "A5", "A6"}]
    if [source["id"] for source in sources] != ["A1", "A2", "A5", "A6"]:
        raise RuntimeError("The required four-source order changed")
    for source in sources:
        raw_path = ROOT / source["raw_path"]
        text_path = ROOT / source["text_path"]
        if sha256_path(raw_path) != source["raw_sha256"] or sha256_path(text_path) != source["sha256"]:
            raise RuntimeError(f"Base frozen source changed: {source['id']}")

    matters = parse_matters((TRANSFER_DIR / "evaluator-controls-v1.md").read_text(encoding="utf-8"))
    packet_paths = materialize_packet()
    candidate_text = "\n".join(path.read_text(encoding="utf-8") for path in packet_paths.values())
    forbidden = tuple(matters) + tuple(value["question"].split("\n", 1)[0] for value in matters.values())
    leaks = [term for term in forbidden if term in candidate_text]
    if leaks:
        raise RuntimeError(f"Candidate packet contains held-out material: {leaks}")

    artifact_paths = [
        TRANSFER_DIR / name for name in (
            "README.md", "packet-selection-v1.md", "audit-instructions-v1.md",
            "evaluator-controls-v1.md", "test-protocol-v1.md",
            "freeze_transfer_v1.py", "run_transfer_v1.py", "analyze_transfer_v1.py",
        )
    ]
    artifact_paths.extend(packet_paths.values())
    artifact_paths.extend((ROOT / "prompts" / name) for name in ("core.md", "judge.md"))
    artifact_paths.append(ROOT / "experiments" / "reg-b-casebook" / "answer-only-schema-v1.json")
    missing = [str(path) for path in artifact_paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"Freeze artifacts are missing: {missing}")
    frozen_at = datetime.now(UTC).isoformat().replace("+00:00", "Z")
    manifest = {
        "version": PREFIX,
        "frozen_at": frozen_at,
        "source_parent_version": base["version"],
        "source_parent_frozen_at": base["frozen_at"],
        "title_12_issue_date": base.get("title_12_issue_date"),
        "models": MODELS,
        "judge": {"provider": "chatgpt", "model": "gpt-5.6-sol", "effort": "medium"},
        "sources": sources,
        "packet_hashes": {name: sha256_path(path) for name, path in packet_paths.items()},
        "artifacts": {str(path.relative_to(ROOT)): sha256_path(path) for path in artifact_paths},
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
        "packet_words": {
            name: len(path.read_text(encoding="utf-8").split())
            for name, path in packet_paths.items()
        },
        "matters": list(matters),
        "candidate_calls": 96,
        "judge_calls": 120,
    }, indent=2))


if __name__ == "__main__":
    main()
