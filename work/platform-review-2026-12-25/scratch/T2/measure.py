"""Backtest of landscape row families against the targets of later weeks. Read-only."""
import sys, math
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
sys.path.insert(0,'/home/user/ctipilot/tools'); sys.path.insert(0,'/home/user/ctipilot/site')
import content_model as cm, threat_landscape as tm
E=cm.collect_entries(); R=cm.load_registry(); C=tm.load_classes(); T=cm.load_attack_dataset()['techniques']; A=cm.product_alias_index(R)
co={}
V=[]
for e in E:
    if e.get('kind') in tm.SKIP_KINDS or not tm.facts(e): continue
    k=tm.keys_of(e,R,A,C,T,co)
    here='switzerland' in (e.get('regions') or []); sec='public-sector' in (e.get('sectors') or [])
    V.append(dict(id=e['id'],facts=tm.facts(e),p=tm.PRIORITY_WEIGHT.get(e.get('priority'),1),prio=e.get('priority'),kind=e.get('kind'),here=here,sec=sec,k=k,
      nearby=bool({'europe','dach','eu'}&set(e.get('regions') or []))))
def fam(v):
    k=v['k']; o={}
    o['actor']=k['actor']; o['vector']=k['vector']; o['class']=k['product_class']
    o['vc']=[f'{x}@{c}' for x in k['vector'] for c in k['product_class']]
    o['tech']=[t for t in k['technique']]
    o['ts']=[f'{t}@ps' for t in k['technique']] if v['sec'] else []
    return o
for v in V: v['f']=fam(v)
HL={'actor':60,'vector':90,'class':45,'vc':60,'tech':90,'ts':90}
def rows(asof,family,rel,share=True,hl=None):
    w=defaultdict(float); n=Counter()
    for v in V:
        s=[t for t in v['facts'] if t<=asof]
        if not s: continue
        age=(asof-s[-1]).total_seconds()/86400
        if age>365: continue
        ks=v['f'][family]
        for x in ks:
            w[x]+=v['p']*rel(v)*0.5**(age/(hl or HL[family]))/(math.sqrt(len(ks)) if share else 1); n[x]+=1
    least=2 if family=='actor' else 1
    return sorted((x for x in w if n[x]>=least),key=lambda x:(-w[x],x)),n
def targets(a,b): return [v for v in V if a<v['facts'][0]<=b and (v['prio'] in('critical','high') or (v['kind']=='incident' and v['here']))]
END=datetime(2026,12,25,23,59,59,tzinfo=timezone.utc)
flat=lambda v:1
def relw(a,b,c):
    return lambda v: 1+a*v['here']+b*v['sec']+c*v['nearby']
if __name__=='__main__':
    weeks=[(END-timedelta(days=7*(i+1)),END-timedelta(days=7*i)) for i in range(16)][::-1]
    for a,b in weeks[-4:]:
        t=targets(a,b); print(a.date(),b.date(),len(t),Counter((v['prio'],v['here'],v['kind']) for v in t).most_common(5), 'nothing named',sum(not(v['f']['actor'] or v['f']['vector'] or v['f']['class']) for v in t))
    for name,rel in(('flat',flat),('here3sec1',relw(2,.5,0)),('here1sec.5near.25',relw(1,.5,.25)),('sec1',relw(0,1,0))):
        for label,ws in(('last4',weeks[-4:]),('last16',weeks)):
            out=[]
            for f,n in(('actor',15),('actor',30),('class',8),('class',5),('vc',10),('vc',15),('vc',20),('tech',20),('ts',15)):
                h=m=0; rh=0; rt=0
                for a,b in ws:
                    top,_=rows(a,f,rel); top=set(top[:n]); seen=set()
                    for v in targets(a,b):
                        ks=[x for x in v['f'][f] if not x=='T1190']
                        if ks: m+=1; h+=bool(set(ks)&top); seen|=set(ks)&top
                    rh+=len(seen); rt+=len(top)
                out.append(f'{f}{n} {h}/{m} rows {100*rh//max(rt,1)}%')
            print(name,label,' | '.join(out))
