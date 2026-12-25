import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
cs=collections.Counter(); surf=collections.Counter(); kindc=collections.Counter(); scopeK=collections.Counter(); code=collections.Counter(); dec=collections.Counter(); notes=collections.Counter()
byfire={}
for rid in fires('2026-12-14'):
    sc=scope(rid,1); 
    for c in sc.values(): scopeK[(c.get('kind'))]+=1
    b=collections.Counter()
    for f in finds(rid,1):
        adv='adv' if f['adv'] else 'count'
        code[(f.get('code'),adv)]+=1
        dec[(adv,f['rem'][0] if f['rem'] else 'none')]+=1
        if f['rem']: notes[(rid[:10],f['rem'][2][:80])]+=1
        if f['adv'] or f.get('code') not in TRUTH: continue
        k=f['klass']; b[k]+=1; cs[k]+=1
        s=[sc[i] for i in f['cids'] if i in sc]
        if s: surf[(k,re.sub(r'\[.*|\d+.*','',str(s[0].get('surface'))))]+=1; kindc[s[0]['kind']]+=1
        else: surf[(k,'noid')]+=1
    byfire[rid[:10]]=(sum(b.values()),len(sc),dict(b.most_common()))
for k,v in byfire.items(): print(k,v)
print(cs); print('codes',sorted(code.items(),key=lambda x:-x[1])); print(dec)
print('kind defects',kindc,'scope',scopeK)
S=collections.Counter()
for (k,s),n in surf.items(): S[s]+=n
print(S.most_common(20))
print(surf.most_common(40))
print([n for n in notes.most_common(12)])
