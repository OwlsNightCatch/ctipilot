import yaml,sys
ended=open('/home/user/ctipilot/work/2026-12-20T1406Z-audit/truth-TF.ended_at').read().strip()
started=open('/home/user/ctipilot/work/2026-12-20T1406Z-audit/truth-TF.started_at').read().strip()
def clean(entry, note=None, length_note=None, leads=None, findings=None):
    return dict(entry=entry, verdict='clean', defect=None, ground_truth=None, ground_truth_url=None, passage=None,
                findings=findings or [], note=note, length_note=length_note, leads_6a=leads or [])
def bad(entry, verdict, defect, gt, url, passage, findings, note=None, length_note=None, leads=None):
    return dict(entry=entry, verdict=verdict, defect=defect, ground_truth=gt, ground_truth_url=url, passage=passage,
                findings=findings, note=note, length_note=length_note, leads_6a=leads or [])
E=[]
E.append(clean('2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities',
  note="Single-source (Mitel's own advisory) although a KEV listing is cited; KEV restates the vendor, so the flag holds. The two revision-bound clauses ('no longer names the hardening script') hold: rev 2.0 wording was settled from the earlier verifier's direct read of that revision plus the current page's revision history (the current page no longer shows the earlier text).",
  length_note='main analysis about 546 words, just under the 550 bound'))
E.append(clean('2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve'))
E.append(clean('2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw',
  note="The `mitigation-only` status was dropped correctly: Palo Alto's advisory lists fixed builds on every supported branch."))
E.append(clean('2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution',
  note="Advisory (F11, not a defect): the 2026-12-16 record summary omits the section's Conditional Access clause; the section itself is correct."))
E.append(clean('2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path', length_note='main analysis about 545 words, just under the 550 bound'))
E.append(clean('2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads',
  note='`notable` is borderline against `high` (developer-tool flaw, public PoC, no exploitation); held.'))
E.append(clean('2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template',
  note='`notable` is borderline against `high` (unauthenticated CMS template flaw, no exploitation, no constituency exposure shown); held.'))
E.append(clean('2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center'))
E.append(bad('2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical','imprecision',
  "Body renders CVE-2026-141123 as 'injection that lets a low-privileged user escalate to root'; the vendor writes 'could allow'.",
  "CTX697402: 'Multiple injection vulnerabilities ... could allow a low-privileged user/attacker to escalate privileges to root' (modality dropped).",
  'https://support.citrix.com/external/article/CTX697402',
  'could allow a low-privileged user/attacker to escalate privileges to root',
  [dict(code='F3', claim_id='0248d137c6', where='body, second paragraph', defect="CVE-2026-141123 (9.4, injection that lets a low-privileged user escalate to root)",
        ground_truth="The vendor bulletin hedges: 'could allow'. All CVE scores, preconditions, fixed builds, the twelve-CVE count, KEV status (none of the six listed) and the NCSC-CH, CERT-FR, THN, Field Effect and CSA content were verified.",
        ground_truth_url='https://support.citrix.com/external/article/CTX697402',
        passage='Multiple injection vulnerabilities ... could allow a low-privileged user/attacker to escalate privileges to root',
        fix="Write 'could let a low-privileged user escalate to root' (v4.139 modality).")],
  note='`high` holds.'))
E.append(clean('2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated',
  note="Ivanti's per-product advisory is login-walled; the claims rest on SecurityWeek and Previdian. `high` holds.",
  leads=[dict(finding="2026-12-13 audit F3: summary put the capture on 2026-12-09; fix = 'Previdian reported on 2026-12-09 that its honeypot had caught', headline 'a day later'", outcome='held',
              passage="Previdian's post is dated 9 December 2026 and says the exploit attempt was 'captured' with no capture date; Ivanti's disclosure was 8 December and SecurityWeek writes 'a day after the disclosure'. Summary and headline both match.")]))
E.append(clean('2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated',
  note='`notable` is borderline against `high` (KEV-listed 2026-12-15 and EUVD exploited since 2026-12-15, but no constituency exposure shown); held. EUVD: published Dec 7, updated Dec 16, CVSS 9.8, Airbus CNA; the 12.9.0 release post confirms the fix.'))
