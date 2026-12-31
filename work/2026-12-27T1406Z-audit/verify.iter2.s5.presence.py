import re,json,glob,html,unicodedata
def norm(t):
    t=html.unescape(t)
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t)
    t=t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('«','"').replace('»','"').replace(' ',' ').replace(' ',' ')
    t=re.sub(r'[*`_\[\]]','',t)
    t=re.sub(r'\]\([^)]*\)','',t)
    t=re.sub(r'\(https?://[^)]*\)','',t)
    t=re.sub(r'\s+',' ',t)
    t=t.replace(' ,',',').replace(' .','.').replace('" ','"').replace(' "','"')
    return t.lower()
bodies={}
for f in glob.glob('quote-bodies/*'):
    try: raw=open(f,encoding='utf-8',errors='ignore').read()
    except Exception: continue
    bodies[f]=norm(raw)
pages=open('scope.iter2.s5.yaml',encoding='utf-8').read().split('\npages:',1)[1]
m={}
for line in pages.splitlines():
    g=re.match(r'\s+"([^"]+)": \{.*?body: ([^,}]+)(?:, other: \[([^\]]*)\])?',line)
    if g:
        files=[g.group(2)]+([x.strip() for x in g.group(3).split(',')] if g.group(3) else [])
        m[g.group(1)]=[x.split('work/2026-12-27T1406Z-audit/')[-1] for x in files]
for line in open('verification.iter2.s5.claims.yaml',encoding='utf-8'):
    g=re.match(r'\s+- \{claim_id: "([0-9a-f]+)", verdict: (\w+), source_url: "([^"]*)", passage: (".*")\}',line)
    if not g: continue
    c,v,u,p=g.groups(); p=json.loads(p)
    files=m.get(u) or []
    txt=' '.join(bodies.get(f,'') for f in files)
    if not files:
        import hashlib
        txt=''
    bad=[part for part in p.split(' ... ') if norm(part).strip(' .') not in txt]
    if bad: print(c,u[-40:],'|',bad[0][:90], '| nofiles' if not files else '')
