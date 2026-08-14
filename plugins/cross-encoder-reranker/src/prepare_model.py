from __future__ import annotations

from pathlib import Path

from huggingface_hub import snapshot_download

from plugin import MODEL_DIRECTORY, MODEL_REPOSITORY, MODEL_REVISION


def main() -> None:
    MODEL_DIRECTORY.mkdir(parents=True, exist_ok=True)
    resolved = snapshot_download(
        repo_id=MODEL_REPOSITORY,
        revision=MODEL_REVISION,
        local_dir=MODEL_DIRECTORY,
        allow_patterns=[
            "config.json",
            "onnx/model.onnx",
            "special_tokens_map.json",
            "tokenizer.json",
            "tokenizer_config.json",
            "vocab.txt",
        ],
    )
    model_path = Path(resolved) / "onnx" / "model.onnx"
    if not model_path.is_file():
        raise RuntimeError(f"prepared snapshot is missing {model_path}")
    print(f"prepared {MODEL_REPOSITORY}@{MODEL_REVISION} in {resolved}")


if __name__ == "__main__":
    main()
