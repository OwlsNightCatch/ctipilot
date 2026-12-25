import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
# editorial findings on pass 1 and later: codes/ where; and per pass marginal
C=collections.Counter(); L=collections.Counter(); W2=collections.Counter()
for rid in fires('2026-12-10'):
    ns=sorted({int(re.search(r'iter(\d+)',p.name).group(1)) for p in (W/rid).glob('verification.iter*.findings.yaml')})
    for n in ns:
        for f in finds(rid,n):
            if f['adv']: continue
            t=f.get('code') in TRUTH
            where='runrecord' if str(f.get('entry')).startswith('runs/') or 'run record' in str(f.get('entry')).lower() else 'registry' if ':' in str(f.get('entry')) else 'entry'
            if n==1 and not t: C[f.get('code')]+=1
            if n>1: L[('truth' if t else 'edit',f.get('code'))]+=1; W2[('truth' if t else 'edit',where, 'P2' if n==2 else 'P3+')]+=1
print('first editorial',C); print('later',L); print(W2)
