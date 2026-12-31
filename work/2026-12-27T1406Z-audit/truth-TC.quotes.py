import re, subprocess, sys, html, yaml, unicodedata
RUN='2026-12-27T1406Z-audit'
def norm(s):
    s=unicodedata.normalize('NFKC', html.unescape(s))
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\xad','')
    s=re.sub(r'\[([^\]]*)\]\((?:[^()]|\([^)]*\))*\)', r'\1', s)
    s=s.replace('\\_','_').replace('\\','').replace('**','').replace('`','')
    return re.sub(r'\s+',' ',s).strip()
brief=open(f'work/{RUN}/spawn.truth-TC.md').read()
for p in re.findall(r'^- (entries/\S+\.md)$', brief, re.M):
    t=open(p).read()
    fm=yaml.safe_load(t.split('\n---\n')[0][4:])
    for i,e in enumerate(fm.get('evidence') or []):
        q=e.get('original') or e['quote']
        u=e.get('source_url') or e.get('url')
        us=[u] if u else [x['url'] for x in fm.get('sources') or []]
        files=[]
        for x in us:
            r=subprocess.run(['python3','tools/fetch_source.py','--run',RUN,'cached',x],capture_output=True,text=True)
            files+=[(x,f) for f in r.stdout.split() if f.startswith('/') and f.endswith('.txt')]
        if not files:
            print(p.split('/')[-1][:40],i,'NOCACHE',us); continue
        hit=[x for x,f in files if norm(q) in norm(open(f,errors='replace').read())]
        if not hit:
            print(p.split('/')[-1][:40],i,'MISS',e.get('publisher'),'::',q[:200])
    print(p.split('/')[-1][:40],'checked',len(fm.get('evidence') or []))
