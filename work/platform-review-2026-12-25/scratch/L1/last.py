import re
src=open('work/platform-review-2026-12-25/scratch/L1/surf.py').read().split("S=collections")[0]; exec(src)
R=('title','headline','summary','immediate_action')
import statistics as st
# A: v4.152 replay loss
tot=collections.Counter()
for d in sorted(glob.glob('work/2026-12-*')):
    if not(d>='work/2026-12-10' and re.search('intel|audit',d)): continue
    K='audit' if 'audit' in d else 'intel'
    okc=collections.Counter(); its=collections.defaultdict(list)
    for p in glob.glob(d+'/scope.iter*.yaml'):
        m=re.search(r'iter(\d+)(\.s\d+)?\.yaml',p); its[int(m[1])].append((p,m[2] or ''))
    for i in sorted(its):
        new=collections.Counter()
        for p,s in its[i]:
            role=re.search(r'role: (\S+)',open(p).read(1500))[1]
            f=load(f'{d}/verification.iter{i}{s}.findings.yaml') or []
            if isinstance(f,dict): f=f.get('findings') or []
            bad=collections.defaultdict(list)
            for x in f:
                if isinstance(x,dict) and not re.search('low confidence|pre-existing',json.dumps(x,default=str).lower()): bad[str(x.get('claim_id'))].append(x.get('code'))
            for c in (load(p) or {}).get('claims') or []:
                cid=str(c['claim_id'])
                if role=='post-fix' and c.get('why')!='changed' and okc[cid]>=2 and c['surface'] not in R:
                    tot[K,'dropped']+=1
                    if cid in bad: tot[K,'counted']+=1; tot[K,'truth']+=any(z in('F1','F2','F3','F4','F5','F9','F10','F14') for z in bad[cid]); 
            v=load(f'{d}/verification.iter{i}{s}.claims.yaml') or {}; v=v.get('claims',v) if isinstance(v,dict) else v
            for r in v or []:
                if isinstance(r,dict) and r.get('verdict')=='ok': new[str(r['claim_id'])]+=1
        okc.update(new)
print('v4.152 replay',dict(tot))
# B: claims per entry by priority and new/update
G=collections.defaultdict(lambda:[set(),0,collections.Counter(),0])
for d in sorted(glob.glob('work/2026-12-*-intel')):
    if d<'work/2026-12-14': continue
    day=d[5:15]
    for p in glob.glob(d+'/scope.iter1*.yaml'):
        for c in (load(p) or {}).get('claims') or []:
            e=str(c.get('entry')); 
            pr=str(fmc(e).get('priority')) if 'fmc' in globals() else None
            if pr is None:
                import functools; fmc=functools.lru_cache(None)(fm); pr=str(fmc(e).get('priority'))
            k=(pr,'new' if e.startswith(day) else 'update'); g=G[k]; g[0].add((d,e)); g[1]+=1; g[2][re.sub(r'[\[ ].*','',c['surface'])]+=1
for k,g in sorted(G.items()): print(k,'n',len(g[0]),'claims',g[1],'per %.1f'%(g[1]/len(g[0])),g[2].most_common(7))
xs=[(r[2],r[1]) for r in []]
import numpy as np
D={'12-14':(18,11.79),'12-15':(177,40.46),'12-16':(274,74.41),'12-17':(276,77.73),'12-18':(244,54.47),'12-19':(156,39.78),'12-20':(70,27.81),'12-21':(57,16.83),'12-22':(121,27.91),'12-24':(249,50.84),'12-25':(171,36.7)}
for lab,ks in (('all 11 compacted',list(D)),('since 12-18',[k for k in D if k>='12-18'])):
    x=np.array([D[k][0] for k in ks]);y=np.array([D[k][1] for k in ks]); b,a=np.polyfit(x,y,1); print(lab,'cost = %.1f + %.3f*claims'%(a,b),'r2 %.2f'%np.corrcoef(x,y)[0,1]**2)
