#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
def dig(p): return sha256(p.read_bytes()).hexdigest()
def main():
 f=json.loads((HERE/'freeze-manifest-v1.json').read_text()); rows={r['cell_key']:r for r in map(json.loads,(HERE/'candidate-manifest-v1.jsonl').read_text().splitlines()) if r.get('status')=='complete'}
 out={}
 for key,c in f['cells'].items():
  if key not in rows: raise RuntimeError(f'incomplete {key}')
  controls=c['answers']; recs={
   'shared_start':controls['shared_start'],'old_fork':controls['old_fork'],'direct_revision':controls['direct_revision'],
   'gated_revision':controls['gated_revision'],'one_shot_comparative':controls['one_shot_comparative'],'prior_cross_examination':controls['cross_examination']}
  for arm,name in [('sol_raw','sol-raw.md'),('sol_direct','sol-direct.md'),('sol_final_classifier','sol-final-classifier.md'),('sol_neutral_cross','sol-neutral-cross.md')]:
   p=HERE/'run-v1'/key/name; recs[arm]={'path':str(p.relative_to(ROOT)),'sha256':dig(p)}
  for r in recs.values():
   p=ROOT/r['path']; assert dig(p)==r['sha256'] and p.read_text().strip()
  out[key]=recs
 result={'schema_version':1,'experiment_id':HERE.name,'status':'frozen_before_judging','answers':out,'candidate_manifest_sha256':dig(HERE/'candidate-manifest-v1.jsonl')}
 (HERE/'candidate-freeze-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n'); print('CANDIDATES_FROZEN 40 answers')
if __name__=='__main__': main()
