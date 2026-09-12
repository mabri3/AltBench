#!/usr/bin/env python3
from collections import Counter
from decimal import Decimal,ROUND_HALF_UP
import json
from pathlib import Path
H=Path(__file__).resolve().parent
ARMS=['shared_start','old_fork','direct_revision','gated_revision','one_shot_comparative','prior_cross_examination','sol_raw','sol_direct','sol_final_classifier','sol_neutral_cross']
D=['legal_accuracy','material_issue_coverage','practical_usefulness_actionability','source_support_traceability','communication_quality']
def mean(v): return float((sum(Decimal(str(x)) for x in v)/Decimal(len(v))).quantize(Decimal('.001'),rounding=ROUND_HALF_UP))
def prof(rs,a): return {'aggregate':mean([r['profiles'][a]['aggregate'] for r in rs]),'dimensions':{d:mean([r['profiles'][a]['dimensions'][d]['score'] for r in rs]) for d in D},'guard_breaches':sum(x['status']=='breached' for r in rs for x in r['profiles'][a]['critical_guards']),'material_errors':sum(len(r['profiles'][a]['material_legal_errors']) for r in rs)}
def contrast(rs,a,b):
 ds=[r['profiles'][a]['aggregate']-r['profiles'][b]['aggregate'] for r in rs]; return {'contrast':f'{a}_minus_{b}','mean_delta':mean(ds),'wins':sum(x>0 for x in ds),'losses':sum(x<0 for x in ds),'ties':sum(x==0 for x in ds),'range':[min(ds),max(ds)]}
def trans(rs,a,b,field):
 c=Counter()
 for r in rs:
  x={i['id']:i['status'] for i in r['profiles'][a][field]}; y={i['id']:i['status'] for i in r['profiles'][b][field]}
  for k,v in x.items(): c[f'{v}->{y[k]}']+=1
 return dict(sorted(c.items()))
def main():
 js=list(map(json.loads,(H/'judge-manifest-sol-v1.jsonl').read_text().splitlines())); cs=[x for x in map(json.loads,(H/'candidate-manifest-v1.jsonl').read_text().splitlines()) if x.get('status')=='complete' and ':' in x['cell_key'] and not x['cell_key'].startswith('raw:')]
 pooled={a:prof(js,a) for a in ARMS}; attempts=len(list((H/'run-v1').glob('**/raw-output.txt')))-len(list((H/'run-v1/judge').glob('**/raw-output.txt')))
 out={'schema_version':1,'status':'complete','quality_selection':{'pooled_rankings':sorted(({'configuration':a,**pooled[a]} for a in ARMS),key=lambda x:-x['aggregate'])},'matter_results':{r['cell_key']:{a:{'aggregate':r['profiles'][a]['aggregate'],'dimensions':{d:r['profiles'][a]['dimensions'][d]['score'] for d in D}} for a in ARMS} for r in js},'contrasts':[contrast(js,'sol_raw','shared_start'),contrast(js,'sol_direct','sol_raw'),contrast(js,'sol_final_classifier','prior_cross_examination'),contrast(js,'sol_neutral_cross','sol_direct'),contrast(js,'sol_neutral_cross','sol_final_classifier')],'item_transitions':{a:trans(js,a,'sol_neutral_cross','required_items') for a in ('sol_raw','sol_direct','sol_final_classifier')},'guard_transitions':{a:trans(js,a,'sol_neutral_cross','critical_guards') for a in ('sol_raw','sol_direct','sol_final_classifier')},'decisions':{r['cell_key']:{'final_only':r['final_only'],'neutral':r['neutral'],'neutrality':r['neutrality']} for r in cs},'resources':{'candidate_api_attempts':attempts,'accepted_candidate_calls':sum(len(r['calls']) for r in cs)+3,'field_repairs':sum(len(r['field_repairs']) for r in cs),'judge_calls':len(js),'judge_latency_ms_sum':round(sum(r['metrics']['latency_ms'] for r in js),3)}}
 (H/'analysis-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if __name__=='__main__': main()
