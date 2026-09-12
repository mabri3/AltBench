#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[1]
def dig(p): return sha256(p.read_bytes()).hexdigest()
def main():
 f=json.loads((H/'freeze-manifest-v1.json').read_text()); f['schema_version']=2; f['status']='frozen'; f['version']='v2'; f['setup_history']={'v1':'DeepSeek strict json_schema probe returned HTTP 400; zero legal calls'}; f['transport']={'deepseek':'json_object plus prompted schema, reasoning_effort max, thinking enabled','kimi':'json_object plus prompted schema, provider-default reasoning'}
 for name in ('test-protocol-v2.md','prepare_freeze_v2.py','run_adjudicators_v2.py','freeze_selections_v2.py','analyze_v2.py'):
  p=H/name; f['frozen_artifacts'][str(p.relative_to(ROOT))]=dig(p)
 (H/'freeze-manifest-v2.json').write_text(json.dumps(f,indent=2,sort_keys=True)+'\n'); print('FROZEN_V2 4 cells; 2 probes; 8 legal calls; transport-only correction')
if __name__=='__main__': main()
