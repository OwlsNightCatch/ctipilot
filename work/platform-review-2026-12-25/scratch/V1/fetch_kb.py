"""Fetch the KB file of every CVE named in entries discovered in the last 45 days (raw address, pinned commit)."""
import glob,yaml,json,subprocess,os,concurrent.futures as cf,sys
SHA='aba9c5d7ec783909f1ba0d2c31e9e9b0efce0a28'
ent=[]
for f in sorted(glob.glob('entries/2026-1[12]-*/*.md')):
    if f.split('/')[1]<'2026-11-10': continue
    fm=yaml.safe_load(open(f).read().split('---\n',2)[1])
    ent.append(dict(f=f,kind=fm['kind'],prio=fm['priority'],disc=str(fm['discovered_at']),title=fm['title'],products=fm.get('affected_products') or [],cves=[c if isinstance(c,str) else c for c in fm.get('cves') or []]))
json.dump(ent,open('/tmp/v1/entries.json','w'),default=str)
ids=sorted({(c if isinstance(c,str) else c['id']) for e in ent for c in e['cves']})
def g(c):
    p=f'/tmp/v1/rec/{c}.json'
    if os.path.exists(p): return c,'cached'
    r=subprocess.run(['curl','-sS','-m','40','-o',p,'-w','%{http_code}',f'https://raw.githubusercontent.com/opencve/opencve-kb/{SHA}/{c[4:8]}/{c}.json'],capture_output=True,text=True)
    if r.stdout!='200': os.path.exists(p) and os.remove(p)
    return c,r.stdout
with cf.ThreadPoolExecutor(8) as ex: res=dict(ex.map(g,ids))
from collections import Counter
print(len(ent),len(ids),Counter(res.values()));print([c for c in res if res[c] not in('200','cached')])
