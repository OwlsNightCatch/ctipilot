"""KB CVEs with high score, recent, for products a public administration plausibly runs, absent from the store."""
import json,glob,re,os
store=set()
for root in ['entries','state','runs']:
    for d,_,fs in os.walk('/home/user/ctipilot/'+root):
        for f in fs:
            if f.endswith(('.md','.json')): store|=set(re.findall(r'CVE-\d{4}-\d+',open(os.path.join(d,f),errors='replace').read()))
print('ids named anywhere in store',len(store))
W=re.compile(r'^(microsoft|vmware|citrix|netscaler|cisco|fortinet|paloaltonetworks|f5|ivanti|redhat|oracle|sap|atlassian|zimbra|synacor|typo3|drupal|joomla|nextcloud|owncloud|hpe|dell|veeam|commvault|sophos|sonicwall|juniper|checkpoint|splunk|elastic|gitlab|jenkins|apache|nginx|samba|postgresql|liferay|moodle|ilias|papercut|manageengine|zohocorp|solarwinds|progress|adobe|google|mozilla|teamviewer|connectwise|n-able|kaseya|qnap|synology|hikvision|axis|aruba|arubanetworks|ruckuswireless|extremenetworks|openssl|openssh|isc|bitwarden|keepass|keycloak|grafana|zabbix|otrs|znuny|glpi-project|mattermost|rocketchat|roundcube|open-xchange|proxmox|docker|kubernetes|rancher|suse|canonical|libreoffice|foxit|barco|mitel|avaya|3cx|broadcom|symantec|trendmicro|eset|bitdefender|sentinelone|crowdstrike|trellix)$')
rows=[]
for f in glob.iglob('/tmp/v1/y26/2026/*.json'):
    r=json.load(open(f))
    if 'opencve' not in r or r['cve'] in store: continue
    o=r['opencve'];cr=o['created']['data'] or ''
    if cr<'2026-12-08': continue
    s=max([(o['metrics'].get(k)or{}).get('data',{}).get('score',0) or 0 for k in('cvssV4_0','cvssV3_1','cvssV3_0')])
    v=[x for x in o['vendors']['data'] if W.match(x.split('$')[0])]
    vec=str(((o['metrics'].get('cvssV3_1')or{}).get('data')or{}).get('vector'))+str(((o['metrics'].get('cvssV4_0')or{}).get('data')or{}).get('vector'))
    if v and s>=9 and 'AV:N' in vec and 'PR:N' in vec: rows.append((cr[:10],r['cve'],s,(r.get('epss')or{}).get('score'),((o['metrics']['ssvc']['data']or{}).get('options')or{}).get('Exploitation'),[x.split('$')[-1] for x in v if '$' in x][:3],(o['title']['data'] or o['description']['data'])[:130].replace('\n',' ')))
rows.sort();print(len(rows))
for r in rows: print(*r,sep=' | ')
