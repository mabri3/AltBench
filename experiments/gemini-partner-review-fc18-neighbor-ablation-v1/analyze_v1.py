#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def agg(x): return round(.3*x['legal_accuracy']+.25*x['coverage']+.2*x['usefulness']+.15*x['source_support']+.1*x['communication'],3)
def main():
 rows=json.loads((HERE/'results.json').read_text()); out=[]
 for r in rows:
  raw=r['judge']['candidates'][r['label_map']['raw']]; review=r['judge']['candidates'][r['label_map']['reviewed']]
  out.append({'id':r['id'],'raw':{**raw,'aggregate':agg(raw)},'reviewed':{**review,'aggregate':agg(review)},'delta':{k:round(review[k]-raw[k],3) for k in ['legal_accuracy','coverage','usefulness','source_support','communication']}|{'aggregate':round(agg(review)-agg(raw),3)}})
 summary={'n':len(out),'improved_aggregate':sum(x['delta']['aggregate']>0 for x in out),'worse_aggregate':sum(x['delta']['aggregate']<0 for x in out),'same_aggregate':sum(x['delta']['aggregate']==0 for x in out),'mean_delta':{k:round(sum(x['delta'][k] for x in out)/len(out),3) for k in ['legal_accuracy','coverage','usefulness','source_support','communication','aggregate']},'rows':out}
 (HERE/'analysis-v1.json').write_text(json.dumps(summary,indent=2)); print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
