import yaml
def E(entry, verdict='clean', defect='', ground_truth='', url='', passage='', **extra):
    d=dict(entry=entry, verdict=verdict, defect=defect, ground_truth=ground_truth, ground_truth_url=url, passage=passage)
    d.update(extra); return d
def L(finding, outcome, passage): return dict(finding=finding, outcome=outcome, passage=passage)
def F(code, claim_id, defect, url, passage): return dict(code=code, claim_id=claim_id, defect=defect, ground_truth_url=url, passage=passage)

MS='https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/'
MYS='https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/'
LM='https://plc2shell.com/en/plc2shell-vulnerability/'
FI='https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html'
FB='https://www.radiofrance.fr/francebleu/podcasts/l-invite-ici-mayenne/blocage-des-outils-informatiques-des-professeurs-devraient-manquer-a-l-appel-dans-certaines-classes-selon-le-snes-fsu-6927930'
ANSSI_PDF='https://cyber.gouv.fr/documents/821/20260923_NP_TLPCLEAR_ANSSI_Rapport_incident_DGFIP.pdf'
PS='https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/'
MN='https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864'

rows=[]
rows.append(E('2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce'))
rows.append(E('2026-07-09/unk-masstraction-roundcube-edge-exploitation', leads_6a=[
  L('F5 fix: patch status in the Defender takeaway now cited (CISA KEV catalogue)','held','https://roundcube.net/news/2025/06/01/security-updates-1.6.11-and-1.5.10'),
  L('unread claim 68e32f21a5','held','https://roundcube.net/news/2025/06/01/security-updates-1.6.11-and-1.5.10'),
  L('unread claim 20e49892fe','held','email delivery can facilitate compromise of mailservers, and that Chinese operators will continue to treat them like any other edge device'),
]))

rows.append(E('2026-08-15/france-dgfip-tax-authority-credential-intrusion','imprecision',
 defect="Four items. (1) F5: the 2026-08-21 section paragraph starting 'What the ministry itself said about the data is the materially new fact' has no inline citation (claims ef81da3bd2, 5761157532, 022f46c8a6, f2250dbacb, 7838ec5a47); cite the franceinfo article. (2) F3 22f99a3377 (2026-08-31 section): 'without their assigned school days'; France Bleu says substitute teachers had not all received their assigned SCHOOL ('etablissement d'affectation') for the rentree. (3) F13 (low confidence) 5aae9db356: the 2026-09-06 record summary folds Bloctel into 'this cluster's already-tracked DGFiP/Education nationale/Bloctel thread' although the entry itself says no source ties them; the zataz page only says the prosecutor also names several other organisations. (4) F4 (low confidence) dc1a90281f: the August takeaway ('the control this cluster keeps pointing at is not authentication but egress volume accounting') is contradicted by the later CNIL notice and ANSSI report naming missing MFA. Also: the cited ANSSI actualites page is unreadable this pass (Incapsula challenge, jina pool empty); claims that rest on it are 'unreadable' and its two evidence[] quotes are unverified. A Wayback copy was refused by the auto mode check, so no archive was tried after that. The ANSSI report PDF (linked by The Hacker News) is readable and confirms the substance; its section 2.4 itself says ANSSI has no application-level supervision on the scope, so attributing missing application-log access to The Hacker News alone under-credits ANSSI (low confidence). Minor: 'Two months elapsed' is about seven weeks.",
 ground_truth="Substitute teachers had not all received their assigned school for the start of term; the ministry's data statement is carried by franceinfo.",
 url=FB, passage="les professeurs remplaçants n'ont pas tous reçu leur établissement d'affectation pour la rentrée.",
 findings=[
  F('F5','ef81da3bd2','paragraph has no inline citation (also 5761157532, 022f46c8a6, f2250dbacb, 7838ec5a47)',FI,"Ce système d'information ne contient ni données bancaires, ni mots de passe, ni données relatives aux élèves."),
  F('F3','22f99a3377',"'school days' should be 'school'",FB,"les professeurs remplaçants n'ont pas tous reçu leur établissement d'affectation pour la rentrée."),
  F('F13','5aae9db356','(low confidence) Bloctel grouped into the ZeroBytes thread',"https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/","Le parquet cite également plusieurs autres organisations parmi les victimes des attaques attribuées au groupe."),
  F('F4','dc1a90281f','(low confidence) superseded takeaway: authentication is named by CNIL',"https://www.cnil.fr/fr/mise-en-demeure-dgfip","en raison de l’absence d’authentification multifacteur"),
 ],
 leads_6a=[
  L('F3 fix: record summary names edges-only sensor placement and missing application-log access as The Hacker News account','held',"Its detection sensors sit only at the entry and exit points of the RIE and the internet"),
  L("unread claim c1f445ef53 ('not a statement on ANSSI's page')",'held',"L’ANSSI ne dispose pas de supervision applicative sur c e périmètre."),
  L('unread claim bf725b7b95','held',"Its detection sensors sit only at the entry and exit points of the RIE and the internet"),
 ]))

