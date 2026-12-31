import yaml,re,glob,json,html
W='work/2026-12-31T0355Z-intel/'
rows=yaml.safe_load(open(W+'verification.iter1.s1.claims.yaml'))['claims']
texts={}
for f in glob.glob(W+'quote-bodies/*'):
    try: t=open(f,errors='ignore').read()
    except Exception: continue
    m=re.search(r'(https?://\S+?)\s*-->',t[:600]) or re.search(r'^url: (\S+)',t[:2000],re.M)
    if m: texts.setdefault(m.group(1),[]).append(t)
def norm(s):
    s=html.unescape(s).replace('’',"'").replace('\\_','_').replace('\\/','/').replace('\\-','-')
    s=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',s)
    s=re.sub(r'[`*]','',s)
    return re.sub(r'\s+',' ',s).strip()
for r in rows:
    c=texts.get(r['source_url'],[])
    p=norm(r['passage'])
    ok=any(p in norm(t) for t in c)
    if not ok: print(r['claim_id'],len(c),r['source_url'],'::',r['passage'])
