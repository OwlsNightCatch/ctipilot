"""Volume of a subscription in KB vocabulary, and KEV / exploited coverage of the store."""
import json,glob,re,os,collections as C
ent=set()
for f in glob.glob('/home/user/ctipilot/entries/*/*.md'): ent|=set(re.findall(r'CVE-\d{4}-\d+',open(f).read()))
S={'windows server 2019/2022/2025':r'microsoft\$PRODUCT\$windows_server_20(19|22|25).*','windows 11':r'microsoft\$PRODUCT\$windows_11.*','exchange':r'microsoft\$PRODUCT\$.*exchange_server.*','sharepoint':r'microsoft\$PRODUCT\$.*sharepoint.*','office':r'microsoft\$PRODUCT\$(office.*|365_apps)','fortios':r'fortinet\$PRODUCT\$fortios','pan-os':r'palo.*\$PRODUCT\$pan-os','netscaler':r'(citrix|netscaler)\$PRODUCT\$.*(netscaler|adc|gateway).*','vcenter/esx':r'vmware\$PRODUCT\$.*(esx|vcenter).*','rhel':r'redhat\$PRODUCT\$enterprise_linux','chrome':r'google\$PRODUCT\$chrome','firefox':r'mozilla\$PRODUCT\$firefox','typo3':r'typo3\$PRODUCT\$.*','drupal core':r'drupal\$PRODUCT\$(drupal|drupal_core)','tomcat':r'apache\$PRODUCT\$(tomcat|apache_tomcat)','httpd':r'apache\$PRODUCT\$http_server','cisco asa/ftd':r'cisco\$PRODUCT\$.*(adaptive_security|threat_defense).*','cisco ios xe':r'cisco\$PRODUCT\$.*ios_xe.*','ise':r'cisco\$PRODUCT\$.*identity_services.*','postgresql':r'postgresql\$PRODUCT\$postgresql'}
P={k:re.compile(v) for k,v in S.items()}
n=C.Counter();hi=C.Counter();ex=C.Counter();cov=C.Counter();allhit=set();allhi=set();allex=set();ev=C.Counter();evv=C.Counter()
kev=[];act=[]
for f in glob.iglob('/tmp/v1/y26/2026/*.json'):
    r=json.load(open(f))
    if 'opencve' not in r: continue
    o=r['opencve'];c=r['cve'];cr=o['created']['data'] or ''
    k=(o['metrics'].get('kev')or{}).get('data')or{}
    if k.get('dateAdded','')>='2026-11-01': kev.append(c)
    days={(ch['created'][:10],d['type']) for ch in o['changes'] for d in ch['data']}
    if any(a=='2026-12-23' for a,b in days): ev['files with a change event']+=1
    for a,b in days:
        if a=='2026-12-23': evv[b]+=1
    if not('2026-11-25'<=cr<'2026-12-25'): continue
    s=max([((o['metrics'].get(m)or{}).get('data')or{}).get('score',0) or 0 for m in('cvssV4_0','cvssV3_1','cvssV3_0')])
    x=((o['metrics']['ssvc']['data']or{}).get('options')or{}).get('Exploitation')
    if x=='active': act.append(c)
    for kk,p in P.items():
        if any(p.fullmatch(v) for v in o['vendors']['data']):
            n[kk]+=1;allhit.add(c);hi[kk]+=s>=9;ex[kk]+=x=='active' or bool(k);cov[kk]+=c in ent
            if s>=9: allhi.add(c)
            if x=='active' or k: allex.add(c)
print('30 days, 20 products');[print(k,n[k],'>=9.0:',hi[k],'exploited:',ex[k],'in store entries:',cov[k]) for k in S]
print('union',len(allhit),'>=9',len(allhi),'exploited',len(allex),'in entries',len(allhit&ent),'exploited not in entries',sorted(allex-ent))
print('KEV since 11-01 with 2026 id',len(kev),'not in entries',sorted(set(kev)-ent));print('ssvc active in window',len(act),'not in entries',sorted(set(act)-ent))
print(ev,evv)
