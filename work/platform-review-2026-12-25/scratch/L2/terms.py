import sys,hashlib; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
B=Path('work/platform-review-2026-12-25/scratch/L2/bodies')
def body(u):
    p=B/(hashlib.md5(u.encode()).hexdigest()[:12]+'.txt')
    return p.read_text(errors='ignore').lower() if p.is_file() and p.stat().st_size>800 else None
GEN=set('swiss switzerland german germany french france english european europe december november october september january monday tuesday wednesday thursday friday saturday sunday windows linux internet cve cvss exposure detection triage defender takeaway update correction improvement the this that these its no on in for from with while where when after before until under each both one two three four five six seven eight nine ten and but if as at by to of a an it they he she however only once ai-agent it\'s'.split())
def terms(t):
    t=re.sub(r"\*\*[^*]+:\*\*","",t); out=set()
    sents=re.split(r"(?<=[.;:])\s+|\(\s*$",t)
    for s in sents:
        w=re.findall(r"`[^`]+`|[A-Za-zÀ-ÿ][\w.\-/’']*\w",s)
        for i,x in enumerate(w):
            if x.startswith('`'): out.add(x.strip('`')); continue
            if i==0 and not re.search(r"[A-Z].*[A-Z]|\d",x): continue
            if re.match(r"[A-Z]",x) or re.search(r"[a-z][A-Z]",x): out.add(x)
    return {x for x in out if x.lower() not in GEN and len(x)>2 and not re.fullmatch(r"\d.*",x)}
tot=collections.Counter(); ex=[]
CL={'attribution','scope','uncited','-','fix','version','exploitation'}
for rid in fires('2026-12-23'):
    b={str(c['claim_id']):c for c in (y(W/rid/'claims.iter1.yaml') or {}).get('claims') or []}
    F=finds(rid,1); T=set(i for f in F if f.get('code') in TRUTH for i in f['cids']); Any=set(i for f in F for i in f['cids'])
    own=set(i for f in F if f.get('code') in TRUTH and f['klass'] in CL for i in f['cids'])
    for i,c in scope(rid,1).items():
        if c.get('kind')!='cited': continue
        us=c.get('urls') or b.get(i,{}).get('urls') or []
        bs=[body(u) for u in us]
        if not us or any(x is None for x in bs): tot['nobody']+=1; continue
        tot['clauses']+=1; tot['truth']+= i in T; pg=' '.join(bs)+' '.join(us).lower()
        miss=[t for t in terms(str(b.get(i,c).get('text') or c['text'])) if t.lower().rstrip("s'’") not in pg and not all(q in pg for q in re.split(r"[-/ ]",t.lower()) if q)]
        if miss:
            tot['flag']+=1; tot['hitT']+= i in T; tot['hitAny']+= i in Any; tot['hitown']+= i in own
            ex.append((rid[5:10],i in T,i in Any,c['surface'],miss,us[0][:60]))
print(tot)
for e in ex: print(e)
