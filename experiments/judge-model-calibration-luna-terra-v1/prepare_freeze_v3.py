from __future__ import annotations
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
HIST=ROOT/'experiments/jit-v6-v17-answerable-rest-replication-v1'
QIDS=('W1C-DENIAL','W1C-COUNTEROFFER','RB-02','FCRA-AN-01')
def digest(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p:Path)->dict:return {'path':str(p.relative_to(ROOT)),'sha256':digest(p)}
def main()->None:
    v2=json.loads((HERE/'freeze-manifest-v2.json').read_text())
    artifacts={}
    for qid in QIDS:
        base=HIST/'run-v1/judge'/qid/'attempt-1'
        artifacts[qid]={'input':rec(base/'input.txt'),'schema':rec(base/'schema.json'),'sol_output':rec(base/'output.json')}
    frozen={'schema_version':3,'experiment_id':'judge-model-calibration-luna-terra-v3','status':'frozen','models':v2['models'],'questions':list(QIDS),'selected_arms':v2['arms'],'historical_artifacts':artifacts,'historical_manifest':rec(HIST/'judge-manifest-sol-v1.jsonl'),'historical_analysis':rec(HIST/'analysis-v1.json'),'package_results':{'luna':rec(HERE/'judge-manifest-luna-v2.jsonl'),'terra':rec(HERE/'judge-manifest-terra-v2.jsonl')},'protocol':rec(HERE/'test-protocol-v3.md'),'expected_new_calls':8}
    (HERE/'freeze-manifest-v3.json').write_text(json.dumps(frozen,indent=2)+'\n')
if __name__=='__main__':main()