E.append(bad('2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912','imprecision',
  "The primary source (a GitHub write-up) no longer resolves, so the repo-only claims cannot be re-read.",
  "https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow now returns 404 (jina, WebFetch and direct, 2026-12-20); the owner's repository list (136 repositories, query 'draytek') shows only DrayTek_Vigor2960_Security_Analysis. The repo was live on 2026-12-16 (the earlier run's verifier read it: commit 2026-11-30T12:14:55Z, affected lower bounds 3.9.3 and 4.3.5.1, admin-account demo).",
  'https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow',
  'HTTP 404 Not Found (repository removed after 2026-12-16)',
  [dict(code='F1', claim_id=None, where='sources[0].url (primary) and every claim that rests on it',
        defect='The primary repository URL is dead; the 3.9.3 / 4.3.5.1 affected lower bounds, the preconditions, the admin-account demonstration, the UDP source-port trigger, the 2026-11-30 commit date and evidence quote 1 are repo-only.',
        ground_truth="The surviving pages support only 'up to 4.4.6.3' and 'fixed 4.4.6.4': NCSC Ireland's PDF and the CVE record (CNA VulDB, CVSS 10.0, affected 4.4.6.0 to 4.4.6.3, SSVC exploitation 'poc'). The CVE record's score of 10.0 is not cited by the entry.",
        ground_truth_url='https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf',
        passage='CVE record: affected 4.4.6.0 to 4.4.6.3, fixed 4.4.6.4 (NCSC Ireland PDF); repo returns 404.',
        fix="Record the repository removal (correction or improvement dated 2026-12-20), keep the version bounds as 'up to 4.4.6.3' with NCSC Ireland as the citation, and state that the lower bounds and the demonstration rest on the since-removed repository. Unreadable claim ids: 9acee4dad5 fb37629ff7 1b083fd759 0b7e056b58 271e9d20b0 9a88725c78 273fc6e9b5 d363cbdec1 b9da11f219 81f600033f d23931c4bd.")],
  note="Not in KEV. `notable` held; `high` is arguable (public PoC, WAN pre-auth RCE on an edge router) but no constituency exposure is shown."))
E.append(clean('2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves',
  note="Recounted from the risk matrices by script over 305 rows: 31 rows Remote=Yes with CVSS >= 9.0, 27 unique CVEs, 7 at 9.8 in four components, 9 non-remote rows at 9.0 to 9.9; every claim, section and record detail verified against Oracle, Tenable (two posts), Censys, Oracle24Shell, Datadog and KEV (CVE-2026-111497 added 2026-10-27; CVE-2026-127507 and CVE-2026-127506 not in KEV). Single-source flag acceptable (Oracle is the primary and sole assessor); `high` holds.",
  length_note='main analysis about 549 words, just under the 550 bound'))
E.append(clean('2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical',
  note="Quote and translation faithful (NCSC-NL NCSC-2026-0568, 2026-12-15). Two low-confidence advisories, neither a counted defect: (1) F16 (rating claim a74f83f325): unauthenticated, EDR management console, a national CERT says exploited, no default mitigation = the `critical` pattern; `high` holds only under 'unsure means high' because exploitation rests on one CERT with unnamed sources (SSVC exploitation none, not in KEV, Trellix support article sign-in-walled). (2) F9 (claims ce905ec565, 780bdd4d95): the body's 'the exploitation statement is single-source' and the sourcing_note's 'NCSC-NL's alone' are now contradicted by the cited EUVD records.",
  findings=[
    dict(code='F16', claim_id='a74f83f325', where='priority: high (rating) (low confidence)',
         defect='filed `high` although the pattern (unauthenticated, EDR management console, exploitation stated by NCSC-NL) fits `critical`',
         ground_truth="EUVD-2026-155649, -155651 and -155652 now stamp 'Exploited since Dec 16, 2026' (the earlier run read EPSS 0.0 and no stamp), which strengthens the exploitation basis beyond NCSC-NL alone.",
         ground_truth_url='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649',
         passage="NCSC-NL: 'Uit betrouwbare bronnen is bekend dat deze kwetsbaarheden misbruikt waren.' EUVD: 'Exploited since Dec 16, 2026'.",
         fix='Re-judge toward `critical` now that EUVD carries an exploited stamp, or keep `high` and say in the sourcing note that the call rests on one CERT.'),
    dict(code='F9', claim_id='ce905ec565', where="body 'the exploitation statement is single-source' and sourcing_note 'NCSC-NL's alone' (claims ce905ec565, 780bdd4d95) (low confidence)",
         defect="The body and sourcing_note say the exploitation statement is NCSC-NL's alone.",
         ground_truth="The cited EUVD pages now stamp the three records exploited (page revised after filing; the ENISA stamp may mirror NCSC-NL).",
         ground_truth_url='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651',
         passage='Exploited since Dec 16, 2026',
         fix="Add an update record naming the EUVD stamp as read 2026-12-20, or soften 'single-source' to 'NCSC-NL's statement, now echoed by an ENISA exploited stamp of unnamed basis'.")]))
