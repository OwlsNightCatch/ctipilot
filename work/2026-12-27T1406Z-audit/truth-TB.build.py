import yaml, glob, re
CISA='https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a'
UB='https://ubuntu.com/security/CVE-2026-99362'
ADOBE='https://helpx.adobe.com/security/products/magento/apsb26-92.html'
WIZ='https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201'
E=[]
def lead(f,o,p): return {'finding':f,'outcome':o,'passage':p}

E.append({'entry':'2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable','verdict':'imprecision',
'defect':("(1) F3, summary (e739b05bdd): 'Initial access is exploitation of the known FortiOS and FortiProxy authentication-bypass flaws CVE-2024-55591 and CVE-2025-24472 ...' states it as the only route. The advisory says 'primarily through the exploitation of known vulnerabilities' and adds that KNPA saw credential-exposure and SSH access-control weaknesses in VPN gateways, and default credentials on an SSL-VPN appliance. Fix: 'Initial access is primarily exploitation of ...; the South Korean police also saw weak VPN credentials, SSH access control and default credentials abused'. "
"(2) F14, body (7fd09bea14): 'file-integrity monitoring ... is the only control that sees the OTP backdoor at all; it produces no failed logins, no impossible travel and no anomalous token' is not in the advisory, and the entry's own Triage line names another discriminator (the same one-time-password value across sessions or users). Fix: drop 'the only control that sees ... at all' and the negatives, e.g. 'file-integrity monitoring ... catches the modified files'."),
'ground_truth':"CISA AA26-222A: initial access 'primarily' through known vulnerabilities; KNPA additionally observed credential-exposure and SSH access-control weaknesses and default credentials; the advisory states no exclusive detection control.",
'ground_truth_url':CISA,
'passage':"primarily through the exploitation of known vulnerabilities in internet-facing devices",
'leads_6a':[
 lead("step 6a fix: 'The Windows encryptor enumerates drives'",'held',"Gunra’s Windows encryptor relies on native operating system (OS) application programming interfaces (APIs) to drive both execution and targeted encryption activity."),
 lead("step 6a unread claim, body [495fe1ad1c]",'held',"To avoid dedicating encryption resources to non-critical files, the binary includes filtering logic to exclude common system directories")]})

E.append({'entry':'2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover','verdict':'clean','defect':'',
'note':"All three 6a fixes and the three unread claims held. Pre-existing F11 advisory only: the 2026-12-13 correction section narrates the edit ('The analysis no longer says ...').",
'ground_truth':"Adobe's bulletin (last updated 2026-08-18) says it is not aware of exploits; CISA KEV lists CVE-2026-71362 since 2026-09-24.",
'ground_truth_url':ADOBE,
'passage':"Adobe is not aware of any exploits in the wild for any of the issues addressed in these updates.",
'leads_6a':[
 lead("step 6a fix: body clause 'Adobe's bulletin, as read on 2026-12-20, still says'",'held',"Adobe is not aware of any exploits in the wild for any of the issues addressed in these updates."),
 lead("step 6a fix: second body clause anchored the same way",'held',"Last updated on Aug 18, 2026"),
 lead("step 6a fix: record summary anchored the same way",'held',"Adobe is not aware of any exploits in the wild for any of the issues addressed in these updates."),
 lead("step 6a unread claim, body [96253838e5]",'held',"Adobe is not aware of any exploits in the wild for any of the issues addressed in these updates."),
 lead("step 6a unread claim, section 2026-12-20T15:34:08Z [2ff3bf658d]",'held','"dateAdded": "2026-09-24",'),
 lead("step 6a unread claim, record 2026-12-20T15:34:08Z [4381ed0243]",'held',"lets attackers switch a customer session to another customer account")]})

