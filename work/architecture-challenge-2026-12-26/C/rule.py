import sys; sys.path.insert(0,'/tmp/ac-C')
from ssvc import *
import random
held={c['id'] for x in e for c in (x.get('cves') or []) if isinstance(c,dict)}
dl=collections.defaultdict(list)
for run,t in D['L']:
    for i in cv.findall(re.split(r' — | – ',t)[0]):
        dl[i].append((run[:10],t))
never=[i for i in dl if i not in held]
print('distinct dropped CVEs Dec',len(dl),'never in an entry',len(never))
def cls(r):
    if not r: return 'no record'
    if r['kev'] or (r['ss'] and r['ss'][0]=='active'): return 'active'
    if not r['ss']: return 'no assessment'
    s=r['ss']; return f"{s[0]}/auto={s[1]}/{s[2]}"
a=collections.Counter(cls(rec(i)) for i in never)
pubc=[(f,p,rs) for f,p,rs,_ in E_ if rs]
order=['active','poc/auto=yes/total','none/auto=yes/total']
def best(rs):
    c=[cls(r) for r in rs]
    for o in order:
        if o in c: return o
    return sorted(c)[0]
b=collections.Counter(best(rs) for _,_,rs in pubc)
print('DROPPED',a.most_common()); print('PUBLISHED entries',b.most_common())
print('--- active, dropped, never entry')
for i in never:
    r=rec(i)
    if cls(r)=='active': print(i,r['kev'],r['ss'],dl[i][0][0],dl[i][0][1][:110])
print('--- none/auto/total never entry')
for i in never:
    r=rec(i)
    if cls(r) in order[1:]: print(i,r['score'],r['ss'][3],dl[i][0][0],re.split(r' — ',dl[i][0][1])[-1][:120])
print('--- published none/auto/total'); 
for f,p,rs in pubc:
    if best(rs)=='none/auto=yes/total': print(p,f[:95])
random.seed(20261226)
pp=[x for x in E_ if x[2] and any(r['ss'] for r in x[2])]
print('---10 of',len(pp))
for f,p,rs,x in random.sample(sorted(pp,key=lambda z:z[0]),10): print(p,f[:80],[(r['id'][4:],r['ss'],r['kev'],r['score']) for r in rs][:3],[ (c.get('status')) for c in x['cves']][:2])
