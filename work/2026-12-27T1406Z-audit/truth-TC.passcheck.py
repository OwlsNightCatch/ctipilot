import json, re, subprocess, html, unicodedata, sys, functools
RUN='2026-12-27T1406Z-audit'; ROOT='/home/user/ctipilot'
def norm(s):
    s=unicodedata.normalize('NFKC', html.unescape(s))
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\xad','')
    s=re.sub(r'\[([^\]]*)\]\((?:[^()]|\([^)]*\))*\)', r'\1', s)
    s=re.sub(r'\\u003c.*?\\u003e',' ',s)
    s=re.sub(r'<[^>]{0,300}>',' ',s)
    s=s.replace('\\n',' ').replace('\\_','_').replace('\\','').replace('**','').replace('`','')
    return re.sub(r'\s+',' ',s).strip()
@functools.lru_cache(None)
def texts(u):
    r=subprocess.run(['python3','tools/fetch_source.py','--run',RUN,'cached',u],capture_output=True,text=True,cwd=ROOT)
    return tuple(norm(open(f,errors='replace').read()) for f in r.stdout.split() if f.startswith('/') and f.endswith('.txt'))
for l in open(f'{ROOT}/work/{RUN}/truth-TC.claims.yaml'):
    l=l.strip()
    if not l.startswith('- {"'): continue
    d=json.loads(l[2:])
    if d['verdict']=='unreadable' or not d.get('source_url'): continue
    p=norm(d['passage'])
    ts=texts(d['source_url'])
    if not ts: print(d['claim_id'],'NOCACHE',d['source_url'][:80]); continue
    if not any(p in t for t in ts): print(d['claim_id'],d['verdict'],d['source_url'][:60],'::',d['passage'][:90])
