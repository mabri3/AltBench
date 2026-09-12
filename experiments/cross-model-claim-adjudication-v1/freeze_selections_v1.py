#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path
H=Path(__file__).resolve().parent
def dig(p): return sha256(p.read_bytes()).hexdigest()
def main():
 f=json.loads((H/'freeze-manifest-v1.json').read_text()); rows=[r for r in map(json.loads,(H/'adjudication-manifest-v1.jsonl').read_text().splitlines()) if r.get('status')=='complete' and r['call_key'].split(':',1)[0] in f['adjudicators'] and not r['call_key'].startswith('probe:')]
 if len(rows)!=8: raise RuntimeError(f'expected 8 adjudications, got {len(rows)}')
 out={}
 for r in rows:
  expected=f['cells'][r['cell_key']]['answers'][r['selected_arm']]['sha256']
  if r['selected_sha256']!=expected: raise RuntimeError('selected answer changed')
  p=H/'run-v1/adjudications'/r['provider_id']/r['cell_key']/'selected-answer.md'
  if dig(p)!=expected: raise RuntimeError('selected file hash mismatch')
  out.setdefault(r['provider_id'],{})[r['cell_key']]={'selected_arm':r['selected_arm'],'sha256':r['selected_sha256'],'path':str(p.relative_to(H.parents[1]))}
 v={'schema_version':1,'status':'frozen_before_analysis','selections':out,'manifest_sha256':dig(H/'adjudication-manifest-v1.jsonl')}
 (H/'selection-freeze-v1.json').write_text(json.dumps(v,indent=2,sort_keys=True)+'\n'); print('SELECTIONS_FROZEN 8')
if __name__=='__main__': main()
