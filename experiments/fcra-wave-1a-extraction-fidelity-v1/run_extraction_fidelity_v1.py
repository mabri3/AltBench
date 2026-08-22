#!/usr/bin/env python3
"""Run the frozen, no-model-call Wave 1A extraction comparison."""

from __future__ import annotations

from datetime import UTC, datetime
from hashlib import sha256
import argparse
import json
from pathlib import Path
from time import perf_counter

import httpx
import trafilatura

from altbench.sources import _visible_text


ROOT = Path(__file__).parent
USER_AGENT = "AltBench Wave 1A source extraction fidelity/1.0"
TRAFILATURA_OPTIONS = {
    "include_comments": True,
    "include_tables": True,
    "deduplicate": False,
    "favor_precision": False,
    "favor_recall": True,
    "output_format": "txt",
}

# Each ordered string is a premarked legal unit. These are source checks, not
# answer keys: the experiment does not make any candidate or judge calls.
PAGES = (
    {
        "id": "usc-15-1681b",
        "kind": "United States Code",
        "url": "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title15-section1681b&num=0&edition=prelim",
        "effective_version_note": "US Code House preliminary edition requested by the frozen URL.",
        "units": (
            "15 USC 1681b: Permissible purposes of consumer reports",
            "(a) In general",
            "In accordance with the written instructions of the consumer",
            "intends to use the information in connection with a credit transaction involving the consumer",
            "(f) Certain use or obtaining of information",
        ),
    },
    {
        "id": "usc-15-1681m",
        "kind": "United States Code",
        "url": "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title15-section1681m&num=0&edition=prelim",
        "effective_version_note": "US Code House preliminary edition requested by the frozen URL.",
        "units": (
            "15 USC 1681m: Requirements on users of consumer reports",
            "(a) Duties of users taking adverse actions on basis of information contained in consumer reports",
            "a numerical credit score",
            "the name, address, and telephone number of the consumer reporting agency",
        ),
    },
    {
        "id": "ecfr-12-1002-6",
        "kind": "eCFR section",
        "url": "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?chapter=X&part=1002&subpart=A&section=1002.6",
        "effective_version_note": "Official eCFR current renderer endpoint; frozen retrieval date supplies the current-version record.",
        "units": (
            "§ 1002.6 Rules concerning evaluation of applications.",
            "(a) General rule concerning use of information.",
            "(b) Specific rules concerning use of information.",
            "(2) Age",
            "a creditor may use an applicant's age as a predictive variable",
        ),
    },
    {
        "id": "ecfr-12-1002-7",
        "kind": "eCFR section",
        "url": "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?chapter=X&part=1002&subpart=A&section=1002.7",
        "effective_version_note": "Official eCFR current renderer endpoint; frozen retrieval date supplies the current-version record.",
        "units": (
            "§ 1002.7 Rules concerning extensions of credit.",
            "(d) Signature of spouse or other person",
            "(1) Rule for qualified applicant. Except as provided in this paragraph, a creditor shall not require the signature of an applicant's spouse",
            "(4) Secured credit. If an applicant requests secured credit, a creditor may require the signature of the applicant's spouse",
            "make the property being offered as security available to satisfy the debt in the event of default",
        ),
    },
    {
        "id": "ecfr-12-1002-9",
        "kind": "eCFR section",
        "url": "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?chapter=X&part=1002&subpart=A&section=1002.9",
        "effective_version_note": "Official eCFR current renderer endpoint; frozen retrieval date supplies the current-version record.",
        "units": (
            "§ 1002.9 Notifications.",
            "(a) Notification of action taken, ECOA notice, and statement of specific reasons",
            "30 days after receiving a completed application",
            "(b) Form of ECOA notice and statement of specific reasons",
            "must be specific and indicate the principal reason(s) for the adverse action",
        ),
    },
    {
        "id": "ecfr-12-1002-appendix-c",
        "kind": "CFR appendix",
        "url": "https://www.ecfr.gov/api/versioner/v1/full/2026-08-18/title-12.xml?part=1002",
        "effective_version_note": "Official eCFR versioner XML for the latest title-12 issue available at preflight, 2026-08-18.",
        "units": (
            "Appendix C to Part 1002",
            "Sample Notification Forms",
            "Form C-1 contains the Fair Credit Reporting Act disclosure",
            "Forms C-2 through C-5 contain only the section 615(a) disclosure",
            "NOTICE: The Federal Equal Credit Opportunity Act prohibits creditors from discriminating",
        ),
    },
    {
        "id": "cfpb-reg-b-navigation",
        "kind": "CFPB navigation page",
        "url": "https://www.consumerfinance.gov/rules-policy/regulations/1002/",
        "effective_version_note": "CFPB Regulation B page marked current at retrieval; frozen retrieval date and body hash preserve the page state.",
        "units": (
            "12 CFR Part 1002 - Equal Credit Opportunity Act (Regulation B)",
            "Most recently amended July 21, 2026",
            "View current regulation",
            "Notification of action taken (including adverse action)",
            "Signature requirements",
        ),
    },
)


