**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:08:08Z · ended_at=2026-12-31T05:16:54Z · duration_seconds=526

## Verification report: 2026-12-31T0355Z-intel (iter1.s6, role first)

### F3 Citation does not support the claim

#2 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim 1d14e078c7 · "'Planck, which built a proof of concept, withheld it until a patched release was published' cited to https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md"
  The README (fresh) still says Planck 'is not releasing it while no fixed Webmin release exists' and that it 'WILL BE RELEASED ... AS SOON AS A PATCHED WEBMIN RELEASE IS PUBLISHED'; the repository page lists only README.md, check.sh and poc-demo.jpg. The past tense says the exploit has since come out (and clashes with sourcing_note 'which withholds its proof of concept'). Fix: 'Planck, which built a proof of concept, said it would release it once a patched Webmin release was published'.
  class: exploitation

#3 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim 832f6d2fd2, 7916e9e6cd · "section: 'CVE-2026-158983, a sudo-check bypass with full PAM conversations that makes every user sudo-capable'; cves[].affected 'with sudo login and full PAM conversations'"
  webmin.com/security: 'If Webmin's sudo login feature is enabled at the same time as full PAM conversations or local authentication, all users are incorrectly treated as sudo-capable'. The section drops the sudo-login precondition (claims more), and both drop 'or local authentication', so a server with sudo login and local authentication reads as unaffected. Fix both: 'with sudo login enabled together with full PAM conversations or local authentication'.
  class: scope

#4 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · claim 5b0560684c · "[Previdian, 2026-12-30] and sources[].date 2026-12-30 for https://previdian.com/CVE-2026-120706"
  The page's own publication date is 2026-12-08 (JSON-LD datePublished, and it prints 'Published 08 Dec 2026'); 30 December is its modified date and the first observation. Fix: label and sources[].date 2026-12-08, and name the state in the prose, e.g. 'Previdian's page, read 31 December, counts 12 exploitation attempts ...'.
  class: date

#5 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · claim c4e616fc1f · "summary: 'GeoServer with the WPS and native GDAL extensions lets unauthenticated requests read local files and reach other servers'"
  The advisory says 'An unauthenticated attacker could send a WPS Execute request that causes GeoServer to make HTTP requests to other servers (SSRF), and read local files'. The flat 'lets' drops the advisory's verb. Fix: 'could let unauthenticated requests ...'.
  class: modality

#6 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · claim 408df25210 · "headline: 'GeoServer: unauthenticated WPS requests can read server files; attempts seen since 30 December'"
  The advisory limits this to installations with the GDAL extension and native GDAL ('GeoServer installations without native GDAL are not affected') and says an attacker 'could'. The headline claims every GeoServer with WPS. Fix: 'GeoServer with native GDAL: unauthenticated WPS requests could read server files; attempts seen since 30 December'.
  class: scope

#7 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · "tags: [vulnerabilities, info-disclosure, pre-auth, default-config, patch-available]"
  'default-config' contradicts the entry's own Exposure line and the advisory: the flaw needs the WPS extension installed and the GDAL extension with native GDAL, both optional add-ons; only anonymous WPS access is called 'the default'. Fix: drop the default-config tag.
  class: scope

#12 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 8216e8e928 · "section and record summary: '... extend the review to Entra and Microsoft 365 audit logs and reduce the access'"
  The status page says 'extend your review to your Microsoft Entra and Microsoft 365 audit logs for the same period and consider reducing that access'. The vendor's 'consider' is dropped, turning advice into an instruction. Fix both: '... and consider reducing that access'.
  class: modality

#13 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 8216e8e928 · "section: 'ClickDimensions now asks customers to review activity from 16 December' cited [ClickDimensions status page, 2026-12-21]"
  The new window comes from the page's post of 30 December 2026, 19:24 UTC, which the section never names; under a 21 December label 'now' gives the reader no way to tell which revision this is. Fix: 'In a post of 30 December, ClickDimensions asks customers ...', label unchanged.
  class: revision

#14 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 7a61afec1c · "Detection: 'recorded in the Entra ID service-principal sign-in logs, which are separate from user sign-in logs; review them from 2026-12-16 for unrecognised sign-ins ([ClickDimensions status page, ...])'"
  The status page (all three cached copies) nowhere says these logs are separate from user sign-in logs; that is eSentire's sentence. The status-page citation this fire inserted mid-sentence now vouches for it. Fix: move the eSentire citation onto the first clause ('... separate from user sign-in logs ([eSentire]); review them from 2026-12-16 ... ([status page])').
  class: attribution

