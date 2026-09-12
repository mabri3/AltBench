from __future__ import annotations

import json
import math
from pathlib import Path
import re
import statistics
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DIMS = ["legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality"]


def latest(path: Path) -> dict[str, dict[str, Any]]:
    out = {}
    for line in path.read_text().splitlines():
        if line.strip():
            value = json.loads(line)
            out[value["cell_key"]] = value
    return out


def rankdata(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=values.__getitem__)
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i + 1
        while j < len(order) and values[order[j]] == values[order[i]]:
            j += 1
        rank = (i + 1 + j) / 2
        for k in order[i:j]:
            ranks[k] = rank
        i = j
    return ranks


def corr(a: list[float], b: list[float]) -> float:
    ma, mb = statistics.mean(a), statistics.mean(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b)) / math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))


def band(value: float) -> int:
    return 0 if value < 80 else 1 if value < 90 else 2


def resources(record: dict[str, Any]) -> dict[str, float | int | None]:
    artifact = ROOT / record["artifact_dir"]
    stderr = (artifact / "stderr.txt").read_text()
    matches = re.findall(r"(?im)^tokens used\s*[:\n]\s*([0-9,]+)", stderr)
    tokens = record.get("reported_total_tokens")
    if tokens is None and matches:
        tokens = int(matches[-1].replace(",", ""))
    return {"tokens": tokens, "latency_ms": record["latency_ms"], "prompt_characters": record["prompt_characters"], "output_characters": record["output_characters"]}


def main() -> None:
    frozen = json.loads((HERE / "freeze-manifest-v2.json").read_text())
    historical = json.loads((ROOT / "experiments/jit-v6-v17-answerable-rest-replication-v1/analysis-v1.json").read_text())["per_matter"]
    records = {model: latest(HERE / f"judge-manifest-{model}-v2.jsonl") for model in ("luna", "terra")}
    cells = {}
    for model in ("luna", "terra"):
        for context in ("package_only", "sample_only"):
            old_scores=[]; new_scores=[]; dim_abs={d:[] for d in DIMS}; dim_bias={d:[] for d in DIMS}
            pair_ok=pair_total=winner_ok=0; resource_rows=[]; matter_rows={}
            for qid in frozen["questions"]:
                record=records[model][f"{model}:{context}:r1:{qid}"]
                if record["status"]!="complete": raise RuntimeError(record["cell_key"])
                resource_rows.append(resources(record))
                base_rank=frozen["historical_baseline"][qid]["baseline_ranking"]
                winner_ok += record["ranking"][0] == base_rank[0]
                for i in range(3):
                    for j in range(i+1,3):
                        pair_total += 1; pair_ok += record["ranking"].index(base_rank[i]) < record["ranking"].index(base_rank[j])
                matter_rows[qid]={"historical_winner":base_rank[0],"observed_winner":record["ranking"][0],"winner_match":record["ranking"][0]==base_rank[0],"ranking":record["ranking"]}
                for arm in frozen["arms"]:
                    old=float(historical[qid]["scores"][arm]); new=float(record["profiles"][arm]["aggregate"])
                    old_scores.append(old); new_scores.append(new)
                    for d in DIMS:
                        delta=float(record["profiles"][arm]["dimensions"][d]["score"])-float(historical[qid]["dimensions"][arm][d])
                        dim_abs[d].append(abs(delta)); dim_bias[d].append(delta)
            diffs=[new-old for old,new in zip(old_scores,new_scores)]
            cells[f"{model}:{context}"]={
                "answer_count":12,
                "mean_absolute_score_error":statistics.mean(abs(x) for x in diffs),
                "mean_score_bias":statistics.mean(diffs),
                "pearson_score_correlation":corr(old_scores,new_scores),
                "spearman_score_correlation":corr(rankdata(old_scores),rankdata(new_scores)),
                "score_band_agreement":sum(band(a)==band(b) for a,b in zip(old_scores,new_scores))/12,
                "pairwise_rank_agreement":pair_ok/pair_total,
                "winner_agreement":winner_ok/4,
                "dimension_mean_absolute_error":{d:statistics.mean(v) for d,v in dim_abs.items()},
                "dimension_mean_bias":{d:statistics.mean(v) for d,v in dim_bias.items()},
                "matters":matter_rows,
                "resources":{"calls":4,"reported_tokens":sum((r["tokens"] or 0) for r in resource_rows),"mean_latency_ms":statistics.mean(r["latency_ms"] for r in resource_rows),"prompt_characters":sum(r["prompt_characters"] for r in resource_rows),"output_characters":sum(r["output_characters"] for r in resource_rows)},
            }
    ranking=sorted(cells, key=lambda k:(-cells[k]["winner_agreement"],-cells[k]["pairwise_rank_agreement"],cells[k]["mean_absolute_score_error"]))
    result={"schema_version":2,"experiment_id":frozen["experiment_id"],"status":"complete","sample_size":{"questions":4,"answers":12,"judgments":16},"historical_sol_reference":"experiments/jit-v6-v17-answerable-rest-replication-v1/analysis-v1.json","cells":cells,"utility_ranking":ranking,"observed_leader":ranking[0],"integrity":{"valid":True,"usable_calls":16,"retries":0,"protocol_expected_call_count":8,"actual_call_count":16,"counting_deviation":"The frozen protocol miscomputed 4 questions x 2 models x 2 contexts as 8. All 16 actual cells were within the authorized factors."}}
    (HERE / "analysis-v2.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__ == "__main__": main()
