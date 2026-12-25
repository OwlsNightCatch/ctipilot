import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
R=collections.defaultdict(collections.Counter); P=collections.defaultdict(collections.Counter)
import glob
names=set()
for rid in fires('2026-12-04'):
    u=json.load(open(W/rid/'usage.json'))
    tot=u['totals']['cost_usd_est']; row=collections.Counter()
    for a in u['agents']:
        m=re.search(r'iter(\d+)',a['name'])
        t=a.get('type'); 
        if m:
            r=role(rid,int(m.group(1))) or '?'
            row[int(m.group(1))]+=a['cost_usd_est']; R[r]['cost']+=a['cost_usd_est']; R[r]['agents']+=1; R[r]['calls']+=a['calls']
        else: P[t]['cost']+=a['cost_usd_est']; P[t]['n']+=1
    print(rid[:10],tot,{k:round(v,2) for k,v in sorted(row.items())})
for r,k in R.items(): print(r,dict(k))
for r,k in P.items(): print(r,dict(k))
# findings per $ by role and main cost during loop unavailable
