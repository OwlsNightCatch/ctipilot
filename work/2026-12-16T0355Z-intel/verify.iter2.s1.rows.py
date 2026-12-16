import re, sys, yaml, json
R='/home/user/ctipilot/work/2026-12-16T0355Z-intel/'
QB=R+'quote-bodies/'
B={
 'hive': QB+'d8a9d068904bca15.extract.txt',
 'readme': QB+'39972965937bd7aa.html.txt',
 'b39626': R+'verify.iter2.s1.39626.fresh.txt',
 'b39495': QB+'fa1077d5600ada62.extract.txt',
 'kev': QB+'33ec5703b8636869.extract.txt',
 'rn9030': QB+'7eadc0920e53118c.extract.txt',
 'rn912': QB+'215f921747984ae1.extract.txt',
 'rn80': QB+'49e39bd8d894a3e4.extract.txt',
 'hpe': QB+'dbbb1aec53e6653b.extract.txt',
 'b39639': R+'verify.iter2.s1.39639.fresh.txt',
 'kb': QB+'e11efdb2eca3702b.extract.txt',
}
URL={
 'hive':'https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903',
 'readme':'https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md',
 'b39626':'https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626',
 'b39495':'https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495',
 'kev':'https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json',
 'rn9030':'https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html',
 'rn912':'https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html',
 'rn80':'https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html',
 'hpe':'https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt',
 'b39639':'https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639',
 'kb':'https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html',
}
def norm(s):
    s=s.replace('\\_','_').replace('\\u2019',"'")
    s=re.sub(r'\[([^\]]*)\]\((https?://[^)]*)\)',r'\1',s)
    s=s.replace('\\','')
    return re.sub(r'\s+',' ',s)
