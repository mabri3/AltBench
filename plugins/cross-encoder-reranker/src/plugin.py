from __future__ import annotations

import json
import math
import os
from pathlib import Path
import sys
from typing import Any, Protocol, Sequence


PROTOCOL_VERSION = 1
MAX_CANDIDATES = 128
MAX_RESULTS = 64
MAX_LENGTH = 512
MODEL_REPOSITORY = "Xenova/ms-marco-MiniLM-L-6-v2"
MODEL_REVISION = "a09144355adeed5f58c8ed011d209bf8ee5a1fec"
PLUGIN_ROOT = Path(__file__).resolve().parents[1]
MODEL_DIRECTORY = PLUGIN_ROOT / ".venv" / "model"

# Transformers otherwise emits a misleading framework warning even though this
# plugin intentionally runs the exported model with ONNX Runtime.
os.environ.setdefault("TRANSFORMERS_VERBOSITY", "error")


class Scorer(Protocol):
    def score(self, query: str, texts: Sequence[str]) -> list[float]: ...


class OnnxCrossEncoder:
    """Fixed, local-only ONNX sequence-classification model."""

    def __init__(self, model_directory: Path = MODEL_DIRECTORY) -> None:
        try:
            import onnxruntime as ort
            from transformers import AutoTokenizer
        except Exception as exc:  # pragma: no cover - exercised by the command boundary
            raise RuntimeError(f"cross-encoder dependencies unavailable: {exc}") from exc

        model_path = model_directory / "onnx" / "model.onnx"
        if not model_path.is_file():
            raise RuntimeError(
                "cross-encoder model unavailable; run "
                "`.venv/bin/python src/prepare_model.py` in the plugin directory"
            )
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(
                model_directory,
                local_files_only=True,
            )
            options = ort.SessionOptions()
            options.intra_op_num_threads = 1
            options.inter_op_num_threads = 1
            options.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
            self.session = ort.InferenceSession(
                str(model_path),
                sess_options=options,
                providers=["CPUExecutionProvider"],
            )
            self.input_names = {item.name for item in self.session.get_inputs()}
        except Exception as exc:
            raise RuntimeError(f"cross-encoder model unavailable: {exc}") from exc

    def score(self, query: str, texts: Sequence[str]) -> list[float]:
        import numpy as np

        encoded = self.tokenizer(
            [query] * len(texts),
            list(texts),
            padding=True,
            truncation=True,
            max_length=MAX_LENGTH,
            return_tensors="np",
        )
        feeds = {
            name: np.asarray(value, dtype=np.int64)
            for name, value in encoded.items()
            if name in self.input_names
        }
        logits = self.session.run(None, feeds)[0]
        scores = np.asarray(logits, dtype=np.float64).reshape(len(texts), -1)
        if scores.shape[1] != 1:
            raise RuntimeError(f"cross-encoder returned {scores.shape[1]} logits per candidate")
        return [float(item) for item in scores[:, 0]]


def _integer_setting(settings: dict[str, Any], name: str, default: int) -> int:
    value = settings.get(name, default)
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"setting {name} must be an integer")
    if value < 1 or value > MAX_RESULTS:
        raise ValueError(f"setting {name} must be between 1 and {MAX_RESULTS}")
    return value


def _validated_candidates(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        raise ValueError("payload candidates must be a list")
    if len(value) > MAX_CANDIDATES:
        raise ValueError(f"payload candidates exceeds the {MAX_CANDIDATES}-candidate bound")
    candidates: list[dict[str, Any]] = []
    for index, item in enumerate(value):
        if not isinstance(item, dict):
            raise ValueError(f"candidate {index} must be an object")
        required = {"source_id", "start", "end", "text", "retriever"}
        missing = sorted(required - item.keys())
        if missing:
            raise ValueError(f"candidate {index} is missing {missing[0]}")
        if not isinstance(item["source_id"], str) or not item["source_id"]:
            raise ValueError(f"candidate {index} source_id must be non-empty text")
        if (
            isinstance(item["start"], bool)
            or not isinstance(item["start"], int)
            or isinstance(item["end"], bool)
            or not isinstance(item["end"], int)
            or item["start"] < 0
            or item["end"] <= item["start"]
        ):
            raise ValueError(f"candidate {index} has invalid bounds")
        if not isinstance(item["text"], str) or not item["text"]:
            raise ValueError(f"candidate {index} text must be non-empty")
        if item["end"] - item["start"] != len(item["text"]):
            raise ValueError(f"candidate {index} bounds do not match its text")
        if not isinstance(item["retriever"], str) or not item["retriever"]:
            raise ValueError(f"candidate {index} retriever must be non-empty text")
        candidates.append(dict(item))
    return candidates


def rerank(
    query: Any,
    candidate_value: Any,
    settings: dict[str, Any],
    scorer: Scorer,
) -> list[dict[str, Any]]:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("payload query must be non-empty text")
    candidates = _validated_candidates(candidate_value)
    if not candidates:
        return []
    limit = min(_integer_setting(settings, "max_results", 8), len(candidates))
    scores = scorer.score(query, [item["text"] for item in candidates])
    if len(scores) != len(candidates):
        raise RuntimeError("cross-encoder returned the wrong number of scores")
    ranked: list[tuple[float, int, dict[str, Any]]] = []
    for index, (candidate, score) in enumerate(zip(candidates, scores, strict=True)):
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not math.isfinite(score):
            raise RuntimeError(f"cross-encoder returned an invalid score for candidate {index}")
        output = dict(candidate)
        output["score"] = float(score)
        ranked.append((float(score), index, output))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [item[2] for item in ranked[:limit]]


def handle(request: Any, scorer: Scorer | None = None) -> dict[str, Any]:
    if not isinstance(request, dict):
        raise ValueError("request must be an object")
    if request.get("protocol_version") != PROTOCOL_VERSION:
        raise ValueError("unsupported protocol version")
    if request.get("operation") != "rerank":
        raise ValueError("unsupported operation; expected rerank")
    settings = request.get("settings", {})
    payload = request.get("payload", {})
    if not isinstance(settings, dict) or not isinstance(payload, dict):
        raise ValueError("settings and payload must be objects")
    active_scorer = scorer or OnnxCrossEncoder()
    candidates = rerank(payload.get("query"), payload.get("candidates"), settings, active_scorer)
    return {
        "protocol_version": PROTOCOL_VERSION,
        "id": request.get("id"),
        "ok": True,
        "result": {
            "candidates": candidates,
            "model": MODEL_REPOSITORY,
            "model_revision": MODEL_REVISION,
        },
        "metrics": {"tokens": 0, "cost": 0},
    }


def main() -> int:
    request: Any = None
    try:
        request = json.loads(sys.stdin.readline())
        response = handle(request)
    except Exception as exc:
        response = {
            "protocol_version": PROTOCOL_VERSION,
            "id": request.get("id") if isinstance(request, dict) else None,
            "ok": False,
            "error": f"{type(exc).__name__}: {exc}",
            "metrics": {"tokens": 0, "cost": 0},
        }
    print(json.dumps(response, ensure_ascii=False, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
