import sys; sys.argv=['x']
exec(open('work/platform-review-2026-12-25/scratch/L1/truth.py').read().split('prev={}')[0])
prev={}
for a in A[:2]:
    for p in sorted(glob.glob(a+'/truth-T?.claims.yaml')):
        for r in rows(p): prev[str(r.get('claim_id'))]=str(r.get('verdict'))
a=A[2]; C=collections.Counter(); B=collections.Counter(); out=[]; perentry=collections.defaultdict(lambda:[0,0])
for t in 'ABCDEF':
    v={str(r.get('claim_id')):r for r in rows(f'{a}/truth-T{t}.claims.yaml')}
    ent=''
    m={}
    for l in open(f'{a}/truth-T{t}.ledger.yaml'):
        x=re.match(r'\s+# entry: (\S+)',l); 
        if x: ent=x[1]
        x=re.search(r'claim_id: "(\w+)"',l)
        if x: m[x[1]]=ent
    for c in rows(f'{a}/truth-T{t}.ledger.yaml'):
        cid=str(c['claim_id']); n=sum(fire[cid].values()); p=prev.get(cid)=='ok'
        e=m.get(cid,''); perentry[e][0]+=1; settled=p and n>=1
        if settled: perentry[e][1]+=1
        k=('settled' if settled else 'open',c.get('fetch')); C[k]+=1
        vd=str(v.get(cid,{}).get('verdict'))
        if vd not in('ok','unreadable'): 
            B[k]+=1
            if settled: out.append((e[:45],vd,c['surface'],c.get('fetch'),c['text'][:150],str(v[cid])[:420]))
for k in C: print(k,C[k],B[k])
print(sum(1 for x in perentry.values() if x[1]==x[0]),'entries fully settled of',len(perentry))
for o in out: print(o,'\n')