rows.append(E('2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce','imprecision',
 defect="F3 dbe11184b2: the sentence 'Wordfence published the technical write-up ... on 2026-08-17, seventeen days after the fix shipped, and ... NCSC relayed ...' is cited only to the NCSC post, which carries neither the Wordfence date nor the fix date. Fix: add the Wordfence/malware.news citation to the first half.",
 ground_truth="Version 1.56.2 was released on 2026-07-31; the Wordfence post is dated 2026-08-17.",
 url=MN, passage="The fully patched version of the plugin, 1.56.2, was released."))

rows.append(E('2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync','imprecision',
 defect="F5: the third body paragraph ('The only prerequisite is any published Elementor page ... The fix in 4.2.2 synchronizes ...') has no inline citation (claims a85f10da8c, 45d6da1d53, fbeffe29a3, e623ee23da). Fix: cite the Patchstack article. Low confidence sub-note: 'The fix in 4.2.2 ... additionally re-checks the extension inside process_field()' where Patchstack says 'Current versions additionally re-check', not 4.2.2.",
 ground_truth="The Patchstack article carries the paragraph's facts.",
 url=PS, passage="The only prerequisite is that the target site has at least one published Elementor page containing a Form widget with a File Upload field."))

rows.append(E('2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions','factual-error',
 defect="(1) F13 c7814e2dd9 (intro): 'what is new here is confirmation that the chain reached real production environments'. Microsoft only assesses that initial access likely occurred, 'consistent with the vulnerability chain', and lists 'Relevant public vulnerability paths'; it confirms no chain and names no production environment. It also contradicts the 2026-12-20 correction ('it does not state the chain as the confirmed entry'). Fix: drop or reword the sentence. (2) F3 41744fd45b: 'SSRF-then-RCE against a web application' drops Microsoft's hedge 'Possible SSRF-style reconnaissance'. (3) F3 7cf98a9e18: 'exposes this class of attack earlier' where the page says 'can expose attacks earlier than product-specific indicators alone'.",
 ground_truth="Initial access is an assessment, not a confirmation that the chain was used.",
 url=MS, passage="Initial access likely occurred through exploitation of the exposed LiteLLM gateway surface, consistent with the vulnerability chain",
 findings=[
  F('F13','c7814e2dd9','unhedged confirmation of the chain',MS,"Initial access likely occurred through exploitation of the exposed LiteLLM gateway surface, consistent with the vulnerability chain"),
  F('F3','41744fd45b','hedge dropped on SSRF',MS,"Possible SSRF-style reconnaissance followed several days later by code execution"),
  F('F3','7cf98a9e18',"'can' dropped",MS,"can expose attacks earlier than product-specific indicators alone"),
 ],
 leads_6a=[
  L('F5 fix: Microsoft Threat Intelligence cited on the high-confidence assessment sentence (Case 3)','held',"Exploitation could allow an unauthenticated remote attacker with network access to bypass the login mechanism, define a malicious workflow using the Process runner"),
  L('F5 fix: Microsoft citation at the end of the Case 3 paragraph','held',"A later workflow-origin event used a curl-pipe-shell pattern for follow-on collection."),
  L('unread claim f8b62e0643','held',"Exploitation could allow an unauthenticated remote attacker with network access to bypass the login mechanism, define a malicious workflow using the Process runner"),
  L('unread claim a6343fa692','held',"A later workflow-origin event used a curl-pipe-shell pattern for follow-on collection."),
 ]))

rows.append(E('2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce',
 defect="", note="Clean on everything that could be read. The cited Wordfence PSA is unreadable this pass (HTTP 202 challenge): claims 264a595e32, bff916dc50 and dbbb70d5c3 are 'unreadable'. Optional: the summary leaves out the register_argc_argv precondition.",
 leads_6a=[
  L("F11 fix: record summary 2026-12-20T15:36:31Z now ends at 'state the privileges the code runs with'",'held','No authenticated administrative action is involved.'),
  L('unread claim dbbb70d5c3 (Ressl half read; Wordfence half unreadable)','held','No authenticated administrative action is involved.')]))
