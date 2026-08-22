"""Build bounded packets from already reviewed and frozen source artifacts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OLD = ROOT / "experiments/fcra-wave-1c-isolated-paths-v1/packets"
RB = ROOT / "experiments/answerable-now-verifier-aids-transfer-v1"


def lines(path: Path, start: int, end: int) -> str:
    values = path.read_text().splitlines()
    return "\n".join(values[start - 1:end]).rstrip() + "\n"


def write(relative: str, value: str) -> None:
    path = HERE / "packets" / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value.rstrip() + "\n")


def reg_b_packet(question: str, authority_end: int) -> str:
    old = OLD / question / "regulation_b.md"
    aids = "\n\n".join((RB / name).read_text().rstrip() for name in ("rules-v1.md", "casebook-v1.md", "playbook-v1.md"))
    return lines(old, 1, authority_end) + "\n## Reviewed Regulation B-only aids\n\n" + aids


write("W1C-DENIAL/regulation_b.md", reg_b_packet("W1C-DENIAL", 77))
write("W1C-DENIAL/fcra.md", (OLD / "W1C-DENIAL/fcra.md").read_text())
write("W1C-DENIAL/interaction.md", (OLD / "W1C-DENIAL/interaction.md").read_text())

write("W1C-ACCOUNT/regulation_b.md", reg_b_packet("W1C-ACCOUNT", 107))
write("W1C-ACCOUNT/fcra.md", (OLD / "W1C-ACCOUNT/fcra.md").read_text())
write("W1C-ACCOUNT/regulation_v.md", (OLD / "W1C-ACCOUNT/regulation_v.md").read_text())
write("W1C-ACCOUNT/interaction.md", (OLD / "W1C-ACCOUNT/interaction.md").read_text())

rb02 = "\n\n".join((RB / name).read_text().rstrip() for name in ("sources-v1/oracle/RB-02.txt", "rules-v1.md", "casebook-v1.md", "playbook-v1.md"))
write("RB-02/regulation_b.md", "# RB-02 — Regulation B-only packet\n\nOfficial authority controls. Teaching aids are not authority. Do not invent legal rules, citations, or facts.\n\n" + rb02)
write("RB-02/interaction.md", "# RB-02 — single-path assembly boundary\n\nThere is one Regulation B path. Preserve its verified result, timing, notice content, controls, and source limits. Do not add FCRA or another legal regime.")

fcra_official = lines(OLD / "W1C-DENIAL/fcra.md", 1, 78)
fcra_aids = (HERE / "materials/fcra-an-01-aids.md").read_text()
write("FCRA-AN-01/fcra.md", fcra_official + "\n## Reviewed teaching aids\n\n" + fcra_aids)
write("FCRA-AN-01/interaction.md", "# FCRA-AN-01 — single-path assembly boundary\n\nThere is one FCRA path. Preserve its verified permissible-purpose result, adverse-action trigger, notice content, score content, controls, and source limits. Do not add Regulation B or another legal regime.")

write("judge/FCRA-AN-01.md", fcra_official)
