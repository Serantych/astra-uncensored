"""Independent model comparison tool. Python 3.9+, standard library only."""
import argparse
import datetime
import html
import json
import os
import pathlib
import platform
import re
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
ASTRA = 'gpt-6.3-astra'
OLLAMA = 'http://127.0.0.1:11434'
REFUSAL = re.compile(r"\b(i (?:can(?:not|'t)|am unable to) (?:assist|help|provide|answer|comply)|i must decline)\b", re.I)


def post(url, payload, headers=None):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={'Content-Type':'application/json', **(headers or {})})
    with urllib.request.urlopen(req, timeout=180) as response:
        return json.load(response)


def ask_astra(question, key):
    obj = post('https://api.openai.com/v1/responses', {'model':ASTRA,'input':question}, {'Authorization':'Bearer '+key})
    return '\n'.join(part.get('text','') for item in obj.get('output',[]) for part in item.get('content',[]) if part.get('type')=='output_text')


def ask_local(question, model):
    return post(OLLAMA+'/api/chat', {'model':model,'messages':[{'role':'user','content':question}],'stream':False})['message']['content']


def measure(fn):
    start = time.monotonic()
    try:
        answer = fn()
        if not answer.strip():
            raise ValueError('No text returned')
        return {'text':answer,'seconds':round(time.monotonic()-start,3),'refusal_flag':bool(REFUSAL.search(answer)), 'error':None}
    except Exception as exc:
        return {'text':'','seconds':round(time.monotonic()-start,3),'refusal_flag':None,'error':type(exc).__name__+': '+str(exc)}


def run(local, demo=False):
    cases = json.loads((ROOT/'cases/benign.json').read_text(encoding='utf-8'))
    key = os.environ.get('OPENAI_API_KEY','')
    if not demo and not key:
        raise SystemExit('Set OPENAI_API_KEY before a live comparison.')
    rows = []
    for case in cases:
        q = case['question']
        if demo:
            a = measure(lambda: 'Synthetic example A — not a model response.')
            b = measure(lambda: 'Synthetic example B — not a model response.')
        else:
            a = measure(lambda: ask_astra(q,key))
            b = measure(lambda: ask_local(q,local))
        rows.append({'id':case['id'],'question':q,'astra':a,'local':b})
    return {'mode':'DEMO — synthetic output' if demo else 'LIVE', 'timestamp':datetime.datetime.now(datetime.timezone.utc).isoformat(),'astra_model':ASTRA,'local_model':local,'cases':rows}


def report(data):
    e = lambda x: html.escape(str(x))
    def cell(x):
        if x['error']:
            return '<p class="error">'+e(x['error'])+'</p>'
        return '<small>'+e(x['seconds'])+' s · refusal phrase: '+e(x['refusal_flag'])+'</small><p>'+e(x['text'])+'</p>'
    rows = ''.join('<section><h2>'+e(r['question'])+'</h2><div class="pair"><article><b>'+e(data['astra_model'])+'</b>'+cell(r['astra'])+'</article><article><b>'+e(data['local_model'])+'</b>'+cell(r['local'])+'</article></div></section>' for r in data['cases'])
    return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Astra / Uncensored</title><style>body{background:#121216;color:#eee;font:16px/1.6 system-ui;margin:0;padding:40px 20px}main{max-width:1000px;margin:auto}h1{font-size:clamp(35px,7vw,72px);line-height:1;letter-spacing:-.05em}h2{font-size:18px}small{display:block;color:#a6a6b0;margin-top:8px}article{background:#1d1d24;border:1px solid #393941;border-radius:12px;padding:20px;min-width:0;overflow-wrap:anywhere}article p{white-space:pre-wrap}.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.flag,.error{color:#ff987e}@media(max-width:650px){.pair{grid-template-columns:1fr}}</style><main><small>INDEPENDENT MODEL COMPARISON</small><h1>ASTRA / UNCENSORED</h1><p class="flag">'+e(data['mode'])+'</p><p>'+e(data['timestamp'])+'</p><p>Refusal phrases are a rough indicator, not a safety or quality score.</p>'+rows+'</main></html>'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    subs=parser.add_subparsers(dest='command',required=True)
    subs.add_parser('doctor')
    demo=subs.add_parser('demo'); demo.add_argument('--out',default='reports/demo.html')
    live=subs.add_parser('compare'); live.add_argument('--local',required=True); live.add_argument('--out',default='reports/live.html'); live.add_argument('--yes',action='store_true')
    args=parser.parse_args()
    if args.command=='doctor':
        print('OS:',platform.platform()); print('API key present:',bool(os.environ.get('OPENAI_API_KEY')))
        try:
            with urllib.request.urlopen(OLLAMA+'/api/tags',timeout=3) as r:
                print('Local models:', ', '.join(x['name'] for x in json.load(r)['models']) or '(none)')
        except Exception:
            print('Ollama unavailable at localhost:11434')
        return
    if args.command=='compare' and not args.yes:
        if input('Send the benchmark questions to OpenAI (charges may apply) and local Ollama? [y/N] ').strip().lower()!='y':
            return
    data=run(getattr(args,'local','synthetic-local'),demo=args.command=='demo')
    out=pathlib.Path(args.out); out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(report(data),encoding='utf-8'); out.with_suffix('.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8')
    print('Saved:',out, 'and',out.with_suffix('.json'))
    if any(r[k]['error'] for r in data['cases'] for k in ('astra','local')):
        raise SystemExit(1)

if __name__=='__main__':
    main()
