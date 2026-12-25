import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
# Post-first pass truth findings: new text vs first-pass miss
agg=collections.defaultdict(collections.Counter); conf=[]
for rid in fires('2026-12-04'):
    prev={} ; hist=collections.Counter(); 
    ns=sorted({int(re.search(r'iter(\d+)',p.name).group(1)) for p in (W/rid).glob('verification.iter*.findings.yaml')})
    seen=set(); row=[]
    for n in ns:
        sc=scope(rid,n); F=[f for f in finds(rid,n) if not f['adv'] and f.get('code') in TRUTH]
        c=collections.Counter()
        for f in F:
            ids=f['cids']
            if not ids: k='noid'
            elif any(i in seen for i in ids): k='missed-earlier'   # same text was in an earlier pass's scope & read
            else: k='new-text'
            c[k]+=1; agg[(role(rid,n),k)]['n']+=1
            if role(rid,n)=='confirmation': conf.append((rid,n,k,f))
        row.append((n,role(rid,n)[:5] if role(rid,n) else '?',dict(c)))
        seen|=set(verd(rid,n))
    print(rid[:10],row)
for k,v in agg.items(): print(k,dict(v))
print()
for rid,n,k,f in conf: print(rid,n,k,f.get('code'),f['klass'],f.get('entry'),'|',str(f.get('summary'))[:600],'\n')