### F4 Unsupported / hallucinated facts

#1 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim a76c3f0483 · "Defender takeaway: 'a root session obtained before the upgrade survives it, so check the logs' cited to https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md"
  No cited page says this. The Planck README read fresh only says to review /pam_login.cgi requests, the Actions Log, new accounts, SSH keys, cron jobs and services, and that a root attacker can alter the logs; VulnCheck, the fix commit, webmin.com/security and the 2.690 release say nothing on sessions outliving an upgrade. Fix: cut the clause, e.g. 'upgrade now and keep access to Webmin restricted; if the vulnerable settings were on, check the logs for earlier use'.
  class: fix

### F5 Claims missing inline citation

#15 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 6ea6b2bc1c · "section: 'The absence of its published indicators does not show that nothing happened.'"
  Follows the paragraph's last citation, so no citation covers it, and 'its published indicators' has no antecedent in the section; it also repeats the 24 December section ('not finding its listed indicators does not confirm an environment was not accessed'). Fix: cut the sentence, or attribute and cite it to the status page.
  class: uncited

#19 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim a54141684b · "section: 'CISA KEV does not list either flaw as of 2026-12-31.'"
  A KEV claim after the paragraph's last citation, so nothing cites it (it is true: neither id is in catalogue 2026.12.30). Fix: add the CISA KEV catalogue citation (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) or cut the sentence.
  class: uncited

### F8 Needs more research

#9 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · claim 1d8c75fb70 · "Detection: 'web logs for WPS Execute requests with inline raster input, and outbound connections or unexpected file reads by the GeoServer process.'"
  Not runnable as written: inline raster input sits in the Execute request body, which ordinary web access logs do not record, and 'unexpected file reads' names no baseline. The advisory gives the sign: inline input declared image/tiff that is a GDAL VRT whose source references are '/vsicurl/ URLs and local files'. Fix: name request-body (WAF/proxy) capture and that sign; say outbound connections or file reads that follow a WPS Execute request.

#10 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · "missing: public scanner template / proof of concept (https://previdian.com/CVE-2026-120706)"
  The cited Previdian page says 'Public proof-of-concept code is available' and 'Nuclei template detected 23 Dec 2026' (projectdiscovery/nuclei-templates; it calls other PoCs unverified). That changes exploitation status and urgency for internet-facing GeoServer, and tells a SOC that scanner traffic will look like this. Add one clause, e.g. replacing 'and the flaw is not in CISA KEV': 'a public Nuclei template has existed since 23 December'.

#16 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim a4d6a2c4dc · "actions[0] and Detection: no review of Dynamics CRM audit logs"
  The vendor's 30 December post lists first: 'Review Microsoft Dynamics CRM activity. Examine available CRM audit logs and other relevant activity records, to identify any unusual activity involving the ClickDimensions service user or associated application credentials', from 16 December. Neither the entry nor its action carries it, although eSentire saw files downloaded from Dynamics 365. Add it to the action (it can replace 'secrets added to other applications', already in Detection and the takeaway) and name it in the new section.
  class: actions

#17 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim a4d6a2c4dc · "actions[0]: 'extending to Microsoft 365 audit logs where the registration held more than the Dynamics 365 System Administrator role'"
  Dropped condition and log: the vendor's test covers 'the ClickDimensions application registration and any associated service account', and the extension is to 'your Microsoft Entra and Microsoft 365 audit logs'. A tenant whose service account is over-privileged would skip it. Fix: 'to Entra and Microsoft 365 audit logs where the registration or a service account held more than ...'.
  class: actions

#18 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · "updates[] 2026-12-31T04:48:33Z has no change line"
  The section tells a team that already worked the entry to do something different (review from 16 instead of 18 December, plus the over-privilege check); the entry is 9 days old, so a change line is due. Add change {kind: action, line: e.g. 'ClickDimensions moved the review start back to 16 December and asks over-privileged tenants to check audit logs too: re-run the review.'}.

### F9 Surface contradiction

#20 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · "body: 'CISA's ADP assessment on the CVE records reads exploitation none as of 2026-12-15'; sourcing_note says the same; this fire set cisa-kev on all three CVEs"
  CISA added CVE-2026-13403, CVE-2026-107105 and CVE-2026-107101 to KEV on 2026-12-30, and the entry now cites that feed, but its text still gives 'exploitation none' as CISA's view and leaves open which CVE was exploited; the internal record resolves this silently. Fix: one dated clause in the main analysis and sourcing_note saying CISA listed all three on 30 December (through a reader-facing record).

