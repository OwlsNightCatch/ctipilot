"""Lags inside the KB records and against the entries' discovered_at."""
import json,glob,statistics as S,datetime as D
T=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00'))
R={r['cve']:r for r in (json.load(open(f)) for f in glob.glob('/tmp/v1/rec/*.json')) if 'opencve' in r}
def first(r,typ,sub=None):
    for c in r['opencve']['changes']:
        for d in c['data']:
            if d['type']==typ:
                x=d['details']
                if sub:
                    if any(sub in (x.get(k) or {}) for k in('added','updated')): return T(c['created'])
                elif typ in('cpes','vendors'):
                    if x.get('added'): return T(c['created'])
                else: return T(c['created'])
def q(v,n):
    v=sorted(v)
    if not v: return print(n,'none')
    p=lambda f:v[min(len(v)-1,int(f*len(v)))]
    print(f"{n}: n={len(v)} p10={p(.1):.1f} median={p(.5):.1f} p90={p(.9):.1f} max={v[-1]:.1f} h")
h=lambda a,b:(a-b).total_seconds()/3600
base={}
A={k:[] for k in('kbfirst','vend','cpe','ssvc','ssvc_src','enr','nvdcre','kevlag','cpe_missing')}
new={k:r for k,r in R.items() if r['mitre']['created']>='2026-11-05'}
print('records',len(R),'with CVE record published since 2026-11-05:',len(new))
for k,r in new.items():
    m=T(r['mitre']['created']);b=T(r['opencve']['changes'][0]['created']) if r['opencve']['changes'] else None
    if b:A['kbfirst'].append(h(b,m))
    v=first(r,'vendors');c=first(r,'cpes');s=first(r,'metrics','ssvc')
    if v:A['vend'].append(h(v,m))
    if c:A['cpe'].append(h(c,m))
    if s:
        A['ssvc'].append(h(s,m)); A['ssvc_src'].append(h(s,T(r['vulnrichment']['created'])))
    A['enr'].append(h(T(r['enrichment']['created']),m)); A['nvdcre'].append(h(T(r['nvd']['created']),m))
    kv=first(r,'metrics','kev')
    if kv and (r['opencve']['metrics']['kev']['data'] or {}).get('dateAdded'):A['kevlag'].append(h(kv,T(r['opencve']['metrics']['kev']['data']['dateAdded'])))
for k in A:q(A[k],k)
print('new records without any CPE:',sum(not r['opencve']['cpes']['data'] for r in new.values()),'of',len(new))
E=json.load(open('/tmp/v1/entries.json'))
lead=[];pre=[];first_for_entry=[]
for e in E:
    if e['kind']!='vulnerability' or not e['cves']: continue
    ids=[c if isinstance(c,str) else c['id'] for c in e['cves']]
    t=[T(new[i]['opencve']['changes'][0]['created']) for i in ids if i in new and new[i]['opencve']['changes']]
    if not t: continue
    d=h(T(e['disc']),min(t)); lead.append((d,e['prio'],e['f'].split('/')[-1][:60]))
q([x[0] for x in lead],'entry discovered_at minus first KB change of its earliest CVE')
q([x[0] for x in lead if x[1]!='notable'],'  critical/high only')
print('entries before KB:',[x for x in sorted(lead) if x[0]<0])
print('no-CVE vulnerability entries:',sum(e['kind']=='vulnerability' and not e['cves'] for e in E),'of',sum(e['kind']=='vulnerability' for e in E))
for e in E:
    if e['kind']=='vulnerability' and not e['cves']: print('   ',e['prio'],e['disc'][:10],e['f'].split('/')[-1][:80])
