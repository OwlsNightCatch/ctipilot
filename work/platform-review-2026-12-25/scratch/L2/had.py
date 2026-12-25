import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
def norm(s): return re.findall(r"\w+",s.lower())
def grams(w,n=4): return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
R=collections.defaultdict(collections.Counter); ex=[]
for rid in fires('2026-12-14'):
    G=set()
    for p in (W/rid).glob('findings.*.yaml'): G|=grams(norm(p.read_text()))
    sc=scope(rid,1)
    P=set()
    for c in sc.values():
        for q in c.get('passages') or []: P|=grams(norm(str(q)))
    for f in finds(rid,1):
        if f['adv'] or f.get('code') not in TRUTH: continue
        s=str(f.get('summary')); qs=re.findall(r"['\"“‘]([^'\"”’]{18,}(?:'[a-z][^'\"”’]*)*)['\"”’]",s)
        txt=' '.join(str(sc[i].get('text')) for i in f['cids'] if i in sc)
        tg=grams(norm(txt)) if txt else set()
        best=0;bp=0
        for q in qs:
            g=grams(norm(q))-tg
            if len(g)<2: continue
            best=max(best,len(g&G)/len(g)); bp=max(bp,len(g&P)/len(g))
        k='noquote' if not qs else ('had-row' if best>=.6 else 'in-scope-passage' if bp>=.6 else 'not-in-findings')
        R[f['klass']][k]+=1
for k,v in sorted(R.items(),key=lambda x:-sum(x[1].values())): print(k,dict(v))
t=collections.Counter()
for v in R.values(): t.update(v)
print(t)
