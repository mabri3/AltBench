from __future__ import annotations

import io
import json
from pathlib import Path
import subprocess
import sys

import pytest


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN_ROOT / "src"))

import plugin  # noqa: E402


class FixedScorer:
    def __init__(self, scores: list[float]) -> None:
        self.scores = scores

    def score(self, query: str, texts: list[str]) -> list[float]:
        return self.scores


def candidate(source_id: str, text: str, start: int = 0) -> dict[str, object]:
    return {
        "source_id": source_id,
        "start": start,
        "end": start + len(text),
        "text": text,
        "score": 0.25,
        "retriever": "semantic-retrieval",
    }


def test_rerank_is_bounded_stable_and_preserves_provenance() -> None:
    inputs = [candidate("source-a", "first"), candidate("source-b", "second", 10), candidate("source-c", "third")]
    output = plugin.rerank(
        "notice requirements",
        inputs,
        {"max_results": 2},
        FixedScorer([0.5, 0.9, 0.5]),
    )

    assert [item["source_id"] for item in output] == ["source-b", "source-a"]
    assert output[0] == {**inputs[1], "score": 0.9}
    assert output[1] == {**inputs[0], "score": 0.5}
    assert inputs[1]["score"] == 0.25


def test_invalid_settings_and_candidate_bounds_fail_plainly() -> None:
    with pytest.raises(ValueError, match="between 1 and 64"):
        plugin.rerank("query", [candidate("source", "text")], {"max_results": 0}, FixedScorer([1.0]))
    broken = candidate("source", "text")
    broken["end"] = 0
    with pytest.raises(ValueError, match="invalid bounds"):
        plugin.rerank("query", [broken], {}, FixedScorer([1.0]))


def test_missing_model_fails_without_scores(tmp_path: Path) -> None:
    with pytest.raises(RuntimeError, match="cross-encoder model unavailable"):
        plugin.OnnxCrossEncoder(tmp_path)


def test_command_reports_model_unavailability_without_fabricated_result(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    def unavailable() -> object:
        raise RuntimeError("cross-encoder model unavailable")

    request = {
        "protocol_version": 1,
        "id": "missing-model",
        "operation": "rerank",
        "settings": {},
        "payload": {"query": "query", "candidates": [candidate("source", "text")]},
    }
    monkeypatch.setattr(plugin, "OnnxCrossEncoder", unavailable)
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(request) + "\n"))

    assert plugin.main() == 0
    response = json.loads(capsys.readouterr().out)
    assert response["ok"] is False
    assert "model unavailable" in response["error"]
    assert "result" not in response


def test_real_command_is_deterministic_and_returns_model_scores() -> None:
    request = {
        "protocol_version": 1,
        "id": "focused-test",
        "operation": "rerank",
        "settings": {"max_results": 2},
        "payload": {
            "query": "What notice must a creditor give after taking adverse action?",
            "candidates": [
                candidate("irrelevant", "Bananas are yellow tropical fruit."),
                candidate("authority", "A creditor must provide an adverse action notice with specific reasons.", 40),
                candidate("other", "The office closes on weekends.", 100),
            ],
        },
    }
    command = [str(PLUGIN_ROOT / ".venv" / "bin" / "python"), str(PLUGIN_ROOT / "src" / "plugin.py")]

    outputs = []
    for _ in range(2):
        completed = subprocess.run(
            command,
            cwd=PLUGIN_ROOT,
            input=json.dumps(request) + "\n",
            text=True,
            capture_output=True,
            check=True,
            timeout=30,
        )
        outputs.append(json.loads(completed.stdout))

    assert outputs[0] == outputs[1]
    assert outputs[0]["ok"] is True
    ranked = outputs[0]["result"]["candidates"]
    assert len(ranked) == 2
    assert ranked[0]["source_id"] == "authority"
    assert ranked[0]["start"] == 40
    assert ranked[0]["text"].startswith("A creditor")
    assert ranked[0]["score"] != 0.25
