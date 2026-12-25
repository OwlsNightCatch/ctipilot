import sys; sys.path.insert(0,'/home/user/ctipilot/work/platform-review-2026-12-25/scratch/V0')
from load import *; from collections import Counter
E=load()
print('entries',len(E),E[0]['_id'],E[-1]['_id'])
def d(e): return str(e['discovered_at'])[:10]
import datetime
for name,sel in [('all',E),('60d',[e for e in E if d(e)>='2026-10-26']),('30d',[e for e in E if d(e)>='2026-11-25'])]:
    print('=====',name,len(sel),Counter(e['kind'] for e in sel))
    v=[e for e in sel if e['kind']=='vulnerability']; w=[e for e in sel if e.get('cves')]
    cv=[c for e in sel for c in (e.get('cves') or [])]
    ids={c.get('id') for c in cv}
    print('vuln',len(v),'with cves',len(w),'cve records',len(cv),'distinct',len(ids), 'vuln entries no cves',sum(1 for e in v if not e.get('cves')))
    print('keys',Counter(k for c in cv for k in c))
    def filled(x): return x not in (None,'',[],'unknown','not stated','n/a','none')
    fk=Counter(k for c in cv for k,x in c.items() if filled(x)); 
    for k,n in fk.most_common(): print('  ',k,n,round(100*n/len(cv)))
    print(' status',Counter(json.dumps(c.get('status')) for c in cv).most_common(25))
    print(' prio of vuln',Counter(e['priority'] for e in v))
    al=[e.get('affected_products') or [] for e in v]
    print(' vuln with affected_products',sum(1 for a in al if a),'exposure line',sum('**Exposure:**' in e['_body'] for e in v),'detection',sum('**Detection:**' in e['_body'] for e in v),'triage',sum('**Triage:**' in e['_body'] for e in v),'takeaway',sum('**Defender takeaway:**' in e['_body'] for e in v),'actions',sum(bool(e.get('actions')) for e in v))
    print(' cwe in raw',sum(bool(re.search(r'CWE-\d+',e['_raw'])) for e in v),'epss',sum(bool(re.search(r'epss',e['_raw'],re.I)) for e in v),'cpe',sum(bool(re.search(r'cpe:[2/]',e['_raw'])) for e in sel),'purl',sum(bool(re.search(r'\bpkg:',e['_raw'])) for e in sel))
