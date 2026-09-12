#!/usr/bin/env python3
from __future__ import annotations
import importlib.util, json, os, time
from pathlib import Path
import httpx
from playmaker.providers.base import schema_instruction

H=Path(__file__).resolve().parent; ROOT=H.parents[1]
sp=importlib.util.spec_from_file_location('v1',H/'run_adjudicators_v1.py'); v1=importlib.util.module_from_spec(sp); assert sp.loader; sp.loader.exec_module(v1)
v1.HERE=H/'v2-work'; v1.MANIFEST=H/'adjudication-manifest-v2.jsonl'
def load_v2():
 f=json.loads((H/'freeze-manifest-v2.json').read_text())
 if f.get('status')!='frozen' or f.get('version')!='v2': raise RuntimeError('v2 not frozen')
 for p,h in f['frozen_artifacts'].items():
  if v1.dig(ROOT/p)!=h: raise RuntimeError(f'frozen artifact changed: {p}')
 return f
def custom_call(f,model,messages,out,schema_value,key):
 v1.prior.old.prior.prior.load_playmaker_provider_env(); errors=[]
 endpoint='https://api.deepseek.com' if model['provider']=='deepseek' else 'https://api.neuralwatt.com/v1'
 env='DEEPSEEK_API_KEY' if model['provider']=='deepseek' else 'NEURALWATT_API_KEY'; token=os.environ.get(env)
 if not token: raise RuntimeError(f'{env} unavailable')
 prepared=[{'role':'system','content':schema_instruction(schema_value)},*messages]
 for attempt in range(1,f['maximum_attempts']+1):
  art=out/f'attempt-{attempt}'
  try:
   art.mkdir(parents=True,exist_ok=False); (art/'messages.json').write_text(json.dumps(prepared,indent=2,ensure_ascii=False)+'\n')
   payload={'model':model['model'],'messages':prepared,'response_format':{'type':'json_object'}}
   if model['provider']=='deepseek': payload.update(reasoning_effort='max',thinking={'type':'enabled'})
   began=time.monotonic()
   with httpx.Client(timeout=f['timeout_seconds']) as client: response=client.post(endpoint+'/chat/completions',headers={'Authorization':f'Bearer {token}'},json=payload)
   response.raise_for_status(); body=response.json(); choice=body['choices'][0]; raw=choice.get('message',{}).get('content') or ''
   if isinstance(raw,list): raw=''.join(x.get('text','') for x in raw if isinstance(x,dict))
   (art/'raw-output.txt').write_text(str(raw)); value=json.loads(raw)
   metrics={'latency_ms':round((time.monotonic()-began)*1000,3),'finish_reason':choice.get('finish_reason')}
   usage=body.get('usage',{})
   for source,target in [('prompt_tokens','input_tokens'),('completion_tokens','output_tokens'),('total_tokens','total_tokens')]:
    if isinstance(usage.get(source),(int,float)): metrics[target]=usage[source]
   return value,{'attempt':attempt,'metrics':{'latency_ms':metrics['latency_ms'],'metrics':metrics,'diagnostics':[]},'prior_errors':errors,'artifact_dir':str(art.relative_to(ROOT))}
  except Exception as e:
   err=f'{type(e).__name__}: {e}'; errors.append(err); v1.append({'call_key':f'{key}:attempt:{attempt}','status':'error','error':err})
   if attempt==f['maximum_attempts'] or not (isinstance(e,(ValueError,json.JSONDecodeError)) or v1.prior.old.prior.prior.retryable(e)): raise
   time.sleep(2**attempt)
 raise RuntimeError
v1.load=load_v2; v1.call=custom_call
if __name__=='__main__': v1.main()
