import sys; sys.path.insert(0,'/home/user/ctipilot/work/platform-review-2026-12-25/scratch/V0'); sys.path.insert(0,'/home/user/ctipilot/site')
from load import *; from collections import Counter,defaultdict
import content_model as cm, inspect
E=load()
sig=[n for n in dir(cm) if 'product' in n.lower()]; print(sig)
reg=yaml.load((R/'entities/registry.yaml').read_text(),Loader=yaml.CSafeLoader)
recs=reg['entities'] if isinstance(reg,dict) else reg
prod=[r for r in recs if str(r['key']).startswith('product:')]
print('product recs',len(prod),'tombstoned',sum(bool(r.get('merged_into')) for r in prod), 'with vendor field',sum('vendor' in r for r in prod),'keys',Counter(k for r in prod for k in r))
strings=Counter(p for e in E for p in e.get('affected_products') or [])
s60=Counter(p for e in E if str(e['discovered_at'])[:10]>='2026-10-26' for p in e.get('affected_products') or [])
print('distinct strings all',len(strings),'60d',len(s60),'mentions',sum(strings.values()),sum(s60.values()),'used once',sum(v==1 for v in strings.values()))
idx=cm.product_alias_index(reg if isinstance(reg,dict) and 'entities' not in reg else {r['key']:r for r in recs})
use=defaultdict(lambda:[Counter(),set()])
for e in E:
    for p in e.get('affected_products') or []:
        k=cm.product_key(p,idx) or 'NONE'
        use[k][0][p]+=1; use[k][1].add(e['_id'])
print('canonical keys in use',len(use))
stop={'server','the','for','and','enterprise','edition','software','suite','platform','products','series','devices','plugin','of','with','all'}
def toks(k): return frozenset(w for w in k.split(':')[-1].split('-') if w not in stop)
ks=list(use); T={k:toks(k) for k in ks}
pairs=[]
for i,a in enumerate(ks):
    for b in ks[i+1:]:
        A,B=T[a],T[b]
        if not A or not B: continue
        j=len(A&B)/len(A|B); sub=(A<=B or B<=A) and len(A&B)>=2
        if A==B or j>=0.75: pairs.append((len(use[a][1])+len(use[b][1]),round(j,2),a,len(use[a][1]),b,len(use[b][1])))
pairs.sort(reverse=True)
print('near-dup pairs',len(pairs), 'keys involved',len({x for p in pairs for x in (p[2],p[4])}))
for p in pairs[:70]: print(p)
print('--- fw/vendor clusters')
W=Counter(k.split(':')[-1].split('-')[0] for k in ks); print(W.most_common(40))
print('=====LIST')
if len(sys.argv)>1:
    for k in sorted(ks):
        if re.search(sys.argv[1],k): print(k.split(':')[1],len(use[k][1]),dict(use[k][0]) if len(use[k][0])>1 else '')
