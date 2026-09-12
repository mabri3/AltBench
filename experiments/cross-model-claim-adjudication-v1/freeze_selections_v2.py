#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path
H=Path(__file__).resolve().parent
def dig(p): return sha256(p.read_bytes()).hexdigest()
def main():
 f=json.loads((H/'freeze-manifest-v2.json').read_text()); rows=[r for r in map(json.loads,(H/'adjudication-manifest-v2.jsonl').read_text().splitlines()) if r.get('status')=='complete' and not r['call_key'].startswith('probe:')]
 if len(rows)!=8: raise RuntimeError(f'expected 8 adjudications, got {len(rows)}')
 out={}
 for r in rows:
  expected=f['cells'][r['cell_key']]['answers'][r['selected_arm']]['sha256']; p=H/'v2-work/run-v1/adjudications'/r['provider_id']/r['cell_key']/'selected-answer.md'
  if r['selected_sha256']!=expected or dig(p)!=expected: raise RuntimeError('selected answer changed')
  out.setdefault(r['provider_id'],{})[r['cell_key']]={'selected_arm':r['selected_arm'],'sha256':expected,'path':str(p.relative_to(H.parents[1]))}
 v={'schema_version':2,'status':'frozen_before_analysis','selections':out,'manifest_sha256':dig(H/'adjudication-manifest-v2.jsonl')}
 (H/'selection-freeze-v2.json').write_text(json.dumps(v,indent=2,sort_keys=True)+'\n'); print('SELECTIONS_FROZEN_V2 8')
if __name__=='__main__': main()
