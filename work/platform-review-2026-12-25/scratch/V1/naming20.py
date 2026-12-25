import json,re,glob,collections as C
Q=[('Cisco Secure Email Gateway',r'cisco\$PRODUCT\$(secure_email(_gateway)?|asyncos|secure_email_gateway_.*)',0),
('Cisco Secure Firewall ASA Software',r'cisco\$PRODUCT\$.*(adaptive_security|_asa).*',0),
('Fortinet FortiManager',r'fortinet\$PRODUCT\$fortimanager.*',0),('Fortinet FortiWeb',r'fortinet\$PRODUCT\$fortiweb.*',0),
('Palo Alto Networks PAN-OS',r'palo.*\$PRODUCT\$pan-?_?os',0),('F5 BIG-IP APM',r'f5\$PRODUCT\$(big-ip|big-ip_access_policy_manager|big-ip_apm)',0),
('Citrix NetScaler ADC',r'(citrix|netscaler|cloud_software_group)\$PRODUCT\$(adc|netscaler_adc|netscaler_application_delivery_controller|netscaler|netscaler_adc_.*)',0),
('VMware ESX',r'(vmware|broadcom)\$PRODUCT\$.*esxi?.*',0),('Microsoft Exchange Server SE',r'microsoft\$PRODUCT\$.*exchange_server.*',0),
('Microsoft .NET Framework',r'microsoft\$PRODUCT\$.*net_framework.*',0),('Microsoft IIS',r'microsoft\$PRODUCT\$.*(\biis\b|internet_information).*',0),
('Keycloak (upstream)',r'(keycloak|redhat|red_hat)\$PRODUCT\$.*keycloak.*',0),('Drupal Core',r'drupal\$PRODUCT\$(drupal|drupal_core|core)',0),
('Proxmox VE',r'proxmox.*\$PRODUCT\$(proxmox.*|virtual_environment|pve.*)',0),('SonicWall SMA 1000',r'sonicwall\$PRODUCT\$.*sma.*',0),
('Ivanti ITSM',r'ivanti\$PRODUCT\$.*(service_management|itsm).*',0),('Evidian Web Access Manager',r'.*\$PRODUCT\$web_access_manager.*',0),
('Samba',r'samba\$PRODUCT\$samba',0),('TeamViewer Full Client',r'teamviewer\$PRODUCT\$(full_client|teamviewer.*|remote.*)',0),
('SEPPmail Secure E-Mail Gateway',r'seppmail.*\$PRODUCT\$.*',0)]
n=C.defaultdict(C.Counter);cp=C.defaultdict(C.Counter)
for f in glob.iglob('/tmp/v1/y26/2026/*.json'):
    r=json.load(open(f))
    if 'opencve' not in r: continue
    o=r['opencve'];cv=(o['cpes']['data'])
    for i,(q,p,_) in enumerate(Q):
        h=[v for v in o['vendors']['data'] if re.fullmatch(p,v)]
        if h:
            n[i].update(h);cp[i]['cves']+=1
            pr={v.split('$')[-1] for v in h};cp[i]['with cpe for it']+=any(len(c.split(':'))>5 and c.split(':')[4] in pr for c in cv)
            cp[i]['multi']+=len(h)>1
            for v in h: cp[i]['only:'+v]+=len(h)==1
for i,(q,p,_) in enumerate(Q): print(q,'| names',len(n[i]),'| cves',cp[i]['cves'],'cpe',cp[i]['with cpe for it'],'|',', '.join(f'{k.replace("$PRODUCT$",">")}:{v}' for k,v in n[i].most_common(7)),'| best single name covers',max(n[i].values(),default=0))
