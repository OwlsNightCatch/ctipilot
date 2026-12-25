"""Three measurements: staleness of the KB, how versions are stated per CVE, and what BOD 26-04 Table 1 makes of the sample."""
import json,glob,sys,re,collections as C,datetime as D,statistics as S
P=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00')) if s.endswith('Z') or '+' in s else D.datetime.fromisoformat(s+'+00:00')
rows=json.load(open(sys.argv[1]+'/rows.json')); T=[('Y','Y','Y','T','3d+forensic'),('Y','Y','Y','P','3d'),('Y','Y','N','T','3d+forensic'),('Y','Y','N','P','14d'),('Y','N','Y','T','3d'),('Y','N','Y','P','14d'),('Y','N','N','T','14d'),('Y','N','N','P','60d'),('N','Y','Y','T','3d+forensic'),('N','Y','Y','P','14d'),('N','Y','N','T','14d'),('N','Y','N','P','14d'),('N','N','Y','T','60d'),('N','N','Y','P','60d'),('N','N','N','T','upgrade'),('N','N','N','P','upgrade')]
T={x[:4]:x[4] for x in T}
kev={v['cveID'] for v in json.load(open('/tmp/V2/kev.json'))['vulnerabilities']}
stale=[];ver=C.Counter();bod={'Y':C.Counter(),'N':C.Counter()};ssv=C.Counter();pr=C.defaultdict(C.Counter);ssvclag=[];expl=C.Counter();sbehind=[]
num=re.compile(r'^\d+(\.\d+)*$'); mixed=re.compile(r'^[vV]?\d[\w.\-+:]*$')
for c,r in rows.items():
    try: a=json.load(open(f'{sys.argv[1]}/{c}.cl.json')); b=json.load(open(f'{sys.argv[1]}/{c}.kb.json'))
    except Exception: continue
    up=P(a['cveMetadata']['dateUpdated']); m=P(b['mitre']['updated'])
    if (up-m).total_seconds()>3600: stale.append((c,round((up-m).total_seconds()/86400,1),str(up)[:16]))
    cna_up=P(a['containers']['cna']['providerMetadata']['dateUpdated']); en=b.get('enrichment') or {}
    if en and en.get('affected') and P(en['updated'])<cna_up: sbehind.append((c,str(cna_up)[:10],en['updated'][:10]))
    cl=set()
    for x in a['containers']['cna'].get('affected',[]):
        if x.get('defaultStatus')=='affected' and not x.get('versions'): cl.add('all versions'); continue
        for v in x.get('versions',[]):
            hi=v.get('lessThan') or v.get('lessThanOrEqual')
            if v['status']!='affected' and x.get('defaultStatus')!='affected': continue
            if hi: cl.add('open range *' if hi=='*' else 'range, dotted numbers' if num.match(hi) else 'range, vendor scheme' if mixed.match(hi) else 'range, words')
            else: cl.add('list, dotted numbers' if num.match(v['version']) else 'list, vendor scheme' if mixed.match(v['version']) else 'words')
    order=['range, dotted numbers','range, vendor scheme','list, dotted numbers','list, vendor scheme','open range *','range, words','words','all versions']
    ver[next((o for o in order if o in cl),'none')]+=1
    s=None
    for x in a['containers'].get('adp',[]):
        for m2 in x.get('metrics',[]):
            o=m2.get('other') or {}
            if o.get('type')=='ssvc': s={k:v for d in o['content']['options'] for k,v in d.items()}; st=o['content'].get('timestamp')
    if s:
        ssvclag.append((P(st)-P(a['cveMetadata']['datePublished'])).total_seconds()/3600); expl[s['Exploitation']]+=1
        k=('Y' if c in kev else 'N','Y' if s['Automatable']=='yes' else 'N','T' if s['Technical Impact']=='total' else 'P')
        for e in 'YN': bod[e][T[(e,)+k]]+=1
        pr[T[('Y',)+k]][r['prio']]+=1
    else: ssv['none']+=1
print('KB mitre part older than the record by over 1 h:',len(stale),stale[:12]); print('KB enrichment older than the CNA container:',len(sbehind),sbehind[:12])
print('version statement',ver.most_common()); print('BOD exposed',bod['Y']); print('BOD not exposed',bod['N']); print('no ssvc',ssv,'exploitation',expl)
print('SSVC timestamp minus publication, hours, deciles',[round(x,1) for x in S.quantiles(ssvclag,n=10)]); print({k:dict(v) for k,v in pr.items()})
