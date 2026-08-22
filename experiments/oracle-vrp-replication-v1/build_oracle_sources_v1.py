"""Build exact question-specific excerpts from frozen current CFPB pages."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "sources-v1" / "clean"
ORACLE = ROOT / "sources-v1" / "oracle"


def lines(name: str, *ranges: tuple[int, int]) -> str:
    source = (CLEAN / name).read_text(encoding="utf-8").splitlines()
    return "\n".join(line for start, end in ranges for line in source[start - 1:end])


def packet(blocks: list[tuple[str, str, str]]) -> str:
    parts = ["QUESTION-SPECIFIC REGULATION B EXCERPTS",
             "Exact excerpts from current CFPB regulation pages fetched for this experiment.",
             "Omitted text is outside this question's evaluated rule set."]
    for label, url, body in blocks:
        parts += ["", f"## {label}", f"Source: {url}", body]
    return "\n".join(parts) + "\n"


def main() -> None:
    ORACLE.mkdir(parents=True, exist_ok=True)
    base = "https://www.consumerfinance.gov/rules-policy/regulations/1002"
    packets = {
        "RB-12.txt": packet([
            ("Collection and self-test inquiry", f"{base}/5/", lines("1002.5.txt", (6, 15), (23, 44))),
            ("Form of written disclosure", f"{base}/4/", lines("1002.4.txt", (41, 50))),
            ("Self-test definition and privilege", f"{base}/15/", lines("1002.15.txt", (6, 18), (23, 58), (69, 104))),
        ]),
        "RB-14.txt": packet([
            ("Definitions", f"{base}/2/", lines("1002.2.txt", (87, 94), (123, 128))),
            ("Discrimination and discouragement", f"{base}/4/", lines("1002.4.txt", (6, 29))),
            ("Use of neutral information", f"{base}/6/", lines("1002.6.txt", (6, 10))),
        ]),
        "RB-15.txt": packet([
            ("Creditor, transaction, treatment, prohibited basis", f"{base}/2/", lines("1002.2.txt", (87, 94), (123, 128))),
            ("Discrimination and discouragement", f"{base}/4/", lines("1002.4.txt", (6, 29))),
        ]),
        "RB-18.txt": packet([
            ("Special purpose credit programs", f"{base}/8/", lines("1002.8.txt", (6, 42))),
        ]),
        "RB-19.txt": packet([
            ("Collection for special purpose credit", f"{base}/5/", lines("1002.5.txt", (6, 26))),
            ("Age and prohibited basis", f"{base}/2/", lines("1002.2.txt", (94, 95), (123, 128))),
            ("Special purpose credit programs", f"{base}/8/", lines("1002.8.txt", (6, 44))),
            ("Use in a special purpose program", f"{base}/6/", lines("1002.6.txt", (16, 19))),
        ]),
    }
    for name, content in packets.items():
        (ORACLE / name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
