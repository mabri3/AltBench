#!/usr/bin/env python3
"""Freeze the bounded official FCRA and Regulation V source set for Wave 1B."""

from __future__ import annotations

from datetime import UTC, datetime
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import httpx

from altbench.sources import _visible_text


ROOT = Path(__file__).parent
SOURCES = (
    ("usc-15-1681a", "15 U.S.C. § 1681a", "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title15-section1681a&num=0&edition=prelim"),
    ("usc-15-1681b", "15 U.S.C. § 1681b", "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title15-section1681b&num=0&edition=prelim"),
    ("usc-15-1681g", "15 U.S.C. § 1681g", "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title15-section1681g&num=0&edition=prelim"),
    ("usc-15-1681m", "15 U.S.C. § 1681m", "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title15-section1681m&num=0&edition=prelim"),
    *tuple((f"ecfr-12-1022-{section}", f"12 C.F.R. § 1022.{section}", f"https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?chapter=X&part=1022&subpart=H&section=1022.{section}") for section in range(70, 76)),
    ("ecfr-12-1022-appendix-h", "12 C.F.R. Part 1022 Appendix H", "https://www.ecfr.gov/api/versioner/v1/full/2026-08-18/title-12.xml?part=1022"),
)


def sha256(value: bytes) -> str:
    return __import__("hashlib").sha256(value).hexdigest()


def main() -> int:
    raw_dir = ROOT / "sources-v1" / "raw"
    text_dir = ROOT / "sources-v1" / "text"
    raw_dir.mkdir(parents=True, exist_ok=True)
    text_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, object]] = []
    with httpx.Client(follow_redirects=True, timeout=30.0, trust_env=False, headers={"User-Agent": "AltBench Wave 1B FCRA source freeze/1.0"}) as client:
        for source_id, citation, requested_url in SOURCES:
            began = perf_counter()
            response = client.get(requested_url)
            response.raise_for_status()
            raw = response.content
            media_type = response.headers.get("content-type", "text/plain").split(";", 1)[0]
            decoded = raw.decode(response.encoding or "utf-8")
            text = _visible_text(decoded, media_type)
            (raw_dir / f"{source_id}.source").write_bytes(raw)
            (text_dir / f"{source_id}.txt").write_text(text, encoding="utf-8")
            records.append({
                "id": source_id,
                "citation": citation,
                "requested_url": requested_url,
                "final_url": str(response.url),
                "retrieved_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
                "latency_ms": round((perf_counter() - began) * 1000, 3),
                "media_type": media_type,
                "raw_sha256": sha256(raw),
                "text_sha256": sha256(text.encode("utf-8")),
                "text_characters": len(text),
            })
    (ROOT / "sources-v1" / "source-manifest-v1.json").write_text(json.dumps({"schema_version": 1, "sources": records}, indent=2) + "\n", encoding="utf-8")
    print(ROOT / "sources-v1" / "source-manifest-v1.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
