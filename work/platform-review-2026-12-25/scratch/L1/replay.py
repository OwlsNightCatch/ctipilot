# replay v4.152's rule (unchanged claims with >=2 ok leave, restating fields stay) on audits and intel fires; and how much of iter2 is once-ok
import yaml,glob,re,collections
R=('title','headline','summary','immediate_action')
def load(p):
    try: return yaml.safe_load(open(p))
    except Exception: return None
for d in sorted(glob.glob('work/2026-12-*')):
    if d<'work/2026-12-10' or not ('intel' in d or 'audit' in d): continue
    okc=collections.Counter(); its=collections.defaultdict(list)
    for p in glob.glob(d+'/scope.iter*.yaml'):
        m=re.search(r'iter(\d+)(\.s\d+)?\.yaml',p); its[int(m[1])].append((p,m[2] or ''))
    o=[]
    for i in sorted(its):
        new=collections.Counter(); n=drop=ch=0; role=''
        for p,s in its[i]:
            role=re.search(r'role: (\S+)',open(p).read(1500))[1]
            for c in (load(p) or {}).get('claims') or []:
                n+=1; cid=str(c['claim_id']); ch+=c.get('why')=='changed'
                if role=='post-fix' and c.get('why')!='changed' and okc[cid]>=2 and c['surface'] not in R: drop+=1
            v=load(f'{d}/verification.iter{i}{s}.claims.yaml') or {}; v=v.get('claims',v) if isinstance(v,dict) else v
            for r in v or []:
                if isinstance(r,dict) and r.get('verdict')=='ok': new[str(r['claim_id'])]+=1
        okc.update(new); o.append(f'i{i} {role} n{n} ch{ch} drop{drop}')
    print(d[5:21],' | '.join(o))
