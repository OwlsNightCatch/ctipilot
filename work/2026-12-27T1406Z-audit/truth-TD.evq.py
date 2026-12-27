import sys,json,re,yaml,subprocess,html,unicodedata
entries=[l[2:].strip() for l in open(sys.argv[1]) if l.startswith('- entries/')]
def norm(s):
    s=unicodedata.normalize('NFKC',html.unescape(s))
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('–','-').replace('—','-').replace('\u00ad','')
    s=re.sub(r'\\([_*\[\]#|`<>~-])',r'\1',s)
    s=re.sub(r'[*`]','',s)
    return re.sub(r'\s+','',s).lower()
def body(url):
    r=subprocess.run(['python3','tools/fetch_source.py','--run','2026-12-27T1406Z-audit','cached',url],capture_output=True,text=True)
    paths=[p for p in r.stdout.split() if p.startswith('/') or p.startswith('work/')]
    txt=''
    for p in paths:
        for cand in [p,p.replace('.extract.txt','.html.txt')]:
            try:
                raw=open(cand,errors='replace').read()
            except OSError: continue
            if cand.endswith('.pdf.txt'):
                try: raw=json.loads(raw[raw.index('{'):])['text']
                except Exception: pass
            txt+='\n'+raw
    return txt
for e in entries:
    t=open(e).read()
    fm=yaml.safe_load(t.split('---',2)[1])
    ev=fm.get('evidence') or []
    bad=[];unc=[]
    for q in ev:
        lit=q.get('original') or q.get('quote')
        u=q.get('source_url')
        if not u: continue
        b=body(u)
        if not b.strip(): unc.append(u); continue
        if norm(lit) not in norm(b): bad.append((lit[:200],u))
    techs=fm.get('techniques') or []
    print('##',e.split('/',1)[1][:60],'evidence',len(ev),'bad',len(bad),'uncached',len(unc),'techniques',' '.join(techs))
    for x in bad: print('  NOTFOUND',x)
    for x in unc: print('  UNCACHED',x)
