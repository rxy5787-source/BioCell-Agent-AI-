"""Bounded local research workflow; model output is never executed as code."""
import json, hashlib, uuid, os
from pathlib import Path
from urllib.request import Request, urlopen
from workbench import submit

REGISTRY = {'analyze': {'description': 'Batch segmentation and morphology', 'args': {'dark': bool}}, 'report': {'description': 'Summarize measured evidence', 'args': {}}}

def validate(plan, budget=2):
    if not isinstance(plan,list) or len(plan)>budget or len(plan)!=2: raise ValueError('Expected two bounded steps')
    for step,name in zip(plan,('analyze','report')):
        if not isinstance(step,dict) or set(step)!={'tool','args'} or step['tool']!=name: raise ValueError('Invalid tool or order')
        args=step['args']; schema=REGISTRY[name]['args']
        if not isinstance(args,dict) or set(args)!=set(schema) or any(type(args[k]) is not t for k,t in schema.items()): raise ValueError('Invalid arguments')
    return plan

def rule_plan(dark=False):
    return validate([{'tool':'analyze','args':{'dark':dark}},{'tool':'report','args':{}}])

def ollama_plan(task, model='qwen2.5:3b'):
    prompt='Return JSON object with key plan, exactly two steps: analyze with args {dark: boolean}, then report with args {}. No other tools. User task: '+task[:2000]
    req=Request('http://127.0.0.1:11434/api/generate',data=json.dumps({'model':model,'prompt':prompt,'format':'json','stream':False,'options':{'num_predict':256}}).encode(),headers={'Content-Type':'application/json'})
    with urlopen(req,timeout=30) as res: raw=json.loads(res.read(65536))
    return validate(json.loads(raw['response'])['plan'])

def execute(root, uploads, plan, source='rule'):
    validate(plan)
    if source not in ('rule','simulated','ollama_unverified'): raise ValueError('Invalid planner source')
    root=Path(root); root.mkdir(parents=True,exist_ok=True)
    state_path=root/(uuid.uuid4().hex+'.json')
    state={'status':'running','planner_source':source,'plan':plan,'completed':[]}
    def save():
        tmp=state_path.with_suffix('.tmp'); tmp.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8'); os.replace(tmp,state_path)
    save()
    try:
        job,report=submit(root/'jobs',uploads,**plan[0]['args'])
        state['completed'].append('analyze'); state['job']=job.name; save()
        evidence=job/'results/report.json'
        ok=[r for r in report['records'] if r['status']=='ok']
        state['report']={'successful_images':len(ok),'failed_images':len(report['records'])-len(ok),'candidate_counts':[{'sample':r['sample'],'count':r['count']} for r in ok],'evidence_sha256':hashlib.sha256(evidence.read_bytes()).hexdigest(),'evidence_path':str(evidence.relative_to(root)),'limitations':'Traditional segmentation; no validated cell counts, viability, diagnosis or treatment conclusions.'}
        state['completed'].append('report'); state['status']='completed' if len(ok)==len(report['records']) else ('partial' if ok else 'failed')
    except Exception as exc:
        state['status']='failed'; state['error']=str(exc)
    save(); return state
