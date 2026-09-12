import json
from pathlib import Path
H=Path(__file__).resolve().parent
def a(x): return round(.3*x['legal_accuracy']+.25*x['coverage']+.2*x['usefulness']+.15*x['source_support']+.1*x['communication'],3)
r=[]
for z in json.loads((H/'results.json').read_text()):
 x=z['judge']['candidates']; raw=x[z['label_map']['raw']]; review=x[z['label_map']['reviewed']]; d={k:round(review[k]-raw[k],2) for k in ['legal_accuracy','coverage','usefulness','source_support','communication']};d['aggregate']=round(a(review)-a(raw),2);r.append({'id':z['id'],'raw':{**raw,'aggregate':a(raw)},'reviewed':{**review,'aggregate':a(review)},'delta':d})
o={'n':len(r),'mean_delta':{k:round(sum(x['delta'][k] for x in r)/len(r),2) for k in list(r[0]['delta'])},'improved':sum(x['delta']['aggregate']>0 for x in r),'worse':sum(x['delta']['aggregate']<0 for x in r),'rows':r};(H/'analysis-v2.json').write_text(json.dumps(o,indent=2));print(json.dumps(o,indent=2))
