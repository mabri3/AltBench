from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

import pytest


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PLUGIN_ROOT / "data"
sys.path.insert(0, str(PLUGIN_ROOT / "src"))

from librarian import CatalogError, LibrarianCatalog, handle_request  # noqa: E402


AUTHORITY_FIELDS = {
    "id",
    "law",
    "citation",
    "title",
    "authority_type",
    "url",
    "source_status",
    "edition_or_status",
    "checked_on",
    "topics",
    "aliases",
    "summary",
}
ISSUE_FIELDS = {
    "id",
    "title",
    "phrases",
    "terms",
    "authority_ids",
    "routing_note",
}


def request(query: str, *, max_results: int = 5) -> dict[str, object]:
    return {
        "protocol_version": 1,
        "id": "request-1",
        "operation": "search",
        "settings": {"max_results": max_results},
        "payload": {"query": query},
    }


def response(query: str, *, max_results: int = 5) -> dict[str, object]:
    return handle_request(request(query, max_results=max_results), data_dir=DATA_DIR)


def hits(query: str, *, max_results: int = 5) -> list[dict[str, str]]:
    value = response(query, max_results=max_results)
    assert value["ok"] is True
    result = value["result"]
    assert isinstance(result, dict)
    assert result["external_calls"] == 0
    found = result["hits"]
    assert isinstance(found, list)
    return found


def ids(found: list[dict[str, str]]) -> list[str]:
    authorities = {
        row["url"]: row["id"]
        for row in _jsonl(DATA_DIR / "authorities.jsonl")
    }
    return [authorities[item["url"]] for item in found]


