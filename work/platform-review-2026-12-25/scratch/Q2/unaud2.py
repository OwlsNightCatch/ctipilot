import sys,re,glob,json,collections,os
sys.path.insert(0,'site'); import content_model as cm
E=list(cm.collect_entries())
leg=set(json.load(open('state/legacy_review.json'))['entries'])
hc=[e for e in E if '2026-07-01'<=e['id'][:10]<='2026-09-30' and e['id'] not in leg and e.get('priority') in('high','critical') and not any('audit' in str(r.get('run_id')) for r in e.get('updates') or [])]
fs=[f for f in glob.glob('work/*-audit/truth-*.yaml') if 'ledger' not in f]
T={f:open(f,errors='ignore').read() for f in fs}
none=[];v=collections.Counter()
for e in hc:
    got=[]
    for f,t in T.items():
        i=t.find(e['id'])
        if i>=0:
            m=re.search(r'verdict"?: *"?([\w-]+)',t[i:i+1500]); got.append((f[5:15],m and m.group(1)))
    if not got: none.append((e['id'],e['priority'],e['run_id']))
    else: v[got[-1][1]]+=1
print(len(hc),'none',len(none),v)
for n in none: print(n)
ids={e['id'] for e in hc}
# claim-level reads since ledger
C=collections.Counter()
for f in glob.glob('work/*/truth-*.ledger.yaml')+glob.glob('work/*/scope.iter*.yaml')+glob.glob('work/*/claims.iter1.yaml'):
    t=open(f,errors='ignore').read()
    for i in ids:
        if i in t: C[(('ledger' if 'ledger' in f else 'scope'), 'audit' in f,i)]+=1
print(collections.Counter(k[:2] for k in C))
