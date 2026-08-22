"""Build exact question-specific excerpts from the frozen clean CFPB pages."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "sources-v1" / "clean"
ORACLE = ROOT / "sources-v1" / "oracle"


def lines(name: str, *ranges: tuple[int, int]) -> str:
    source = (CLEAN / name).read_text(encoding="utf-8").splitlines()
    selected: list[str] = []
    for start, end in ranges:
        selected.extend(source[start - 1 : end])
    return "\n".join(selected)


def packet(blocks: list[tuple[str, str, str]]) -> str:
    parts = [
        "QUESTION-SPECIFIC REGULATION B EXCERPTS",
        "Exact excerpts from current CFPB regulation pages fetched for this experiment.",
        "Omitted text is outside this question's evaluated rule set.",
    ]
    for label, url, body in blocks:
        parts.extend(("", f"## {label}", f"Source: {url}", body))
    return "\n".join(parts) + "\n"


def main() -> None:
    ORACLE.mkdir(parents=True, exist_ok=True)
    url2 = "https://www.consumerfinance.gov/rules-policy/regulations/1002/2/"
    url4 = "https://www.consumerfinance.gov/rules-policy/regulations/1002/4/"
    url6 = "https://www.consumerfinance.gov/rules-policy/regulations/1002/6/"
    url9 = "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/"

    neutral_use = lines("1002.6.txt", (1, 11))
    treatment = lines("1002.4.txt", (1, 17))
    reasons = lines("1002.9.txt", (60, 71))
    prohibited_basis = lines("1002.2.txt", (94, 94), (123, 129))

    packets = {
        "RB-06.txt": packet([
            ("Definitions and prohibited basis", url2, prohibited_basis),
            ("12 C.F.R. § 1002.4(a)", url4, treatment),
            ("12 C.F.R. § 1002.6(a)", url6, neutral_use),
            ("12 C.F.R. § 1002.9(b)(2)", url9, reasons),
        ]),
        "RB-07.txt": packet([
            ("Prohibited basis and public assistance", url2, lines("1002.2.txt", (122, 129))),
            ("12 C.F.R. § 1002.6(a), (b)(2), and (b)(5)", url6, lines("1002.6.txt", (1, 11), (21, 22), (32, 36), (38, 38), (40, 40), (44, 55))),
            ("12 C.F.R. § 1002.9(b)(2)", url9, reasons),
        ]),
        "RB-08.txt": packet([
            ("Definitions and prohibited basis", url2, prohibited_basis),
            ("12 C.F.R. § 1002.4(a)", url4, treatment),
            ("12 C.F.R. § 1002.6(a)", url6, neutral_use),
            ("12 C.F.R. § 1002.9(b)(2)", url9, reasons),
        ]),
        "RB-09.txt": packet([
            ("Creditor, treatment, and prohibited basis definitions", url2, lines("1002.2.txt", (87, 94), (123, 129))),
            ("12 C.F.R. § 1002.4(a), (b)", url4, lines("1002.4.txt", (1, 33))),
            ("12 C.F.R. § 1002.6(a)", url6, neutral_use),
        ]),
        "RB-10.txt": packet([
            ("Age and scoring-system definitions", url2, lines("1002.2.txt", (52, 52), (95, 109), (113, 113), (115, 115), (122, 123))),
            ("12 C.F.R. § 1002.6(b)(1), (2)", url6, lines("1002.6.txt", (12, 31), (38, 41))),
        ]),
    }
    for name, content in packets.items():
        (ORACLE / name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