def _jsonl(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def _write_jsonl(path: Path, rows: list[dict[str, object]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
        encoding="utf-8",
    )


def _fixture_data(tmp_path: Path) -> Path:
    data_dir = tmp_path / "data"
    data_dir.mkdir(parents=True)
    for name in ("authorities.jsonl", "issues.jsonl"):
        (data_dir / name).write_bytes((DATA_DIR / name).read_bytes())
    return data_dir


def test_combined_adverse_action_routes_to_reg_b_and_fcra() -> None:
    found = ids(hits("We declined the application based on a consumer report. What adverse action notice is required?"))
    assert "fcra-1681m" in found
    assert "reg-b-1002-9" in found


def test_counteroffer_routes_to_reg_b_definitions_and_notifications() -> None:
    found = ids(hits("We offered a smaller loan. The applicant rejected the counteroffer. What notice timing applies?"))
    assert "reg-b-1002-2" in found
    assert "reg-b-1002-9" in found
    assert "reg-v-1022-72" not in found
    assert "reg-v-1022-73" not in found


def test_permissible_purpose_routes_to_fcra_1681b() -> None:
    found = ids(hits("What FCRA permissible purpose lets us obtain and use the consumer report?"))
    assert found[0] == "fcra-1681b"


def test_plain_credit_report_access_question_routes_to_fcra_1681b_first() -> None:
    found = ids(hits("May a lender pull a credit report to evaluate a loan request?"))
    assert found[0] == "fcra-1681b"


def test_risk_based_pricing_routes_to_fcra_and_regulation_v() -> None:
    found = ids(hits("We granted credit on materially less favorable terms because of a consumer report. Is a risk-based pricing notice required?"))
    assert {"fcra-1681m", "reg-v-1022-72", "reg-v-1022-73"}.issubset(found)


def test_automated_specific_reasons_routes_to_current_reg_b_guidance() -> None:
    found = ids(hits("Our machine-learning underwriting model declined the application. Must the notice give specific principal reasons?"))
    assert "reg-b-1002-9" in found
    assert "cfpb-circular-2022-03" not in found


def test_plain_counteroffer_and_automated_reason_paraphrases_route() -> None:
    counteroffer = ids(hits("If the borrower does not accept our offer for a lower amount, what happens next?"))
    assert "reg-b-1002-2" in counteroffer
    assert "reg-b-1002-9" in counteroffer

    automated = ids(hits("A neural network rejected the loan. How detailed must our explanation be?"))
    assert "reg-b-1002-9" in automated
    assert "cfpb-circular-2022-03" not in automated


def test_withdrawn_circular_is_not_topical_guidance_but_exact_citation_warns() -> None:
    record = next(
        row for row in _jsonl(DATA_DIR / "authorities.jsonl") if row["id"] == "cfpb-circular-2022-03"
    )
    assert record["source_status"] == "withdrawn_guidance"
    assert record["edition_or_status"] == "withdrawn effective 2025-05-12"

    topical = hits("A neural network rejected the loan. How detailed must our explanation be?")
    assert "cfpb-circular-2022-03" not in ids(topical)

    exact = hits("Circular 2022-03")
    assert ids(exact)[0] == "cfpb-circular-2022-03"
    assert "withdrawn" in exact[0]["snippet"].casefold()
    assert "2025-05-12" in exact[0]["snippet"]
    assert "current guidance" in exact[0]["snippet"].casefold()


def test_bank_data_query_flags_classification_without_asserting_fcra_coverage() -> None:
    found = hits("Is bank-transaction data from a third party a consumer report under the FCRA?")
    assert "fcra-1681a" in ids(found)
    combined = " ".join(item["snippet"] for item in found).casefold()
    assert "classification" in combined
    assert "read" in combined and "fetched source" in combined
    assert "fcra applies" not in combined
    assert "fcra always applies" not in combined


@pytest.mark.parametrize(
    ("query", "expected"),
    [
        ("15 U.S.C. § 1681m", "fcra-1681m"),
        ("15 USC 1681b", "fcra-1681b"),
        ("12 C.F.R. § 1002.9", "reg-b-1002-9"),
        ("12 CFR 1022.73", "reg-v-1022-73"),
    ],
)
def test_exact_citations_are_ranked_first(query: str, expected: str) -> None:
    assert ids(hits(query))[0] == expected


def test_results_are_bounded_deduplicated_and_deterministic() -> None:
    query = "consumer report adverse action notice decline application specific reasons"
    first = hits(query, max_results=3)
    second = hits(query, max_results=3)
    assert first == second
    assert 0 < len(first) <= 3
    assert len({item["url"] for item in first}) == len(first)

    authorities = {row["url"]: row for row in _jsonl(DATA_DIR / "authorities.jsonl")}
    issue_ids = {row["id"] for row in _jsonl(DATA_DIR / "issues.jsonl")}
    for item in first:
        assert set(item) == {"title", "url", "snippet"}
        assert item["url"] in authorities
        record = authorities[item["url"]]
        assert item["title"] == f'{record["citation"]} — {record["title"]}'
        assert str(record["summary"]) in item["snippet"]
        routed = item["snippet"].split("matched issue cards: ", 1)
        if len(routed) == 2:
            listed = routed[1].split(";", 1)[0].split(", ")
            assert set(listed).issubset(issue_ids)


def test_unknown_query_returns_honest_empty_result_without_external_calls() -> None:
    value = response("How should the office choose lunch for the garden club?")
    assert value["ok"] is True
    assert value["result"] == {
        "hits": [],
        "external_calls": 0,
        "errors": ["No catalog authority matched this query; continue with available evidence."],
    }


@pytest.mark.parametrize(
    "bad_request",
    [
        {"protocol_version": 2, "id": "x", "operation": "search", "settings": {}, "payload": {"query": "notice"}},
        {"protocol_version": 1, "id": "x", "operation": "read", "settings": {}, "payload": {"query": "notice"}},
        {"protocol_version": 1, "id": "x", "operation": "search", "settings": {"max_results": True}, "payload": {"query": "notice"}},
        {"protocol_version": 1, "id": "x", "operation": "search", "settings": {"max_results": 0}, "payload": {"query": "notice"}},
        {"protocol_version": 1, "id": "x", "operation": "search", "settings": {"max_results": 11}, "payload": {"query": "notice"}},
        {"protocol_version": 1, "id": "x", "operation": "search", "settings": {}, "payload": {"query": "x" * 501}},
    ],
)
def test_invalid_request_and_setting_return_bounded_protocol_errors(bad_request: dict[str, object]) -> None:
    value = handle_request(bad_request, data_dir=DATA_DIR)
    assert value["ok"] is False
    assert value["protocol_version"] == 1
    assert isinstance(value["error"], str)
    assert 0 < len(value["error"]) <= 500
    assert value["metrics"] == {"tokens": 0, "cost": 0}


def test_catalog_rejects_duplicate_ids_and_broken_issue_references(tmp_path: Path) -> None:
    duplicate = _fixture_data(tmp_path / "duplicate")
    authorities = _jsonl(duplicate / "authorities.jsonl")
    _write_jsonl(duplicate / "authorities.jsonl", authorities + [authorities[0]])
    with pytest.raises(CatalogError, match="duplicate authority id"):
        LibrarianCatalog.from_directory(duplicate)

    broken = _fixture_data(tmp_path / "broken")
    issues = _jsonl(broken / "issues.jsonl")
    issue = dict(issues[0])
    issue["authority_ids"] = [*issue["authority_ids"], "missing-authority"]
    issues[0] = issue
    _write_jsonl(broken / "issues.jsonl", issues)
    with pytest.raises(CatalogError, match="unknown authority id"):
        LibrarianCatalog.from_directory(broken)


def test_entrypoint_emits_exactly_one_json_line() -> None:
    completed = subprocess.run(
        [sys.executable, str(PLUGIN_ROOT / "src" / "plugin.py")],
        input=json.dumps(request("15 USC 1681m")) + "\n",
        text=True,
        capture_output=True,
        check=True,
        cwd=PLUGIN_ROOT,
    )
    assert completed.stderr == ""
    assert len(completed.stdout.splitlines()) == 1
    value = json.loads(completed.stdout)
    assert value["ok"] is True
    assert value["result"]["external_calls"] == 0


def test_catalog_records_have_exact_fields_and_safe_bounded_output() -> None:
    authorities = _jsonl(DATA_DIR / "authorities.jsonl")
    issues = _jsonl(DATA_DIR / "issues.jsonl")
    assert len(authorities) == 17
    assert len(issues) == 9
    assert all(set(row) == AUTHORITY_FIELDS for row in authorities)
    assert all(set(row) == ISSUE_FIELDS for row in issues)

    for item in hits("consumer report adverse action notice", max_results=10):
        assert len(item["title"]) <= 300
        assert len(item["url"]) <= 2048
        assert len(item["snippet"]) <= 1000
        assert item["url"].startswith("https://")
        assert "@" not in item["url"].split("/", 3)[2]


def test_query_runtime_uses_only_standard_library_and_no_network_imports() -> None:
    source = (PLUGIN_ROOT / "src" / "librarian.py").read_text(encoding="utf-8")
    forbidden = ("httpx", "requests", "urllib.request", "socket", "subprocess", "openai", "fastembed")
    assert not any(name in source for name in forbidden)
