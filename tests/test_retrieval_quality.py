from __future__ import annotations

import hashlib
from pathlib import Path
import re
from time import perf_counter

import httpx

from altbench.contracts import MemoryOperation, RunState, SourceInput, SourceRecord
from altbench.memory import LexicalToolsMemoryStrategy, _lexical_candidates
from altbench.sources import DirectSourceLoader


FIXTURE = Path(__file__).parent / "fixtures" / "cfpb-regulation-page.html"


def _source(text: str, source_id: str = "source-cfpb") -> SourceRecord:
    return SourceRecord(
        id=source_id,
        kind="url",
        name="Regulation B",
        origin="https://example.test/reg-b",
        final_url="https://example.test/reg-b",
        text=text,
        sha256=hashlib.sha256(text.encode()).hexdigest(),
        loaded_at="2026-08-14T00:00:00Z",
    )


def _fixture_loader() -> DirectSourceLoader:
    html = FIXTURE.read_bytes()

    def fetch(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            headers={"content-type": "text/html; charset=utf-8"},
            content=html,
            request=request,
        )

    return DirectSourceLoader(
        transport=httpx.MockTransport(fetch),
        resolver=lambda host, port: ["93.184.216.34"],
    )


def test_cfpb_html_prefers_content_main_over_site_navigation() -> None:
    record = _fixture_loader().load(
        SourceInput(kind="url", value="https://example.test/reg-b")
    )

    assert "§ 1002.9 Notifications." in record.text
    assert "prequalification" in record.text
    assert "30 days" in record.text
    assert "90 days" in record.text
    assert "specific reasons" in record.text
    for noise in ("Submit a Complaint", "Open the main menu", "Table of Contents", "Footer text"):
        assert noise not in record.text


def test_content_main_stops_after_void_elements() -> None:
    html = (
        '<div id="content__main"><p>Legal text<br>More law</p></div>'
        '<div>Unrelated trailing banner</div>'
    )

    def fetch(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, headers={"content-type": "text/html"}, text=html, request=request)

    record = DirectSourceLoader(
        transport=httpx.MockTransport(fetch),
        resolver=lambda host, port: ["93.184.216.34"],
    ).load(SourceInput(kind="url", value="https://example.test/reg-b"))

    assert record.text == "Legal text\nMore law"


def test_main_content_keeps_text_after_a_self_closing_void_element() -> None:
    from altbench.sources import _visible_text

    assert _visible_text("<main>A<br/><p>B</p></main>", "text/html") == "A\nB"


def test_main_content_ignores_an_unmatched_closing_tag() -> None:
    from altbench.sources import _visible_text

    assert _visible_text("<main>A</div><p>B</p></main>", "text/html") == "A\nB"


def test_ipv6_host_header_is_bracketed_and_keeps_the_explicit_port() -> None:
    loader = DirectSourceLoader()

    _connect_url, headers, _extensions = loader._validated_request_target(
        "https://[2606:4700:4700::1111]:8443/rules"
    )

    assert headers["Host"] == "[2606:4700:4700::1111]:8443"


def test_natural_language_lexical_search_finds_regulation_passages() -> None:
    source = _source(_fixture_loader().load(
        SourceInput(kind="url", value="https://example.test/reg-b")
    ).text)
    strategy = LexicalToolsMemoryStrategy(slice_chars=1800)
    state = RunState(
        run_id="run-retrieval",
        arm="staged",
        question="What notice applies?",
        sources={source.id: source},
    )

    result = strategy.execute(
        MemoryOperation(
            action="search",
            query="prequalification completed application adverse action specific reasons",
        ),
        state,
    )

    assert result.content
    assert any(term in result.content.casefold() for term in ("prequalification", "adverse action", "specific reasons"))
    labels = re.findall(r"\[(source-[^ ]+) (\d+):(\d+)\]", result.content)
    assert labels
    for source_id, start, end in labels:
        assert result.content.split(f"[{source_id} {start}:{end}]\n", 1)[1].startswith(
            source.text[int(start):int(end)]
        )


def test_lexical_golden_output_for_the_cfpb_fixture_is_byte_stable() -> None:
    source = _source(_fixture_loader().load(
        SourceInput(kind="url", value="https://example.test/reg-b")
    ).text)
    query = "prequalification completed application adverse action specific reasons"
    state = RunState("golden", "staged", query, {source.id: source})
    result = LexicalToolsMemoryStrategy(slice_chars=1800).execute(
        MemoryOperation(action="search", query=query), state
    )
    candidates = _lexical_candidates(
        "Explain prequalification, the 30 day adverse action notice, the 90 day counteroffer timing, and specific reasons.",
        (source,),
        slice_chars=220,
    )

    assert result.source_ids == ("source-cfpb",)
    assert len(result.content) == 446
    assert hashlib.sha256(result.content.encode()).hexdigest() == (
        "00fb2fcd767c84329966a7ebb37b5ecf7b5e464a0abb318dc6d1535d1ca02d0b"
    )
    assert [
        (candidate.source_id, candidate.start, candidate.end,
         hashlib.sha256(candidate.text.encode()).hexdigest(), candidate.score, candidate.retriever)
        for candidate in candidates
    ] == [
        ("source-cfpb", 172, 392, "b75f8af3d0ae977d33f0340074d90d23b45bcafc46982bb4c277dd7c2c791bc7", 0.6, "builtin:lexical"),
        ("source-cfpb", 34, 254, "726a0edc06131a09f4cc13f766d4c878d82ff9b232798730a98a2a6c4a1b6d83", 0.3, "builtin:lexical"),
    ]


