import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
EFF=re.compile(r"\b(lets?|letting|allows?|allowing|gives?|giving|gains?|can|enables?|leads? to|leading to|runs?|leaks?|steals?|reach(es)?|grants?|bypass(es)?)\b",re.I)
tot=collections.Counter(); H=collections.defaultdict(collections.Counter)
R=cl._RESTATING
for rid in fires('2026-12-14'):
    sc=scope(rid,1); claims=list(sc.values())
    # base claims carry urls
    base=y(W/rid/'claims.iter1.yaml') or {}
    b={str(c['claim_id']):c for c in (base.get('claims') or [])}
    for c in claims:
        if not c.get('urls'): c['urls']=b.get(str(c['claim_id']),{}).get('urls') or []
    F=finds(rid,1)
    mod=set(i for f in F if f['klass']=='modality' and f.get('code') in TRUTH for i in f['cids'])
    modcount=set(i for f in F if f['klass']=='modality' and f.get('code') in TRUTH and not f['adv'] for i in f['cids'])
    anyf=set(i for f in F if f.get('code') in TRUTH for i in f['cids'])
    try: flags={x.split()[0] for x in cl.dropped_hedges(claims,rid)}
    except Exception as e: print(rid,'ERR',e); continue
    rest={str(c['claim_id']) for c in claims if str(c.get('surface')) in R or str(c.get('surface')).startswith('registry')}
    tot['flags']+=len(flags); tot['hit_mod']+=len(flags&mod); tot['hit_any']+=len(flags&anyf); tot['mod_rest']+=len(mod&rest); tot['mod_rest_missed']+=len((mod&rest)-flags); tot['mod_all']+=len(mod)
    # flat-effect lint on title/headline/summary/immediate_action/actions sentences without hedge
    ef=set()
    for c in claims:
        s=str(c.get('surface')); 
        if not (s in R or s.startswith('registry')): continue
        for sent in re.split(r"(?<=[.;:])\s+",str(c['text'])):
            if EFF.search(sent) and not cl._HEDGE_RE.search(sent): ef.add(str(c['claim_id'])); break
    H['eff']['flags']+=len(ef); H['eff']['hit']+=len(ef&mod); H['eff']['missed']+=len((mod&rest)-ef)
    print(rid[:10],'flags',len(flags),'hit',len(flags&mod),'any',len(flags&anyf),'| mod on restating',len(mod&rest),'missed',len((mod&rest)-flags),'| eff',len(ef),len(ef&mod))
print(tot,dict(H))
