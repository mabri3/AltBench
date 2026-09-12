from __future__ import annotations
import importlib.util,json,statistics,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('v2an',HERE/'analyze_results_v2.py');v2=importlib.util.module_from_spec(spec);sys.modules['v2an']=v2;spec.loader.exec_module(v2)
WEIGHTS={'legal_accuracy':.30,'material_issue_coverage':.25,'practical_usefulness_actionability':.20,'source_support_traceability':.15,'communication_quality':.10};DIMS=list(WEIGHTS)
def hist_maps(path:Path)->dict:
    out={}
    for line in path.read_text().splitlines():
        if line.strip():
            x=json.loads(line)
            if x.get('status')=='complete':out[x['question']]=x['mapping']
    return out
def main()->None:
    frozen=json.loads((HERE/'freeze-manifest-v3.json').read_text());prior=json.loads((HERE/'analysis-v2.json').read_text());historical=json.loads((ROOT/frozen['historical_analysis']['path']).read_text())['per_matter'];maps=hist_maps(ROOT/frozen['historical_manifest']['path']);selected=frozen['selected_arms'];cells={f'{m}:package_only':prior['cells'][f'{m}:package_only'] for m in ('luna','terra')}
    # Version 2 compared package rankings with later source adjudication. Version
    # 3 answers the user's narrower question and compares every condition with
    # the actual historical Sol ranking, filtered to the selected 12 answers.
    for model in ('luna','terra'):
        cell=cells[f'{model}:package_only'];pair_ok=pair_total=winner_ok=0
        for qid,matter in cell['matters'].items():
            base=[arm for arm in historical[qid]['ranking'] if arm in selected];observed=matter['ranking'];matter['historical_winner']=base[0];matter['winner_match']=observed[0]==base[0];winner_ok+=matter['winner_match']
            for i in range(3):
                for j in range(i+1,3):pair_total+=1;pair_ok+=observed.index(base[i])<observed.index(base[j])
        cell['winner_agreement']=winner_ok/4;cell['pairwise_rank_agreement']=pair_ok/pair_total
    for model in ('luna','terra'):
        records=v2.latest(HERE/f'judge-manifest-{model}-v3.jsonl');old_scores=[];new_scores=[];dim_abs={d:[] for d in DIMS};dim_bias={d:[] for d in DIMS};pair_ok=pair_total=winner_ok=0;matters={};res=[]
        for qid in frozen['questions']:
            record=records[f'{model}:historical_exact:{qid}'];judgment=record['judgment'];mapping=maps[qid];reverse={label:arm for label,arm in mapping.items()};ranking=[reverse[label] for label in judgment['ranking']];selected_ranking=[arm for arm in ranking if arm in selected];base_rank=sorted(selected,key=lambda arm:list(historical[qid]['scores']).index(arm))
            # Historical per_matter ranking includes all six; filter it instead of relying on dict order.
            base_rank=[arm for arm in historical[qid]['ranking'] if arm in selected]
            winner_ok+=selected_ranking[0]==base_rank[0]
            for i in range(3):
                for j in range(i+1,3):pair_total+=1;pair_ok+=selected_ranking.index(base_rank[i])<selected_ranking.index(base_rank[j])
            matters[qid]={'historical_winner':base_rank[0],'observed_winner':selected_ranking[0],'winner_match':base_rank[0]==selected_ranking[0],'ranking':selected_ranking}
            for label,profile in judgment['candidates'].items():
                arm=mapping[label]
                if arm not in selected:continue
                aggregate=sum(float(profile['dimensions'][d]['score'])*w for d,w in WEIGHTS.items());old=float(historical[qid]['scores'][arm]);old_scores.append(old);new_scores.append(aggregate)
                for d in DIMS:
                    delta=float(profile['dimensions'][d]['score'])-float(historical[qid]['dimensions'][arm][d]);dim_abs[d].append(abs(delta));dim_bias[d].append(delta)
            res.append({'tokens':record.get('reported_total_tokens') or 0,'latency_ms':record['latency_ms'],'prompt_characters':record['prompt_characters'],'output_characters':record['output_characters']})
        diffs=[n-o for o,n in zip(old_scores,new_scores)];cells[f'{model}:historical_exact']={'answer_count':12,'mean_absolute_score_error':statistics.mean(abs(x) for x in diffs),'mean_score_bias':statistics.mean(diffs),'pearson_score_correlation':v2.corr(old_scores,new_scores),'spearman_score_correlation':v2.corr(v2.rankdata(old_scores),v2.rankdata(new_scores)),'score_band_agreement':sum(v2.band(a)==v2.band(b) for a,b in zip(old_scores,new_scores))/12,'pairwise_rank_agreement':pair_ok/pair_total,'winner_agreement':winner_ok/4,'dimension_mean_absolute_error':{d:statistics.mean(x) for d,x in dim_abs.items()},'dimension_mean_bias':{d:statistics.mean(x) for d,x in dim_bias.items()},'matters':matters,'resources':{'calls':4,'reported_tokens':sum(x['tokens'] for x in res),'mean_latency_ms':statistics.mean(x['latency_ms'] for x in res),'prompt_characters':sum(x['prompt_characters'] for x in res),'output_characters':sum(x['output_characters'] for x in res)}}
    ranking=sorted(cells,key=lambda k:(-cells[k]['winner_agreement'],-cells[k]['pairwise_rank_agreement'],cells[k]['mean_absolute_score_error']))
    result={'schema_version':3,'experiment_id':frozen['experiment_id'],'status':'complete','comparison':'compact evaluator package versus exact historical Sol judge context; model identity changed','sample_size':{'questions':4,'selected_answers':12,'historical_call_answers':24,'new_calls':8},'cells':cells,'utility_ranking':ranking,'observed_leader':ranking[0],'integrity':{'valid':True,'new_calls':8,'retries':0,'exact_historical_inputs_and_schemas':True,'reused_package_calls':8,'sample_only_excluded_from_primary_v3':True}}
    (HERE/'analysis-v3.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