def test_lexical_search_stays_bounded_for_repeated_terms() -> None:
    source = _source("adverse action " * 20_000, "source-repeated")
    state = RunState("repeated", "staged", "adverse action", {source.id: source})
    started = perf_counter()

    result = LexicalToolsMemoryStrategy(slice_chars=6_000).execute(
        MemoryOperation(action="search", query="adverse action"), state
    )

    assert result.content
    assert perf_counter() - started < 5


def test_lexical_window_cap_retains_the_best_late_passage() -> None:
    text = (
        ("alpha " * 300)
        + ("x " * 1_000)
        + ("delta " * 300)
        + ("y " * 1_000)
        + "alpha delta beta decisive late passage"
    )
    source = _source(text, "source-cap")

    candidates = _lexical_candidates(
        "alpha delta beta", (source,), max_results=1
    )

    assert len(candidates) == 1
    assert candidates[0].start == 7_375
    assert candidates[0].text == source.text[candidates[0].start:candidates[0].end]
    assert "alpha delta beta decisive late passage" in candidates[0].text


def test_builtin_lexical_candidates_cover_distinct_relevant_passages() -> None:
    source = _source(_fixture_loader().load(
        SourceInput(kind="url", value="https://example.test/reg-b")
    ).text)
    candidates = _lexical_candidates(
        "Explain prequalification, the 30 day adverse action notice, the 90 day counteroffer timing, and specific reasons.",
        (source,),
        slice_chars=220,
    )

    assert len(candidates) > 1
    assert any("prequalification" in candidate.text.casefold() for candidate in candidates)
    assert any(
        "specific reasons" in candidate.text.casefold() or "90 days" in candidate.text.casefold()
        for candidate in candidates
    )
    assert all("Submit a Complaint" not in candidate.text for candidate in candidates)
    for candidate in candidates:
        assert candidate.text == source.text[candidate.start:candidate.end]


def test_lexical_results_do_not_crowd_out_a_second_relevant_source() -> None:
    notices = _source(
        ("Adverse action notice specific reasons counteroffer timing. " * 45),
        "source-notices",
    )
    definitions = _source(
        ("Definitions and application rules. " * 20)
        + "A prequalification becomes an application when the creditor evaluates facts and communicates a decline.",
        "source-definitions",
    )
    query = "prequalification application adverse action notice specific reasons counteroffer timing"
    state = RunState(
        run_id="run-diversity",
        arm="staged",
        question=query,
        sources={notices.id: notices, definitions.id: definitions},
    )

    search = LexicalToolsMemoryStrategy(slice_chars=6000).execute(
        MemoryOperation(action="search", query=query, length=6000), state
    )
    candidates = _lexical_candidates(query, (notices, definitions), max_results=8)

    assert set(search.source_ids) == {notices.id, definitions.id}
    assert {candidate.source_id for candidate in candidates} == {notices.id, definitions.id}
    for source in (notices, definitions):
        selected = [candidate for candidate in candidates if candidate.source_id == source.id]
        for index, left in enumerate(selected):
            for right in selected[index + 1:]:
                overlap = max(0, min(left.end, right.end) - max(left.start, right.start))
                assert overlap <= min(left.end - left.start, right.end - right.start) // 2


def test_lexical_result_body_matches_its_final_near_budget_range() -> None:
    source = _source("adverse action " * 80)
    strategy = LexicalToolsMemoryStrategy(slice_chars=2_000)
    state = RunState("run-budget", "staged", "adverse action", {source.id: source})
    original_header = f"[{source.id} 0:{len(source.text)}]\n"

    result = strategy.execute(
        MemoryOperation(action="search", query="adverse action", length=len(original_header) + 10),
        state,
    )

    label, body = result.content.split("\n", 1)
    offsets = re.search(r" (\d+):(\d+)\]$", label)
    assert offsets is not None
    start, end = map(int, offsets.groups())
    assert body == source.text[start:end]


def test_lexical_search_start_paginates_the_final_ranked_results() -> None:
    first = _source("adverse action first", "source-first")
    second = _source("adverse action second", "source-second")
    strategy = LexicalToolsMemoryStrategy(slice_chars=2_000, max_search_results=2)
    state = RunState(
        "run-page", "staged", "adverse action", {first.id: first, second.id: second}
    )

    result = strategy.execute(
        MemoryOperation(action="search", query="adverse action", start=1), state
    )

    assert result.source_ids == (second.id,)
