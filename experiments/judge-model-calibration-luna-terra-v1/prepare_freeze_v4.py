from __future__ import annotations
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
def digest(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p:Path)->dict:return {'path':str(p.relative_to(ROOT)),'sha256':digest(p)}
def main()->None:
    v2=json.loads((HERE/'freeze-manifest-v2.json').read_text())
    v2['schema_version']=4;v2['experiment_id']='judge-model-calibration-luna-terra-v4';v2['status']='frozen';v2['contexts']=['package_model_benchmark'];v2['schedule']={'package_model_benchmark':v2['schedule']['package_only']};v2['expected_calls']={'luna':4,'terra':4,'total':8}
    v2['inputs']={'protocol_v4':rec(HERE/'test-protocol-v4.md'),'benchmark_prompt_v4':rec(HERE/'compact-model-benchmark-prompt-v4.md'),'calibration_manifest':v2['inputs']['calibration_manifest'],'package_manifest':v2['inputs']['package_manifest'],'predecessor_freeze':v2['inputs']['predecessor_freeze'],'source-coverage-v1.md':v2['inputs']['source-coverage-v1.md']}
    v2['comparison_artifacts']={'historical_analysis':rec(ROOT/'experiments/jit-v6-v17-answerable-rest-replication-v1/analysis-v1.json'),'package_analysis_v3':rec(HERE/'analysis-v3.json')}
    (HERE/'freeze-manifest-v4.json').write_text(json.dumps(v2,indent=2)+'\n')
if __name__=='__main__':main()
