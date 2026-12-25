import sys; sys.path.insert(0,'/home/user/ctipilot/work/platform-review-2026-12-25/scratch/V0')
from load import *; import subprocess,statistics as st,datetime as D
from concurrent.futures import ThreadPoolExecutor
P=pathlib.Path('/tmp/v0/cve')
E=[e for e in load() if str(e['discovered_at'])[:10]>='2026-11-25' and e.get('cves')]
ids=sorted({c['id'] for e in E for c in e['cves']})
def get(i):
    f=P/(i+'.json')
    if not f.exists() or f.stat().st_size<50: subprocess.run(['curl','-sS','-m','30','--retry','2','-o',str(f),f'https://cveawg.mitre.org/api/cve/{i}'])
    try: return i,json.loads(f.read_text())
    except Exception as x: return i,{'error':str(x)}
with ThreadPoolExecutor(4) as ex: R_=dict(ex.map(get,ids))
print('ids',len(ids),'ok',sum('cveMetadata' in r for r in R_.values()),[i for i,r in R_.items() if 'cveMetadata' not in r][:10])
def ts(x): return D.datetime.fromisoformat(str(x).replace('Z','+00:00')) if not isinstance(x,D.datetime) else (x if x.tzinfo else x.replace(tzinfo=D.timezone.utc))
rows=[]
for e in E:
    if e['kind']!='vulnerability': continue
    best=None
    for c in e['cves']:
        m=R_[c['id']].get('cveMetadata') or {}
        if m.get('datePublished'): 
            t=ts(m['datePublished'] if m['datePublished'].endswith('Z') else m['datePublished']+'Z') if '+' not in m['datePublished'] else ts(m['datePublished'])
            if best is None or t>best[0]: best=(t,c['id'])   # newest CVE of the entry = when the finding could first be complete
    first=e['cves'][0]['id']; m=R_[first].get('cveMetadata') or {}
    if not m.get('datePublished'): rows.append((None,e['_id'],first,m.get('state'),e['priority'],e.get('event_date'))); continue
    s=m['datePublished']; t=ts(s if s.endswith('Z') or '+' in s else s+'Z')
    rows.append(((ts(e['discovered_at'])-t).total_seconds()/3600,e['_id'],first,m['state'],e['priority'],e.get('event_date')))
ok=[r for r in rows if r[0] is not None]
print('entries',len(rows),'with date',len(ok)); h=sorted(r[0] for r in ok)
q=lambda a,p:a[min(len(a)-1,int(p*len(a)))]
print('median h',round(st.median(h),1),'p25',round(q(h,.25)),'p75',round(q(h,.75)),'p90',round(q(h,.9)),'neg',sum(x<0 for x in h),'<24',sum(0<=x<24 for x in h),'24-48',sum(24<=x<48 for x in h),'48-168',sum(48<=x<168 for x in h),'168-720',sum(168<=x<720 for x in h),'>720',sum(x>=720 for x in h))
hc=[r[0] for r in ok if r[4] in('critical','high')]; print('crit/high n',len(hc),'median',round(st.median(hc),1))
for r in sorted(ok): print(round(r[0]),r[1][:75],r[2],r[4],r[5])
print('NO DATE',[r for r in rows if r[0] is None])
print('no cve entries',[(e['_id'],e['priority']) for e in load() if str(e['discovered_at'])[:10]>='2026-11-25' and e['kind']=='vulnerability' and not e.get('cves')])
# structured facts available in the records
k=dict(cna_versions=0,cna_range=0,cpe=0,cwe=0,cvss_vec=0,ssvc=0,kev=0,default_status=0,adp=0)
n=0
for i,r in R_.items():
    c=(r.get('containers') or {}); 
    if not c: continue
    n+=1; cna=c.get('cna') or {}; adp=c.get('adp') or []; J=json.dumps(c)
    vs=[x for a in cna.get('affected') or [] for x in a.get('versions') or []]
    k['cna_versions']+=bool(vs); k['cna_range']+=any('lessThan' in x or 'lessThanOrEqual' in x for x in vs)
    k['cpe']+='cpe:2.3' in J; k['cwe']+='CWE-' in J; k['cvss_vec']+='CVSS:' in J; k['ssvc']+='"ssvc"' in J or 'Automatable' in J; k['kev']+='knownExploited' in J or '"kev"' in J.lower(); k['adp']+=bool(adp)
print(n,{a:(b,round(100*b/n)) for a,b in k.items()})
