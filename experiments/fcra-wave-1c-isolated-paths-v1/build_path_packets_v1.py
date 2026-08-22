"""Build small, question-specific legal-path packets from reviewed materials."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
CONFIG = HERE / "path-config-v1.json"
V5 = ROOT / "experiments/fcra-wave-1b-question-first-v5/forward-run-v1/candidate"
REG_B = ROOT / "experiments/reg-b-casebook"
PACKETS = HERE / "packets"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def heading_section(path: Path, heading: str, level: int) -> str:
    text = path.read_text(encoding="utf-8")
    marker = f"{'#' * level} {heading}"
    start = text.find(marker)
    if start < 0:
        raise RuntimeError(f"missing heading {marker!r} in {path}")
    pattern = re.compile(rf"^#{{1,{level}}} ", re.MULTILINE)
    match = pattern.search(text, start + len(marker))
    return text[start : match.start() if match else len(text)].strip()


def official_reg_b(control_path: Path) -> str:
    text = control_path.read_text(encoding="utf-8")
    marker = "# OFFICIAL AUTHORITY — FCRA AND REGULATION V"
    end = text.index(marker)
    return text[:end].strip()


def authority_text(unit_ids: list[str]) -> str:
    authority_map = json.loads((V5 / "authority-map.json").read_text(encoding="utf-8"))
    by_id = {item["id"]: item for item in authority_map["units"]}
    blocks = []
    for unit_id in unit_ids:
        item = by_id[unit_id]
        blocks.append(
            f"## Authority unit {unit_id}: {item['citation']}\n\n{item['quote']}"
        )
    return "\n\n".join(blocks)


def aid_text(relative_paths: list[str]) -> str:
    blocks = []
    for relative in relative_paths:
        path = V5 / relative
        blocks.append(f"<!-- Exact reviewed aid: {path.relative_to(ROOT)} -->\n\n{path.read_text(encoding='utf-8').strip()}")
    return "\n\n".join(blocks)


def reg_b_aids(spec: dict[str, Any]) -> str:
    blocks = []
    for heading in spec.get("reg_b_sections", []):
        blocks.append(heading_section(REG_B / "matched-rule-summary-v2.md", heading, 2))
    for heading in spec.get("reg_b_examples", []):
        blocks.append(heading_section(REG_B / "casebook-v2.md", heading, 2))
    for heading in spec.get("reg_b_playbook_sections", []):
        blocks.append(heading_section(REG_B / "adverse-action-playbook-v2.md", heading, 2))
    return "\n\n".join(blocks)


def write_packet(path: Path, title: str, authority: str, aids: str) -> None:
    value = f"""# {title}

This packet is limited to one legal analysis path. Official authority controls.
Teaching aids are not legal authority. Do not invent legal rules, citations, or facts.

## Official authority

{authority.strip()}

## Reviewed teaching aids

{aids.strip()}
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value.strip() + "\n", encoding="utf-8")


def main() -> None:
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    manifest: dict[str, Any] = {"schema_version": 1, "questions": {}}
    for question_id, question in config["questions"].items():
        control = ROOT / question["control_packet"]
        reg_b_official = official_reg_b(control)
        item: dict[str, Any] = {
            "control": {
                "path": str(control.relative_to(ROOT)),
                "sha256": digest(control),
                "words": len(control.read_text(encoding="utf-8").split()),
            },
            "paths": {},
        }
        for path_id, spec in question["paths"].items():
            output = PACKETS / question_id / f"{path_id}.md"
            if path_id == "regulation_b":
                authority = reg_b_official
                aids = reg_b_aids(spec)
            else:
                authority = authority_text(spec["authority_units"])
                aids = aid_text(spec["aids"])
            write_packet(output, f"{question_id} — {path_id} analysis packet", authority, aids)
            item["paths"][path_id] = {
                "path": str(output.relative_to(ROOT)),
                "sha256": digest(output),
                "words": len(output.read_text(encoding="utf-8").split()),
            }

        interaction = question["interaction"]
        output = PACKETS / question_id / "interaction.md"
        interaction_authority = (
            f"{reg_b_official}\n\n# Selected FCRA and Regulation V authority\n\n"
            f"{authority_text(interaction['authority_units'])}"
        )
        write_packet(
            output,
            f"{question_id} — cross-law interaction packet",
            interaction_authority,
            aid_text(interaction["aids"]),
        )
        item["interaction"] = {
            "path": str(output.relative_to(ROOT)),
            "sha256": digest(output),
            "words": len(output.read_text(encoding="utf-8").split()),
        }
        manifest["questions"][question_id] = item

    manifest_path = HERE / "packet-manifest-v1.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