rows.append(E('2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited'))
rows.append(E('2026-11-25/greynoise-gt13-check-point-management-servers',
 note="Minor, not a verdict: Check Point's CNA record says 'Take 36/118/158 or below affected' while sk185169 (lastModified 24 Sep 2026) says the fix starts 'from Take 36/118/158' (the entry follows the sk); cves[CVE-2026-16232].affected leaves out R77.30/R80.x which the sk lists (the Exposure line says 'unsupported earlier train')."))

rows.append(E('2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol','factual-error',
 defect="(a) STALE AND NOW FALSE: CODESYS released 4.24.0.0 on 2026-12-17 (Advisory 2026-17 'Last Change: 2026-12-17'; Limes page and changelog). The entry still says it is 'planned for December 2026' / no fixed release, in summary, actions[0], the cves[].fixed values and status lists (mitigation-only on 127148, 127071, 79626), body and takeaway (F4: 983a80a321, 1b90dab019, 393280ff20, d080a3b17b, 3d6428db02, 19ed7f02b2, 23a5a8d324, 2470c09458). The 2026-12-20 audit update cited the same changelog and missed it. CERT@VDE VDE-2026-169 still shows revision 1.0.0 ('planned'). Needs an update/correction. (b) F4: cves[CVE-2026-127071] and [CVE-2026-79626] give affected from 3.5.0.0, but their CNA records give 3.5.22.0 < 3.5.22.50 (Windows/RTE) and 4.21.0.0 < 4.24.0.0 (Linux); only 127072 starts at 3.5.0.0. (c) F3 aa94ca0f68: the Limes page (revised 12-21) now says thirteen published November 17 to 30, not eleven on November 24 and 30. (d) F3 (low confidence) b90741b569: Limes says only CVE-2026-127148 and -127149 were also found independently by Borzacchiello (the CNA records credit him as finder on all). (e) b8c2e837f7 unreadable (Ostorlab revised 12-05). (f) Dated but material: VIVAVIS 2026-12-22 has released a fixpack for ACOS 750 Release 9.x.",
 ground_truth="Fixed versions exist for all affected CODESYS products; 4.24.0.0 for the Linux-based runtimes shipped 2026-12-17.",
 url=LM, passage="Fixed versions are available for all affected CODESYS products; the update for the Linux-based runtimes (4.24.0.0) followed on December 17, 2026.",
 findings=[
  F('F4','23a5a8d324','4.24.0.0 is released, not planned (vendor advisory, Last Change 2026-12-17)','https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf','Update the following products to version 4.24.0.0.'),
  F('F4','19ed7f02b2','Limes changelog','https://plc2shell.com/en/plc2shell-vulnerability/changelog/','CODESYS released 4.24.0.0, so fixes are now available for all affected CODESYS products, including the Linux-based runtimes.'),
  F('F4','d080a3b17b','affected lower bound of 127071','https://www.cve.org/CVERecord?id=CVE-2026-127071','3.5.22.0 < 3.5.22.50 affected (default unaffected)'),
  F('F4','3d6428db02','affected lower bound of 79626','https://www.cve.org/CVERecord?id=CVE-2026-79626','3.5.22.0 < 3.5.22.50 affected (default unaffected)'),
  F('F3','aa94ca0f68','count and dates changed on the revised Limes page',LM,'The first thirteen of our vulnerabilities were published by CERT@VDE between November 17 and 30, 2026.'),
  F('F3','b90741b569','(low confidence) independent discovery is stated for 127148/127149 only',LM,'CVE-2026-127148 and CVE-2026-127149 were also found independently by Luca Borzacchiello (Nozomi Networks).'),
  dict(code='F8', claim_id=None, defect='VIVAVIS fixpack for ACOS 750 Release 9.x (12-22 update)', ground_truth_url='https://www.vivavis.com/update-zu-kritischer-codesys-schwachstelle-cve-2026-127148-plc2shell-neue-erkenntnisse-und-sicherheitsupdate-fuer-release-9-x/', passage='VIVAVIS hat ein Fixpack zur Behebung der Schwachstelle für Release 9.x veröffentlicht.'),
 ]))

rows.append(E('2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm',
 note="Open question: CVE-2026-80326 as patch-available holds. The CNA record carries a [patch] reference (product-downloads.pingidentity.com) and bounded affected ranges ending at 8.1.1 / 8.0.2 / 7.5.3, so an upgrade path exists, although no fixed version is named (and none inside the 7.0 to 7.2 branches). Minor: the second EUVD-141867 citation on 39b3008f32 carries nothing about configuration.",
 leads_6a=[L('unread claim a6c6734260 (Exposure line)','held','PingIDM versions 7.2.0 to 7.2.2, 7.1.0 to 7.1.6 and 7.0.0 to 7.0.4 (CVE-2026-80326 only)')]))
