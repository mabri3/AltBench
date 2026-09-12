#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("candidate_v1", HERE / "run_candidates_v1.py")
runner = importlib.util.module_from_spec(spec); assert spec.loader; spec.loader.exec_module(runner)


def main() -> None:
    runner.load_playmaker_provider_env()
    frozen = runner.load_frozen()
    qid = "W1CCOUNTEROFFER-N4"
    packet = frozen["questions"][qid]["packet"]
    aliases = ["W1C-PACKET", "W1CCOUNTEROFFER-N4", "W1CCOUNTER-N4", *[f"FULL{i:02d}" for i in (1,2,3,5,8,9,10,11,12,13)]]
    frozen["questions"][qid]["map_sources"] = [{"id": alias, "law_family":"Regulation B / FCRA / Regulation V", "authority_type":"frozen official authority packet alias", "citation":"Frozen W1 counteroffer packet", "locator":alias, **packet} for alias in aliases]
    original = runner.latest()
    runner.MANIFEST = HERE / "candidate-manifest-w1-source-id-repair-v2.jsonl"
    runner.RUN = HERE / "run-w1-source-id-repair-v2"
    with runner.MANIFEST.open("w", encoding="utf-8") as handle:
        for cfg in frozen["configs"]:
            row = dict(original[f"{qid}:{cfg['id']}:one-pass"])
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    runner.parallel([(frozen, qid, cfg) for cfg in frozen["configs"]], runner.full_loop, workers=3)


if __name__ == "__main__": main()