def digest(value: str | bytes) -> str:
    raw = value.encode("utf-8") if isinstance(value, str) else value
    return sha256(raw).hexdigest()


def normalized(text: str) -> str:
    return " ".join(text.casefold().split())


def unit_positions(text: str, units: tuple[str, ...]) -> tuple[list[int], list[str]]:
    body = normalized(text)
    positions = [body.find(normalized(unit)) for unit in units]
    missing = [unit for unit, position in zip(units, positions, strict=True) if position < 0]
    return positions, missing


def noise_hits(text: str, markers: tuple[str, ...]) -> list[str]:
    body = normalized(text)
    return [marker for marker in markers if normalized(marker) in body]


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--replay", action="store_true",
        help="extract only from raw source files saved by the preflight",
    )
    parser.add_argument(
        "--result-version", default="v1",
        choices=("v1", "v2"),
        help="version suffix for the replay comparison artifact",
    )
    args = parser.parse_args()
    started_at = datetime.now(UTC)
    raw_dir = ROOT / "sources-v1" / "raw"
    output_dir = ROOT / "outputs-v1"
    raw_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)
    results: list[dict[str, object]] = []
    preflight = {}
    if args.replay:
        preflight = {
            item["id"]: item
            for item in json.loads((output_dir / "preflight-comparison-v1.json").read_text(encoding="utf-8"))["pages"]
        }

    client = httpx.Client(
        follow_redirects=True, headers={"User-Agent": USER_AGENT}, timeout=30.0, trust_env=False
    )
    try:
        for page in PAGES:
            if args.replay:
                prior = preflight[page["id"]]
                raw = (raw_dir / f"{page['id']}.source").read_bytes()
                charset = "utf-8"
                decoded = raw.decode(charset)
                media_type = str(prior["media_type"])
                final_url = str(prior["final_url"])
                retrieved_at = str(prior["retrieved_at"])
                elapsed_ms = 0.0
            else:
                began = perf_counter()
                response = client.get(page["url"])
                response.raise_for_status()
                elapsed_ms = round((perf_counter() - began) * 1000, 3)
                raw = response.content
                charset = response.encoding or "utf-8"
                decoded = raw.decode(charset)
                media_type = response.headers.get("content-type", "text/plain").split(";", 1)[0]
                final_url = str(response.url)
                retrieved_at = datetime.now(UTC).isoformat().replace("+00:00", "Z")
            baseline = _visible_text(decoded, media_type)
            contender = trafilatura.extract(decoded, url=final_url, **TRAFILATURA_OPTIONS) or ""
            repeat_baseline = _visible_text(decoded, media_type)
            repeat_contender = trafilatura.extract(decoded, url=final_url, **TRAFILATURA_OPTIONS) or ""
            (raw_dir / f"{page['id']}.source").write_bytes(raw)
            write_text(output_dir / "current-loader" / f"{page['id']}.txt", baseline + "\n")
            write_text(output_dir / "trafilatura" / f"{page['id']}.txt", contender + "\n")
            baseline_positions, baseline_missing = unit_positions(baseline, page["units"])
            contender_positions, contender_missing = unit_positions(contender, page["units"])
            results.append({
                **page,
                "requested_url": page["url"],
                "final_url": final_url,
                "retrieved_at": retrieved_at,
                "retrieval_latency_ms": elapsed_ms,
                "media_type": media_type,
                "raw_sha256": digest(raw),
                "current_loader": {
                    "sha256": digest(baseline), "characters": len(baseline),
                    "unit_positions": baseline_positions, "missing_units": baseline_missing,
                    "ordered_units": baseline_positions == sorted(baseline_positions) and not baseline_missing,
                    "repeat_sha256": digest(repeat_baseline), "repeat_identical": baseline == repeat_baseline,
                    "noise_markers_found": noise_hits(baseline, ("Jump To:", "Source Credit", "Miscellaneous", "Search this regulation", "Additional resources")),
                },
                "trafilatura": {
                    "sha256": digest(contender), "characters": len(contender),
                    "unit_positions": contender_positions, "missing_units": contender_missing,
                    "ordered_units": contender_positions == sorted(contender_positions) and not contender_missing,
                    "repeat_sha256": digest(repeat_contender), "repeat_identical": contender == repeat_contender,
                    "noise_markers_found": noise_hits(contender, ("Jump To:", "Source Credit", "Miscellaneous", "Search this regulation", "Additional resources")),
                },
            })
    finally:
        client.close()
    report = {
        "schema_version": 1,
        "experiment_id": "fcra-wave-1a-extraction-fidelity-v1",
        "started_at": started_at.isoformat().replace("+00:00", "Z"),
        "completed_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "runner": str(Path(__file__).relative_to(ROOT)),
        "runner_sha256": digest(Path(__file__).read_bytes()),
        "trafilatura_version": trafilatura.__version__,
        "trafilatura_options": TRAFILATURA_OPTIONS,
        "pages": results,
    }
    result_path = output_dir / (
        f"comparison-{args.result_version}.json" if args.replay else "preflight-comparison-v1.json"
    )
    result_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(result_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
