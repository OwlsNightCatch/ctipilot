import yaml,glob,re,collections,json
A=['work/2026-12-06T1406Z-audit','work/2026-12-13T1406Z-audit','work/2026-12-20T1406Z-audit']
def rows(p):
    try: d=yaml.safe_load(open(p))
    except Exception as e: print('ERR',p,str(e)[:80]); return []
    if isinstance(d,dict): d=d.get('claims') or d.get('findings') or []
    return [r for r in d if isinstance(r,dict)]
fire=collections.defaultdict(collections.Counter)
for d in sorted(glob.glob('work/2026-1[12]-*-intel')):
    for p in glob.glob(d+'/verification.iter*.claims.yaml'):
        for r in rows(p):
            if r.get('verdict')=='ok': fire[str(r.get('claim_id'))][d[5:15]]+=1
prev={}
for a in A:
    st=collections.defaultdict(lambda:[0,0,collections.Counter()])
    for t in 'ABCDEF':
        lp=f'{a}/truth-T{t}.ledger.yaml'
        try: led=[str(c['claim_id']) for c in rows(lp)]
        except FileNotFoundError: led=[]
        v={str(r.get('claim_id')):str(r.get('verdict')) for r in rows(f'{a}/truth-T{t}.claims.yaml')} if glob.glob(f'{a}/truth-T{t}.claims.yaml') else {}
        ids=led or list(v)
        for c in ids:
            n=sum(fire[c].values()); k=('prev-audit-ok' if prev.get(c)=='ok' else 'new-to-audit', 'fire-ok:'+('0' if n==0 else '1' if n==1 else '2+'))
            st[k][0]+=1
            vv=v.get(c,'none')
            if vv!='ok': st[k][1]+=1; st[k][2][vv]+=1
        prev.update(v)
    print(a,sum(x[0] for x in st.values()))
    for k,x in sorted(st.items()): print('   ',k,x[0],x[1],'%.1f%%'%(100*x[1]/x[0]),dict(x[2]))
