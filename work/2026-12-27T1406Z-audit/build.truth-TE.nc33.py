import json,yaml
R='/home/user/ctipilot/work/2026-12-27T1406Z-audit/'
D=json.load(open(R+'desc.truth-TE.json'))
HU='https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains'
HF2='https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/'
HF3='https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/'
REL='https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/'
BLOG='https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available'
BC='https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/'
AXIS='https://openwall.com/lists/oss-security/2026/11/06/12'
HB='https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers'
PREV='https://previdian.com/VULN-2026-0009'
FE='https://fieldeffect.com/blog/n-central-offline-alleged-zero-days'
R7='https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/'
H5='https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available'
E3='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151503'
def rec(c): return 'https://www.cve.org/CVERecord?id='+c
rows=[]
def r(i,v,u,p): rows.append([i,v,u,p[:200]])
ok='ok'
r('746cd499df',ok,HU,'That move came after an independent researcher published the details of 33 critical vulnerabilities to GitHub that can be chained to lead to four different exploits')
r('f33e2cc462',ok,HB,'The servers that had applied the patch were compromised just the same.')
r('9a8c30b3d3','F3',REL,'Available December 17th, 2026 for On-Premise customers.')
r('41a8fcce76',ok,REL,'You must upgrade to 2026.4.1 HF5 (2026.4.1.57) prior to upgrading to this version')
led=yaml.safe_load(open(R+'truth-TE.ledger.yaml'))
ids={'5e316084b2':'CVE-2026-125883','2b79ccd4b1':'CVE-2026-125881','f37d0bf9c1':'CVE-2026-125878','8916a55cb2':'CVE-2026-125882','1dd5ac1d5a':'CVE-2026-125879','3a2d2c1c10':'CVE-2026-91000','8377083c30':'CVE-2026-125880','a0e3b3948b':'CVE-2026-90436','5cc5d7ceea':'CVE-2026-129271','f9171424f6':'CVE-2026-129272','165e5b9dd1':'CVE-2026-129273','ab5d31932c':'CVE-2026-129274','d88f513fd4':'CVE-2026-129275','12e2db6f4d':'CVE-2026-129276','06a0e8f57d':'CVE-2026-129277','745a41034f':'CVE-2026-129278','6fb9e818e8':'CVE-2026-129279','ec251fe09a':'CVE-2026-129280','8791ce60d6':'CVE-2026-129281','4081646331':'CVE-2026-129282','f5931a0113':'CVE-2026-129283','d3e9145a56':'CVE-2026-129284','d6892ff054':'CVE-2026-129285','897e55d7b7':'CVE-2026-129286','fb402d63b7':'CVE-2026-129287','2eae5833a8':'CVE-2026-125958','aff377881e':'CVE-2026-148703','745677d36d':'CVE-2026-148704','c8c5e01d03':'CVE-2026-148705','36de7b93f1':'CVE-2026-148706','38c4680f7c':'CVE-2026-148707','eb0a5f24b7':'CVE-2026-148708','6e0000e908':'CVE-2026-148709','77939f9fec':'CVE-2026-148710'}
for i,c in ids.items():
    r(i,ok,rec(c),D[c])