rows.append(E('2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after'))
rows.append(E('2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves',
 note="31 risk-matrix rows and 27 CVEs recomputed; only the Brotli CVE-2026-111497 is in KEV."))
rows.append(E('2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering',
 note="Open question: priority high holds. Exploitation suspected and reported 2026-12-20 by BleepingComputer, identity brokering is a normal federation setup, public PoC, full account takeover. Not in KEV (catalogue 2026.12.23).",
 leads_6a=[
  L('F16 declined: stays high','held','This vulnerability is rated as Critical for Red Hat Build of Keycloak and Red Hat Single Sign-On'),
  L('unread fix claim d18b66c7f5 (labelled inference)','held','A remote attacker with a valid brokered account can manipulate the active user in the session to bypass authentication'),
 ]))

rows.append(E('2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin',
 note="Not a defect: 'under 13 hours' is Unit 42's figure from public disclosure (CVE record published 2026-12-01T19:59Z to 08:54Z next day is 12h55m). The summary words it 'after CISA disclosed it'; the record's datePublic (18:00Z) would give about 15 hours, so 'after its public disclosure' (as the body says) is safer. Not in KEV."))

rows.append(E('2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption','imprecision',
 defect="F3 (low confidence) fd39f687dd: Exposure says 'or an earlier one with the toggle on', which reads as any earlier version; the advisory says 'Earlier affected versions are vulnerable only when the sqlExpressions feature toggle is enabled' (the CNA record lists 12.1.10 upwards). Fix: 'an earlier affected version'.",
 ground_truth="Only earlier AFFECTED versions with the toggle on are vulnerable.",
 url='https://grafana.com/security/security-advisories/cve-2026-142621', passage='Earlier affected versions are vulnerable only when the sqlExpressions feature toggle is enabled.'))

rows.append(E('2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function','imprecision',
 defect="URGENT, missed development (not a composing error: correct when published 2026-12-24T04:34Z). The cited mySites.guru page was rewritten 24 to 26 Dec and is now titled that YOOtheme Pro sites are being hacked: exploitation observed since 24 Dec, web shells survive the update to 5.0.60, a site on 5.0.60 was re-infected from a neighbour in the same hosting account. So cves[].status [patch-available] lacks 'exploited' (F3 3fbd556353), the summary's 'knew of no exploitation reports as of 2026-12-23' is superseded for a reader (F3 0bf23206d4), and priority notable is now too low (F16 e202cb36fb): high. Needs an update record: status exploited, priority high, compromise check across every site of the hosting account (no attacker filenames). Step 5b lead: the evidence quote 'We know of no reports of exploitation as of 23 December 2026.' was verbatim at publication (the 2026-12-24 run recorded the sentence) and has since been removed from the page: page edited after publication; replace it in the update. The Detection clause 'because no login was needed' was also reworded on the page. No second source or KEV listing seen; CVE record SSVC still says none. Open question priority: at publication notable was arguable (unauthenticated PHP execution on internet-facing Joomla, so high would also have been defensible); now high.",
 ground_truth="mySites.guru reports compromised sites from 24 December and says yes to 'is it being exploited'; it has no access log showing the exploit request.",
 url=MYS, passage="Since 24 December 2026 we have seen Joomla sites that ran an affected YOOtheme Pro version compromised.",
 findings=[
  F('F3','3fbd556353','status lacks exploited',MYS,"Yes. Since 24 December 2026 we have found web shells on Joomla sites that ran YOOtheme Pro 5.0.59, and two of the attackers' own files name CVE-2026-154967."),
  F('F16','e202cb36fb','priority notable is now too low: high',MYS,"Of the YOOtheme Pro 5.0.x sites flagged since 24 December and still marked hacked, 43.5% already run 5.0.60."),
 ]))

rows.append(E('2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials'))
rows.append(E('2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins',
 note="Truth-clean. Outside the truth checks, for the main agent's judgement: the Detection bullet 'PHP files anywhere under /wp-content/' matches every plugin and theme file, so it cannot be run without narrowing (Censys places the dropped files in uploads/, cache/ and the root of /wp-content/)."))

yaml.safe_dump({'entries':rows}, open('truth-TC.yaml','w'), allow_unicode=True, sort_keys=False, width=1000)
d=yaml.safe_load(open('truth-TC.yaml'))
import collections
print(len(d['entries']), collections.Counter(r['verdict'] for r in d['entries']), sum(len(r.get('leads_6a',[])) for r in d['entries']))
