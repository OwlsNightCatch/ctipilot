import json,glob,re,subprocess
# cost per first-pass claim, and per role unit costs, by date; settle 'work since v4.152'
import collections
rows=[]
for f in sorted(glob.glob('work/2026-12-*/usage.json')):
    d=json.load(open(f)); b=f.rsplit('/',1)[0]
    n=0
    for p in glob.glob(b+'/scope.iter1*.yaml'):
        h=open(p).read(1500); m=re.search(r'# in_shard: (\d+)',h) or re.search(r'# in_scope: (\d+)',h); n+=int(m[1]) if m else 0
    c=collections.Counter()
    for a in d['agents']:
        r='main' if a['name']=='main' else 'verify' if a['name'].startswith('verify') or 'erif' in a['name'] else 'truth' if 'ruth' in a['name'] else 'research'
        c[r]+=a['cost_usd_est']
    g=glob.glob(f"runs/*/{d['run_id']}.md"); t=open(g[0]).read() if g else ''
    m=re.search(r'entries_published: ?(\d+)',t); u=re.search(r'entries_updated: ?(\d+)',t)
    rows.append((d['run_id'],d['totals']['cost_usd_est'],n,dict(c)))
    print(d['run_id'][:16],d['totals']['cost_usd_est'],'claims1',n,'$/claim',n and round(d['totals']['cost_usd_est']/n,3),{k:round(v,1) for k,v in c.items()})
import statistics as s
for lab,lo,hi in (('12-10..12-13','2026-12-10','2026-12-14'),('12-14..12-20','2026-12-14','2026-12-21'),('12-21..12-25','2026-12-21','2026-12-26')):
    R=[r for r in rows if lo<=r[0][:10]<hi]
    I=[r for r in R if 'intel' in r[0]]; A=[r for r in R if 'audit' in r[0]]
    print(lab,'intel n',len(I),'sum',round(sum(r[1] for r in I),1),'mean',round(s.mean(r[1] for r in I),1),{k:round(sum(r[3].get(k,0) for r in I)/sum(r[1] for r in I),2) for k in('main','research','verify')},'audit',[r[1] for r in A])
