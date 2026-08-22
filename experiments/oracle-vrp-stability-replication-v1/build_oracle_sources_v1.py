"""Build exact question-specific excerpts from frozen current CFPB pages."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "sources-v1" / "clean"
ORACLE = ROOT / "sources-v1" / "oracle"


def lines(name: str, *ranges: tuple[int, int]) -> str:
    source = (CLEAN / name).read_text(encoding="utf-8").splitlines()
    return "\n".join(line for start, end in ranges for line in source[start - 1 : end])


def packet(blocks: list[tuple[str, str, str]]) -> str:
    parts = [
        "QUESTION-SPECIFIC REGULATION B EXCERPTS",
        "Exact excerpts from current CFPB regulation pages fetched for this experiment.",
        "Omitted text is outside this question's evaluated rule set.",
    ]
    for label, url, body in blocks:
        parts += ["", f"## {label}", f"Source: {url}", body]
    return "\n".join(parts) + "\n"


def main() -> None:
    ORACLE.mkdir(parents=True, exist_ok=True)
    base = "https://www.consumerfinance.gov/rules-policy/regulations/1002"
    packets = {
        "RB-21.txt": packet([
            ("Self-test definition, privilege, and correction", f"{base}/15/", lines("1002.15.txt", (6, 84))),
        ]),
        "RB-22.txt": packet([
            ("Marital-status definition", f"{base}/2/", lines("1002.2.txt", (114, 114))),
            ("Spouse information and marital-status inquiry", f"{base}/5/", lines("1002.5.txt", (46, 67))),
        ]),
        "RB-23.txt": packet([
            ("Support obligations and income inquiry", f"{base}/5/", lines("1002.5.txt", (55, 74))),
            ("Evaluation of support income", f"{base}/6/", lines("1002.6.txt", (44, 55))),
        ]),
        "RB-24.txt": packet([
            ("Appraisals and written valuations", f"{base}/14/", lines("1002.14.txt", (6, 63))),
        ]),
        "RB-25.txt": packet([
            ("Express withdrawal and notification", f"{base}/9/", lines("1002.9.txt", (6, 12))),
            ("Action-taken alternatives", f"{base}/9/", lines("1002.9.txt", (13, 34))),
            ("Incomplete applications and oral requests", f"{base}/9/", lines("1002.9.txt", (73, 94))),
        ]),
    }
    for name, content in packets.items():
        (ORACLE / name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