E.append(bad('2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure','imprecision',
  "Body links TYPO3-CORE-SA-2026-035 to 036 ('combined with 036') and drops the upload-field condition of the file-deletion path.",
  "SA-035 states the condition itself: with an upload field in the form, the attacker can delete files and folders; SA-036 is the backend-user variant.",
  'https://news.typo3.com/security/advisory/typo3-core-sa-2026-035',
  'If the form also contains an upload field, the attacker can delete files and folders in the file storage, up to the storage root. No authentication is needed to exploit this vulnerability.',
  [dict(code='F3', claim_id='9c15bf41bc', where='body, SA-035 sentence',
        defect="TYPO3-CORE-SA-2026-035 adds that, combined with 036, unauthenticated attackers could also delete files and folders in the file storage",
        ground_truth="There is no 'combined with 036' in SA-035; the deletion needs an upload field in the form, and SA-036 requires a valid backend-user account.",
        ground_truth_url='https://news.typo3.com/security/advisory/typo3-core-sa-2026-035',
        passage='If the form also contains an upload field, the attacker can delete files and folders in the file storage, up to the storage root. No authentication is needed to exploit this vulnerability.',
        fix="Write: if the form also has an upload field, an unauthenticated attacker can delete files and folders up to the storage root (SA-2026-035); drop the 'combined with 036' link.")],
  note='All four advisories otherwise verified (affected ranges, fixed versions, severities, SA-054 enableGeneratorPhp); not in KEV; `notable` holds.'))
E.append(bad('2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap','imprecision',
  "Exposure line omits DefaultRAGroup and the SAML branch that the SSL VPN advisory's v1.1 (2026-12-17) added to the not-affected condition.",
  "cisco-sa-asaftd-authbypass-h79qD82x is Version 1.1 (2026-DEC-17 19:43 GMT, 'added information about SAML and DefaultRAGroup').",
  'https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x',
  'if all tunnel groups, including DefaultRAGroup and DefaultWEBVPNGroup, are configured for authentication using digital certificates with SCEP enrollment disabled or SAML 2.0 single sign-on (SSO)',
  [dict(code='F3', claim_id='10189346cb', where='Exposure',
        defect="The four companion flaws do not affect a device whose tunnel groups, DefaultWEBVPNGroup included, all use certificate authentication with SCEP enrollment disabled",
        ground_truth='Revision 1.1 names DefaultRAGroup as well and adds SAML 2.0 SSO as a second not-affected configuration.',
        ground_truth_url='https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x',
        passage='if all tunnel groups, including DefaultRAGroup and DefaultWEBVPNGroup, are configured for authentication using digital certificates with SCEP enrollment disabled or SAML 2.0 single sign-on (SSO)',
        fix='Restate the condition per v1.1 (DefaultRAGroup and DefaultWEBVPNGroup; certificates with SCEP disabled, or SAML 2.0 SSO) and name the revision, via an update or correction record.')],
  note='Advisory v1.0 2026-12-16 (CVSS 10.0, exploitation aware Nov 2026, no workaround), NCSC-CH 13385, KEV (added 2026-12-16), CISA alert, Censys and THN verified; companion scores 7.4, 6.8, 5.3, 5.3 verified. `critical` holds.'))
