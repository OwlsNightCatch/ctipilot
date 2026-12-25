import yaml,glob,re,collections,json,sys
def load(p):
    try: return yaml.safe_load(open(p))
    except Exception: return None
def run(fires,lab):
    per=collections.defaultdict(lambda:[0,0,0]); noid=collections.Counter(); reason=collections.defaultdict(lambda:[0,0,0])
    for d in fires:
        okc=collections.Counter(); its=collections.defaultdict(list)
        for p in glob.glob(d+'/scope.iter*.yaml'):
            m=re.search(r'iter(\d+)(\.s\d+)?\.yaml',p); its[int(m[1])].append((p,m[2] or ''))
        for i in sorted(its):
            new=collections.Counter()
            for p,s in its[i]:
                sc=load(p); h=open(p).read(1500); role=re.search(r'role: (\S+)',h)[1]
                f=load(f'{d}/verification.iter{i}{s}.findings.yaml') or []
                if isinstance(f,dict): f=f.get('findings') or []
                bad=collections.defaultdict(list)
                for x in f:
                    if not isinstance(x,dict): continue
                    t=json.dumps(x,default=str).lower()
                    if 'low confidence' in t or x.get('advisory') or 'pre-existing' in t: continue
                    truth=x.get('code') in('F1','F2','F3','F4','F5','F9','F10','F14')
                    bad[str(x.get('claim_id'))].append(truth)
                    if not x.get('claim_id'): noid[(role,truth)]+=1
                v=load(f'{d}/verification.iter{i}{s}.claims.yaml') or {}
                v=v.get('claims',v) if isinstance(v,dict) else v
                for c in sc.get('claims') or []:
                    cid=str(c['claim_id']); n=min(okc[cid],3)
                    if role=='post-fix':
                        for k,D in ((n,per),((c.get('why'),n),reason)):
                            D[k][0]+=1
                            if cid in bad: D[k][1]+=1; D[k][2]+=any(bad[cid])
                for r in v or []:
                    if isinstance(r,dict) and r.get('verdict')=='ok': new[str(r['claim_id'])]+=1
            okc.update(new)
    print('==',lab)
    for k in sorted(per): print(' ok',k,per[k],'counted %.2f%% truth %.2f%%'%(100*per[k][1]/per[k][0],100*per[k][2]/per[k][0]))
    for k in sorted(reason,key=str): print('   ',k,reason[k],'%.2f%% truth %.2f%%'%(100*reason[k][1]/reason[k][0],100*reason[k][2]/reason[k][0]))
    print('  no claim id',dict(noid))
A=sorted(glob.glob('work/2026-12-*-audit')); I=sorted(glob.glob('work/2026-12-*-intel'))
run(A,'audits'); run([d for d in I if d>='work/2026-12-10'],'intel since 12-10'); run([d for d in I if d>='work/2026-12-23T'],'intel since 12-23')
