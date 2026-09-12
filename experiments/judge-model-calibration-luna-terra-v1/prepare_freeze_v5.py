from __future__ import annotations
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
def digest(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p:Path)->dict:return {'path':str(p.relative_to(ROOT)),'sha256':digest(p)}
def main()->None:
    v4=json.loads((HERE/'freeze-manifest-v4.json').read_text());v4['schema_version']=5;v4['experiment_id']='judge-model-calibration-luna-terra-v5';v4['contexts']=['package_similarity'];v4['schedule']={'package_similarity':v4['schedule']['package_model_benchmark']};v4['inputs']['protocol_v5']=rec(HERE/'test-protocol-v5.md');v4['inputs']['similarity_prompt_v5']=rec(HERE/'compact-similarity-prompt-v5.md');v4['inputs'].pop('protocol_v4',None);v4['inputs'].pop('benchmark_prompt_v4',None);v4['comparison_artifacts']['analysis_v4']=rec(HERE/'analysis-v4.json');(HERE/'freeze-manifest-v5.json').write_text(json.dumps(v4,indent=2)+'\n')
if __name__=='__main__':main()
