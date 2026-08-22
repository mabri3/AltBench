"""Post-freeze read-only verifier for active-casebook v1 context boundaries.

The frozen runner's name-based source check is too broad because the casebook
legitimately names provisions that are also official source titles. This
verifier checks source IDs, complete bodies, drafts, memos, and schedules.
It does not change candidate inputs or outputs.
"""

from __future__ import annotations

import importlib.util
import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
RUNNER_PATH = ROOT / "experiments" / "active-casebook-v1" / "run_active_casebook_v1.py"


def load_runner() -> Any:
    spec = importlib.util.spec_from_file_location("active_casebook_frozen_runner", RUNNER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load frozen runner")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    runner = load_runner()
    frozen = runner.load_frozen()
    results = []
    for lane in runner.LANES:
        runner.BASE.verify_live_models(frozen)
        matter = frozen["schedule"]["blocks"][0]["matter_id"]
        question = frozen["matters"][matter]["question"]
        draft = (ROOT / frozen["drafts"][f"{lane}:{matter}:r1"]["artifact_path"]).read_text(encoding="utf-8")
        rules_prompt = (runner.EXPERIMENT_DIR / "rules-view-instructions-v1.md").read_text(encoding="utf-8")
        case_prompt = (runner.EXPERIMENT_DIR / "casebook-view-instructions-v1.md").read_text(encoding="utf-8")
        rule_messages = runner.stage_messages(question=question, prompt=rules_prompt, sources=runner.rules_packet(frozen), name="rules_view")
        case_messages = runner.stage_messages(question=question, prompt=case_prompt, sources=runner.casebook_packet(frozen), name="casebook_view")
        rule_content = "\n".join(message["content"] for message in rule_messages)
        case_content = "\n".join(message["content"] for message in case_messages)

        if draft in rule_content or draft in case_content:
            raise RuntimeError(f"A specialist received the stored draft: {lane}")
        for source in frozen["sources"]:
            marker = f"[Source {source['id']}:"
            full_body = (ROOT / source["text_path"]).read_text(encoding="utf-8")
            if marker not in rule_content or full_body not in rule_content:
                raise RuntimeError(f"Rules specialist lacks official source {source['id']}: {lane}")
            if marker in case_content or full_body in case_content:
                raise RuntimeError(f"Casebook specialist received official source {source['id']}: {lane}")
        if "[Source T1-rules:" not in rule_content or "[Source T2-casebook:" in rule_content:
            raise RuntimeError(f"Rules specialist aid boundary failed: {lane}")
        if "[Source T2-casebook:" not in case_content or "[Source T1-rules:" in case_content:
            raise RuntimeError(f"Casebook specialist aid boundary failed: {lane}")

        for condition, sentinel in {"S0": None, "S1": "RULE_MEMO_SENTINEL", "S2": "CASE_MEMO_SENTINEL"}.items():
            memo_type = {"S1": "rules", "S2": "casebook"}.get(condition)
            messages = runner.auditor_messages(
                question=question, draft=draft, memo=sentinel, memo_type=memo_type,
                sources=runner.rules_packet(frozen), frozen=frozen, condition=condition,
            )
            content = "\n".join(message["content"] for message in messages)
            if draft not in content or "[Source T1-rules:" not in content or "[Source T2-casebook:" in content:
                raise RuntimeError(f"Final auditor boundary failed: {lane}:{condition}")
            for source in frozen["sources"]:
                if f"[Source {source['id']}:" not in content:
                    raise RuntimeError(f"Final auditor lacks {source['id']}: {lane}:{condition}")
            if sentinel and sentinel not in content:
                raise RuntimeError(f"Final auditor lacks memo: {lane}:{condition}")

        specialist_first = [frozen["schedule"]["specialist_orders"][f"{lane}:{block['matter_id']}:r1"][0] for block in frozen["schedule"]["blocks"]]
        if Counter(specialist_first) != Counter({"rules": 2, "casebook": 2}):
            raise RuntimeError(f"Specialist order imbalance: {lane}")
        for contrast in frozen["contrasts"]:
            candidate_a = [frozen["schedule"]["judge_pairs"][f"{lane}:{block['matter_id']}:r1:{contrast['id']}"]["candidate_a"] for block in frozen["schedule"]["blocks"]]
            if Counter(candidate_a) != Counter({contrast["numerator"]: 2, contrast["denominator"]: 2}):
                raise RuntimeError(f"Judge label imbalance: {lane}:{contrast['id']}")
        results.append({"lane": lane, "status": "PASS", "specialist_first": dict(Counter(specialist_first))})
    print(json.dumps({"status": "PASS", "checks": results}, indent=2))


if __name__ == "__main__":
    main()
