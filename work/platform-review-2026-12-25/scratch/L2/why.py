import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
for name,fs in (('5.5 12-10..12-22',[r for r in fires('2026-12-10') if r[:10]<'2026-12-23']),('5.6 12-23..25',fires('2026-12-23'))):
    A=collections.defaultdict(collections.Counter)
    for rid in fs:
        ns=sorted({int(re.search(r'iter(\d+)',p.name).group(1)) for p in (W/rid).glob('scope.iter*.yaml')})
        ok=collections.Counter()
        for n in ns:
            sc=scope(rid,n); r=role(rid,n)
            bT=set();bE=set()
            for f in finds(rid,n):
                if f['adv']: continue
                (bT if f.get('code') in TRUTH else bE).update(f['cids'][:1])
            if r!='first':
                for i,c in sc.items():
                    k=(r,'P2' if n==2 else 'P3+',c.get('why') if r=='post-fix' else 'all',min(ok[i],2))
                    A[k]['n']+=1; A[k]['T']+= i in bT; A[k]['E']+= i in bE and i not in bT
            for i,v in verd(rid,n).items():
                if v.get('verdict')=='ok': ok[i]+=1
    print(name)
    for k,c in sorted(A.items(),key=str): print('  ',k,dict(c),f"T {100*c['T']/c['n']:.2f}% E {100*c['E']/c['n']:.2f}%")
