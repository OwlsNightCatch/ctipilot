import yaml,glob,re,collections,json,os
def load(p):
    try: return yaml.safe_load(open(p))
    except Exception: return None
def fm(e):
    p=f'entries/{e}.md'
    if not os.path.exists(p): return {}
    t=open(p).read(); 
    try: return yaml.safe_load(t.split('\n---',1)[0].lstrip('-').strip())
    except Exception: return {}
S=collections.defaultdict(lambda:[0,0,0]); P=collections.defaultdict(lambda:[0,0,set(),0]); cache={}
passlen=collections.Counter(); hit=collections.defaultdict(lambda:[0,0,0])
i3=[0,0,0]
def norm(s): return re.sub(r'\W+',' ',s.lower()).split()
for d in sorted(glob.glob('work/2026-12-*-intel')):
    if d<'work/2026-12-14': continue
    rid=d[5:]
    for p in sorted(glob.glob(d+'/scope.iter*.yaml')):
        m=re.search(r'iter(\d+)(\.s\d+)?\.yaml',p); i=int(m[1]); s=m[2] or ''
        sc=load(p) or {}; h=open(p).read(1500); role=re.search(r'role: (\S+)',h)[1]
        f=load(f'{d}/verification.iter{i}{s}.findings.yaml') or []
        if isinstance(f,dict): f=f.get('findings') or []
        bad={str(x.get('claim_id')) for x in f if isinstance(x,dict) and 'low confidence' not in json.dumps(x,default=str).lower()}
        v=load(f'{d}/verification.iter{i}{s}.claims.yaml') or {}; v=v.get('claims',v) if isinstance(v,dict) else v
        vv={str(r.get('claim_id')):r for r in v if isinstance(r,dict)}
        for c in sc.get('claims') or []:
            cid=str(c['claim_id']); e=str(c.get('entry'))
            if e not in cache: cache[e]=fm(e)
            su=re.sub(r'\[.*','',c['surface']); su=re.sub(r' .*','',su)
            pr=str(cache[e].get('priority'));
            P[pr][3]+=1
            if role=='first':
                S[su][0]+=1; S[su][1]+=cid in bad; P[pr][0]+=1; P[pr][1]+=cid in bad; P[pr][2].add((rid,e))
            k=c['kind']; pl=sum(len(x) for x in c.get('passages') or []); passlen[k]+=pl
            r=vv.get(cid)
            if r and r.get('verdict')=='ok' and c.get('passages') and r.get('passage'):
                w=set(x for x in norm(str(r['passage'])) if len(x)>3); q=set(norm(' '.join(c['passages'])))
                hit[k][0]+=1; 
                if w and len(w&q)/len(w)>=.7: hit[k][1]+=1
                u=str(r.get('source_url')); hit[k][2]+= any(u and u in x for x in c['passages'])
T=sum(x[0] for x in S.values()); print('first-pass claims',T)
for k,x in sorted(S.items(),key=lambda z:-z[1][0])[:22]: print('  %-20s %4d %4.1f%% yield %.1f%%'%(k,x[0],100*x[0]/T,100*x[1]/x[0]))
al=sum(x[3] for x in P.values())
for k,x in P.items(): print('prio',k,'first claims',x[0],'%.0f%%'%(100*x[0]/T),'yield %.1f%%'%(100*x[1]/max(1,x[0])),'entry-fires',len(x[2]),'claims/entry %.1f'%(x[0]/max(1,len(x[2]))),'all-pass share %.0f%%'%(100*x[3]/al))
print('passage chars',passlen.most_common())
for k,x in hit.items(): print('passage used',k,x,'text %.0f%% url %.0f%%'%(100*x[1]/x[0],100*x[2]/x[0]))
