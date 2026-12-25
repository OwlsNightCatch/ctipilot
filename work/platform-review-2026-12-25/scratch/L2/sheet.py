import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
R=cl._RESTATING
tab=collections.defaultdict(collections.Counter)
for rid in fires('2026-12-14'):
    sc=scope(rid,1); base={str(c['claim_id']):c for c in (y(W/rid/'claims.iter1.yaml') or {}).get('claims') or []}
    claims=list(sc.values())
    for c in claims: c['urls']=c.get('urls') or base.get(str(c['claim_id']),{}).get('urls') or []
    F=finds(rid,1); T=set(i for f in F if not f['adv'] and f.get('code') in TRUTH for i in f['cids']); M=set(i for f in F if f['klass']=='modality' and f.get('code') in TRUTH for i in f['cids'])
    size=n=hit=0
    for c in claims:
        s=str(c['surface']); lab=re.match(r"\W*(Exposure|Detection|Triage|Defender takeaway)",str(c['text']))
        if s in R or s.startswith(('registry','actions','record','sourcing_note')) or lab:
            n+=1; size+=len(str(c['text']))+sum(min(320,len(str(p).partition(' :: ')[2])) for p in (c.get('passages') or [])[:1])+60; hit+=str(c['claim_id']) in T
    print(rid[:10],'sheet claims',n,'chars',size,'truth hits',hit,'of',len(T))
    preds=cl._hedged_predicates(rid,cl.ROOT,claims); urls={}
    for c in claims: urls.setdefault(str(c['entry']),set()).update(list(c['urls'])+[str(p).partition(' :: ')[0].strip() for p in c.get('passages') or []])
    era='5.6' if rid>='2026-12-23' else '5.5'
    for c in claims:
        s=str(c['surface'])
        if s not in R and not s.startswith('registry'): continue
        h=[p for u in urls[str(c['entry'])] for w,p in preds.get(u,[])]
        best=0
        for sent in re.split(r"(?<=[.;:])\s+",str(c['text'])):
            if cl._HEDGE_RE.search(sent): continue
            ws=cl._content_words(sent); best=max([best]+[len(ws&p) for p in h])
        for k in (2,3,4):
            if best>=k: tab[(era,k)]['flags']+=1; tab[(era,k)]['hit']+=str(c['claim_id']) in M
        tab[(era,'all')]['mod']+=str(c['claim_id']) in M
for k,v in sorted(tab.items(),key=str): print(k,dict(v))
