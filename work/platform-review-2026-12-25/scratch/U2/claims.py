from common_u2 import *
import yaml,collections,glob,json
W=R/'work';tot=collections.Counter();bad=collections.Counter();codes=collections.defaultdict(collections.Counter);perent=collections.defaultdict(collections.Counter);allv=0
words=collections.Counter();nonclaim=0;sentn=0;unc=0
for run in sorted(glob.glob(str(W/'2026-12-2*T*-intel'))):
    run=Path(run); cl={}
    f=run/'claims.iter1.yaml'
    if not f.exists(): print('no',f);continue
    d=yaml.safe_load(f.read_text()); cs=d['claims'] if isinstance(d,dict) else d
    V={}
    for v in glob.glob(str(run/'verification.iter1*.claims.yaml')):
        for r in (yaml.safe_load(open(v).read()) or {}).get('claims') or []: V[str(r['claim_id'])]=r['verdict']
    n=collections.Counter()
    cur=None
    for c in cs:
        cur=c.get('entry') or cur
        s=str(c['surface']); s=re.sub(r"\[.*","",s).split(' ')[0]; k=s
        if s=='body':
            t=c['text']; k='body'
        tot[k]+=1; n[k]+=1; v=V.get(str(c['claim_id'])); perent[(run.name,cur)][k]+=1
        if v and v!='ok': bad[k]+=1;codes[k][v]+=1
    print(run.name,sum(n.values()),dict(n))
print('surface claims bad%')
for k,v in tot.most_common(): print(k,v,round(100*v/sum(tot.values())),'% bad',bad[k],round(100*bad[k]/v,1),dict(codes[k]))
rs=('title','headline','summary','immediate_action','actions','record')
print('restating',sum(tot[k] for k in rs),sum(bad[k] for k in rs),'all',sum(tot.values()),sum(bad.values()))
