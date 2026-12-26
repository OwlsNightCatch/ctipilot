import glob,yaml,re,json,urllib.request,os
from datetime import datetime,timezone
os.chdir('/home/user/ctipilot')
# item: name, cves, outside signals (name,timestamp)
I=[
('W1','Exchange OWA',['CVE-2026-145693']),('W1','TeamViewer client RCE',['CVE-2026-125690']),
('W1','.NET/IIS NemesIIS',['CVE-2026-142748']),('W1','HTTP.sys memory disclosure',['CVE-2026-145705']),
('W1','IIS path equivalence',['CVE-2026-105519']),('W1','Windows Kerberos RCE',['CVE-2026-132566']),
('W1','Exchange Server RCE',['CVE-2026-118158','CVE-2026-132575']),('W1','Azure API Management',['CVE-2026-139934']),
('W1','SharePoint RCE',['CVE-2026-130196','CVE-2026-136561','CVE-2026-136562']),('W1','Windows DNS EoP',['CVE-2026-122851']),
('W1','Cisco SEG',['CVE-2026-131530']),('W1','F5 BIG-IP APM',['CVE-2026-145717']),('W1','F5 AI Guardrails',['CVE-2026-144435']),
('W1','FortiManager/FAZ OFTP/GUI',['CVE-2026-147577']),('W1','FortiWeb GUI',['CVE-2026-142383']),
('W1','FortiManager/FAZ clusterd',['FG295']),('W1','Forti weak recovery',['FG296']),
('W1','PAN-OS SAML',['CVE-2026-0342']),('W1','Linux BPF reuseport',['CVE-2026-52910']),('W1','WhatsApp',['CVE-2026-23871']),
('W1','NetScaler CTX697390',['CVE-2026-141120','CVE-2026-141110','CVE-2026-141121','CVE-2026-141111']),
('W1','Ivanti ITSM',['CVE-2026-126124']),('W1','PaperCut NG/MF',['CVE-2026-94182','CVE-2026-85099','CVE-2026-6894']),
('W1','Apache httpd HTTP/2',['CVE-2026-137827','CVE-2026-130807']),('W1','Airflow FAB',['CVE-2026-120352']),
('W1','Craft CMS',['CVE-2026-149920']),('W1','Cirrus Link MQTT',['CVE-2026-129747','CVE-2026-134908']),
('W1','TeamCity (KEV)',['CVE-2026-136858']),('W1','Vite (KEV)',['CVE-2026-140097']),
('W2','Cisco ASA/FTD',['CVE-2026-131524']),('W2','Cisco ASA/FTD SSL VPN bypass',['CVE-2026-131525']),('W2','Barracuda ESG',['CVE-2026-151754']),
('W2','SonicWall SMA1000',['CVE-2026-152654']),('W2','ServiceNow',['CVE-2026-138442']),('W2','PingAM',['CVE-2026-133146']),
('W2','Drupal core',['CVE-2026-154269']),('W2','ONLYOFFICE Workspace',['CVE-2026-142119']),('W2','FileMaker Server',['CVE-2026-86934']),
('W2','vCenter (KEV)',['CVE-2026-123903']),('W2','SAP NetWeaver (KEV)',['CVE-2026-120017']),('W2','Veeam VSPC (KEV)',['CVE-2026-58072','CVE-2026-58073']),
('W2','F5 iControl (KEV)',['CVE-2026-41225']),('W2','Mitel MiCollab (KEV)',['CVE-2026-146857']),('W2','Acronis plugin (KEV)',['CVE-2026-152070']),
('W2','Oracle Dec CSPU',['ORACLE']),('W2','Keycloak brokering',['CVE-2026-127227']),('W2','Node.js JSON.parse',['CVE-2026-143945']),
('W2','PHP',['CVE-2026-151113','CVE-2026-150630']),('W2','XWiki',['CVE-2026-152679']),('W2','Samba',['CVE-2026-125632','CVE-2026-135113']),
('W2','Trellix HX',['TRELLIX']),('W2','Apple iOS 27.3',['APPLE273']),('W2','FortiOS SSHole',['CVE-2026-123158']),
('W2','Xen Orchestra',['CVE-2026-91974']),
('W2','Zyxel firewall (KEV old)',['CVE-2022-0342']),('W2','Tomcat (KEV old)',['CVE-2023-45648']),('W2','Apache httpd (KEV old)',['CVE-2024-38474']),
('W2','Liferay (KEV old)',['CVE-2024-25608','CVE-2025-4388','CVE-2025-4576']),('W2','Grafana (KEV old)',['CVE-2025-4123']),('W2','Next.js (KEV old)',['CVE-2025-29927']),
]
ent={}
allt={}
for f in sorted(glob.glob('entries/*/*.md')):
    t=open(f).read(); allt[f]=t
    m=re.search(r'\ncves:\n(.*?)\n(?=[a-z_]+:)',t,re.S)
    if m:
        for c in re.findall(r'- id: "?(CVE-\d+-\d+)',m[1]): ent.setdefault(c,[]).append(f)
def g(t,k):
    m=re.search(r'\n%s: "?([^"\n]+)'%k,t); return m[1] if m else None
kev={r['cve']:r['date_added'] for r in json.load(open('/tmp/ac-B/kev.json'))['rows']}
csh=json.load(open('/tmp/ac-B/csh.json')); csh=csh if isinstance(csh,list) else csh.get('posts') or csh.get('items')
cshm={}
for p in csh:
    s=json.dumps(p); cr=p.get('created') or p.get('createdAt') or p.get('created_at') or ''
    for c in re.findall(r'CVE-\d{4}-\d+',s): cshm[c]=min(cshm.get(c,'9'),cr)
cache='/tmp/ac-B/cve.json'; C=json.load(open(cache)) if os.path.exists(cache) else {}
def rec(c):
    if c not in C:
        try:
            d=json.load(urllib.request.urlopen('https://cveawg.mitre.org/api/cve/'+c,timeout=30)); C[c]=d['cveMetadata'].get('datePublished')
        except Exception as e: C[c]='ERR '+str(e)[:40]
    return C[c]
if __name__=='__main__':
  for w,n,cs in I:
    fs=sorted({f for c in cs for f in ent.get(c,[])})
    e=[(g(allt[f],'discovered_at'),g(allt[f],'priority'),f[8:70]) for f in fs]; e.sort()
    r=[rec(c) for c in cs if c.startswith('CVE')]
    print(w,'|',n,'|rec',min(r or ['-'])[:16],'|csh',min([cshm.get(c,'-') for c in cs])[:16],'|kev',min([kev.get(c,'-') for c in cs]),'|',e[:2] or 'NONE')
  json.dump(C,open(cache,'w'))
