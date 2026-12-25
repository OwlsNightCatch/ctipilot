import json,sys,collections
sys.path.insert(0,'/home/user/ctipilot/site')
b=json.load(open('live_data_briefbook.json'))['entries']
R={'critical':0,'high':1,'notable':2,'routine':3}; LENS={'switzerland'}
import re
src=open('/home/user/ctipilot/site/build.py').read(); print(re.findall(r'ORG_LENS_REGIONS[^\n]*',src)[:3])
# events per day (activity folded per run)
runs=collections.defaultdict(list)
for e in b:
    runs[e['activity_run_id']].append(e)
pos=[];inv=0;n=0;invh=0
for r,es in sorted(runs.items()):
    if r<'2026-11-27': continue
    es=sorted(es,key=lambda e:e['activity_at'],reverse=True)
    best=[i for i,e in enumerate(es) if R[e['priority']]<=1]
    crit=[i+1 for i,e in enumerate(es) if e['priority']=='critical']
    n+=1; pos.append((r,len(es),crit,[i+1 for i in best]))
for p in pos: print(*p)
