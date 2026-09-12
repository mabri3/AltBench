from __future__ import annotations
import argparse,json,re,subprocess,tempfile,time
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
def append(path:Path,value:dict)->None:
    with path.open('a') as f:f.write(json.dumps(value,sort_keys=True)+'\n')
def latest(path:Path)->dict:
    out={}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                x=json.loads(line);out[x['cell_key']]=x
    return out
def tokens(stderr:str):
    m=re.findall(r'(?im)^tokens used\s*[:\n]\s*([0-9,]+)',stderr)
    return int(m[-1].replace(',','')) if m else None
def run(frozen:dict,model_key:str,qid:str)->dict:
    manifest=HERE/f'judge-manifest-{model_key}-v3.jsonl'; key=f'{model_key}:historical_exact:{qid}'
    prior=latest(manifest).get(key)
    if prior and prior.get('status') in ('complete','technical_exhausted'):return prior
    model=frozen['models'][model_key]; records=frozen['historical_artifacts'][qid]
    prompt=(ROOT/records['input']['path']).read_text(); schema=ROOT/records['schema']['path']
    for attempt in range(1,4):
        artifact=HERE/'run-v3'/model_key/'historical_exact'/qid/f'attempt-{attempt}';artifact.mkdir(parents=True,exist_ok=False)
        output=artifact/'output.json'; started={'cell_key':key,'status':'started','model_key':model_key,'question':qid,'attempt':attempt,**model,'historical_input_sha256':records['input']['sha256'],'historical_schema_sha256':records['schema']['sha256'],'prompt_characters':len(prompt)};append(manifest,started)
        cmd=['codex','exec','--model',model['model'],'-c','model_reasoning_effort="medium"','--ephemeral','--skip-git-repo-check','--sandbox','read-only','--output-schema',str(schema.resolve()),'--output-last-message',str(output.resolve()),'-']
        began=time.monotonic()
        with tempfile.TemporaryDirectory(prefix=f'altbench-historical-{model_key}-{qid.lower()}-') as tmp:c=subprocess.run(cmd,input=prompt,text=True,capture_output=True,cwd=tmp)
        latency=round((time.monotonic()-began)*1000,3);(artifact/'stdout.txt').write_text(c.stdout);(artifact/'stderr.txt').write_text(c.stderr)
        try:
            value=json.loads(output.read_text());
            if c.returncode!=0 or set(value['candidates'])!=set(f'Candidate {x}' for x in 'ABCDEF') or len(value['ranking'])!=6:raise RuntimeError('invalid historical-schema output')
            record={**started,'status':'complete','judgment':value,'latency_ms':latency,'reported_total_tokens':tokens(c.stderr),'output_characters':len(output.read_text()),'artifact_dir':str(artifact.relative_to(ROOT))}
        except Exception as exc:record={**started,'status':'judge_error','error':f'{type(exc).__name__}: {exc}','returncode':c.returncode,'retryable':c.returncode!=0,'latency_ms':latency,'artifact_dir':str(artifact.relative_to(ROOT))}
        append(manifest,record);print('JUDGE_DONE '+json.dumps({'cell_key':key,'status':record['status'],'attempt':attempt}),flush=True)
        if record['status']=='complete':return record
        if record.get('retryable') and attempt<3:continue
        exhausted={**record,'status':'technical_exhausted'};append(manifest,exhausted);return exhausted
    raise AssertionError
def main()->None:
    p=argparse.ArgumentParser();p.add_argument('--model',choices=('luna','terra'),required=True);p.add_argument('--workers',type=int,default=4);a=p.parse_args();f=json.loads((HERE/'freeze-manifest-v3.json').read_text())
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futures=[ex.submit(run,f,a.model,q) for q in f['questions']]
        for future in as_completed(futures):future.result()
if __name__=='__main__':main()
