import yaml,glob,json,re,html
led=yaml.safe_load(open('truth-TE.ledger.yaml'))
pages=led['pages']
rows=yaml.safe_load(open('truth-TE.claims.yaml'))['claims']
def norm(s):
    s=html.unescape(s)
    for a,b in [('\u2019',"'"),('\u2018',"'"),('\u201c','"'),('\u201d','"'),('\u2011','-'),('\u2010','-'),('\u00a0',' '),('\u2013','-'),('\u2014','-')]:
        s=s.replace(a,b)
    s=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',s)
    s=s.replace('**','').replace('\\','')
    return re.sub(r'\s+',' ',s).strip()
def texts_of(path):
    out=[]
    if not path: return out
    try: raw=open(path,errors='replace').read()
    except Exception: return out
    out.append(raw)
    if path.endswith('.html.txt'):
        t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',raw)
        out.append(re.sub(r'<[^>]+>',' ',t)); out.append(re.sub(r'<[^>]+>','',t))
    if '"csaf' in raw[:4000] or raw.lstrip().startswith('{') or '\n{' in raw[:600]:
        try:
            d=json.loads(raw[raw.index('{'):])
            def walk(x):
                if isinstance(x,str): yield x
                elif isinstance(x,dict):
                    for v in x.values(): yield from walk(v)
                elif isinstance(x,list):
                    for v in x: yield from walk(v)
            out.append(' '.join(walk(d)))
        except Exception: pass
    if path.endswith('.pdf.txt'):
        try: out.append(json.loads(raw[raw.index('{'):])['text'])
        except Exception: pass
    return out
import os
def bodies(u):
    pg=pages.get(u) or {}
    res=[]
    for key in ('body','other'):
        v=pg.get(key)
        if isinstance(v,str):
            for p in (v, '/home/user/ctipilot/'+v):
                if os.path.exists(p): res.append(p); break
    return res
allfiles=glob.glob('quote-bodies/*')
cache={}
def get(p):
    if p not in cache: cache[p]=[norm(t) for t in texts_of(p)]
    return cache[p]
bad=[]
for r in rows:
    pa=norm(r.get('passage') or '')
    u=r.get('source_url')
    if not pa: bad.append((r['claim_id'],'empty',u)); continue
    found=False
    for p in bodies(u or ''):
        if any(pa in t for t in get(p)): found=True;break
    if not found:
        for p in allfiles:
            if any(pa in t for t in get(p)): found=True;bad.append((r['claim_id'],'other-file:'+p,u));break
    if not found: bad.append((r['claim_id'],'NOTFOUND',u,pa[:90]))
print(len(rows),'rows;',len(bad),'to inspect')
import collections
nf=[b for b in bad if b[1]=='NOTFOUND']
print('notfound',len(nf))
for b in nf: print(b)
