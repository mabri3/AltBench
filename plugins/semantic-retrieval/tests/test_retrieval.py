from __future__ import annotations

import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parent.parent
PYTHON = ROOT / ".venv/bin/python"


def invoke(query: str, sources: list[dict[str, str]], **settings: int) -> dict:
    request = {
        "protocol_version": 1,
        "id": "focused-test",
        "operation": "retrieve",
        "settings": settings,
        "payload": {"query": query, "sources": sources},
    }
    completed = subprocess.run(
        [str(PYTHON), "src/plugin.py"],
        cwd=ROOT,
        input=json.dumps(request) + "\n",
        text=True,
        capture_output=True,
        check=True,
        timeout=60,
    )
    return json.loads(completed.stdout)


def lexical_overlap(query: str, text: str) -> int:
    query_terms = set(query.lower().split())
    return len(query_terms.intersection(text.lower().split()))


def test_semantic_result_beats_lexical_tie_and_preserves_frozen_source() -> None:
    irrelevant = "The office cafeteria revised its weekly menu and lunch schedule."
    relevant = "The creditor rejected the borrower's request for financing after reviewing the file."
    sources = [
        {"id": "noise", "text": irrelevant},
        {"id": "authority", "text": relevant},
    ]
    query = "credit application denial"
    assert lexical_overlap(query, irrelevant) == lexical_overlap(query, relevant) == 0

    response = invoke(query, sources, max_results=1, chunk_chars=200)

    assert response["ok"] is True
    assert response["result"]["model"] == "BAAI/bge-small-en-v1.5"
    assert len(response["result"]["candidates"]) == 1
    candidate = response["result"]["candidates"][0]
    assert candidate["source_id"] == "authority"
    frozen = relevant
    assert candidate["text"] == frozen[candidate["start"]:candidate["end"]]


def test_candidates_are_bounded_deterministic_and_exact_slices() -> None:
    text = (
        "A creditor must communicate the principal reasons for an adverse decision. " * 12
        + "A garden catalog describes roses and planting soil. " * 12
    )
    sources = [{"id": "reg-b", "text": text}]

    first = invoke("why was the loan refused", sources, max_results=2, chunk_chars=200)
    second = invoke("why was the loan refused", sources, max_results=2, chunk_chars=200)

    assert first == second
    candidates = first["result"]["candidates"]
    assert 0 < len(candidates) <= 2
    for candidate in candidates:
        assert candidate["source_id"] == "reg-b"
        assert 0 <= candidate["start"] < candidate["end"] <= len(text)
        assert candidate["text"] == text[candidate["start"]:candidate["end"]]


def test_empty_material_returns_no_candidates_without_loading_model() -> None:
    response = invoke("", [{"id": "empty", "text": ""}], max_results=3)
    assert response["ok"] is True
    assert response["result"]["candidates"] == []
    assert response["result"]["chunks_scored"] == 0


def test_tight_global_cap_samples_both_sources_and_preserves_offsets() -> None:
    first = "The creditor must send an adverse action notice. " * 8
    second = "The counteroffer notice must explain specific reasons. " * 8
    response = invoke(
        "notice reasons",
        [{"id": "first", "text": first}, {"id": "second", "text": second}],
        max_results=2,
        chunk_chars=200,
        max_chunks=2,
    )

    assert response["ok"] is True
    assert response["result"]["chunks_scored"] == 2
    assert {candidate["source_id"] for candidate in response["result"]["candidates"]} == {"first", "second"}
    for candidate in response["result"]["candidates"]:
        source = {"first": first, "second": second}[candidate["source_id"]]
        assert candidate["text"] == source[candidate["start"]:candidate["end"]]