r('07fb427032',ok,FE,'the exploit chains could allow remote code execution, privilege escalation, administrator account creation, credential disclosure, configuration changes')
r('595d11d843',ok,HF2,'Build Number: 2026.4.1.26')
r('006e199a69',ok,BC,'The 4EverAble2Shell exploit allows unauthenticated attackers to execute commands as root on vulnerable N-central servers. However, the researcher says exploitation requires the platform\'s Legacy API')
r('747a23b6d8',ok,HB,'They sit in the United States (9), South Africa (4), Canada (4), the United Kingdom, Germany, France and Sweden (1 each).')
r('89e2d24ee6',ok,HF3,'We have removed the configuration option for legacy APIs, and legacy APIs are now permanently blocked.')
r('b1dd512988',ok,BLOG,'Importantly, this release addresses the remaining security issues identified in the November 9 vulnerability disclosures')
r('8fd78c8b6a',ok,HU,'Additionally, N-able confirmed that Agent2Shell exploitation (like 4EverAble2Shell) requires the non-default Legacy API to be enabled.')
r('bff79fb41e',ok,HF3,'Agents and Probes that are not upgraded are susceptible to impersonation.')
r('9736a17c62',ok,REL,'Upgrade your Agents and Probes to version 2026.4.2.8.')
r('03d2d26760',ok,FE,'a compromised N-central server can give attackers a path to downstream systems')
r('295ddf2821',ok,HU,'Review login and authentication activity from November 8 onward for unexpected or unauthorized access.')
r('a0e18600df',ok,HB,'It works from `/tmp/.xvd`, or `/var/tmp/.xvd` if `/tmp` is unusable, and remounts it exec when running as root.')
r('c7063bb743',ok,HU,'Note: PowerShell is very commonly seen as a child process of N-able, it\'s the command that is running that is of interest in this case.')
r('91c7e5e80b',ok,REL,'Both hosted and on-premises customers must upgrade their Agents and Probes to apply the security updates in this release')
r('becead7e89',ok,HB,'19 of the 21 report build `2026.')
r('cecd1ac454',ok,FE,'Where unauthorized activity is identified, rotate credentials associated with N-central administration, service accounts, and integrations.')
r('67b4e46968',ok,None,'')
r('dd957d82f8',ok,HF2,'On-premises customers must upgrade their own servers and must also upgrade their Agents and Probes.')
r('0d990f0898',ok,HF2,'Take Control continues to work as expected.')
r('dc7d379829',ok,AXIS,'This affects all Apache Axis 1.x versions through 1.4.')
r('ebfbf08666',ok,BC,'The attack combines an Apache Axis vulnerability, tracked as CVE-2026-90436, with a separate N-central privilege escalation weakness to gain root-level access.')
r('b120f3daef',ok,HB,'The operator\'s mining pool account lists 21 `nc_` rigs, all active.')
r('4727f68991',ok,PREV,'Previdian sensors observed exploitation attempts targeting VULN-2026-0009.')
r('ec4670f0bb',ok,BC,'Cybersecurity company [Huntback](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers) also reports that attackers have already successfully compromised at least 21')
r('d62eb45d6e','F3',AXIS,'As Axis 1 has been EOL we recommend you migrate to a different SOAP engine, such as Apache Axis 2/Java.')
r('260f9345f6',ok,HF3,'This hotfix builds on the existing N-central 2026.4 Hotfix 2 release and includes everything delivered in it.')
r('bddf0915d1',ok,rec('CVE-2026-129286'),'An attacker able to supply or modify the update metadata received by the server can write files outside the download directory and execute code')
r('f089b1925d',ok,HF3,'All customers, hosted and on-premise, must upgrade all of their Agents and Probes to the latest version.')
r('788a1b166d',ok,HU,'N-able states that legacy APIs are now pe')
r('ee5d6adead',ok,HF3,'MMS3 appliance authentication bypass via predictable passcode')
r('8651aad033',ok,R7,'November 25, 2026:** Rapid7 requests clarity on whether')
r('6f49bfbeb2',ok,E3,'HF5 does not check permissions on the outbound mail relay (SMTP authentication) and disk diagnostics administration pages, or permissions and ownership when returning automation policy information.')
r('75c198b328',ok,R7,'All versions of N-central prior to 2026.4.1.57 are vulnerable.')
r('31eae1e065',ok,R7,'N-able confirms that CVE-2026-129271 and CVE-2026-125958 are two distinct vulnerabilities with two distinct root causes.')
r('0c532c1f10','F3',REL,'Available December 17th, 2026 for On-Premise customers.')
r('c6fd2d6a5c',ok,BLOG,'this release addresses the remaining security issues identified in the November 9 vulnerability disclosures, which were made outside established responsible disclosure practices.')
r('483b2286b7',ok,REL,'A vulnerability in N-central that could allow an authenticated attacker to remotely execute commands')
r('9fb77e498d',ok,HF2,'You must still upgrade your Agents and Probes.')
r('9ea336d08b',ok,BC,'In its advisory, N-able said it had seen no signs of compromise using the new flaws, although security researchers have since reported successful exploitation')
r('87d617511c',ok,HF2,'To maintain uninterrupted Agent-to-Probe communication, upgrade Agents first, followed by Probes.')
r('4d7c46582b',ok,HF3,'Stronger protection against Agent impersonation')
r('f33f714d6a',ok,H5,'N-able has not yet published a definitive indicator-of-compromise procedure for the new claims.')
r('2242dcf200','F3',REL,'Available December 17th, 2026 for On-Premise customers.')
want=[c for c in led['claims']] if isinstance(led.get('claims'),list) else []
json.dump(rows,open(R+'rows.TE.nc33.json','w'))
print(len(rows))