TXT={k:norm(open(v,encoding='utf-8',errors='replace').read()) for k,v in B.items()}
# (claim_id, verdict, srckey, passage)  passage '' = no check
rows=[
('f57aacac56','ok','hive','CVE-2026-123903 is a critical (CVSS 9.8) authentication bypass in the VMware Directory Service (vmdir)'),
('31a45acc19','F3','b39626','A malicious actor with network access to ESX may execute code on the host.'),
('009041a454','F4','readme','The VMSA will always be the source of truth for which products and versions are affected and the proper patches to keep your organization secure. This document is a supplement to the advisory'),
('e2fd0a8fce','ok','hive','An unattributed, AI-assisted threat actor weaponized CVE-2026-123903, a critical authentication bypass in the VMware Directory Service (vmdir) of vCenter'),
('6db36e7b51','ok','hive','Block external access to vCenter LDAP (TCP 389/636), the vmdir RPC ports (2012, 2014, 2020), VAMI (5480), SSH (22) and the web interface (443).'),
('bcdeb193ed','ok','hive','Upgrade to vCenter 8.0 U3m, 9.0.2.0300 or 9.1.2 (VCF 5.x: 5.2.5) as an emergency change, since Broadcom lists no workaround.'),
('e003938767','ok','hive','Review every member of the Administrators, SystemConfiguration.Administrators, LicenseService.Administrators and BashShellAdministrators groups.'),
('cfe564c022','ok','readme','An attacker with network access to ESX may exploit them to execute code on the host.'),
('a5cf0dc14a','ok','b39626','Contact Broadcom Support if you have extended support contract.'),
('c0ee6b1068','ok','readme','On November 24, 2026, Broadcom released a critical VMware Security Advisory (VMSA), VMSA-2026-0011'),
('01b183405e','F3','readme','CVE-2026-123903 is a new and distinct issue.'),
('5ba31fd1ad','ok','readme','CVE-2026-123912 has two scores: 9.3 for Workstation and Fusion, and 8.5 for ESX, where exploitation is contained within the VMX sandbox.'),
('1878dfed5b','ok','readme','For vCenter 9.0.x, compare your version with the fixed version in the VMSA.'),
('ffdd86c7db','ok','b39495','Response matrix paraphrase: vCenter 9.1.x.x fixed 9.1.1.0200 and vCenter 9.0.x.x fixed 9.0.2.0200 for CVE-2026-123890'),
('b168229fda','unreadable','kb','KB463535 body unreadable: extract returns a Loading shell, cached jina copy is a sign-in page. README supports the second half: only resolves a small portion of the issues in this VMSA'),
('59230e3e6e','ok','kev','"dateAdded": "2026-12-15", "shortDescription": "Broadcom VMware vCenter Server contains an improper authentication vulnerability in VMware Directory Service (vmdir).'),
('e8f3220207','ok','hive','Using a public proof-of-concept, the actor gained unauthenticated administrator rights over the vCenter Single Sign-On directory of an internet-facing, unpatched vCenter appliance in under a second.'),
('f4ae218d43','ok','hive','Alert on failed SASL SRP binds (error 49) for privileged identities that are followed by directory writes, group changes or large subtree searches'),
('702d32a666','ok','hive','If vCenter was exposed before patching, assume the SAML token-signing key was stolen.'),
('315bb8091e','unreadable','kb','KB463535 unreadable this pass: extract returns a Loading shell and the cached jina copy is a sign-in page; no other cached page carries the TCP 9080 rule'),
('29fb62e1b9','ok','readme','These issues qualify under ITIL methodologies as an emergency change, requiring prompt action from your organization.'),
('fdf7f7f7e2','ok','kev','"vulnerabilityName": "Broadcom VMware vCenter Server Improper Authentication Vulnerability", "dateAdded": "2026-12-15"'),
('0a016a70e1','ok','hive','Five days later, the actor targeted an unpatched, internet-facing vCenter Server 8.0.0 appliance in the Asia-Pacific region.'),
('32d2d9bdb2','ok','hive','never clears the claimed identity from the connection, so every later LDAP request on that same TCP session runs with full administrator rights, no password or key needed'),
('c2bd184909','ok','hive','Within 69 seconds of first exploitation, the actor dumped the entire SSO directory over the same LDAP session, pulling more than 1,500 entries.'),
('f953220485','ok','hive','No passwords were recovered, but the stolen verifiers remain open to future cracking.'),
('1284184fea','ok','hive','Replace the STS signing certificate and private key so forged Golden SAML tokens stop working'),
('4a04f8dba5','ok','rn9030','This release resolves CVE-2026-123903, CVE-2026-123904, CVE-2026-123905, CVE-2026-123906, CVE-2026-123907, CVE-2026-123908, and CVE-2026-123909.'),
('6857c6290f','ok','rn912','This release resolves CVE-2026-123906, CVE-2026-123907, CVE-2026-123908, and CVE-2026-123909.'),
('ea9d945c92','ok','rn80','This release resolves CVE-2026-123890.'),
('81adb222cb','ok','kev','bypass authentication and perform unauthorized privileged directory operations, potentially allowing administrator account creation and access to sensitive vCenter SSO information.'),
('76d9eadc40','ok','hive','as patching does not remove planted accounts'),
('b2f6360051','ok','hpe','ALE 5.2.1 and above (ETA: TBD)'),
('5a3b1c6f3c','ok','hpe','6.12.x and 6.11.x are not impacted'),
('577853f63b','ok','b39639','2026-12-15: Fixed versions released for VMware Tanzu Greenplum Operator for VMware Tanzu Platform (11.0.2) and VMware Tanzu Greenplum Ingestion Operator for VMware Tanzu Platform (11.0.2).'),
('6913adb5ea','ok','hpe','Revision 2 / 2026-Dec-15 / Updated Resolution section as software releases'),
('1063b63d07','ok','hpe','NetEdit 2.20.0 and above'),
('bac14c9c5d','ok','b39639','VMware Tanzu Greenplum Operator for VMware Tanzu Platform | Before 11.0.2 (OpenJDK 17.0.21.0.2 and 21.0.13.0.3 in 11.0.1) | 11.0.2'),
]
bad=0
for cid,v,k,p in rows:
    if v in('unreadable',) or p.startswith('Response matrix paraphrase'): continue
    if norm(p) not in TXT[k]:
        bad+=1; print('NOT FOUND',cid,k,p[:90])
    if len(p)>200: print('LONG',cid,len(p))
print('rows',len(rows),'bad',bad)
json.dump([[c,v,URL[k],p] for c,v,k,p in rows],open(R+'verify.iter2.s1.rows.json','w'))
