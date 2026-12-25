import sys; sys.path.insert(0,'/home/user/ctipilot/work/platform-review-2026-12-25/scratch/V0')
from load import *
E=[e for e in load() if str(e['discovered_at'])[:10]>='2026-11-25']
v=[e for e in E if e['kind']=='vulnerability' or e.get('cves')]
print(len(v))
for i,e in enumerate(v): print(i,e['_id'],e['priority'][:4],e['kind'][:4],e.get('affected_products'))
