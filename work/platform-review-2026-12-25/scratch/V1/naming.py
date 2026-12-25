import json,re,glob,collections as C
v=json.load(open('/tmp/v1/vendors26.json'))
Q={'Cisco Secure Email Gateway':r'cisco\$PRODUCT\$.*(secure_email|asyncos|email_security)','Cisco Secure Firewall ASA Software':r'cisco\$PRODUCT\$.*(adaptive_security|asa|secure_firewall)','Fortinet FortiManager':r'fortinet\$PRODUCT\$fortimanager','Fortinet FortiWeb':r'fortinet\$PRODUCT\$fortiweb','Palo Alto PAN-OS':r'palo.*\$PRODUCT\$.*pan-?_?os','F5 BIG-IP APM':r'f5\$PRODUCT\$.*(big-ip_access|big-ip$|big_ip|big-ip_apm)','Citrix NetScaler ADC':r'(citrix|netscaler|cloud_software).*\$PRODUCT\$.*(netscaler|adc)','VMware ESX':r'(vmware|broadcom)\$PRODUCT\$.*esx','Microsoft Exchange SE':r'microsoft\$PRODUCT\$.*exchange','Microsoft IIS':r'microsoft\$PRODUCT\$.*(iis|internet_information)','Microsoft .NET Framework':r'microsoft\$PRODUCT\$.*\.net','Keycloak':r'.*\$PRODUCT\$.*keycloak','Drupal Core':r'drupal\$PRODUCT\$(drupal|core|drupal_core)','Proxmox VE':r'proxmox.*\$PRODUCT\$.*','SonicWall SMA 1000':r'sonicwall\$PRODUCT\$.*sma','Ivanti ITSM':r'ivanti\$PRODUCT\$.*(service_man|itsm)','Barracuda ESG':r'barracuda.*\$PRODUCT\$.*','Evidian WAM':r'(evidian|atos|eviden).*\$PRODUCT\$.*','Samba':r'samba\$PRODUCT\$.*','TeamViewer':r'teamviewer\$PRODUCT\$.*','Mitel MiCollab':r'mitel\$PRODUCT\$.*micollab','Zimbra Collaboration':r'(zimbra|synacor).*\$PRODUCT\$.*','Windows Server 2019':r'microsoft\$PRODUCT\$windows_server_2019.*','TYPO3 CMS':r'typo3.*\$PRODUCT\$(typo3|cms|core).*','ServiceNow AI Platform':r'servicenow\$PRODUCT\$.*','SEPPmail':r'sepp.*\$PRODUCT\$.*'}
for q,p in Q.items():
    m=sorted(((n,k) for k,n in v.items() if re.fullmatch(p,k)),reverse=True)
    print(q,'|',len(m),'|',', '.join(f'{k.replace("$PRODUCT$",">")}:{n}' for n,k in m[:9]))
# subscriber blind spots: CVEs carrying only one of two vendor spellings
pairs=[('paloaltonetworks','palo_alto_networks'),('redhat','red_hat'),('d-link','dlink'),('citrix','netscaler'),('vmware','broadcom'),('pulsesecure','ivanti'),('microsoft','microsoft_corporation')]
sets=C.defaultdict(set);sp=C.defaultdict(set)
for f in glob.iglob('/tmp/v1/y26/2026/*.json'):
    r=json.load(open(f))
    for x in r.get('opencve',{}).get('vendors',{}).get('data') or []:
        if '$' not in x: sets[x].add(r['cve'])
        elif x.startswith(('paloaltonetworks$','palo_alto_networks$','netscaler$','citrix$')): sp[x].add(r['cve'])
for a,b in pairs: print(a,len(sets[a]),b,len(sets[b]),'both',len(sets[a]&sets[b]),'only second',len(sets[b]-sets[a]))
A=set().union(*[s for k,s in sp.items() if re.search(r'pan-?_?os',k)]);B=sp['paloaltonetworks$PRODUCT$pan-os'];print('PAN-OS any spelling',len(A),'canonical',len(B),'missed',sorted(A-B)[:12])
A=set().union(*[s for k,s in sp.items() if 'netscaler' in k or 'adc' in k or 'gateway' in k]);print({k:len(s) for k,s in sp.items() if 'netscaler' in k});B=sp['citrix$PRODUCT$netscaler_application_delivery_controller'];print('NetScaler any',len(A),'canonical',len(B),len(A-B))