E.append({'entry':'2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass','verdict':'imprecision',
'defect':("Vulnerability facts, CVSS 9.8, KEV date and priority hold; the provenance and two clauses do not. "
"(1) F4, sourcing_note (2dfbc6cc2b): 'The vulnerability disclosure itself is corroborated by independent parties (JFrog's own advisory, GitHub Advisory Database, IONIX Threat Center)'. The GHSA page is published from NVD (JFrog's CNA record) and IONIX restates JFrog and NVD, so there is one origin, the vendor. Fix: 'JFrog's own advisory is the origin of the disclosure; GitHub and IONIX restate it.' "
"(2) F3, section 2026-09-02 (8eee3860c6): 'watchTowr's own telemetry independently caught the same activity'. NCSC-CH post 12902, the other side of 'independently', rests on watchTowr's own X post; the entry's sourcing_note says the confirmation traces to a single origin. Fix: drop 'independently' and say NCSC-CH's status cites watchTowr. "
"(3) F5 x2, section 2026-09-15 (6f6763449a, 6856d38cbf): the post-exploitation list and the sentence on NCSC-CH's 2026-09-14 update carry no citation in their paragraph (content correct per Wiz and NCSC-CH). "
"F11 advisory, pre-existing: 'this entry's priority moves to critical', 'this entry previously said the vendor had withheld' (section and record), 'Defender takeaway (updated)' / '(updated again)', 'see the update of 2026-09-15'. "
"(low confidence) tag 'rce' although the JFrog CTO quoted by SecurityWeek calls it improper authentication rather than RCE."),
'ground_truth':"GHSA-c5pf-6p5j-gj87 is published by NVD (CNA record from JFrog); NCSC-CH's 'Actively Exploited' status cites watchTowr's post.",
'ground_truth_url':'https://github.com/advisories/GHSA-c5pf-6p5j-gj87',
'passage':"Published by the [National Vulnerability Database](https://nvd.nist.gov/vuln/detail/CVE-2026-82329)",
'leads_6a':[
 lead("step 6a fix: body clause narrowed to plugins 'dropped on compromised instances'",'held',"Any instance found with these plugins therefore needs its token certificate reset, not merely an upgrade."),
 lead("step 6a fix: 2026-12-20 section, same narrowing",'held',"Critically, a plugin dropped through CVE-2026-42018 / CVE-2026-42016 or CVE-2026-82329 survives patching"),
 lead("step 6a fix: record summary, same narrowing",'held',"Critically, a plugin dropped through CVE-2026-42018 / CVE-2026-42016 or CVE-2026-82329 survives patching"),
 lead("step 6a unread claim, body [deed99a6ea]",'held',"Any instance found with these plugins therefore needs its token certificate reset, not merely an upgrade."),
 lead("step 6a unread claim, body [65e2c7250d]",'held',"There do not appear to be any other reports of active exploitation at the time of writing."),
 lead("step 6a unread claim, body [37e506724d]",'held',"The best known remediation is to upgrade to the patched version above."),
 lead("step 6a unread claim, section 2026-12-20T15:32:55Z [15f9e707b5]",'held',"An attacker holding `private.key` can therefore forge valid tokens for any user and any scope, indefinitely"),
 lead("step 6a unread claim, record 2026-12-20T15:32:55Z [acd277d243]",'held',"Critically, a plugin dropped through CVE-2026-42018 / CVE-2026-42016 or CVE-2026-82329 survives patching")]})

E.append({'entry':'2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root','verdict':'clean','defect':'',
'note':("Open question answered: Ubuntu's page read fresh ('Last updated 27 December 2026') shows fixes for all generic kernels 16.04 to 26.10, the 20.04 and 22.04 HWE builds and 22.04 linux-gke and linux-azure-fde; linux-aws, linux-kvm and linux-lowlatency on 22.04, linux-aws-5.15 on 20.04 and linux-azure-nvidia on 24.04 are still vulnerable. "
"One move since the 2026-12-25 section: linux-gcp-5.15 on 20.04, listed there as still vulnerable, now reads fixed in 5.15.0-1128.138~20.04.1. The section is dated to the 12-25 revision, so this is an update candidate, not an error. "
"12 claims on earlier page states and 3 lore.kernel.org claims (bot wall) are unreadable."),
'ground_truth':"Ubuntu CVE page as of 2026-12-27: linux-gcp-5.15 on 20.04 is fixed.",
'ground_truth_url':UB,
'passage':"20.04 LTS focal | Fixed in 5.15.0-1128.138\\~20.04.1 (Fix available with Ubuntu Pro)",
'leads_6a':[lead("step 6a unread claim, section 2026-12-25T04:50:11Z [3ee17312e2]",'held',"16.04 LTS xenial | Fixed in 4.4.0-300.334 (Fix available with Ubuntu Pro via Legacy Support add-on)")]})

E.append({'entry':'2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve','verdict':'imprecision',
'defect':("Missing fixed build (decision-relevant): Acronis's HF6 notice UPD-2612-c862-3fbe (2026-12-18) gives cPanel & WHM build 1.9.3.1040 (SEC-12777 CVE-2026-152080 high 8.8, SEC-12799 CVE-2026-155513 high 8.8, SEC-12800 low; no signs of active exploitation). actions[0], summary and Exposure stop at 1.9.3.1039, while Plesk users are told to move to the newer 1.8.13.666; the section names HF6's two high local issues and one low without the cPanel build. Fix: tell cPanel & WHM administrators to go to 1.9.3.1040 and state it in the section."),
'ground_truth':"Acronis advisory UPD-2612-c862-3fbe lists 1.9.3.1040 for Acronis Backup plugin for cPanel & WHM.",
'ground_truth_url':'https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe',
'passage':"Acronis Backup plugin for cPanel & WHM 1.9.3.1040"})

