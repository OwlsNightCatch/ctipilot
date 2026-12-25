import json,glob,collections as C
top=C.Counter();adv=C.Counter();has=C.Counter();sub=C.defaultdict(C.Counter);enr=None;verspec=C.Counter()
R=[r for r in (json.load(open(f)) for f in glob.glob('/tmp/v1/rec/*.json')) if 'opencve' in r]
for r in R:
    for k,v in r.items():
        top[k]+=1
        if isinstance(v,dict):
            for s in v: sub[k][s]+=1
    for a in r.get('advisories') or []: adv[a['source']]+=1
    o=r['opencve']
    if o['cpes']['data']: has['cpes']+=1
    if o['vendors']['data']: has['vendors']+=1
    has['cpe prov '+','.join(o['cpes']['providers'] or [])]+=1
    has['vendor prov '+','.join(o['vendors']['providers'] or [])]+=1
    for m in o['metrics']: 
        if o['metrics'][m]['data']: has['metric '+m]+=1
    any_ver=any(len(c.split(':'))>5 and c.split(':')[5] not in('*','-') for c in o['cpes']['data'])
    has['cpe with concrete version']+=any_ver
print(len(R),top,adv,sep='\n')
for k in sub: print(k,dict(sub[k]))
for k,v in sorted(has.items()): print(v,k)
e=[r for r in R if r.get('enrichment')]