E.append(bad('2026-12-17/cve-2026-151754-barracuda-email-security-gateway','imprecision',
  "Barracuda revised its advisory on 2026-12-18 (17:00 EST): the 'automatic patching enabled' qualifier, the 'turned off automatic patching' advice and the 'unexpected files / scheduled tasks / log gaps' wording are gone, and IOCs were added; the entry still carries the earlier wording in six places.",
  "Current page: 'Patch BNSF-40690 has been deployed automatically to ESG appliances. Please confirm that the patch has been applied. If the patch was not applied, customers should manually apply it as soon as possible.' and 'Customers who require assistance verifying their firmware version, applying the security patch, or reviewing an appliance for signs of compromise should contact Barracuda Support'.",
  'https://trust.barracuda.com/security/cve-2026-151754',
  'Updated December 18, 2026, at 5:00 pm EST: Indicators of compromise (IOCs) have been added.',
  [dict(code='F3', claim_id=c, where=w,
        defect=d,
        ground_truth="The current page says the patch 'has been deployed automatically to ESG appliances' and asks customers to confirm it; the automatic-patching-enabled qualifier and the unexpected-files attribution are not on the page.",
        ground_truth_url='https://trust.barracuda.com/security/cve-2026-151754',
        passage='Patch BNSF-40690 has been deployed automatically to ESG appliances. Please confirm that the patch has been applied.',
        fix="Add an update record naming the 2026-12-18 revision (patch deployed automatically; confirm; Barracuda Support for compromise review; IOCs now published, not listed here), and drop the qualifier, the 'turned off' advice and the 'unexpected files' attribution on each surface.")
   for c,w,d in [
     ('e1b7eb6f92','body',"Barracuda says patch BNSF-40690 has been deployed automatically to appliances that have automatic patching enabled and should be applied manually ... where it has not"),
     ('86b99fd7dd','summary','automatic-patching qualifier in the summary'),
     ('e3742ce131','headline','patch deploys automatically where enabled'),
     ('2074fafdb6','Exposure',"Barracuda recommends that a customer who turned automatic patching off set appliances to receive patches automatically"),
     ('cea3d78633','actions[0]',"where automatic patching was turned off, turn it back on as Barracuda recommends"),
     ('e68a6024fe','Detection',"Barracuda tells customers who observe unexpected files, unexpected scheduled tasks or unexplained gaps in the appliance logs to contact Barracuda Support")]],
  note="The earlier run's verifier read the old wording, so it matched when filed; the entry's last record (2026-12-18T04:46Z, internal KEV tag) predates the revision. Mandiant disclosure (CVSS 4.0 9.2, builds before 9.4.0.033), KEV (added 2026-12-17) and the CISA alert verified. The six attacker and relay IPs on the page are not to be reproduced. `critical` holds."))
E.append(clean('2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access',
  note="drupal.org is anti-bot blocked for this session, so the advisory was read from the audit pre-pass cached classic.drupal.org copy (date 2026-December-16, risk 17/25, affected <10.6.24 || >=11.0.0 <11.4.15 || >=11.5.0 <11.5.1 || >=12.0.0 <12.0.1, 'This issue is being exploited in the wild.'). KEV added 2026-12-17; CISA alert of 12-17 lists it. `high` holds (CMS information disclosure, not the edge/mail/identity/management class)."))
E.append(clean('2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username',
  note="`critical` holds: KEV-listed 2026-12-17, PR:N network reach, identity infrastructure, no default mitigation. Ping's advisory SECADV202609 is login-walled and CISA's feed, GHSA and EUVD name no fixed build; the entry correctly states none (EUVD lists eight affected ranges). The KEV feed JSON carries the row the entry cites (forensicTriage Yes, requiredAction 'Apply mitigations in accordance with vendor instructions', notes link SECADV202609); the CISA quote and the CNA quote are carried by the alert page and the GHSA record respectively."))
E.append(clean('2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3',
  note="Exploitation is attributed to its owner (mySites.guru's logs; the CNA/EUVD line 'The issue has been exploited in the wild' is described as unsourced). Not in KEV. `notable` holds (end-of-life Joomla 3 plugin, no constituency exposure shown), borderline against `high`."))
E.append(clean('2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api',
  note="Advisory still Version 1.0 (published and last updated 2026-12-17) on a fresh read 2026-12-20; NCSC-CH 13396 'Actively Exploited' (2026-12-18, references press coverage) and CERT-FR CERTFR-2026-ALE-024 verified; not in KEV. `high` holds: management-API bypass whose interface 'should never be reachable from the internet', exploitation only suspected per the vendor."))
