# yield of post-fix/confirmation claims by number of earlier ok verdicts in the same fire; split period
import yaml,glob,re,os,collections,json
def load(p):
    try: return yaml.safe_load(open(p))
    except Exception: return None
per=collections.defaultdict(lambda:[0,0,0]); ex=[]; tot=collections.defaultdict(lambda:[0,0])
fires=[d for d in sorted(glob.glob('work/2026-12-*-intel')) if d>'work/2026-12-01']
for d in fires:
    era='late' if d>='work/2026-12-18' else 'early'
    okc=collections.Counter(); its=collections.defaultdict(list)
    for p in glob.glob(d+'/scope.iter*.yaml'):
        m=re.search(r'iter(\d+)(\.s\d+)?\.yaml',p); its[int(m[1])].append((p,m[2] or ''))
    for i in sorted(its):
        new=collections.Counter()
        for p,s in its[i]:
            sc=load(p); 
            if not sc: continue
            h=open(p).read(1500); role=re.search(r'role: (\S+)',h); role=role[1] if role else '?'
            f=load(f'{d}/verification.iter{i}{s}.findings.yaml') or []
            if isinstance(f,dict): f=f.get('findings') or []
            bad={}
            for x in f:
                if not isinstance(x,dict): continue
                t=json.dumps(x,default=str).lower()
                if 'low confidence' in t or x.get('advisory'): continue
                bad.setdefault(str(x.get('claim_id')),[]).append(x)
                cid=x.get('claim_id')
                tot[(era,role)][0]+=1
                if not cid: tot[(era,role)][1]+=1
            v=load(f'{d}/verification.iter{i}{s}.claims.yaml') or {}
            v=v.get('claims',v) if isinstance(v,dict) else v
            for c in sc.get('claims') or []:
                cid=str(c['claim_id']); n=min(okc[cid],4)
                if role in('post-fix','confirmation'):
                    k=(era,role,n); per[k][0]+=1
                    if cid in bad:
                        per[k][1]+=1
                        if n>=2 and era=='late': 
                            for x in bad[cid]: ex.append((d[5:15],i,n,c.get('why'),x.get('code'),x.get('class'),c['surface'][:30],str(x.get('summary'))[:260]))
            for r in v or []:
                if isinstance(r,dict) and r.get('verdict')=='ok': new[str(r['claim_id'])]+=1
        okc.update(new)
for k in sorted(per): print(k,per[k][:2],'%.2f%%'%(100*per[k][1]/per[k][0]))
print(dict(tot))
print(len(ex))
for e in ex: print(e)
