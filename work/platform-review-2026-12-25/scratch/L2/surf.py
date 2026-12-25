import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
def S(c):
    t=str(c.get('text')); s=str(c.get('surface'))
    m=re.match(r"\W*(Exposure|Detection|Triage|Defender takeaway)",t)
    if m: return 'label:'+m.group(1)
    return re.sub(r'[ \[].*','',s)
for since,until in (('2026-12-04','2026-12-13'),('2026-12-14','2026-12-25')):
    N=collections.Counter(); D=collections.Counter(); newD=collections.Counter(); newN=collections.Counter()
    for rid in fires(since):
        if rid[:10]>until: continue
        sc=scope(rid,1)
        for c in sc.values():
            N[S(c)]+=1; newN['new' if str(c['entry']).startswith(rid[:10]) else 'upd']+=1
        bad=set()
        for f in finds(rid,1):
            if f['adv'] or f.get('code') not in TRUTH: continue
            for i in f['cids'][:1]:
                if i in sc: D[S(sc[i])]+=1; newD['new' if str(sc[i]['entry']).startswith(rid[:10]) else 'upd']+=1
    print(since,until)
    for k,n in N.most_common(): print(f"  {k}: {D[k]}/{n} = {100*D[k]/n:.1f}%")
    print('  ',{k:f"{newD[k]}/{newN[k]}={100*newD[k]/newN[k]:.1f}%" for k in newN})
