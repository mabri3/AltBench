"""Run two direction-only path-preservation repair cells."""
from __future__ import annotations
import importlib.util, json, subprocess, tempfile, time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
OLD=ROOT/'experiments/fcra-wave-1c-isolated-paths-v1'
spec=importlib.util.spec_from_file_location('oldrun',OLD/'run_isolated_paths_v1.py'); old=importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
frozen=old.load_frozen(); cfg=json.loads((HERE/'repair-config-v1.json').read_text())
old.base.HERE=HERE; old.base.RUN_ROOT=HERE/'run-v1'; old.base.FREEZE=OLD/'freeze-manifest-v2.json'

def sliced(q,p,ranges):
    text=(OLD/'packets'/q/f'{p}.md').read_text().splitlines()
    return '\n'.join(line for a,b in ranges for line in text[a-1:b])

def core(): return old.prompt(frozen,'core')
def qblock(q): return old.question_block(frozen,q)
FIELDS=', '.join(cfg['preservation_fields'])

def call(model,lane,q,path,stage,user,rel,prior):
    return old.base.candidate_call(model=model,frozen=frozen,lane=lane,question=q,dose='repair',arm=path,stage=stage,messages=old.messages(core(),user),path=rel,prior=prior,recovery=False)

def run_lane(lane):
    q=cfg['cells'][lane]['question']; manifest=HERE/f'candidate-manifest-{lane}-v1.jsonl'; prior=old.base.latest(manifest)
    model=old.base.build_model_client(old.base.ModelChoice(**frozen['models'][lane]))
    draft=(OLD/'run-v1'/lane/q/'draft/attempt-1/answer.md').read_text()
    blocks={}
    for path,ranges in cfg['cells'][lane]['paths'].items():
        packet=sliced(q,path,ranges)
        instruction=f'''Analyze only {path}. The packet is authority-closed. Do not analyze another regime. If another regime may matter, emit only one allowed handoff label: {cfg["handoffs"]}. Do not invent facts, rules, or citations.\n\n{qblock(q)}\n\nSOURCE-FREE DRAFT\n{draft}\n\nALLOWLISTED PACKET\n{packet}\n\nReturn an internal Markdown preservation record with these headings: {FIELDS}. This is not the user-facing answer.'''
        a=call(model,lane,q,path,'analysis',instruction,Path(path)/'analysis',prior)
        analysis=old.base.answer_from(a)
        verify=f'''Verify this {path} record only against the frozen facts and allowlisted packet. Remove every non-allowlisted fact, rule, citation, or cross-regime analysis. Preserve the headings {FIELDS}.\n\n{qblock(q)}\n\nPACKET\n{packet}\n\nRECORD\n{analysis}'''
        v=call(model,lane,q,path,'verification',verify,Path(path)/'verification',prior); blocks[path]=old.base.answer_from(v)
    rendered=old.render_blocks(blocks); interaction=(OLD/'packets'/q/'interaction.md').read_text()
    integrate=f'''Create an internal integrated preservation record from the verified records. Preserve every supported field. Resolve only interactions supported by the interaction packet. Add no facts or citations. Use the headings {FIELDS}. Do not write the user-facing answer yet.\n\n{qblock(q)}\n\nVERIFIED RECORDS\n{rendered}\n\nINTERACTION PACKET\n{interaction}'''
    i=call(model,lane,q,'integration','integration',integrate,Path('integration'),prior); integrated=old.base.answer_from(i)
    audit=f'''Audit the integrated record against the frozen facts, verified records, and citation allowlists. List every new fact or citation to remove and every verified field to restore. Do not add legal analysis.\n\n{qblock(q)}\n\nVERIFIED RECORDS\n{rendered}\n\nINTEGRATED RECORD\n{integrated}'''
    a=call(model,lane,q,'integration','audit',audit,Path('audit'),prior); audited=old.base.answer_from(a)
    final=f'''Write the final answer as normal, clear product-counsel prose of no more than 500 words. Do not show JSON, field names, or an internal ledger. Preserve every supported conclusion. Apply the audit. Add no fact, citation, or rule outside the frozen facts, verified records, and interaction packet.\n\n{qblock(q)}\n\nVERIFIED RECORDS\n{rendered}\n\nINTEGRATED RECORD\n{integrated}\n\nAUDIT\n{audited}\n\nINTERACTION PACKET\n{interaction}'''
    call(model,lane,q,'integration','revision',final,Path('revision'),prior)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(); p.add_argument('--lane',choices=['luna','gemini'],required=True); args=p.parse_args()
    old.base.load_playmaker_provider_env(); run_lane(args.lane)
