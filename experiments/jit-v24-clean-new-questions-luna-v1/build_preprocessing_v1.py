#!/usr/bin/env python3
"""Extract the frozen question-led source sections from the supplied pool."""

from __future__ import annotations

from hashlib import sha256
import json
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RAW_OUT = HERE / "selected-raw-v1"
POOL_MANIFEST = HERE / "input" / "source-pool-manifest-v1.json"
SELECTION_MANIFEST = HERE / "input" / "selected-source-manifest-v1.json"


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


POOLS = {
    "reg-b-pool": ROOT / "samples/RegbECOA.txt",
    "reg-v-pool": ROOT / "samples/RegVFCRA.txt",
    "fcra-pool": ROOT / "samples/fair-credit-reporting-act-0918.txt",
}


SELECTIONS = (
    {
        "id": "cfr-12-1002-9",
        "pool": "reg-b-pool",
        "citation": "12 C.F.R. § 1002.9",
        "start": "§ 1002.9 Notifications.",
        "end": "§ 1002.10 Furnishing of credit informa-",
    },
    {
        "id": "cfr-12-1002-9-interpretations",
        "pool": "reg-b-pool",
        "citation": "Official interpretations of 12 C.F.R. § 1002.9",
        "start": "Section 1002.9—Notifications",
        "end": "Section 1002.10—Furnishing of Credit",
    },
    {
        "id": "cfr-12-1022-43",
        "pool": "reg-v-pool",
        "citation": "12 C.F.R. § 1022.43",
        "start": "§ 1022.43 Direct disputes.",
        "end": "Subpart F—Duties of Users Regard-",
    },
    {
        "id": "usc-15-1681c-1",
        "pool": "fcra-pool",
        "citation": "15 U.S.C. § 1681c-1",
        "start": "§\u00a0605A. Identity theft prevention; fraud alerts and active duty",
        "end": "§\u00a0605B. Block of information resulting from identity theft",
    },
    {
        "id": "usc-15-1681c-2",
        "pool": "fcra-pool",
        "citation": "15 U.S.C. § 1681c-2",
        "start": "§\u00a0605B. Block of information resulting from identity theft",
        "end": "§\u00a0606. Disclosure of investigative consumer reports",
    },
    {
        "id": "usc-15-1681g",
        "pool": "fcra-pool",
        "citation": "15 U.S.C. § 1681g",
        "start": "§\u00a0609. Disclosures to consumers [15 U.S.C. §\u00a01681g]",
        "end": "§\u00a0610. Conditions and form of disclosure to consumers",
    },
    {
        "id": "usc-15-1681i",
        "pool": "fcra-pool",
        "citation": "15 U.S.C. § 1681i",
        "start": "§\u00a0611. Procedure in case of disputed accuracy [15 U.S.C. §\u00a01681i]",
        "end": "§\u00a0612. Charges for certain disclosures [15 U.S.C. §\u00a01681j]",
    },
    {
        "id": "usc-15-1681m",
        "pool": "fcra-pool",
        "citation": "15 U.S.C. § 1681m",
        "start": "§\u00a0615. Requirements on users of consumer reports",
        "end": "§\u00a0616. Civil liability for willful noncompliance [15 U.S.C. §\u00a01681n]",
    },
    {
        "id": "usc-15-1681s-2",
        "pool": "fcra-pool",
        "citation": "15 U.S.C. § 1681s-2",
        "start": "§\u00a0623. Responsibilities of furnishers of information to consumer",
        "end": "§\u00a0624. Affiliate sharing [15 U.S.C. §\u00a01681s-3]",
    },
)


def extract(text: str, start: str, end: str) -> str:
    if text.count(start) != 1 or text.count(end) != 1:
        raise RuntimeError(f"non-unique source boundary: {start!r} -> {end!r}")
    left = text.index(start)
    right = text.index(end, left)
    selected = text[left:right].strip()
    if not selected.startswith(start) or not selected:
        raise RuntimeError(f"invalid extraction for {start!r}")
    return selected + "\n"


def main() -> None:
    if RAW_OUT.exists() or POOL_MANIFEST.exists() or SELECTION_MANIFEST.exists():
        raise SystemExit("refusing to overwrite preprocessing inputs")
    RAW_OUT.mkdir()
    pool_records = []
    pool_text = {}
    for pool_id, path in POOLS.items():
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        pool_text[pool_id] = text
        pool_records.append({
            "id": pool_id,
            "path": str(path.relative_to(ROOT)),
            "sha256": digest(raw),
            "characters": len(text),
            "encoding": "utf-8",
            "vintage": "September 2018" if pool_id == "fcra-pool" else "supplied repository snapshot",
        })
    POOL_MANIFEST.write_text(
        json.dumps({"schema_version": 1, "sources": pool_records}, indent=2) + "\n",
        encoding="utf-8",
    )

    selected_records = []
    for spec in SELECTIONS:
        selected = extract(pool_text[spec["pool"]], spec["start"], spec["end"])
        path = RAW_OUT / f"{spec['id']}.txt"
        path.write_text(selected, encoding="utf-8")
        pool_path = POOLS[spec["pool"]]
        selected_records.append({
            "id": spec["id"],
            "citation": spec["citation"],
            "media_type": "text/plain",
            "encoding": "utf-8",
            "raw_path": os.path.relpath(path, HERE / "input"),
            "raw_sha256": digest(selected.encode("utf-8")),
            "source_pool_id": spec["pool"],
            "source_pool_path": str(pool_path.relative_to(ROOT)),
            "source_pool_sha256": digest(pool_path.read_bytes()),
            "selection_start": spec["start"],
            "selection_end_exclusive": spec["end"],
            "vintage": "September 2018" if spec["pool"] == "fcra-pool" else "supplied repository snapshot",
        })
    SELECTION_MANIFEST.write_text(
        json.dumps({"schema_version": 1, "sources": selected_records}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"status": "PASS", "pools": len(pool_records), "sections": len(selected_records)}))


if __name__ == "__main__":
    main()
