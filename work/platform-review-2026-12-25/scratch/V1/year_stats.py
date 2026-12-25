"""Statistics over the whole 2026 folder of the KB (sparse checkout at /tmp/v1/y26)."""
import json,glob,collections as C,datetime as D
T=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00'))
c=C.Counter();M=C.defaultdict(C.Counter);stubs=C.Counter();vl=[];keys=C.Counter();vp=C.Counter();unk=C.Counter()
now=T('2026-12-25T16:00:00+00:00')
for f in glob.iglob('/tmp/v1/y26/2026/*.json'):
    r=json.load(open(f));c['files']+=1
    for k in r:keys[k]+=1
    if 'opencve' not in r: stubs[','.join(sorted(r))]+=1;continue
    o=r['opencve'];m=(o['created']['data'] or '?')[:7];x=M[m];x['n']+=1
    x['cpe']+=bool(o['cpes']['data']);x['vendor']+=bool(o['vendors']['data']);x['vend_only_enr']+=o['vendors']['providers']==['enrichment']
    e=r.get('enrichment',{}).get('affected') or []
    x['enr_range']+=any((y.get('versions') or {}).get('value') for a in e for y in a.get('configurations') or [])
    x['kev']+=bool((o['metrics'].get('kev') or {}).get('data'));x['ssvc_active']+=((o['metrics']['ssvc']['data'] or {}).get('options') or {}).get('Exploitation')=='active'
    x['cvss']+=any((o['metrics'].get(k) or {}).get('data') for k in('cvssV4_0','cvssV3_1','cvssV3_0'))
    for v in o['vendors']['data']:
        if '$PRODUCT$' not in v: vp[v]+=1
for k in sorted(M):print(k,dict(M[k]))
print(c,keys,stubs);print(vp.most_common(40))
