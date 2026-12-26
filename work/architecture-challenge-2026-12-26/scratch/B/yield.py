import glob,re,yaml,json,collections
from collections import Counter,defaultdict
s=json.load(open('sources/sources.json')); L=s if isinstance(s,list) else s['sources']
ids={x['id']:x for x in L}
ent={}
for f in glob.glob('entries/2026-12-*/*.md')+glob.glob('entries/*/*.md'):
    t=open(f).read().split('\n---',1)[0]
    m=re.search(r'\ndiscovered_at: "?(\S+?)"?\n',t)
    ent[f[8:-3]]=dict(run=re.search(r'\nrun_id: (\S+)',t)[1],pri=(re.search(r'\npriority: (\S+)',t) or [0,'?'])[1],urls=set(re.findall(r'url: "([^"]+)"',t)),cves=set(re.findall(r'id: "?(CVE-\S+?)"?\n',t+'\n')),kind=(re.search(r'\nkind: (\S+)',t) or [0,'?'])[1])
first=defaultdict(list); led=defaultdict(lambda:[0,0,0,0]); fnd=0; nofirst=[]
bad=0
for f in sorted(glob.glob('work/2026-12-*-intel/findings.S?.yaml')):
    r=f.split('/')[1]
    try: d=yaml.safe_load(open(f))
    except Exception as e: bad+=1; continue
    for k,v in d.items():
        if isinstance(v,list) and v and isinstance(v[0],dict) and 'attempted' in v[0]:
            for x in v:
                a=led[x.get('id')]; a[0]+=1; a[1]+=int(x.get('in_horizon_items') or 0) if str(x.get('in_horizon_items') or 0).isdigit() else 0; a[2]+=int(x.get('returned') or 0) if str(x.get('returned') or 0).isdigit() else 0
    items=d.get('findings') or d.get('items') or []
    for it in items:
        tr=str(it.get('discovery_trace') or ''); fnd+=1
        m=re.search(r'first seen (?:at|in|via|on)[: ]+(.{0,140})',tr,re.I)
        u=set(re.findall(r'https?://[^\s,;)"]+',json.dumps(it,default=str))); cv=set(it.get('cves') or [])
        hit=[e for e,x in ent.items() if x['run']==r and ((cv and x['cves']&cv) or len(x['urls']&u)>=1)]
        first[r].append((f[-7:-5],it.get('title','')[:60],(m[1] if m else tr[:120]),hit,it.get('novelty')))
json.dump({k:v for k,v in first.items()},open('/tmp/ac-B/first.json','w'))
json.dump(led,open('/tmp/ac-B/led.json','w'))
print('findings',fnd,'bad',bad,'ledger ids',len(led))
import random; random.seed(1)
al=[x for v in first.values() for x in v if x[3]]
print('linked to new entry',len(al), 'distinct entries',len({h for x in al for h in x[3]}))
for x in random.sample(al,14): print(x[0],x[2][:150],'=>',x[3][0][11:60])
