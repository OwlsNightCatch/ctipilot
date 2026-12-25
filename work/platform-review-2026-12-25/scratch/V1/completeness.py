import json,glob,collections as C,datetime as D
T=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00'))
R={r['cve']:r for r in (json.load(open(f)) for f in glob.glob('/tmp/v1/rec/*.json')) if 'opencve' in r}
c=C.Counter();st=C.Counter();old=C.Counter();sl=[];sch=C.Counter();adpver=C.Counter()
for i,r in R.items():
    try:n=json.load(open(f'/tmp/v1/nvd/{i}.json'));m=json.load(open(f'/tmp/v1/mitre/{i}.json'))
    except Exception as e: c['missing file']+=1;continue
    n=n.get('cve',n)
    st[n.get('vulnStatus')]+=1
    age=(T('2026-12-25T16:00:00+00:00')-T(r['mitre']['created'])).days
    conf=n.get('configurations') or []
    rng=any(('versionEndExcluding' in x or 'versionEndIncluding' in x) for a in conf for b in a.get('nodes',[]) for x in b.get('cpeMatch',[]))
    b='<7d' if age<7 else '7-13d' if age<14 else '14-29d' if age<30 else '>=30d'
    old[(b,'all')]+=1; old[(b,'nvd cpe')]+=bool(conf); old[(b,'nvd version range')]+=rng
    cn=m['containers']['cna'];aff=cn.get('affected') or []
    ver=[v for a in aff for v in a.get('versions') or []]
    mr=any(('lessThan' in v or 'lessThanOrEqual' in v) for v in ver)
    c['CNA affected present']+=bool(aff);c['CNA version entry']+=bool(ver);c['CNA machine range (lessThan)']+=mr
    c['CNA solutions']+=bool(cn.get('solutions'));c['CNA workarounds']+=bool(cn.get('workarounds'));c['CNA cpes']+=any(a.get('cpes') for a in aff) or bool(cn.get('cpeApplicability'));c['CNA exploits']+=bool(cn.get('exploits'))
    c['CNA defaultStatus unaffected']+=any(a.get('defaultStatus')=='unaffected' for a in aff);c['CNA packageURL/collection']+=any(a.get('packageURL') or a.get('packageName') for a in aff)
    e=r['enrichment'].get('affected') or []
    er=[x for a in e for x in a.get('configurations') or [] if x.get('versions')]
    c['enrichment version entry']+=bool(er);c['enrichment range']+=any(str((x['versions'] or {}).get('value','')).startswith(('[','(')) for x in er)
    for x in er: sch[(x['versions'] or {}).get('scheme')]+=1
    for a in e: c['enr conf '+str((a.get('enrichment') or {}).get('confidence_source'))]+=1
    c['any range: nvd or cna or enr']+=rng or mr
    c['KB opencve key holds a range']+=0
    adp=[a for a in m['containers'].get('adp',[]) if a.get('providerMetadata',{}).get('shortName')=='CISA-ADP']
    for a in adp:
        for x in a.get('metrics',[]):
            o=x.get('other',{})
            if o.get('type')=='ssvc':
                ts=T(o['content']['timestamp']); ts=ts if ts.tzinfo else ts.replace(tzinfo=D.timezone.utc)
                for ch in r['opencve']['changes']:
                    if any(d['type']=='metrics' and 'ssvc' in (d['details'].get('added') or {}) for d in ch['data']): sl.append((T(ch['created'])-ts).total_seconds()/3600);break
    c['CISA-ADP container']+=bool(adp)
print(len(R));[print(v,k) for k,v in c.most_common()];print(st)
for k in sorted(old):print(k,old[k])
print(sch);sl.sort();print('ssvc made by CISA to KB event h: n',len(sl),'p10',sl[len(sl)//10],'med',sl[len(sl)//2],'p90',sl[int(len(sl)*.9)])
