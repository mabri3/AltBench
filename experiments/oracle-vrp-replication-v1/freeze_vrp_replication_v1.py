"""Freeze exact inputs and balanced six-arm schedules."""

from datetime import UTC,datetime
from hashlib import sha256
import json,re
from pathlib import Path

REPO=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent; OUT=HERE/"freeze-manifest-v1.json"
QUESTIONS=("RB-12","RB-14","RB-15","RB-18","RB-19"); LANES=("luna","gemini")
ARMS=("V","VR","VC","VP","VRP","VALL"); CONDITIONS=tuple(f"oracle:{x}" for x in ARMS); LABELS=tuple(f"Candidate {x}" for x in "ABCDEF")
MODELS={"luna":{"provider":"chatgpt","model":"gpt-5.6-luna","effort":"medium"},"gemini":{"provider":"antigravity","model":"gemini-3.7-flash-medium","effort":"medium"}}
SCOPE="Scope: Apply only supplied current Regulation B authority. Do not analyze other law. Treat controls not stated as legal requirements as prudent recommendations."

def digest(p):return sha256(Path(p).read_bytes()).hexdigest()
def record(p):
    p=Path(p);return {"path":str(p.relative_to(REPO)),"sha256":digest(p),"bytes":p.stat().st_size}
def sections(p):
    text=Path(p).read_text(); matches=list(re.finditer(r"^## (RB-\d{2})(?:\s+—.*)?$",text,re.M)); out={}
    for i,m in enumerate(matches):out[m.group(1)]=SCOPE+"\n\n"+text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)].strip()
    if tuple(out)!=QUESTIONS:raise RuntimeError(f"question mismatch {tuple(out)}")
    return out
def controls(p):
    text=Path(p).read_text(); matches=list(re.finditer(r"^## (RB-\d{2})$",text,re.M));out={};guards={}
    for i,m in enumerate(matches):
        end=matches[i+1].start() if i+1<len(matches) else text.find("\n## Dimension anchors",m.end());body=text[m.end():end]
        items=[]
        for x in re.split(r"(?m)^\d+\. ",body)[1:]:items.append(" ".join(re.split(r"(?m)^Critical guard",x,maxsplit=1)[0].strip().split()))
        if len(items)!=8:raise RuntimeError(f"{m.group(1)} item count")
        gm=re.search(r"(?ms)^Critical guard:\s*(.+)$",body)
        if not gm:raise RuntimeError(f"{m.group(1)} guard missing")
        out[m.group(1)]=items;guards[m.group(1)]=" ".join(gm.group(1).strip().split())
    if tuple(guards)!=QUESTIONS:raise RuntimeError("guard coverage")
    return out,guards

