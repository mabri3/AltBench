from __future__ import annotations

import hashlib
import importlib.util
import json
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BRIDGE = ROOT / "experiments/fcra-wave-1c-bridge-repairs-v1"
PRIOR = ROOT / "experiments/fcra-wave-1c-ir-only-clean-replication-v1"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


bridge = load_module(BRIDGE / "run_bridge_repairs_v1.py", "bridge_runner")
frozen = json.loads((BRIDGE / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
prior_frozen = json.loads((PRIOR / "freeze-manifest-v1.json").read_text(encoding="utf-8"))
cfg = bridge.old.config(prior_frozen)

answers: list[dict[str, str | int]] = []
for lane in ("luna", "gemini"):
    for rep in range(1, 4):
        control = bridge.read_reused(frozen, f"{lane}:r{rep}:control").rstrip() + "\n"
        answers.append({"model": lane, "rep": rep, "arm": "control", "text": control})
        for arm in ("bounded_prompt", "material_bridge"):
            path = BRIDGE / "run-v1" / lane / f"rep-{rep}" / arm / "final" / "answer.md"
            text = path.read_text(encoding="utf-8").rstrip() + "\n"
            answers.append({"model": lane, "rep": rep, "arm": arm, "text": text})

if len(answers) != 18 or len({sha256_text(str(item["text"])) for item in answers}) != 18:
    raise RuntimeError("expected 18 unique answer texts")

rng = random.Random("wave-1c-opus-bridge-repair-review-v1")
rng.shuffle(answers)

labels = [f"A-{index:02d}" for index in range(1, 19)]
mapping: dict[str, dict[str, str | int]] = {}
sections: list[str] = []
for label, item in zip(labels, answers, strict=True):
    text = str(item.pop("text"))
    digest = sha256_text(text)
    mapping[label] = {**item, "answer_sha256": digest}
    sections.append(f"## {label}\n\nAnswer SHA-256: `{digest}`\n\n{text}")

required = "\n".join(f"{index}. {value}" for index, value in enumerate(cfg["required_items"], 1))
guards = "\n".join(f"{index}. {value}" for index, value in enumerate(cfg["critical_guards"], 1))
question = bridge.old.question_block(prior_frozen)
authority = bridge.old.assembled_packet(prior_frozen, "judge")

packet = f"""# Wave 1C Opus blind grading packet, Version 1

This packet contains 18 unique final answers in deterministic shuffled order.
It contains no model, provider, arm, replicate, prior-score, or label-map metadata.
Use only this packet for blind grading. Do not open the experiment directories.

## Grading weights

- Legal accuracy: 30%
- Material issue coverage: 25%
- Practical usefulness and actionability: 20%
- Source support and traceability: 15%
- Communication quality: 10%

## Calibration rules

- Treat the 25-month retention period as running from the date the creditor notifies the applicant of action taken.
- Do not require details of an unused alternative compliance route when an answer correctly selects and fully explains another permitted route.
- Treat product controls as recommendations unless the supplied authority makes them mandatory.

## Question and fixed facts

{question}

## Closed-universe official authority

{authority}

## Required items

{required}

## Critical guards

{guards}

# Anonymous answers

{"\n\n".join(sections)}
"""

(HERE / "opus-blind-packet-v1.md").write_text(packet, encoding="utf-8")
(HERE / "private-label-map-v1.json").write_text(
    json.dumps(
        {
            "status": "private-do-not-supply-before-step-1-freeze",
            "packet_sha256": sha256_text(packet),
            "labels": mapping,
        },
        indent=2,
        sort_keys=True,
    )
    + "\n",
    encoding="utf-8",
)
print(json.dumps({"answers": len(mapping), "packet_sha256": sha256_text(packet)}, indent=2))
