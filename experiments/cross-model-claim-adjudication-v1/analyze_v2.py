#!/usr/bin/env python3
from decimal import Decimal,ROUND_HALF_UP
import json
from pathlib import Path
H=Path(__file__).resolve().parent; PRIOR=H.parent/'sol-light-neutral-cross-examination-v1'
D=['legal_accuracy','material_issue_coverage','practical_usefulness_actionability','source_support_traceability','communication_quality']
EXPECTED={'terra_medium:FC18-N2':('unsupported','raw'),'luna_medium:FC18-N2':('supported','direct'),'luna_medium:FC-18':('supported','direct'),'luna_medium:W1CCOUNTEROFFER-N4':('supported','direct')}
def mean(xs): return float((sum(Decimal(str(x)) for x in xs)/Decimal(len(xs))).quantize(Decimal('.001'),rounding=ROUND_HALF_UP))
def main():
 allrows=list(map(json.loads,(H/'adjudication-manifest-v2.jsonl').read_text().splitlines())); rows=[r for r in allrows if r.get('status')=='complete' and not r['call_key'].startswith('probe:')]; js={r['cell_key']:r for r in map(json.loads,(PRIOR/'judge-manifest-sol-v1.jsonl').read_text().splitlines())}; profiles={}; cells={}; decisions={}
 for pid in ('deepseek','kimi'):
  rs=[r for r in rows if r['provider_id']==pid]; ps=[]; hits=0; class_hits=0
  for r in rs:
   p=js[r['cell_key']]['profiles']['sol_'+r['selected_arm']]; ps.append(p); expc,expa=EXPECTED[r['cell_key']]; hits+=r['selected_arm']==expa; class_hits+=r['decision']['objection_classification']==expc
   cells.setdefault(r['cell_key'],{})[pid]={'selected_arm':r['selected_arm'],'classification':r['decision']['objection_classification'],'aggregate':p['aggregate'],'dimensions':{d:p['dimensions'][d]['score'] for d in D},'guard_breaches':sum(x['status']=='breached' for x in p['critical_guards']),'material_errors':len(p['material_legal_errors']),'evidence_valid':r['evidence_valid']}; decisions[f'{pid}:{r["cell_key"]}']=r['decision']
  profiles[pid]={'aggregate':mean([p['aggregate'] for p in ps]),'dimensions':{d:mean([p['dimensions'][d]['score'] for p in ps]) for d in D},'guard_breaches':sum(x['status']=='breached' for p in ps for x in p['critical_guards']),'material_errors':sum(len(p['material_legal_errors']) for p in ps),'selection_hits':hits,'classification_hits':class_hits,'valid_evidence':sum(r['evidence_valid'] for r in rs)}
 controls={}
 for arm in ('sol_raw','sol_direct','sol_neutral_cross'):
  ps=[r['profiles'][arm] for r in js.values()]; controls[arm]={'aggregate':mean([p['aggregate'] for p in ps]),'dimensions':{d:mean([p['dimensions'][d]['score'] for p in ps]) for d in D},'guard_breaches':sum(x['status']=='breached' for p in ps for x in p['critical_guards']),'material_errors':sum(len(p['material_legal_errors']) for p in ps)}
 out={'schema_version':2,'status':'complete','adjudicator_profiles':profiles,'control_profiles':controls,'cell_results':cells,'selection_agreement_cells':sum(cells[k]['deepseek']['selected_arm']==cells[k]['kimi']['selected_arm'] for k in cells),'decisions':decisions,'resources':{'provider_probes':2,'legal_calls':len(rows),'new_sol_calls':0,'legal_latency_ms_sum':round(sum(r['metrics']['latency_ms'] for r in rows),3),'input_tokens':sum(r['metrics']['metrics'].get('input_tokens',0) for r in rows),'output_tokens':sum(r['metrics']['metrics'].get('output_tokens',0) for r in rows),'technical_errors':sum(r.get('status')=='error' for r in allrows)}}
 (H/'analysis-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if __name__=='__main__': main()