def main():
    old=json.loads(OUT.read_text())
    if old.get("status")!="not_frozen":raise RuntimeError("already frozen")
    validation=json.loads((HERE/"preflight/material-validation-v1.json").read_text());review=json.loads((HERE/"preflight/independent-material-review-v1/attempt-8/output.json").read_text())
    if validation["status"]!="pass" or review["status"]!="pass":raise RuntimeError("material gate failed")
    probes=[json.loads(x) for x in (HERE/"preflight/execution-probes-v1/manifest.jsonl").read_text().splitlines() if x]
    if len(probes)!=4 or any(x["status"]!="pass" for x in probes):raise RuntimeError("probe gate failed")
    schedule={};primary={c:{l:0 for l in LABELS} for c in CONDITIONS};secondary={c:{l:0 for l in LABELS} for c in CONDITIONS};cells=[(l,q) for l in LANES for q in QUESTIONS];rev=tuple(reversed(CONDITIONS))
    for i,(lane,q) in enumerate(cells):
        o=i%6; order=CONDITIONS[o:]+CONDITIONS[:o]; m=dict(zip(LABELS,order,strict=True)); so=(i+2)%6; order2=rev[so:]+rev[:so];m2=dict(zip(LABELS,order2,strict=True));schedule[f"{lane}:{q}"]={"condition_order":list(order),"label_map":m,"second_label_map":m2}
        for label,c in m.items():primary[c][label]+=1
        for label,c in m2.items():secondary[c][label]+=1
    if any(max(v.values())-min(v.values())>1 for v in primary.values()) or any(max(v.values())-min(v.values())>1 for v in secondary.values()):raise RuntimeError("labels unbalanced")
    clean=sorted((HERE/"sources-v1/clean").glob("*.txt")); oracle={q:HERE/"sources-v1/oracle"/f"{q}.txt" for q in QUESTIONS};aids={n:HERE/f"{n}-v1.md" for n in ("rules","casebook","playbook")}
    prompts={"core":REPO/"prompts/core.md","draft":HERE/"draft-prompt-v1.md","verifier":HERE/"verifier-prompt-v1.md","revision":HERE/"revision-prompt-v1.md","audit":HERE/"audit-instructions-v1.md","topics":HERE/"verifier-topics-v1.md","answer_schema":REPO/"experiments/reg-b-casebook/answer-only-schema-v1.json"}
    packets={"V":[],"VR":["rules"],"VC":["casebook"],"VP":["playbook"],"VRP":["rules","playbook"],"VALL":["rules","casebook","playbook"]}
    private={HERE/"evaluator-controls-v1.md",HERE/"source-coverage-v1.md"};candidate={HERE/"questions-v1.md",*oracle.values(),*aids.values(),*prompts.values()}
    if candidate&private:raise RuntimeError("private leak")
    files=[HERE/"origin-v1.md",HERE/"test-protocol-v1.md",HERE/"source-coverage-v1.md",HERE/"questions-v1.md",HERE/"evaluator-controls-v1.md",*aids.values(),*prompts.values(),HERE/"fetch_official_sources_v1.py",HERE/"build_oracle_sources_v1.py",HERE/"validate_materials_v1.py",HERE/"run_material_review_v1.py",HERE/"run_execution_probes_v1.py",HERE/"run_vrp_replication_v1.py",Path(__file__),REPO/"experiments/answerable-now-verifier-aids-transfer-v1/run_answerable_now_v1.py",HERE/"preflight/material-validation-v1.json",HERE/"preflight/independent-material-review-v1/attempt-8/output.json",HERE/"preflight/execution-probes-v1/manifest.jsonl",HERE/"sources-v1/clean-provenance-v1.json",*clean,*oracle.values()]
    files=list(dict.fromkeys(files)); missing=[str(p) for p in files if not p.is_file()]
    if missing:raise RuntimeError(f"missing {missing}")
    items,guards=controls(HERE/"evaluator-controls-v1.md")
    frozen={"schema_version":1,"experiment_id":"oracle-vrp-replication-v1","title":"Oracle Rules-Plus-Playbook Replication","status":"frozen","frozen_at":datetime.now(UTC).isoformat().replace("+00:00","Z"),"authorization":"User directed: Let's run the VRP, after prior approval of the proposed fresh replication.","models":MODELS,"judge":{"primary":{"model":"gpt-5.6-sol","effort":"medium","blind":True,"neutral_directory":True},"second_trigger":{"condition":"primary pooled top-two gap <= 0.5","model":"gpt-5.6-sol","effort":"high","blind":True,"neutral_directory":True,"do_not_average":True}},"questions":sections(HERE/"questions-v1.md"),"checklists":items,"critical_guards":guards,"doses":{"oracle":{q:record(p) for q,p in oracle.items()}},"clean_source_library":[record(p) for p in clean],"aids":{n:record(p) for n,p in aids.items()},"packets":packets,"conditions":list(CONDITIONS),"labels":list(LABELS),"schedule":schedule,"prompts":{n:record(p) for n,p in prompts.items()},"candidate_packet_paths":sorted(str(p.relative_to(REPO)) for p in candidate),"private_evaluator_paths":sorted(str(p.relative_to(REPO)) for p in private),"retry":{"technical_attempts":3,"delayed_recovery_attempts":1,"preserve_usable_text":True},"expected_calls":{"draft":10,"verifier":60,"revision":60,"candidate_successes":130,"primary_judge":10,"triggered_second_judge":"0 or 10","opus":0},"preflight":{"oracle_coverage":"40/40","critical_guards":"5/5 judge-visible and candidate-private","candidate_evaluator_separation":True,"primary_label_balance":primary,"second_label_balance":secondary},"frozen_artifacts":{str(p.relative_to(REPO)):digest(p) for p in files}}
    OUT.write_text(json.dumps(frozen,indent=2)+"\n");print(json.dumps({"status":"FROZEN","expected_calls":frozen["expected_calls"]},indent=2))
if __name__=="__main__":main()
