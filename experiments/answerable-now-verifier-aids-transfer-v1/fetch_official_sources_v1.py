"""Fetch and freeze the current CFPB Regulation B source pages for this experiment."""

from __future__ import annotations

from dataclasses import asdict
import json
from pathlib import Path

from altbench.contracts import SourceInput
from altbench.sources import DirectSourceLoader


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "sources-v1" / "clean"
URLS = {
    "1002.2.txt": "https://www.consumerfinance.gov/rules-policy/regulations/1002/2/",
    "1002.9.txt": "https://www.consumerfinance.gov/rules-policy/regulations/1002/9/",
    "1002.12.txt": "https://www.consumerfinance.gov/rules-policy/regulations/1002/12/",
    "appendix-c.txt": "https://www.consumerfinance.gov/rules-policy/regulations/1002/c/",
}


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    loader = DirectSourceLoader(timeout_seconds=30.0)
    records: list[dict[str, object]] = []
    for filename, url in URLS.items():
        record = loader.load(SourceInput(kind="url", value=url, name=filename))
        (OUTPUT / filename).write_text(record.text, encoding="utf-8")
        records.append(asdict(record))
    (ROOT / "sources-v1" / "clean-provenance-v1.json").write_text(
        json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