E.append(bad('2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine','imprecision',
  "The entry dates exploitation from 2026-11-23 (summary, body, Detection, actions[0], evidence quote); ENISA's record now reads 'Exploited since Dec 16, 2026'.",
  "EUVD-2026-85431, fetched fresh on 2026-12-20 (same 'updated Dec 17, 2026, 4:56:28 AM' stamp), reads 'Exploited since Dec 16, 2026, 12:00:00 AM'; on 2026-12-18 it read 'Exploited since Nov 23, 2026'. KEV added 2026-12-16 and CISA-ADP SSVC exploitation active (as of 2026-12-16) agree with the new stamp.",
  'https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431',
  'Exploited since Dec 16, 2026, 12:00:00 AM',
  [dict(code='F3', claim_id=c, where=w, defect=d,
        ground_truth="The cited ENISA record now carries 'Exploited since Dec 16, 2026'; 'Exploited since Nov 23, 2026' is no longer a substring of the page (evidence quote 1 is affected too).",
        ground_truth_url='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431',
        passage='Published Sep 23, 2026 ... updated Dec 17, 2026, 4:56:28 AM. EPSS: 10.48. Exploited since Dec 16, 2026, 12:00:00 AM.',
        fix="Add an update record naming the revision (the 2026-11-23 stamp was read on 2026-12-18; the 2026-12-20 read shows 2026-12-16), re-anchor the log window and the quote, or say the earlier date came from the earlier state of the record.")
   for c,w,d in [
     ('815eaad4e1','summary',"ENISA's record, updated 2026-12-17, marks it exploited since 2026-11-23"),
     ('6ce8131631','body',"in a record updated 2026-12-17, marks it exploited since 2026-11-23"),
     ('1f47992db6','Detection',"read those logs back to the 2026-11-23 exploited-since date"),
     ('d9b56146a2','actions[0]',"review Web Publishing Engine access logs back to 2026-11-23")]],
  note="KEV feed carries the entry's CISA quote verbatim (shortDescription) and the KEV date; the Claris answer page the KEV row links is a loading shell. `notable` is defensible but borderline against `high` (KEV-exploited, pre-auth bypass with a fixed release, FileMaker not in the edge/mail/identity class, no constituency exposure shown)."))
E.append(bad('2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering','imprecision',
  "cves[CVE-2026-114461] carries `auth: post-auth` (and `vector: zero-click`), which no cited page states.",
  "Red Hat's per-CVE page gives CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N and 'a 0-click account takeover by a low-privileged attacker', which supports the value; the entry cites only the Keycloak 26.8.3 release notes (title only) and Censys ('also closes CVE-2026-114461').",
  'https://access.redhat.com/security/cve/CVE-2026-114461',
  'CVSS 3 8.1 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N) ... a 0-click account takeover by a low-privileged attacker',
  [dict(code='F5', claim_id='18f7af917c', where='cves[CVE-2026-114461].auth',
        defect="auth: post-auth",
        ground_truth='The value is correct per the CNA record and Red Hat page (PR:L); only the citation is missing.',
        ground_truth_url='https://access.redhat.com/security/cve/CVE-2026-114461',
        passage='Red Hat severity: Important · CVSS 3 8.1 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N)',
        fix='Cite the Red Hat per-CVE page for CVE-2026-114461 (also gives the 8.1 score) or set `auth` to null.')],
  note="Quotes verified verbatim (NCSC-NL Dutch original, Censys). Neither CVE is in KEV. `notable` holds (no exploitation reported, needs external brokering and a valid brokered account)."))
E.append(clean('2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure',
  note="All eleven Samba advisories read fresh. `high` holds without stated exploitation: default-configuration anonymous credential theft and a pre-auth AD DC LDAP overflow with no workaround. The 15-CVE count is right (BSI WID-SEC-2026-5387 lists 15; 11 detailed, 142145, 142146, 154252, 154254 not). Iteration-5 fixes hold: the credential-reset bounds match the advisory ('stolen before the update stay valid ... change the affected passwords ... krbtgt password (twice)') and the LDAP-crash Detection clause matches 135113 and 142149. Debian bookworm vulnerable with no fixed version on 2026-12-20 (trixie fixed via DSA-6719-1). Low-confidence advisory: cves[] status carries `mitigation-only` beside `patch-available` on CVE-2026-125632, -135115 and -154253 although fixed releases exist on all three branches (the same class dropped on PAN-OS).",
  length_note='main analysis about 550 words, at the 550 bound'))
d=dict(batch='TF', model='Sonnet 5.5 (`claude-sonnet-5-5`)', timestamps=dict(started=started, ended=ended), entries=E,
  leads_prepass=[
    dict(entry='2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912', check='quote-literal', outcome='page-revised',
         note='The yikesoftware repository returned 404 on 2026-12-20; the quote was readable on 2026-12-16, so the page was removed after filing.'),
    dict(entry='2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912', check='field-tokens', outcome='page-revised',
         note="cves[0].affected lower bounds 3.9.3 and 4.3.5.1 were on the repository when filed (2026-12-16); no surviving cited page carries them.")])
open('/home/user/ctipilot/work/2026-12-20T1406Z-audit/truth-TF.yaml','w').write(yaml.safe_dump(d, sort_keys=False, width=1000, allow_unicode=True))
print(len(E))
