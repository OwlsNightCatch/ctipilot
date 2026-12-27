import yaml,glob,re,json,sys,html
rows=yaml.safe_load(open('truth-TF.claims.yaml'))['claims']
L=yaml.safe_load(open('truth-TF.ledger.yaml'))
def norm(s): return re.sub(r'\s+',' ',s).strip()
cache={}
def load(u):
    if u in cache: return cache[u]
    texts=[]
    p=L['pages'].get(u)
    files=[]
    if p:
        if p.get('body'): files.append('/home/user/ctipilot/'+p['body'])
        for o in (p.get('other') or []): files.append('/home/user/ctipilot/'+o)
    for f in glob.glob('quote-bodies/*.txt'):
        with open(f,errors='replace') as fh:
            head=fh.readline()
        if head.startswith('<!-- '+u+' '):
            files.append(f)
    for f in glob.glob('truth-TF.fresh/*.txt'):
        t=open(f,errors='replace').read()
        if u in t[:1500]: files.append(f)
    for f in files:
        try: t=open(f,errors='replace').read()
        except Exception: continue
        if '"source": "pdf"' in t[:600]:
            try:
                j=json.loads(t[t.index('{'):]); t=j['text']
            except Exception: pass
        texts.append(t)
        if f.endswith('.json.txt') or u.endswith('.json'):
            texts.append(t)
    cache[u]=texts
    return texts
bad=[]
for r in rows:
    if r['verdict']=='unreadable': continue
    u=r.get('source_url'); pa=r.get('passage') or ''
    ts=load(u) if u else []
    if not ts: bad.append((r['claim_id'],'NOCACHE',u)); continue
    n=norm(pa)
    if not any(n in norm(t) or n in norm(html.unescape(t)) for t in ts):
        bad.append((r['claim_id'],'NOMATCH',u,pa[:90]))
for b in bad: print(b)
print(len(rows),'rows;',len(bad),'unmatched')
