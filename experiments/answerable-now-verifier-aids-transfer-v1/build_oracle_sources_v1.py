"""Build exact, question-specific excerpts from the frozen clean sources."""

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
    url9 = "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/"
    url12 = "https://www.consumerfinance.gov/rules-policy/regulations/1002/12/"
    urlc = "https://www.consumerfinance.gov/rules-policy/regulations/1002/c/"

    reason_rules = lines("1002.9.txt", (13, 34), (51, 69))
    notice_rules = lines("1002.9.txt", (13, 34), (51, 64))

    packets = {
        "RB-01.txt": packet([
            ("12 C.F.R. § 1002.9(a), (b)", url9, reason_rules),
            ("Appendix C general comments", urlc, lines("appendix-c.txt", (11, 15))),
        ]),
        "RB-02.txt": packet([
            ("12 C.F.R. § 1002.9(a), (b)", url9, reason_rules),
        ]),
        "RB-03.txt": packet([
            ("12 C.F.R. § 1002.2(c)", url2, lines("1002.2.txt", (9, 18))),
            ("12 C.F.R. § 1002.9(a), (b)", url9, notice_rules),
            ("Appendix C comments and Form C-4 excerpts", urlc, lines("appendix-c.txt", (11, 15), (140, 144), (159, 160))),
        ]),
        "RB-04.txt": packet([
            ("12 C.F.R. § 1002.2(f)", url2, lines("1002.2.txt", (58, 62), (71, 73))),
            ("12 C.F.R. § 1002.9 and § 1002.9(c)", url9, lines("1002.9.txt", (7, 9), (13, 34), (73, 93))),
            ("12 C.F.R. § 1002.12(b)", url12, lines("1002.12.txt", (15, 26), (30, 36))),
            ("Appendix C comments and Form C-6", urlc, lines("appendix-c.txt", (11, 15), (187, 194))),
        ]),
        "RB-05.txt": packet([
            ("12 C.F.R. § 1002.2(f)", url2, lines("1002.2.txt", (58, 70))),
            ("12 C.F.R. § 1002.9 and official interpretations", url9, lines("1002.9.txt", (7, 12), (13, 34), (51, 64))),
        ]),
    }
    for name, content in packets.items():
        (ORACLE / name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
