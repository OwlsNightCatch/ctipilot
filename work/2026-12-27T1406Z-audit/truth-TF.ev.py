import yaml,re,sys,html,json,os
W='work/2026-12-27T1406Z-audit'
led=yaml.safe_load(open(W+'/truth-TF.ledger.yaml'))
pages=led['pages']
ents=[l[2:] for l in open(W+'/spawn.truth-TF.md').read().splitlines() if l.startswith('- entries/')]
def norm(s):
    s=html.unescape(s)
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\xa0',' ').replace('\u2011','-')
    s=re.sub(r'\*\*|__|\\(?=[\[\]_*()#.-])','',s)
    s=re.sub(r'\[([^\]]*)\]\((?:https?:|/|#)[^)]*\)',r'\1',s)
    return re.sub(r'\s+',' ',s).strip()
def strip_html(s):
    s=re.sub(r'(?is)<(script|style).*?</\1>',' ',s)
    s=re.sub(r'<[^>]+>','',s)
    return s
import subprocess
def cached(url):
    r=subprocess.run(['python3','tools/fetch_source.py','--run','2026-12-27T1406Z-audit','cached',url],capture_output=True,text=True)
    return [x.strip() for x in r.stdout.split() if x.strip().startswith(('/','work/'))] if r.returncode==0 else []
def bodies(url):
    if not url: return []
    p=pages.get(url) or {}
    out=[]
    for f in [p.get('body')]+(p.get('other') or [])+cached(url):
        if f and os.path.exists(f): out.append((f,open(f,errors='replace').read()))
    return out
for e in ents:
    t=open(e).read()
    fm=yaml.safe_load(t.split('\n---\n')[0].lstrip('-\n'))
    print('=====',e)
    print('  techniques',fm.get('techniques'),'| class',fm.get('classification'),'| prio',fm.get('priority'),'| verif',fm.get('verification'),'| closed',fm.get('closed_sources'),'| ia',bool(fm.get('immediate_action')),'| tags',fm.get('tags'),'| regions',fm.get('regions'),fm.get('sectors'),'| entities',fm.get('entities'),'| ap',len(fm.get('affected_products') or []),'| watch',fm.get('watchlist_hit'),fm.get('org_triage'))
    for s in fm.get('sources') or []:
        p=pages.get(s['url']) or {}
        print('  SRC',s.get('role'),s.get('date'),s.get('publisher'),'|',s['url'],'|',p.get('dates',''),'' if p else 'NOT-IN-LEDGER')
    for q in fm.get('evidence') or []:
        u=q.get('source_url'); needle=norm(q.get('original') or q['quote'])
        bs=bodies(u) if u else [x for so in fm['sources'] for x in bodies(so['url'])]
        hit=any(needle in norm(b) or needle in norm(strip_html(b)) for f,b in bs)
        print('  EV', ('OK@'+','.join(sorted({so['url'] for so in fm['sources'] for ff,bb in bodies(so['url']) if needle in norm(bb) or needle in norm(strip_html(bb))}))[:150] if not u else '') + ' ', 'OK ' if hit else ('NOCACHE ' if not bs else 'MISS '), '|', needle[:110] if hit else needle, '|', u)
