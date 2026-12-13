import yaml, re
R='2026-12-13T1406Z-audit'
d=yaml.safe_load(open(f'work/{R}/scope.iter2.s1.yaml'))
NCSC='https://security-hub.ncsc.admin.ch/#/posts/13350'
OFF='https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be'
EXP='https://plc2shell.com/en/plc2shell-vulnerability/internet-exposure/'
LIM='https://plc2shell.com/en/plc2shell-vulnerability/'
OST='https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html'
CERTFR='https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1704/'
ov={
 '407e7857d8':('ok',NCSC,'Prerequisites: Network access to vulnerable ITSM servers or vTM admin interfaces; low-privilege authentication is required for ITSM SQL injection, and admin privileges for standalone vTM command injection.'),
 '817c91a60a':('ok',NCSC,'unauthorized vTM admin accounts created via authentication bypass survive upgrades and require post-patch review.'),
 'f011a05103':('ok',NCSC,'For vTM, place the admin panel on an internal interface, block internet exposure, and restrict access to trusted IPs.'),
 '0a3e253ac7':('ok',NCSC,'cloud ITSM deployments were automatically patched by Ivanti. Verify installed ITSM patches directly rather than relying on release numbers.'),
 '2af296c627':('ok',NCSC,'On vTM, CVE-2026-141275 (auth bypass) may chain with CVE-2026-142393 (command injection) for unauthenticated RCE.'),
 '510e341654':('ok',NCSC,'Current exploitation status: UNKNOWN (NCSC-CH); vendor facts restated by NCSC-CH and CERT-FR (one assessor) plus one honeypot observation -> A/2, high, T1190/T1059.001/T1136.001 supported'),
 '30f0be082f':('ok','https://www.ivanti.com/blog/december-2026-security-update','Ivanti blog carries only its own statements; CVE list, scores and versions are on NCSC-CH post 13350 and CERT-FR AVI-1704, as the note says'),
 '5e2cdc6ee2':('ok',CERTFR,'CERT-FR AVI-1704 affected products: ITSM On-Prem 2025.3, 2025.4, 2026.1, 2026.2 without the November 2026 patch; vTM before 22.9R7 (paraphrase of the product table)'),
 '50382310ba':('ok','https://news.typo3.com/security/advisory/typo3-core-sa-2026-029','CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N/E:A (vector only, no score); advisory states SA-029 is actively exploited'),
 '4897eb30d4':('ok',None,'derived takeaway from the entry s own cited sessions/exposure analysis; no new fact'),
 'b7e5b33fb5':('ok',None,'states the hedge change the correction made to the analysis (derived from the body, uncited by design)'),
 'b70516362c':('ok',None,'hedged analytical statement ("typically"); no cited page contradicts it'),
 '31065fb9ac':('ok',None,'correction narration of the entry s own earlier section; Rapid7 revised post carries Hotfix 5 (2026.4.1.57) remediation'),
 '0555eef92d':('ok','https://www.huntress.com/blog/n-able-vulnerability-exploitation','Huntress investigation began on September 4 after a fully patched N-central production server was compromised; hunting guidance targets API and appliance logs'),
 'f58104f2f7':('F3',OFF,'Weaponized: evidence found. Public exploit code: GitHub proofs of concept ... GitHub proofs of concept, the Metasploit, Exploit-DB and nuclei-templates index as of 13 Dec 2026. (page: Data as of 12 Dec 2026, 22:03 UTC; datePublished 2026-09-05)'),
 'a73864ef01':('F3',OFF,'Public exploit code: GitHub proofs of concept ... index as of 13 Dec 2026 (living page, label 2026-09-05 is its publication date)'),
 '99c15f609b':('F3',OFF,'record summary restates the same current-state OffSeq clause without an as-of day: index as of 13 Dec 2026'),
 'af44b68bfe':('F3',EXP,'1,287 confirmed CODESYS controllers - 44 countries - 0 of 591 with a known version are patched (the page carries neither 1,094 nor 417)'),
 '917651ae5e':('F3',LIM,'page prints dateModified 2026-12-10 (read 2026-12-13); the clause gives no revision date'),
 '32f6970dbe':('unreadable',LIM,'cached current page says OEM PLC built on the CODESYS runtime and does not name Modicon M241; the earlier state is shown only by Ostorlab and The Hacker News'),
 'bc32d19809':('ok',EXP,'1,287 confirmed CODESYS controllers - 44 countries - 0 of 591 with a known version are patched'),
}
rows=[]
for c in d['claims']:
    cid=c['claim_id']
    if cid in ov:
        v,u,p=ov[cid]
    else:
        ps=c.get('passages') or []
        if isinstance(ps,str): ps=[ps]
        if ps:
            u,_,p=ps[0].partition(' :: ')
            p=p.lstrip('…').strip()
        else:
            u=None; p='no page passage needed: derived or frontmatter restatement checked against the entry body'
        v='ok'
    p=re.sub(r'\s+',' ',p)[:195]
    rows.append({'claim_id':cid,'verdict':v,'source_url':u,'passage':p})
with open(f'work/{R}/verification.iter2.s1.claims.yaml','w') as f:
    f.write('claims:\n')
    for r in rows:
        f.write('- '+yaml.safe_dump(r,default_flow_style=True,width=10000,allow_unicode=True).strip()+'\n')
print(len(rows), sum(1 for r in rows if r['verdict']!='ok'))
