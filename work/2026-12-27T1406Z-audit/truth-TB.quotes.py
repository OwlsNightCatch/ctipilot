import sys,yaml,re,glob,html,unicodedata,json
base='/home/user/ctipilot/work/2026-12-27T1406Z-audit/quote-bodies/'
urlmap={}
for f in glob.glob(base+'*'):
    try: h=open(f,encoding='utf-8',errors='replace').readline()
    except Exception: continue
    m=re.match(r'<!--\s*(\S+)\s*-->',h)
    if m: urlmap.setdefault(m.group(1),[]).append(f)
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u201e','"').replace('\u00ab','"').replace('\u00bb','"').replace('\xad','')
    s=re.sub(r'[\u2013\u2014]','-',s)
    return re.sub(r'\s+',' ',s).strip()
def strip_md(s):
    s=re.sub(r'\[([^\]]*)\]\((?:[^()]|\([^)]*\))*\)',r'\1',s)
    s=re.sub(r'\\([\\`*_{}\[\]()#+\-.!>~|])',r'\1',s)
    s=s.replace('**','').replace('`','').replace('<sup>','').replace('</sup>','')
    return s
def strip_html(s):
    s=re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>',' ',s)
    s=re.sub(r'(?s)<[^>]+>','',s)
    return html.unescape(s)
def content(f):
    t=open(f,encoding='utf-8',errors='replace').read()
    out=[norm(t),norm(strip_md(t)),norm(strip_html(t))]
    return out
ents=sys.argv[1:]
for e in ents:
    t=open('/home/user/ctipilot/'+e,encoding='utf-8').read()
    fm=yaml.safe_load(t.split('---\n')[1])
    urls=[s.get('url') for s in fm.get('sources') or []]
    print('=====',e)
    for i,ev in enumerate(fm.get('evidence') or []):
        q=ev.get('original') or ev.get('quote')
        su=ev.get('source_url')
        cands=[su] if su else urls
        hit=[]
        for u in cands:
            for f in urlmap.get(u,[]):
                for c in content(f):
                    if norm(q) in c: hit.append((u,f.split('/')[-1])); break
                if hit and hit[-1][0]==u: break
        print(i,'OK' if hit else 'MISS',(hit[0][0][:80] if hit else ''),'|',ev.get('publisher'),'|',q[:100])
        if not hit: print('   cands:',cands[:6], 'cached:',[len(urlmap.get(u,[])) for u in cands[:6]])