E.append({'entry':'2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net','verdict':'imprecision',
'defect':("(1) F1 (e5a09e302c): the cited https://www.scambs.gov.uk/update-on-cyber-security-incident-affecting-council-services answers HTTP 404 on 2026-12-27, so the 'global Microsoft cyber-security incident' and 17 December 'no personal data was breached' wording cannot be re-read. The council's 14 December news article (URL below) says 'national', not 'global'. Fix: re-cite to it and narrow the wording. "
"(2) (low confidence) immediate_action lists fixed builds 4.8.4813.0, 4.8.9366.0 and 4.8.10011.0 and omits 4.7.4152.0, the fix for .NET 4.6.2 to 4.7.2 on Windows Server 2016/2019 (MSRC Security Updates table): a team on those versions cannot confirm its patch from the list. "
"(3) (low confidence) the Mitel sentence (b97c7f69ba) names only MiVoice Connect as affected; the same advisory also marks CMG, InAttend, Virtual Reception, OpenScape SESAP, MiContact Center Business/Enterprise and Mitel CX affected. "
"F11 advisory: 'This supersedes Previdian's page as read on 2026-12-12' (7b7696d1c9) is narration. "
"ASEC refuses the direct transport (HTTP 403): its two lead passages below were read through WebFetch and are not in the body cache. "
"Unreadable: both ne.ch releases (connection reset; ICTjournal corroborates the first, latele.ch the second shutdown), the South Cambs half of 'neither page names the flaw', and Previdian's 12 December state (now 83 attempts, 16 IPs, in KEV)."),
'ground_truth':"South Cambridgeshire council news, 2026-12-14: a 'national' Microsoft cyber-security incident, no data breached. MSRC: 4.7.4152.0 is a fixed build.",
'ground_truth_url':'https://www.scambs.gov.uk/news/councils-confirm-no-data-has-been-breached-following-national-microsoft-cyber-security-incident',
'passage':"Three councils have confirmed that no data has been breached following a national Microsoft cyber-security incident.",
'leads_6a':[
 lead("step 6a fix: 3,722 count dated 2026-12-15, 'nearly a third' share scoped to 2026-12-11",'held',"we have seen at least 3,722 servers"),
 lead("step 6a fix: ASEC wording 'a default.aspx page Windows installs by default in its component store (WinSxS)' (ASEC names the WinSxS path; 'component store' is the standard name of WinSxS)",'held',"It is installed by default on standard Windows systems"),
 lead("step 6a unread claim, section 2026-12-20T15:28:34Z [4783347114]",'held',"The problem is that `savedQuery` is not reset at the same time.")]})

E.append({'entry':'2026-12-12/czech-interior-ministry-shuts-down-its-network-after','verdict':'clean','defect':'',
'note':"Unread claim held. Open question answered: the Detection line matches Lupa's direct quote (account with a password created in 2014, last active August 2025, reactivated only during the attack). The 12-15 section keeps CTK's 'address of the account dates from 2014', which is faithful to its own cited page.",
'ground_truth':"Lupa quotes the ministry on an account whose password was created in 2014.",
'ground_truth_url':'https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/',
'passage':"Využit byl účet, který měl heslo vytvořené v roce 2014",
'leads_6a':[lead("step 6a unread claim, body [d30b77c6e5]",'held',"Vyšetřování podle něj zatím nenašlo stopy využití AI agentů.")]})

E.append({'entry':'2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912','verdict':'clean','defect':'',
'note':"The PoC repository answers HTTP 404, so 6 claims on it are unreadable; the entry already discloses the removal. Version bounds, fix 4.4.6.4, CVSS 4.0 10.0 and non-KEV status hold. F11 advisory: the 2026-12-20 correction record summary says 'the entry'.",
'ground_truth':"NCSC-IE advisory: 4.4.6.4 fixes the issue; EUVD: CVSS 4.0 10.0, up to 4.4.6.3.",
'ground_truth_url':'https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf',
'passage':"Upgrading to version 4.4.6.4 addresses this issue."})

E.append({'entry':'2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access','verdict':'factual-error',
'defect':("F4, Defender takeaway (5e8b5e014f): 'Drupal 11.3.x and below, which receive no security coverage, have no fixed release in the advisory.' This is false for 10.6.x: the same advisory ships 10.6.24, as the entry's own headline, summary, actions and cves[] say. The advisory's 'Drupal 11.3.x and below' sentence stands under its Drupal 11 heading. Fix: 'Drupal 11.0 to 11.3 get no fix of their own (move to 11.4.15), Drupal 8 and 9 get none, and Drupal 10 gets 10.6.24.'"),
'ground_truth':("Under 'Drupal 11': 'Drupal 11.3.x and below are end-of-life and do not receive security coverage.' Under 'Drupal 10': 'we are providing Drupal 10.6.24 which fixes this issue for Drupal 10.' Then 'Drupal 8 and Drupal 9 have both reached end-of-life.' drupal.org's advisory page is bot-walled; the same text is in the cached feed https://www.drupal.org/security/rss.xml."),
'ground_truth_url':'https://www.drupal.org/sa-core-2026-020',
'passage':"Drupal 11.3.x and below are end-of-life and do not receive security coverage.",
'leads_6a':[lead("step 6a unread claim, body [5e8b5e014f]",'new-defect',"Drupal 11.3.x and below are end-of-life and do not receive security coverage.")]})

