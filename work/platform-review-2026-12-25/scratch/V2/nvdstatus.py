"""NVD status and CPE of the sampled CVEs, one request per CVE at the public rate (5 in 30 s)."""
import json,sys,time,urllib.request,collections as C,random
R=sorted(json.load(open(sys.argv[1]+'/rows.json'))); random.seed(7); S=random.sample(R,int(sys.argv[2])); c=C.Counter(); out={}
for k in S:
    for t in range(4):
        try: d=json.load(urllib.request.urlopen('https://services.nvd.nist.gov/rest/json/cves/2.0?cveId='+k,timeout=40)); break
        except Exception as e: time.sleep(12); d=None
    if not d or not d['vulnerabilities']: c['absent']+=1; continue
    v=d['vulnerabilities'][0]['cve']; m=[x for g in v.get('configurations',[]) for n in g['nodes'] for x in n['cpeMatch']]
    c[(v['vulnStatus'],'cpe' if m else 'no cpe')]+=1; out[k]=v['vulnStatus']; time.sleep(6.2)
print(len(S),c); json.dump(out,open(sys.argv[1]+'/nvd.json','w'))
