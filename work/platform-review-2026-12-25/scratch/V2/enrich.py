"""The `enrichment` key of the OpenCVE KB: schemes, confidence, delay against the CVE record, name match."""
import json,glob,sys,datetime as D,collections as C,statistics as S
sch=C.Counter(); src=C.Counter(); conf=[]; lag=[]; lagcna=[]; st=C.Counter(); low=[]; nov=[]; plat=0; adv=C.Counter(); n=0
P=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00'))
for f in sorted(glob.glob(sys.argv[1]+'/*.kb.json')):
    t=open(f).read()
    if t.startswith('ERR'): continue
    b=json.loads(t); c=b['cve']
    if b.get('advisories'):
        adv['files']+=1
        for a in b['advisories']: adv[(a.get('source') or a.get('provider') or str(list(a))) if isinstance(a,dict) else str(a)[:30]]+=1
    e=b.get('enrichment')
    if not e: continue
    n+=1; lag.append((P(e['created'])-P(b['mitre']['created'])).total_seconds()/3600)
    for a in e.get('affected') or []:
        x=a.get('enrichment') or {}; conf.append(x.get('confidence')); src[x.get('confidence_source')]+=1
        if (x.get('confidence') or 0)<80: low.append((c,(a.get('original') or {}).get('product'),a['product'],a['vendor'],x.get('confidence'),x.get('confidence_source')))
        for g in a.get('configurations') or [{}]:
            v=g.get('versions'); st[g.get('status')]+=1
            if g.get('platform'): plat+=1
            if isinstance(v,dict): sch[v.get('scheme')]+=1; (v.get('value') in(None,'','*')) and sch.update(['novalue'])
            else: sch['none' if not v else type(v).__name__]+=1
print(n,'schemes',sch,'status',st,'platform',plat); print('conf src',src,'n',len(conf),'none',sum(x is None for x in conf))
cc=[x for x in conf if x is not None]; print('conf q',S.quantiles(cc,n=10)); print('lag h',S.quantiles(lag,n=10),max(lag)); print('low',len(low)); [print(' ',x) for x in low[:14]]; print(adv)