E.append({'entry':'2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited','verdict':'clean','defect':'',
'note':"Open question answered: the exploitation statement matches Quantum's bulletin word for word (exploited during a confirmed security incident involving a customer running 10.8.0; observed against a single customer environment) and CISA lists it in KEV since 2026-12-23. Inclusion is defensible and notable is the right priority: a vendor-confirmed exploited flaw with no named deployment here does not clear high.",
'ground_truth':"Quantum bulletin: exploited in a confirmed incident, fixed in CatDV Server 10.8.1.",
'ground_truth_url':'https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability',
'passage':"The vulnerabilities identified in the attack sequence have been addressed in CatDV Server 10.8.1.",
'leads_6a':[lead("step 6a unread claim, section 2026-12-24T04:46:04Z [d6c52ebd15]",'held',"The vulnerabilities identified in the attack sequence have been addressed in CatDV Server 10.8.1.")]})

E.append({'entry':'2026-12-23/dicker-data-temporary-access-passes-delegated-admin','verdict':'clean','defect':'',
'ground_truth':"Dicker Data's statement: delegated administrative access used to create accounts, assign admin roles and reset passwords after MFA was bypassed with Temporary Access Passes.",
'ground_truth_url':'https://www.dickerdata.com.au/blog/cyber-security-incident-update',
'passage':"They then used our delegated administrative access to create user accounts, assign administrator privileges and reset user passwords"})

E.append({'entry':'2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code','verdict':'clean','defect':'',
'note':"W3C refuses the direct transport (HTTP 403), so its two pages were read through WebFetch and are not in the body cache; the passage here is the validator project's advisory.",
'ground_truth':"Validator project advisory: unauthenticated command execution, no known CVE, patched in 26.12.22.",
'ground_truth_url':'https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr',
'passage':"an unauthenticated request can run arbitrary commands on the server, as the user the checker runs as."})

E.append({'entry':'2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest','verdict':'clean','defect':'',
'note':"Both unread claims held; Red Hat, Debian and Ubuntu read fresh are unchanged (Ubuntu 'Needs evaluation', RHEL 6, 7 and 8.4 not affected, not in KEV).",
'ground_truth':"Red Hat's CVE page: code execution in the QEMU host process has been demonstrated.",
'ground_truth_url':'https://access.redhat.com/security/cve/CVE-2026-137688',
'passage':"exploitation resulting in code execution in the QEMU host process has been demonstrated",
'leads_6a':[
 lead("step 6a unread claim, body [9f02aa03e0]",'held',"Root in a KVM guest with a virtio-net NIC on vhost-net (the libvirt and Proxmox VE default)"),
 lead("step 6a unread claim, body [adf450c175]",'held',"exploitation resulting in code execution in the QEMU host process has been demonstrated")]})

E.append({'entry':'2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw','verdict':'imprecision',
'defect':("Step 5b lead (quote-literal): the page was revised (now 'Stand: 26.12.2026 08:45 Uhr') and reads 'kurzzeitig' where the evidence `original` has 'kurzfristig', which was correct at the 24.12 revision. A page edited since publication, not a fabricated quote. Fix: update `original` to the present sentence. The revision also adds an access window (detected 22.12.2026 06:02, ended 06:52): a possible update."),
'ground_truth':"CleverReach notice as revised 2026-12-26.",
'ground_truth_url':'https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall',
'passage':"Unbefugte Dritte haben eine bis dahin unbekannte Sicherheitslücke ausgenutzt und sich so kurzzeitig Zugriff auf einen Teil unserer Systeme verschafft."})

yaml.safe_dump({'entries':E},open('truth-TB.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)

bodies={p:open(p,errors='replace').read() for p in glob.glob('quote-bodies/*')}
norm=lambda s:re.sub(r'\s+',' ',s)
nb={p:norm(t) for p,t in bodies.items()}
def find(q):
    hits=[p for p,t in bodies.items() if q in t]
    if hits: return 'lit',hits[0]
    hits=[p for p,t in nb.items() if norm(q) in t]
    return ('ws',hits[0]) if hits else ('MISSING',None)
for e in E:
    for tag,p in [('main',e['passage'])]+[('lead',l['passage']) for l in e.get('leads_6a',[])]:
        k,f=find(p)
        if k!='lit': print(k,e['entry'][:30],tag,p[:90])
print(len(E),'entries written')