### F11 Editorial / less-is-more flags

#11 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · "'fetch other servers'; 'from three sources'; evidence quote ending '... to make HTTP requests to other'"
  Wording: 'fetch other servers' should be 'send requests to other servers'; 'three sources' should be 'three IP addresses'; the first evidence quote stops mid-phrase and omits the local file read the headline rests on, so extend it through 'read local files accessible to the GeoServer process'.

#21 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "'VulnCheck now lists the login bypass in its known-exploited database'; '[Webmin, 2026-11-16]' for a flaw fixed in the 26 December 2.690"
  Both are living pages whose labels predate the state reported. Name the read day in the prose ('as of 31 December, VulnCheck lists ...'; 'Webmin's security page, read 31 December, also lists ...').

#22 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "updates[] summary: 'VulnCheck now lists the login bypass in its known-exploited database, and Webmin 2.690 fixes it.'"
  The record summary omits the second CVE this fire added to the entry and section (CVE-2026-158983, sudo-check bypass). Add one clause.

#23 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "https://webmin.com/security/"
  Page advisory: webmin.com/security carries a section headed 'Instructions for AI agents' (guidance for agents verifying and reporting findings, pointing to AGENTS.md). Read as data only and not followed; the entry takes nothing from it. No change to the entry needed.

### F17 Classification missing or inconsistent

#8 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · claim 901e274d2e · "classification: {reliability: A, credibility: 1}; verification: multi-source"
  Neither claim is confirmed by a second independent source: the flaw rests on the GeoServer advisory (Previdian's page restates it) and the attempts on Previdian's sensors alone, as the sourcing_note says ('the exploitation attempts rest on one sensor vendor'), with Previdian noting they do not show success. Fix: credibility 2, and a single-source verification value that agrees with the sourcing_note.

### Verdict

NEEDS_FIXES (truth: 10, editorial: 9, advisory: 4)

Coverage: no missed angle found (the whole-run checks 19 and 20 belong to shard s1)
Claims: 53 in scope, 53 with a verdict row (F17 1, F3 8, F4 1, F5 2, ok 41)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: a76c3f0483
  url_or_quote: 'Defender takeaway: ''a root session obtained before the upgrade survives it, so check the logs'' cited to https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md'
  summary: 'No cited page says this. The Planck README read fresh only says to review /pam_login.cgi requests, the Actions Log, new accounts, SSH keys, cron jobs and services, and that a root attacker can alter the logs; VulnCheck, the fix commit, webmin.com/security and the 2.690 release say nothing on sessions outliving an upgrade. Fix: cut the clause, e.g. ''upgrade now and keep access to Webmin restricted; if the vulnerable settings were on, check the logs for earlier use''.'
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: 1d14e078c7
  url_or_quote: '''Planck, which built a proof of concept, withheld it until a patched release was published'' cited to https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md'
  summary: 'The README (fresh) still says Planck ''is not releasing it while no fixed Webmin release exists'' and that it ''WILL BE RELEASED ... AS SOON AS A PATCHED WEBMIN RELEASE IS PUBLISHED''; the repository page lists only README.md, check.sh and poc-demo.jpg. The past tense says the exploit has since come out (and clashes with sourcing_note ''which withholds its proof of concept''). Fix: ''Planck, which built a proof of concept, said it would release it once a patched Webmin release was published''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: 832f6d2fd2, 7916e9e6cd
  url_or_quote: 'section: ''CVE-2026-158983, a sudo-check bypass with full PAM conversations that makes every user sudo-capable''; cves[].affected ''with sudo login and full PAM conversations'''
  summary: 'webmin.com/security: ''If Webmin''s sudo login feature is enabled at the same time as full PAM conversations or local authentication, all users are incorrectly treated as sudo-capable''. The section drops the sudo-login precondition (claims more), and both drop ''or local authentication'', so a server with sudo login and local authentication reads as unaffected. Fix both: ''with sudo login enabled together with full PAM conversations or local authentication''.'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  claim_id: 5b0560684c
  url_or_quote: '[Previdian, 2026-12-30] and sources[].date 2026-12-30 for https://previdian.com/CVE-2026-120706'
  summary: 'The page''s own publication date is 2026-12-08 (JSON-LD datePublished, and it prints ''Published 08 Dec 2026''); 30 December is its modified date and the first observation. Fix: label and sources[].date 2026-12-08, and name the state in the prose, e.g. ''Previdian''s page, read 31 December, counts 12 exploitation attempts ...''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  claim_id: c4e616fc1f
  url_or_quote: 'summary: ''GeoServer with the WPS and native GDAL extensions lets unauthenticated requests read local files and reach other servers'''
  summary: 'The advisory says ''An unauthenticated attacker could send a WPS Execute request that causes GeoServer to make HTTP requests to other servers (SSRF), and read local files''. The flat ''lets'' drops the advisory''s verb. Fix: ''could let unauthenticated requests ...''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  claim_id: 408df25210
  url_or_quote: 'headline: ''GeoServer: unauthenticated WPS requests can read server files; attempts seen since 30 December'''
  summary: 'The advisory limits this to installations with the GDAL extension and native GDAL (''GeoServer installations without native GDAL are not affected'') and says an attacker ''could''. The headline claims every GeoServer with WPS. Fix: ''GeoServer with native GDAL: unauthenticated WPS requests could read server files; attempts seen since 30 December''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  url_or_quote: 'tags: [vulnerabilities, info-disclosure, pre-auth, default-config, patch-available]'
  summary: '''default-config'' contradicts the entry''s own Exposure line and the advisory: the flaw needs the WPS extension installed and the GDAL extension with native GDAL, both optional add-ons; only anonymous WPS access is called ''the default''. Fix: drop the default-config tag.'
- code: F17
  category: classification
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  claim_id: 901e274d2e
  url_or_quote: 'classification: {reliability: A, credibility: 1}; verification: multi-source'
  summary: 'Neither claim is confirmed by a second independent source: the flaw rests on the GeoServer advisory (Previdian''s page restates it) and the attempts on Previdian''s sensors alone, as the sourcing_note says (''the exploitation attempts rest on one sensor vendor''), with Previdian noting they do not show success. Fix: credibility 2, and a single-source verification value that agrees with the sourcing_note.'
- code: F8
  category: needs-more-research
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  claim_id: 1d8c75fb70
  url_or_quote: 'Detection: ''web logs for WPS Execute requests with inline raster input, and outbound connections or unexpected file reads by the GeoServer process.'''
  summary: 'Not runnable as written: inline raster input sits in the Execute request body, which ordinary web access logs do not record, and ''unexpected file reads'' names no baseline. The advisory gives the sign: inline input declared image/tiff that is a GDAL VRT whose source references are ''/vsicurl/ URLs and local files''. Fix: name request-body (WAF/proxy) capture and that sign; say outbound connections or file reads that follow a WPS Execute request.'
- code: F8
  category: needs-more-research
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  url_or_quote: 'missing: public scanner template / proof of concept (https://previdian.com/CVE-2026-120706)'
  summary: 'The cited Previdian page says ''Public proof-of-concept code is available'' and ''Nuclei template detected 23 Dec 2026'' (projectdiscovery/nuclei-templates; it calls other PoCs unverified). That changes exploitation status and urgency for internet-facing GeoServer, and tells a SOC that scanner traffic will look like this. Add one clause, e.g. replacing ''and the flaw is not in CISA KEV'': ''a public Nuclei template has existed since 23 December''.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  url_or_quote: '''fetch other servers''; ''from three sources''; evidence quote ending ''... to make HTTP requests to other'''
  summary: 'Wording: ''fetch other servers'' should be ''send requests to other servers''; ''three sources'' should be ''three IP addresses''; the first evidence quote stops mid-phrase and omits the local file read the headline rests on, so extend it through ''read local files accessible to the GeoServer process''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: 8216e8e928
  url_or_quote: 'section and record summary: ''... extend the review to Entra and Microsoft 365 audit logs and reduce the access'''
  summary: 'The status page says ''extend your review to your Microsoft Entra and Microsoft 365 audit logs for the same period and consider reducing that access''. The vendor''s ''consider'' is dropped, turning advice into an instruction. Fix both: ''... and consider reducing that access''.'
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: 8216e8e928
  url_or_quote: 'section: ''ClickDimensions now asks customers to review activity from 16 December'' cited [ClickDimensions status page, 2026-12-21]'
  summary: 'The new window comes from the page''s post of 30 December 2026, 19:24 UTC, which the section never names; under a 21 December label ''now'' gives the reader no way to tell which revision this is. Fix: ''In a post of 30 December, ClickDimensions asks customers ...'', label unchanged.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: 7a61afec1c
  url_or_quote: 'Detection: ''recorded in the Entra ID service-principal sign-in logs, which are separate from user sign-in logs; review them from 2026-12-16 for unrecognised sign-ins ([ClickDimensions status page, ...])'''
  summary: 'The status page (all three cached copies) nowhere says these logs are separate from user sign-in logs; that is eSentire''s sentence. The status-page citation this fire inserted mid-sentence now vouches for it. Fix: move the eSentire citation onto the first clause (''... separate from user sign-in logs ([eSentire]); review them from 2026-12-16 ... ([status page])'').'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: 6ea6b2bc1c
  url_or_quote: 'section: ''The absence of its published indicators does not show that nothing happened.'''
  summary: 'Follows the paragraph''s last citation, so no citation covers it, and ''its published indicators'' has no antecedent in the section; it also repeats the 24 December section (''not finding its listed indicators does not confirm an environment was not accessed''). Fix: cut the sentence, or attribute and cite it to the status page.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: a4d6a2c4dc
  url_or_quote: 'actions[0] and Detection: no review of Dynamics CRM audit logs'
  summary: 'The vendor''s 30 December post lists first: ''Review Microsoft Dynamics CRM activity. Examine available CRM audit logs and other relevant activity records, to identify any unusual activity involving the ClickDimensions service user or associated application credentials'', from 16 December. Neither the entry nor its action carries it, although eSentire saw files downloaded from Dynamics 365. Add it to the action (it can replace ''secrets added to other applications'', already in Detection and the takeaway) and name it in the new section.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: a4d6a2c4dc
  url_or_quote: 'actions[0]: ''extending to Microsoft 365 audit logs where the registration held more than the Dynamics 365 System Administrator role'''
  summary: 'Dropped condition and log: the vendor''s test covers ''the ClickDimensions application registration and any associated service account'', and the extension is to ''your Microsoft Entra and Microsoft 365 audit logs''. A tenant whose service account is over-privileged would skip it. Fix: ''to Entra and Microsoft 365 audit logs where the registration or a service account held more than ...''.'
- code: F8
  category: needs-more-research
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  url_or_quote: updates[] 2026-12-31T04:48:33Z has no change line
  summary: 'The section tells a team that already worked the entry to do something different (review from 16 instead of 18 December, plus the over-privilege check); the entry is 9 days old, so a change line is due. Add change {kind: action, line: e.g. ''ClickDimensions moved the review start back to 16 December and asks over-privileged tenants to check audit logs too: re-run the review.''}.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: a54141684b
  url_or_quote: 'section: ''CISA KEV does not list either flaw as of 2026-12-31.'''
  summary: 'A KEV claim after the paragraph''s last citation, so nothing cites it (it is true: neither id is in catalogue 2026.12.30). Fix: add the CISA KEV catalogue citation (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) or cut the sentence.'
- code: F9
  category: surface-contradiction
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  url_or_quote: 'body: ''CISA''s ADP assessment on the CVE records reads exploitation none as of 2026-12-15''; sourcing_note says the same; this fire set cisa-kev on all three CVEs'
  summary: 'CISA added CVE-2026-13403, CVE-2026-107105 and CVE-2026-107101 to KEV on 2026-12-30, and the entry now cites that feed, but its text still gives ''exploitation none'' as CISA''s view and leaves open which CVE was exploited; the internal record resolves this silently. Fix: one dated clause in the main analysis and sourcing_note saying CISA listed all three on 30 December (through a reader-facing record).'
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: '''VulnCheck now lists the login bypass in its known-exploited database''; ''[Webmin, 2026-11-16]'' for a flaw fixed in the 26 December 2.690'
  summary: Both are living pages whose labels predate the state reported. Name the read day in the prose ('as of 31 December, VulnCheck lists ...'; 'Webmin's security page, read 31 December, also lists ...').
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: 'updates[] summary: ''VulnCheck now lists the login bypass in its known-exploited database, and Webmin 2.690 fixes it.'''
  summary: The record summary omits the second CVE this fire added to the entry and section (CVE-2026-158983, sudo-check bypass). Add one clause.
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: https://webmin.com/security/
  summary: 'Page advisory: webmin.com/security carries a section headed ''Instructions for AI agents'' (guidance for agents verifying and reporting findings, pointing to AGENTS.md). Read as data only and not followed; the entry takes nothing from it. No change to the entry needed.'
```

## Retro

The scope rows with no passage at all (a76c3f0483, 1d14e078c7) were both defects; marking them "no matching passage on page" would send a verifier there first.
Raw .html.txt greps and the GitHub extract dumped about 90 KB of inline SVG into one saved output; a line cap on the raw-page copy would avoid it.
Ubiquiti bulletin 075 is a script shell to every transport and the reader key balance is exhausted (HTTP 402), so the vendor primary could not be read.
