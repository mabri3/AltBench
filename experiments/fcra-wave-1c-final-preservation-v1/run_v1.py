"""Run verified integration and final-prose preservation once per model."""
from __future__ import annotations
import importlib.util, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
OLD=ROOT/'experiments/fcra-wave-1c-isolated-paths-v1'; Q='W1C-COUNTEROFFER'
spec=importlib.util.spec_from_file_location('oldrun',OLD/'run_isolated_paths_v1.py'); old=importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
frozen=old.load_frozen(); cfg=json.loads((HERE/'config-v1.json').read_text())
old.base.HERE=HERE; old.base.RUN_ROOT=HERE/'run-v1'; old.base.FREEZE=OLD/'freeze-manifest-v2.json'
FIELDS=', '.join(cfg['fields'])

def sliced(path,ranges):
    lines=(OLD/'packets'/Q/f'{path}.md').read_text().splitlines()
    return '\n'.join(line for a,b in ranges for line in lines[a-1:b])

def call(model,lane,arm,stage,user,rel,prior):
    return old.base.candidate_call(model=model,frozen=frozen,lane=lane,question=Q,dose='final_preservation',arm=arm,stage=stage,messages=old.messages(old.prompt(frozen,'core'),user),path=rel,prior=prior,recovery=False)

def answer(record): return old.base.answer_from(record)

def run(lane):
    manifest=HERE/f'candidate-manifest-{lane}-v1.jsonl'; prior=old.base.latest(manifest)
    model=old.base.build_model_client(old.base.ModelChoice(**frozen['models'][lane]))
    draft=(OLD/'run-v1'/lane/Q/'draft/attempt-1/answer.md').read_text(); qb=old.question_block(frozen,Q)
    blocks={}
    for path,ranges in cfg['paths'].items():
        packet=sliced(path,ranges)
        a=call(model,lane,path,'analysis',f'''Analyze only {path}. Use only the frozen facts and allowlisted packet. Other regimes receive only these handoff labels: {cfg["handoffs"]}. Do not invent facts, law, or citations. Return an internal Markdown record with headings {FIELDS}.\n\n{qb}\n\nDRAFT\n{draft}\n\nPACKET\n{packet}''',Path(path)/'analysis',prior)
        v=call(model,lane,path,'verification',f'''Correct this {path} record against the frozen facts and allowlisted packet. Remove foreign-regime analysis and non-allowlisted content. Preserve headings {FIELDS}.\n\n{qb}\n\nPACKET\n{packet}\n\nRECORD\n{answer(a)}''',Path(path)/'verification',prior)
        blocks[path]=answer(v)
    interaction=(OLD/'packets'/Q/'interaction.md').read_text(); rendered=old.render_blocks(blocks)
    i=call(model,lane,'integration','integration',f'''Integrate the verified records into one internal record with headings {FIELDS}. Preserve every supported field. Resolve only interactions supported by the interaction packet. Add nothing new.\n\n{qb}\n\nVERIFIED PATHS\n{rendered}\n\nINTERACTION PACKET\n{interaction}''',Path('integration'),prior)
    iv=call(model,lane,'integration','integration_verification',f'''Verify and correct the integrated record. Compare every field with every verified path. Restore every supported exception, timing rule, content item, and control. Remove new facts, rules, and citations. Return one corrected internal record with headings {FIELDS}.\n\n{qb}\n\nVERIFIED PATHS\n{rendered}\n\nINTEGRATED RECORD\n{answer(i)}\n\nINTERACTION PACKET\n{interaction}''',Path('integration_verification'),prior)
    prose=call(model,lane,'integration','prose',f'''Convert the corrected internal record into normal product-counsel prose of no more than 500 words. Do not show JSON, field headings, or an internal ledger. Preserve every material supported field. Add nothing new.\n\n{qb}\n\nCORRECTED RECORD\n{answer(iv)}''',Path('prose'),prior)
    call(model,lane,'integration','final_verification',f'''Return a corrected final answer in ordinary product-counsel prose, no more than 500 words. Compare the prose with the corrected record. Restore every omitted material result, timing rule, content requirement, exception, and control. Remove every fact, citation, or proposition not present in the frozen facts or corrected record. Do not show JSON, field headings, a checklist, or comments about this verification.\n\n{qb}\n\nCORRECTED RECORD\n{answer(iv)}\n\nDRAFT PROSE\n{answer(prose)}''',Path('final_verification'),prior)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(); p.add_argument('--lane',choices=['luna','gemini'],required=True); args=p.parse_args()
    old.base.load_playmaker_provider_env(); run(args.lane)
