from __future__ import annotations
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
def digest(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p:Path)->dict:return {'path':str(p.relative_to(ROOT)),'sha256':digest(p)}
def main()->None:
    v5=json.loads((HERE/'freeze-manifest-v5.json').read_text());v5['schema_version']=6;v5['experiment_id']='judge-model-calibration-sol-light-v6';v5['models']={'sol_light':{'provider':'chatgpt','model':'gpt-5.6-sol','effort':'low'}};v5['expected_calls']={'sol_light':4,'total':4};v5['inputs']['protocol_v6']=rec(HERE/'test-protocol-v6.md');v5['inputs'].pop('protocol_v5',None);v5['comparison_artifacts']['analysis_v5']=rec(HERE/'analysis-v5.json');(HERE/'freeze-manifest-v6.json').write_text(json.dumps(v5,indent=2)+'\n')
if __name__=='__main__':main()
