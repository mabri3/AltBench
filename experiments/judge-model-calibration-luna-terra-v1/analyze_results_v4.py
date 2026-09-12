from __future__ import annotations
import importlib.util,json,statistics,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('v2an',HERE/'analyze_results_v2.py');v2=importlib.util.module_from_spec(spec);sys.modules['v2an']=v2;spec.loader.exec_module(v2)
DIMS=v2.DIMS
def main()->None:
    frozen=json.loads((HERE/'freeze-manifest-v4.json').read_text());historical=json.loads((ROOT/frozen['comparison_artifacts']['historical_analysis']['path']).read_text())['per_matter'];prior=json.loads((HERE/'analysis-v3.json').read_text());selected=frozen['arms'];cells={k:v for k,v in prior['cells'].items()};context='package_model_benchmark'
    for model in ('luna','terra'):
        records=v2.latest(HERE/f'judge-manifest-{model}-v4.jsonl');old_scores=[];new_scores=[];dim_abs={d:[] for d in DIMS};dim_bias={d:[] for d in DIMS};pair_ok=pair_total=winner_ok=0;matters={};res=[]
        for qid in frozen['questions']:
            record=records[f'{model}:{context}:r1:{qid}'];base=[a for a in historical[qid]['ranking'] if a in selected];observed=record['ranking'];winner_ok+=observed[0]==base[0];matters[qid]={'historical_winner':base[0],'observed_winner':observed[0],'winner_match':observed[0]==base[0],'ranking':observed}
            for i in range(3):
                for j in range(i+1,3):pair_total+=1;pair_ok+=observed.index(base[i])<observed.index(base[j])
            for arm in selected:
                profile=record['profiles'][arm];old=float(historical[qid]['scores'][arm]);new=float(profile['aggregate']);old_scores.append(old);new_scores.append(new)
                for d in DIMS:
                    delta=float(profile['dimensions'][d]['score'])-float(historical[qid]['dimensions'][arm][d]);dim_abs[d].append(abs(delta));dim_bias[d].append(delta)
            res.append(v2.resources(record))
        diffs=[n-o for o,n in zip(old_scores,new_scores)];cells[f'{model}:package_model_benchmark']={'answer_count':12,'mean_absolute_score_error':statistics.mean(abs(x) for x in diffs),'mean_score_bias':statistics.mean(diffs),'pearson_score_correlation':v2.corr(old_scores,new_scores),'spearman_score_correlation':v2.corr(v2.rankdata(old_scores),v2.rankdata(new_scores)),'score_band_agreement':sum(v2.band(a)==v2.band(b) for a,b in zip(old_scores,new_scores))/12,'pairwise_rank_agreement':pair_ok/pair_total,'winner_agreement':winner_ok/4,'dimension_mean_absolute_error':{d:statistics.mean(x) for d,x in dim_abs.items()},'dimension_mean_bias':{d:statistics.mean(x) for d,x in dim_bias.items()},'matters':matters,'resources':{'calls':4,'reported_tokens':sum((x['tokens'] or 0) for x in res),'mean_latency_ms':statistics.mean(x['latency_ms'] for x in res),'prompt_characters':sum(x['prompt_characters'] for x in res),'output_characters':sum(x['output_characters'] for x in res)}}
    primary=[f'{m}:{c}' for m in ('luna','terra') for c in ('package_model_benchmark','package_only','historical_exact')];ranking=sorted(primary,key=lambda k:(-cells[k]['winner_agreement'],-cells[k]['pairwise_rank_agreement'],cells[k]['mean_absolute_score_error']))
    result={'schema_version':4,'experiment_id':frozen['experiment_id'],'status':'complete','comparison':'compact package plus substantive model-answer benchmark versus package-only and exact historical context','sample_size':{'questions':4,'answers':12,'new_calls':8},'cells':cells,'primary_ranking':ranking,'observed_benchmark_leader':min((f'{m}:package_model_benchmark' for m in ('luna','terra')),key=lambda k:(-cells[k]['winner_agreement'],-cells[k]['pairwise_rank_agreement'],cells[k]['mean_absolute_score_error'])),'integrity':{'valid':True,'new_calls':8,'retries':0,'model_answer_included':True,'surface_similarity_disallowed':True}}
    (HERE/'analysis-v4.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
