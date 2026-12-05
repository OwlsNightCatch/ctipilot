# S1#2
title: 'Zimbra Collaboration Suite: Rapid7 CNA records add 24 CVE ids (CVE-2026-137834 to -137857), 22 with no confirmed
  fix in ZCS 10.1.22, public Metasploit modules ship, and BSI, NCSC-NL and CERT-FR roll up the batch with conflicting
  version ranges'
sources:
- url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  publisher: Rapid7 (Jonah Burgess), Zimbra vulnerability tracker README, a living document without a printed date
  date: '2026-12-03'
  role: primary
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284
  publisher: ENISA EUVD (record assigned by Rapid7 as CNA)
  date: '2026-12-03'
  role: corroborating
- url: https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json
  publisher: BSI CERT-Bund (WID-SEC-2026-4985)
  date: '2026-12-03'
  role: corroborating
- url: https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json
  publisher: NCSC-NL (NCSC-2026-0531)
  date: '2026-12-04'
  role: corroborating
- url: https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/
  publisher: CERT-FR (CERTFR-2026-AVI-1675)
  date: '2026-12-04'
  role: corroborating
- url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  publisher: Rapid7 (Metasploit wrap-up)
  date: '2026-12-04'
  role: corroborating
discovery_trace: 'first seen at: advisories-ncsc-nl (probe item NCSC-2026-0531, https://advisories.ncsc.nl/advisory?id=NCSC-2026-0531,
  read through ncsc-nl csaf) and anssi-fr (probe item CERTFR-2026-AVI-1675), bsi-de (WID-SEC-2026-4985) → pivot:
  the BSI and NCSC-NL CSAF references list the CVE-2026-1378xx ids and the Rapid7 tracker, URL https://github.com/jburgess-r7/zimbra-vulnerability-tracker
  → primary: Rapid7 tracker README, URL https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  (undated; the ids were published by Rapid7 as CNA on 2026-12-03 per https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284);
  module list from rapid7-research probe item https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release'
summary: 'Update to the Rapid7 Zimbra entry of 2026-12-02. Rapid7, acting as CNA, published CVE ids CVE-2026-137834
  to CVE-2026-137857 on 2026-12-03 for 24 further Zimbra Collaboration Suite findings from the same research, and
  its tracker README lists 22 of them as "No confirmed fix" in ZCS 10.1.22, one (CVE-2026-137847, predictable password-recovery
  codes) as fixed in 10.1.21 and one (CVE-2026-137853, a local escalation to root) as normally restricted in 10.1.21
  but reopened by the extended permission-repair path. Rapid7 rates four of the unfixed ones CVSS 3.1 9.3: stored
  XSS in the Classic client''s appointment view from a crafted resource-attendee address (CVE-2026-137834), stored
  XSS when the Attach Mail picker lists the Inbox with the Attach Mail Zimlet enabled (CVE-2026-137835) and two
  XML sanitization bypasses for attachment content (CVE-2026-137836, CVE-2026-137837); the CNA record for CVE-2026-137834
  says an unauthenticated email sender can trigger it when automatic invitation insertion and Calendar resource
  or GAL support are enabled. The unfixed set also contains a delegated-admin bypass that creates a chosen-password
  global administrator where Archiving and Discovery is enabled (CVE-2026-137848, 8.8), cross-account app-password
  and two-factor bypasses (CVE-2026-137844, CVE-2026-137845, 8.1), five local escalations to root on Ubuntu 22.04
  (CVE-2026-137850 to CVE-2026-137854, 7.3 to 7.8) and two pre-authentication denial-of-service flaws, unbounded
  GraphQL mutation aliases and AutoDiscover XML parsing (CVE-2026-137856, CVE-2026-137857, 7.5). Rapid7 says ZCS
  10.1.22 only updates NGINX and its proxy packages, leaving the application packages relevant to these findings
  unchanged from 10.1.21. Rapid7''s wrap-up of 2026-12-04 also lists new public Metasploit modules for Zimbra: a
  DeployZimlet remote code execution module (administrator-authorized, needs server-side Zimlet JSP execution enabled)
  and an authenticated EWS FindItem cross-mailbox read module for CVE-2026-10631 (fixed in 10.1.20); the tracker
  lists further modules for CVE-2026-93637 and CVE-2026-73571. National CERTs rolled the batch up: BSI''s WID-SEC-2026-4985
  (2026-12-03) carries aggregate severity "kritisch" and names privilege escalation to root or global administrator,
  user impersonation and code execution as root or user among the effects; NCSC-NL''s NCSC-2026-0531 (2026-12-04)
  says Zimbra fixed several flaws "specifically in versions 10.1.0 through 10.1.21"; CERT-FR''s AVI-1675 (2026-12-04)
  lists Zimbra Collaboration versions before 10.1.22 as affected. These scopes conflict with Rapid7''s reading that
  10.1.22 is still affected, and the CNA record for CVE-2026-137834 itself says ZCS 10.1.0 through 10.1.21 are affected;
  treat 10.1.22 as not fixed for the unfixed set until Zimbra says otherwise. No source read this run reports exploitation
  of these 24 ids and none is in KEV.

  '
claims:
- text: 'Rapid7 tracker: CVE-2026-137834, stored XSS in Classic''s appointment view from a resource attendee, 10.1.0
    to 10.1.22, no confirmed fix'
  kind: claim
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: Stored XSS | Execute script from a resource attendee in Classic’s appointment view | 10.1.0–10.1.22 in
    the Classic Web Client | No confirmed fix
- text: 'Rapid7 tracker: ZCS 10.1.22 updates NGINX and proxy packages, application packages relevant to the findings
    are unchanged from 10.1.21'
  kind: claim
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: The application packages and proxy configuration relevant to these findings are unchanged from 10.1.21.
- text: 'Rapid7 tracker: CVE-2026-137848 creates a chosen-password global administrator where Archiving and Discovery
    is enabled, no confirmed fix'
  kind: claim
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: Create a chosen-password global administrator | 10.1.0–10.1.22 with Archiving and Discovery enabled |
    No confirmed fix
- text: 'Rapid7 tracker: CVE-2026-137850 local privilege escalation to root on Ubuntu 22.04, no confirmed fix'
  kind: claim
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: Gain ownership of a root file through the service lifecycle | 10.1.0–10.1.22 on Ubuntu 22.04 | No confirmed
    fix
- text: 'Rapid7 tracker: CVE-2026-137856 pre-authentication denial of service through GraphQL mutation aliases,
    no confirmed fix'
  kind: claim
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: Exhaust resources with unbounded GraphQL mutation aliases | 10.1.0–10.1.22 with GraphQL enabled | No
    confirmed fix
- text: 'Rapid7 tracker: CVE-2026-137857 pre-authentication denial of service in AutoDiscover XML parsing, no confirmed
    fix'
  kind: claim
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: Exhaust CPU in AutoDiscover XML parsing | 10.1.0–10.1.22 | No confirmed fix
- text: 'Rapid7 tracker: CVE-2026-137847 predictable recovery codes fixed in 10.1.21'
  kind: claim
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: Predict a victim recovery code and take over the account | 10.1.0–10.1.20 with password recovery enabled
    | 10.1.21
- text: 'Rapid7 tracker: CVE-2026-137853 root-owned helper replacement is normally restricted in 10.1.21 but reopened
    by extended repair'
  kind: claim
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: 10.1.21 normally restricts ownership; extended repair reopens it
- text: Rapid7 tracker lists a Metasploit scanner module for CVE-2026-93637 (GraphQL brute force)
  kind: fact
  owner: Rapid7
  source_url: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
  passage: auxiliary/scanner/http/zimbra_graphql_brute
- text: 'Rapid7 CNA record for CVE-2026-137834: unauthenticated email sender, crafted iCalendar RESOURCE attendee
    address, payload runs when the recipient opens the event'
  kind: claim
  owner: Rapid7 (CNA)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284
  passage: allows an unauthenticated email sender to execute JavaScript through a crafted iCalendar RESOURCE attendee
    address
- text: Rapid7 CNA record scopes CVE-2026-137834 to ZCS 10.1.0 through 10.1.21
  kind: claim
  owner: Rapid7 (CNA)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284
  passage: ZCS 10.1.0 through 10.1.21 are affected.
- text: EUVD record for CVE-2026-137834 published 2026-12-03 with Rapid7 as assigner
  kind: fact
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284
  passage: 'Assigner: rapid7. Published Dec 3, 2026, 12:07:02 PM'
- text: BSI WID-SEC-2026-4985 rates the Zimbra roll-up kritisch
  kind: assessment
  owner: BSI CERT-Bund
  source_url: https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json
  passage: "aggregate_severity\" : {\n      \"text\" : \"kritisch\""
- text: BSI lists privilege escalation to root or global administrator among the effects
  kind: claim
  owner: BSI CERT-Bund
  source_url: https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json
  passage: Ein Angreifer kann mehrere Schwachstellen in Synacor Zimbra Collaboration Suite ausnutzen, um Sicherheitsmaßnahmen
    zu umgehen, Berechtigungen auf Root- oder globale Administratorebene zu erweitern
- text: NCSC-NL states Zimbra fixed several flaws specifically in versions 10.1.0 through 10.1.21
  kind: claim
  owner: NCSC-NL
  source_url: https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json
  passage: Zimbra heeft meerdere kwetsbaarheden verholpen in Zimbra Collaboration Suite, specifiek in versies 10.1.0
    tot en met 10.1.21.
- text: CERT-FR lists Zimbra Collaboration versions before 10.1.22 as affected
  kind: claim
  owner: CERT-FR
  source_url: https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/
  passage: Zimbra Collaboration versions antérieures à 10.1.22
- text: 'Rapid7 wrap-up: Zimbra DeployZimlet RCE module abuses the administrator-authorized DeployZimletRequest
    when server-side Zimlet JSP execution is enabled'
  kind: fact
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: Rounding out the ETR modules is a Zimbra DeployZimlet RCE that abuses the administrator-authorized `DeployZimletRequest`
    operation when server-side Zimlet JSP execution is enabled on the target.
- text: 'Rapid7 wrap-up: authenticated EWS FindItem cross-mailbox module for CVE-2026-10631'
  kind: fact
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: Adds an authenticated auxiliary module for CVE-2026-10631, the Zimbra EWS `FindItem` cross-mailbox authorization
    bypass.
evidence: []
region_nexus: global; Zimbra Collaboration Suite is widely self-hosted by European public bodies, and three European
  national CERTs (BSI, NCSC-NL, CERT-FR) issued roll-ups in the window
primary_sector_nexus: 'direct product class: self-hosted groupware and mail at public administrations; Swiss deployment
  count not established'
sector: public-sector
cves:
- CVE-2026-137834
- CVE-2026-137835
- CVE-2026-137836
- CVE-2026-137837
- CVE-2026-137838
- CVE-2026-137839
- CVE-2026-137840
- CVE-2026-137841
- CVE-2026-137842
- CVE-2026-137843
- CVE-2026-137844
- CVE-2026-137845
- CVE-2026-137846
- CVE-2026-137847
- CVE-2026-137848
- CVE-2026-137849
- CVE-2026-137850
- CVE-2026-137851
- CVE-2026-137852
- CVE-2026-137853
- CVE-2026-137854
- CVE-2026-137855
- CVE-2026-137856
- CVE-2026-137857
techniques:
- T1190
- T1059.007
- T1068
- T1098
- T1078
affected_products:
- Zimbra Collaboration Suite 10.1.0 to 10.1.22 (Rapid7 tracker)
entity_keys:
- product:zimbra-collaboration
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: MEDIUM
novelty: update-of:2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
extended_notes: 'What moves a defender''s work: (1) the unfixed population is 22 more flaws than the entry''s nine,
  including four more CVSS 9.3 browser-side flaws and five root escalations on Ubuntu 22.04; (2) the national CERTs''
  "fixed in 10.1.21 or 10.1.22" phrasing is not what Rapid7 reports, so upgrading to 10.1.22 closes the earlier
  10.1.17 to 10.1.21 fixes but not this set; (3) public Metasploit modules now exist for the Zimbra EWS read and
  DeployZimlet paths. Hardening levers named by the tracker rows: the unfixed XSS and bypass rows are scoped to
  features that can be switched off or are not default (Attach Mail Zimlet, Archiving and Discovery, GraphQL, two-factor
  and app-password features, Network HSM and object-store licence features, the Classic or Standard HTML client),
  so inventory those switches first. Detection concepts tied to the mechanism: Zimbra audit and mailbox logs for
  new global administrator accounts or delegated-admin role changes, app-password creation and two-factor setting
  changes by an account other than its owner, and mailbox delegation grants created through the legacy GrantPermission
  operation (CVE-2026-137843, 8.1); web logs for oversized GraphQL requests and for bursts of AutoDiscover XML posts.
  Contradiction held open: Rapid7 (10.1.0 to 10.1.22 affected) against NCSC-NL and EUVD (through 10.1.21) and CERT-FR
  (before 10.1.22).

  '
# S1#2 cve_table rows
- cve: CVE-2026-137847
  product: Zimbra Collaboration Suite
  cvss: 7.5 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.20 with password recovery enabled (Rapid7 tracker)
  fixed: 10.1.21 (Rapid7 tracker)
  type: predictable recovery codes
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137834
  product: Zimbra Collaboration Suite
  cvss: 9.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: stored xss
  vector: network
  auth: pre-auth, needs user interaction
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137835
  product: Zimbra Collaboration Suite
  cvss: 9.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 with the Attach Mail Zimlet enabled (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: stored xss
  vector: network
  auth: pre-auth, needs user interaction
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137836
  product: Zimbra Collaboration Suite
  cvss: 9.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: xml sanitization bypass
  vector: network
  auth: pre-auth, needs user interaction
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137837
  product: Zimbra Collaboration Suite
  cvss: 9.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: xml sanitization bypass
  vector: network
  auth: pre-auth, needs user interaction
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137838
  product: Zimbra Collaboration Suite
  cvss: 8.7 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 in the Standard HTML client (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: stored xss
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137839
  product: Zimbra Collaboration Suite
  cvss: 8.7 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 in the Standard HTML client (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: stored xss
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137840
  product: Zimbra Collaboration Suite
  cvss: 8.7 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: stored xss
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137841
  product: Zimbra Collaboration Suite
  cvss: 8.7 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: stored xss
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137842
  product: Zimbra Collaboration Suite
  cvss: 4.7 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: external-resource policy bypass
  vector: network
  auth: pre-auth, needs user interaction
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137843
  product: Zimbra Collaboration Suite
  cvss: 8.1 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: authorization bypass
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137844
  product: Zimbra Collaboration Suite
  cvss: 8.1 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 with the applicable two-factor and app-password features enabled (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: cross-account authorization bypass
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137845
  product: Zimbra Collaboration Suite
  cvss: 8.1 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: authentication-boundary bypass
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137846
  product: Zimbra Collaboration Suite
  cvss: 6.8 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.17–10.1.22 for the patched delegated SaveDraftRequest path (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: delegation authorization bypass
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137848
  product: Zimbra Collaboration Suite
  cvss: 8.8 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 with Archiving and Discovery enabled (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: delegated-admin authorization bypass
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137849
  product: Zimbra Collaboration Suite
  cvss: 8.1 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 with the applicable Network HSM and object-store licence features enabled (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: delegated-admin authorization bypass
  vector: network
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137850
  product: Zimbra Collaboration Suite
  cvss: 7.8 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: local privilege escalation
  vector: local
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137851
  product: Zimbra Collaboration Suite
  cvss: 7.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: local privilege escalation
  vector: local
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137852
  product: Zimbra Collaboration Suite
  cvss: 7.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.7–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: local privilege escalation
  vector: local
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137853
  product: Zimbra Collaboration Suite
  cvss: 7.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.20; conditional on 10.1.21–10.1.22 (Rapid7 tracker)
  fixed: 10.1.21 normally restricts ownership; extended repair reopens it (Rapid7 tracker)
  type: local privilege escalation
  vector: local
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137854
  product: Zimbra Collaboration Suite
  cvss: 7.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: local privilege escalation
  vector: local
  auth: authenticated (low privilege)
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137855
  product: Zimbra Collaboration Suite
  cvss: 4.3 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: html sanitizer bypass
  vector: network
  auth: pre-auth, needs user interaction
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137856
  product: Zimbra Collaboration Suite
  cvss: 7.5 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 with GraphQL enabled (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: pre-authentication denial of service
  vector: network
  auth: pre-auth
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md
- cve: CVE-2026-137857
  product: Zimbra Collaboration Suite
  cvss: 7.5 (CVSS 3.1, Rapid7 as CNA)
  epss: null
  kev: not in KEV
  exploited: no source read in this run reports exploitation
  affected: 10.1.0–10.1.22 (Rapid7 tracker)
  fixed: No confirmed fix (Rapid7 tracker)
  type: pre-authentication denial of service
  vector: network
  auth: pre-auth
  source: https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md

# S2#2
title: 'CODESYS Control CVE-2026-127148: CSIRT Italia now flags a public proof of concept, while the discoverer
  says it withholds exploit details; 1,094 controllers exposed, none of the 417 with a known version patched'
sources:
- url: https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148
  publisher: CSIRT Italia (ACN), alert AL04/261204/CSIRT-ITA
  date: '2026-12-04'
  role: primary
- url: https://plc2shell.com/en/plc2shell-vulnerability/
  publisher: Limes Security GmbH (discoverer, PLC2Shell project)
  date: '2026-12-02'
  role: primary
- url: https://plc2shell.com/en/plc2shell-vulnerability/internet-exposure/
  publisher: Limes Security GmbH
  date: '2026-12-03'
  role: corroborating
- url: https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html
  publisher: Ostorlab
  date: '2026-12-03'
  role: corroborating
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145
  publisher: ENISA EUVD
  date: '2026-11-30'
  role: corroborating
- url: https://www.ncsc.gov.ie/pdfs/2612040292_CVE-2026-127148.pdf
  publisher: NCSC Ireland
  date: '2026-12-04'
  role: corroborating
- url: https://www.cyberattaque.org/plc2shell-faille-codesys-automates-industriels-cve-2026-127148/
  publisher: Cyberattaque.org
  date: '2026-12-04'
  role: corroborating
discovery_trace: 'first seen at: csirt-acn-it, probe item 2026-12-04 ''CODESYS: disponibile PoC per lo sfruttamento
  della CVE-2026-127148'', URL https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148
  → pivot: cyberattaque-org probe item naming PLC2SHELL, URL https://www.cyberattaque.org/plc2shell-faille-codesys-automates-industriels-cve-2026-127148/
  → WebSearch ("PLC2SHELL" Limes Security CODESYS 2026) → primary: Limes Security, URL https://plc2shell.com/en/plc2shell-vulnerability/
  ; vendor-side record CERT@VDE VDE-2026-169 (URL https://www.certvde.com/en/advisories/VDE-2026-169/) already on
  the prior entry; NCSC-IE pdf from the ncsc-ie probe'
summary: 'Delta on the existing entry for CODESYS Control CVE-2026-127148 (unauthenticated out-of-bounds write in
  the online-service packet handling of the CmpChannelMgr and CmpChannelMgrEmbedded components, CVSS 3.1 9.8 per
  CERT@VDE, CVSS 4.0 9.3 and EPSS 0.97 in the EUVD record, not in CISA KEV as of the 2026-12-04 catalogue). New
  in the window: CSIRT Italia alert AL04/261204 of 2026-12-04 states that a proof of concept for this CVE "is publicly
  available" and ticks "PoC present" and "exploitation: none" in its table. The discoverer, Limes Security (PLC2Shell
  project, about 40 CODESYS flaws, eleven published by CERT@VDE on 24 and 30 November), published on 2026-12-02
  that it demonstrated code execution on Windows, Linux and VxWorks runtimes and on a Schneider Electric Modicon
  M241, and says it is intentionally withholding exploitation details; Ostorlab (2026-12-03) reports no public exploit
  code and no in-the-wild exploitation. The three statements conflict on PoC availability and no URL of the PoC
  was found, so the PoC flag is the authority''s claim without a visible artefact. Limes adds that in its lab the
  compromise persisted across restarts until the firmware was reflashed, that most plants cannot verify what a controller
  executes, and that integrity checks of controller and application belong in the response after patching; hardware
  PLCs wait for the device maker''s firmware. Limes'' own scan counted 1,094 confirmed CODESYS controllers reachable
  from the internet in 43 countries, and none of the 417 with a determinable version was patched. Fixed: 3.5.22.50
  for the Windows and RTE products and toolkits; Linux, ARM and PLC-vendor runtimes (PFC100, PFC200, PLCnext, Raspberry
  Pi, WAGO touch panels and others) from 4.24.0.0, which CODESYS plans for December 2026.

  '
claims:
- text: CSIRT Italia states a proof of concept for CVE-2026-127148 is publicly available
  kind: claim
  owner: CSIRT Italia (ACN)
  source_url: https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148
  passage: per la quale un Proof of Concept (PoC) è disponibile pubblicamente in rete
- text: 'CSIRT Italia: vendor plans 4.24.0.0 for December 2026'
  kind: fact
  owner: CSIRT Italia (ACN)
  source_url: https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148
  passage: Il vendor prevede il rilascio delle versioni 4.24.0.0 nel mese di dicembre 2026.
- text: CSIRT Italia recommends updating to 3.5.22.50 and, until 4.24.0.0, restricting the online protocol with
    firewalls and segmentation
  kind: fact
  owner: CSIRT Italia (ACN)
  source_url: https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148
  passage: limitare, mediante firewall e segmentazione di rete, l’accesso ai servizi del protocollo online CODESYS
- text: The flaw is an out-of-bounds write from missing packet-length checks in CmpChannelMgr and CmpChannelMgrEmbedded,
    exploitable by an unauthenticated remote attacker with a crafted packet
  kind: fact
  owner: ENISA EUVD (CNA CERT@VDE text)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145
  passage: By sending a specially crafted packet, an unauthenticated remote attacker can exploit this flaw to execute
    arbitrary code on the affected product.
- text: Limes Security is intentionally withholding exploitation details
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: We are intentionally withholding exploitation details while affected products are being updated.
- text: Limes demonstrated code execution on Windows, Linux and VxWorks runtimes and on a Schneider Electric Modicon
    M241
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: we demonstrated code execution on Windows, Linux and VxWorks runtimes, as well as on a Schneider Electric
    Modicon M241.
- text: On Limes' lab devices persistence survived a restart and stayed until the firmware was reflashed
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: we were able to establish persistence that survives a restart and remains on the controller until the
    firmware is reflashed
- text: 'Limes: patching alone does not answer what a controller executes; integrity checks belong in the response'
  kind: assessment
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: Patching alone does not answer that question. Integrity checks of the controller and its application
    belong in the response.
- text: On hardware PLCs operators cannot patch the runtime themselves and wait for the device maker's update
  kind: fact
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: Operators can't patch it themselves and have to wait for the device manufacturer's update.
- text: Limes' scan found 1,094 CODESYS devices reachable directly from the internet
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: Our own scan found 1,094 CODESYS devices reachable directly from the internet.
- text: None of the 417 exposed controllers with a known version is patched, in 43 countries
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/internet-exposure/
  passage: of 417 with a known version are patched
- text: Ostorlab reports no in-the-wild exploitation, no public exploit code and no KEV listing as of 2026-12-03
  kind: claim
  owner: Ostorlab
  source_url: https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html
  passage: No in-the-wild exploitation or public exploit code is reported, and the CVE is not in CISA KEV as of
    2026-12-03.
evidence:
- quote: per la quale un Proof of Concept (PoC) è disponibile pubblicamente in rete
  attribution: CSIRT Italia (ACN), alert AL04/261204/CSIRT-ITA, 2026-12-04
  source_url: https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148
- quote: We are intentionally withholding exploitation details while affected products are being updated.
  attribution: Limes Security, 2026-12-02
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
- quote: No in-the-wild exploitation or public exploit code is reported, and the CVE is not in CISA KEV as of 2026-12-03.
  attribution: Ostorlab, 2026-12-03
  source_url: https://blog.ostorlab.co/codesys-control-runtime-pre-auth-rce-cve-2026-127148.html
region_nexus: Europe-wide; Limes (Austria) and CSIRT Italia, no Swiss victim; CODESYS runtimes sit in Swiss building
  automation, water and process controllers sold under other brands (WAGO, Phoenix Contact, Schneider and others
  named by the sources)
primary_sector_nexus: indirect (communal water, building and traffic automation; the sources name no Swiss public
  body)
sector: public-sector
cves:
- CVE-2026-127148
techniques:
- T1190
affected_products:
- CODESYS Control RTE (SL)
- CODESYS Control Win (SL)
- CODESYS Control for Linux SL
- CODESYS Control for PFC100/PFC200 SL
- CODESYS Control for PLCnext SL
- CODESYS Control for Raspberry Pi SL
- CODESYS Development System 3
- CODESYS Edge Gateway
- CODESYS Safety SIL2
entity_keys:
- product:codesys-control-rte-sl
- product:codesys-control-win-sl
- product:codesys-control-for-linux-sl
- product:codesys-control-for-pfc200-sl
- product:codesys-control-for-plcnext-sl
new_entities:
- key: trend:plc2shell-codesys-vulnerability-research
  type: trend
  name: PLC2Shell (Limes Security CODESYS research)
  aliases:
  - PLC2SHELL
  summary: Limes Security's research project that found about 40 vulnerabilities in the CODESYS Control runtime,
    visualization and engineering components, headline CVE-2026-127148 (Limes Security, 2026-12-02).
relation_suggestions:
- subject: trend:plc2shell-codesys-vulnerability-research
  object: product:codesys-control-rte-sl
  basis: Limes Security states its PLC2Shell project found CVE-2026-127148 in the CODESYS Control Runtime (Limes
    Security, 2026-12-02)
verification: CONTRADICTED
confidence: MEDIUM
novelty: update-of:2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
extended_notes: 'Only the PoC status is contradicted (CSIRT Italia: public PoC present; Limes: withholds details;
  Ostorlab: no public exploit code; Cyberattaque.org repeats that details are kept confidential). The affected and
  fixed versions, the exposure count and the persistence statement each rest on the discoverer or the vendor record
  and are consistent across sources. CSIRT Italia''s alert gives no PoC URL and its table lists "exploitation" as
  not present. Detection and hardening concept: CODESYS online-service and visualization ports on any controller
  or soft PLC reachable beyond the engineering VLAN (flow logs for connections to the controller from hosts that
  are not the engineering workstation); after patching a Windows soft PLC, verify the controller application against
  the engineering project (Limes says compromise can persist across restarts on hardware controllers). Hardware
  PLCs: ask the maker for the CODESYS runtime build, since devices are often sold under the maker''s brand.

  '
cve_table_note: see top-level cve_table
# S2#2 cve_table rows
- cve: CVE-2026-127148
  product: CODESYS Control runtime (26 products, 13 Windows/RTE and 13 Linux/ARM/embedded)
  cvss: 3.1 9.8 (CERT@VDE); 4.0 9.3 (EUVD)
  epss: 0.97 (EUVD)
  kev: not in KEV (catalogue 2026-12-04, cisa-kev)
  exploited: none reported; PoC flagged present by CSIRT Italia, contradicted by Limes and Ostorlab
  affected: Windows/RTE products and toolkits 3.0.0.0 to before 3.5.22.50; Linux, ARM and PLC-vendor runtimes 3.5.0.0
    to before 4.24.0.0
  fixed: 3.5.22.50 (Windows/RTE products); 4.24.0.0 for Linux, ARM and PLC-vendor runtimes planned for December
    2026, so unfixed today
  type: out-of-bounds write (CmpChannelMgr, CmpChannelMgrEmbedded)
  vector: network, crafted CODESYS online-service packet
  auth: none
  source: CERT@VDE VDE-2026-169 via EUVD-2026-138145 and CSIRT Italia AL04/261204

# S3#2
title: 'PLC2Shell: Limes Security demonstrates a reliable CODESYS Control RCE (CVE-2026-127148) on Windows, Linux,
  VxWorks and a Modicon M241, claims persistence that survives restart, counts 1,094 exposed controllers and none
  patched'
sources:
- url: https://plc2shell.com/en/plc2shell-vulnerability/
  publisher: Limes Security GmbH
  date: '2026-12-02'
  role: primary
- url: https://plc2shell.com/en/plc2shell-vulnerability/internet-exposure/
  publisher: Limes Security GmbH (scan data by AlphaStrike)
  date: '2026-12-03'
  role: primary
- url: https://www.certvde.com/en/advisories/VDE-2026-169/
  publisher: CERT@VDE (CODESYS GmbH advisory)
  date: '2026-11-30'
  role: corroborating
- url: https://www.darkreading.com/ics-ot-security/millions-plcs-risk-40-codesys-bugs
  publisher: Dark Reading
  date: '2026-12-04'
  role: secondary
discovery_trace: 'first seen at: darkreading, URL https://www.darkreading.com/ics-ot-security/millions-plcs-risk-40-codesys-bugs
  → pivot: Limes Security PLC2Shell page, URL https://plc2shell.com/en/plc2shell-vulnerability/ (linked in the article)
  → primary: CERT@VDE advisory, URL https://www.certvde.com/en/advisories/VDE-2026-169/ (linked from the Limes page)'
summary: 'Dark Reading''s 2026-12-04 article led to the discoverer''s own page: Limes Security says its PLC2Shell
  research found about 40 vulnerabilities in CODESYS Control, CODESYS Visualization and the engineering components,
  of which eleven were published by CERT@VDE on 2026-11-24 and 2026-11-30. The covered entry already carries CVE-2026-127148
  (CVSS 3.1 9.8, an unauthenticated out-of-bounds write in the CmpChannelMgr and CmpChannelMgrEmbedded components
  reached through the CODESYS online protocol, VDE-2026-169). New in the discoverer''s account: Limes says it built
  a reliable exploit that works with ASLR enabled and demonstrated code execution on Windows, Linux and VxWorks
  runtimes and on a Schneider Electric Modicon M241, withholding the details while products are updated. Limes also
  claims that on its lab devices it established persistence that survives a restart and stays on the controller
  until the firmware is reflashed, and concludes that integrity checks of the controller and its application belong
  in the response because patching alone does not answer what a controller is running. Nozomi Networks'' Luca Borzacchiello
  is credited with finding the CODESYS Control flaws independently. Limes'' own internet scan found 1,094 confirmed
  CODESYS controllers in 43 countries, and of 417 with a readable runtime version none was on a fixed version. Fixes
  exist for the Windows-based runtimes (3.5.22.50), while CERT@VDE states the Linux, ARM and PLC-vendor runtimes
  (4.24.0.0) are planned for December 2026, so hardware PLCs wait for each manufacturer''s firmware. Neither Limes
  nor VDE reports exploitation in the wild.

  '
claims:
- text: Limes Security found about 40 CODESYS vulnerabilities (project PLC2Shell); the first eleven were published
    by CERT@VDE on 2026-11-24 and 2026-11-30
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: The first eleven vulnerabilities were published by CERT@VDE on November 24 and 30, 2026.
- text: Limes demonstrated code execution on Windows, Linux, VxWorks and a Schneider Electric Modicon M241
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: During our research, we demonstrated code execution on Windows, Linux and VxWorks runtimes, as well as
    on a Schneider Electric Modicon M241.
- text: Limes built a reliable exploit that works with ASLR enabled and withholds the details
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: We have developed a reliable exploit that works even when modern protections, including ASLR, are enabled.
- text: Limes claims persistence on lab devices that survives a restart until the firmware is reflashed
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: On the devices in our lab, we were able to establish persistence that survives a restart and remains
    on the controller until the firmware is reflashed.
- text: Limes says integrity checks of the controller and its application belong in the response
  kind: assessment
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: Patching alone does not answer that question. Integrity checks of the controller and its application
    belong in the response.
- text: Nozomi Networks' Luca Borzacchiello found the CODESYS Control flaws independently
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: The CODESYS Control vulnerabilities were also found independently by Luca Borzacchiello (Nozomi Networks).
- text: Limes' scan found 1,094 CODESYS devices reachable from the internet
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: Our own scan found **1,094 CODESYS devices** reachable directly from the internet.
- text: Limes' exposure page reports confirmed CODESYS controllers, not just open ports
  kind: claim
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/internet-exposure/
  passage: These are confirmed CODESYS controllers, not just open ports.
- text: Fixed versions exist for the Windows-based products; the Linux runtimes are planned for December 2026
  kind: fact
  owner: Limes Security
  source_url: https://plc2shell.com/en/plc2shell-vulnerability/
  passage: Fixed versions are available for the Windows-based products and CODESYS Visualization; the update for
    the Linux-based runtimes is planned for December 2026.
- text: 'CERT@VDE: the vulnerable components are CmpChannelMgr and CmpChannelMgrEmbedded, an out-of-bounds write
    on online service packets'
  kind: fact
  owner: CERT@VDE / CODESYS GmbH
  source_url: https://www.certvde.com/en/advisories/VDE-2026-169/
  passage: The CmpChannelMgr and CmpChannelMgrEmbedded components of the CODESYS Control runtime system performs
    improper length checking when handling online service packets, resulting in an out-of-bounds write.
- text: 'CERT@VDE: the Linux, ARM and PLC-vendor runtimes update to 4.24.0.0, planned December 2026'
  kind: fact
  owner: CERT@VDE / CODESYS GmbH
  source_url: https://www.certvde.com/en/advisories/VDE-2026-169/
  passage: Update the following products to version 4.24.0.0. The release of this version is planned in December
    2026.
- text: 'CERT@VDE mitigation: restrict the online protocol services with firewalls and segmentation'
  kind: fact
  owner: CERT@VDE / CODESYS GmbH
  source_url: https://www.certvde.com/en/advisories/VDE-2026-169/
  passage: Restrict network access to the CODESYS online protocol services using firewalls and network segmentation.
- text: 'Dark Reading: more than 10 million devices run CODESYS'
  kind: claim
  owner: Dark Reading
  source_url: https://www.darkreading.com/ics-ot-security/millions-plcs-risk-40-codesys-bugs
  passage: Overall, more than 10 million devices in the field today utilize CODESYS.
evidence: []
region_nexus: Global OEM runtime; CODESYS controllers sit in Swiss building automation, water, energy and machine
  builders (embedded under many device brands, so operators may not know they run it). Limes counts 1,094 internet-reachable
  controllers in 43 countries, with no per-country figure readable in the cached page.
primary_sector_nexus: indirect (OT in water, energy, building automation; no Swiss deployment named)
sector: public-sector OT and critical infrastructure
cves:
- CVE-2026-127148
- CVE-2026-127149
- CVE-2026-127147
- CVE-2026-127150
- CVE-2026-127146
- CVE-2026-127167
- CVE-2026-127168
techniques:
- T1190
affected_products:
- CODESYS Control RTE (SL)
- CODESYS Control Win (SL)
- CODESYS Control for Linux SL
- CODESYS Control for PFC100/PFC200 SL
- CODESYS Control for PLCnext SL
- CODESYS Safety SIL2
- CODESYS Visualization
entity_keys:
- product:codesys-control-rte-sl
- product:codesys-control-win-sl
- product:codesys-control-for-linux-sl
- product:codesys-control-for-pfc200-sl
- product:codesys-control-for-plcnext-sl
new_entities:
- key: trend:plc2shell-codesys-control-pre-auth-rce
  type: trend
  name: PLC2Shell
  aliases:
  - PLC2Shell research project
  summary: Limes Security's name for its research that found about 40 CODESYS vulnerabilities, led by the pre-auth
    RCE CVE-2026-127148 (Limes Security, 2026-12-02).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: MEDIUM
novelty: update-of:2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
extended_notes: 'Delta over the covered entry: discoverer-side exploit reliability (ASLR on), the four demonstrated
  platforms, the persistence-until-reflash claim (Limes lab devices only, other devices "may be affected in the
  same way"), the second independent finder, the 1,094-controller scan with zero of 417 versioned devices fixed,
  and the further CVEs of VDE-2026-170. Everything about exploit and persistence is the discoverer''s claim; no
  third party reproduces it and no source reports exploitation in the wild. Detection concept: PLC integrity (program
  checksum and firmware hash against a known-good baseline) and online-protocol traffic from hosts other than the
  engineering workstation; the protocol port and the firewall rule are in VDE-2026-169''s mitigation.

  '

# S3#1
title: Chrome will stop trusting CA keys that use ECDSA P-256 on 2027-03-15; sites whose chain contains one get
  a full-page warning, Let's Encrypt and Mozilla move to P-384
sources:
- url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
  publisher: Google Chrome Security Team
  date: '2026-12-03'
  role: primary
- url: https://ctlogs.dev/blog/post-quantum-tls-certificates
  publisher: ctlogs.dev (French certificate-transparency search service)
  date: '2026-12-03'
  role: corroborating
- url: https://blog.mozilla.org/en/mozilla/post-quantum-transition/
  publisher: Mozilla
  date: '2026-12-03'
  role: corroborating
- url: https://letsencrypt.org/2026/12/03/crypto-algorithms
  publisher: Let's Encrypt
  date: '2026-12-03'
  role: corroborating
- url: https://status.pki.goog/incidents/VSQyEJ7pzBoGYGBAkbUG
  publisher: Google Trust Services status dashboard
  date: '2026-12-03'
  role: corroborating
- url: https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html
  publisher: The Hacker News
  date: '2026-12-04'
  role: secondary
- url: https://www.helpnetsecurity.com/2026/12/04/google-chrome-ca-trust-changes/
  publisher: Help Net Security
  date: '2026-12-04'
  role: secondary
discovery_trace: 'first seen at: hackernews, URL https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html
  (also helpnetsecurity probe, URL https://www.helpnetsecurity.com/2026/12/04/google-chrome-ca-trust-changes/) →
  primary: Google Chrome Security Team, URL https://blog.google/security/keeping-https-connections-safe-in-chrome/
  (link in the Hacker News article) → corroborating: Mozilla, URL https://blog.mozilla.org/en/mozilla/post-quantum-transition/;
  Let''s Encrypt, URL https://letsencrypt.org/2026/12/03/crypto-algorithms; Google Trust Services, URL https://status.pki.goog/incidents/VSQyEJ7pzBoGYGBAkbUG;
  ctlogs.dev, URL https://ctlogs.dev/blog/post-quantum-tls-certificates (all linked from the Hacker News article)'
summary: 'Google''s Chrome Security Team announced on 2026-12-03 (page revised 2026-12-04) that from 2027-03-15
  Chrome will stop trusting certification-authority keys that use ECDSA P-256 (secp256r1): a site whose TLS chain
  contains such a CA key gets a full-page interstitial and needs a certificate from a CA without a P-256 key, ideally
  a CNSA 1.0 compliant one. The trigger is the CA key anywhere in the chain (intermediates included), not the site''s
  own leaf key, which Google separately urges operators to move off P-256 and pair with hybrid X25519MLKEM768 key
  agreement. Google says it has contacted all affected CAs and has published no list of them. Google Trust Services
  moved the same day (RSA chain under GTS R1 becomes its default issuance, the P-256 intermediates are discouraged
  and being phased out by about 2026-12-11), Let''s Encrypt states its roots and intermediates are 384-bit and recommends
  ACME clients default to P-384 or 3072-bit RSA, and Mozilla says it is evaluating interim mitigations against P-256
  in the Web PKI without a date. ctlogs.dev (certificate counts, one month, a lower bound) reports that 64 issuing
  CAs with P-256 keys signed 27.5% of November''s new TLS certificates and names Google Trust Services WE1, ZeroSSL
  ECC DV SSL CA 2, Cloudflare TLS Issuing ECC CA 3 and 4, Sectigo DV E36 and an Amazon ECDSA 256 intermediate. The
  backdrop is the NSA''s 2026-12-02 advice to move to post-quantum cryptography after undisclosed AI-lab cryptanalysis
  findings. The Hacker News writes that none of the public statements establishes a practical attack on P-256 and
  that Chrome claims none exists, and the ONCD, NSA and CISA joint statement says the advances do not present an
  immediate and widespread threat. The decision for a defender is therefore an operational deadline for web operators,
  not an exploitation event: every public hostname whose chain contains a P-256 CA key (a common default for ECDSA
  certificates issued through Google, Cloudflare, ZeroSSL, Sectigo and Amazon) has 101 days.

  '
claims:
- text: Chrome intends to stop trusting CA keys using ECDSA P-256 as of 2027-03-15
  kind: fact
  owner: Google Chrome Security Team
  source_url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
  passage: As of March 15, 2027, Chrome intends to stop trusting Certification Authority (CA) keys using ECDSA P-256
    (secp256r1).
- text: Affected sites get a full-page interstitial after that date
  kind: fact
  owner: Google Chrome Security Team
  source_url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
  passage: After that date, Chrome will display a full-page interstitial to users visiting sites using TLS certificates
    that chain to an ECDSA P-256 CA.
- text: A site whose certificates chain to a P-256 CA needs a new certificate
  kind: fact
  owner: Google Chrome Security Team
  source_url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
  passage: Websites whose certificates chain to a P-256 CA will need a new certificate to stay trusted by default
    in Chrome.
- text: Google has contacted all CAs that use the affected keys
  kind: claim
  owner: Google Chrome Security Team
  source_url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
  passage: We’ve communicated with all CAs using impacted keys.
- text: The trigger is the CA key in the chain, not the website's own P-256 key; Google has published no list of
    affected CAs
  kind: claim
  owner: The Hacker News (reading of Google's announcement)
  source_url: https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html
  passage: The trigger is the CA's key in the chain, not a website's own P-256 certificate key.
- text: ctlogs.dev lists the issuing intermediates whose customers need a new chain
  kind: claim
  owner: ctlogs.dev
  source_url: https://ctlogs.dev/blog/post-quantum-tls-certificates
  passage: If it is Google Trust Services WE1, ZeroSSL ECC DV SSL CA 2, Cloudflare TLS Issuing ECC CA 3 or 4, Sectigo
    Public Server Authentication CA DV E36 or an Amazon ECDSA 256 intermediate, you need a certificate from a CA
    without a P-256 key before then.
- text: 64 P-256 issuing CAs signed 27.5% of November's new TLS certificates (certificate counts, one month, direct
    signer only)
  kind: claim
  owner: ctlogs.dev, as reported by The Hacker News
  source_url: https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html
  passage: Of those, 173.2 million, or 27.5%, were signed by the 64 issuing CAs whose keys use P-256.
- text: Google Trust Services recommends RSA chains under GTS R1 and changes its default issuance profile
  kind: fact
  owner: Google Trust Services
  source_url: https://status.pki.goog/incidents/VSQyEJ7pzBoGYGBAkbUG
  passage: GTS is strongly recommending that clients migrate over to certificates using the RSA algorithm (GTS R1).
- text: Google Trust Services aims to stop issuing from the discouraged chains by the end of the following week
  kind: fact
  owner: Google Trust Services
  source_url: https://status.pki.goog/incidents/VSQyEJ7pzBoGYGBAkbUG
  passage: GTS will be limiting issuance from these chains with a goal of preventing further issuance by the end
    of next week.
- text: Let's Encrypt roots and intermediates use 384-bit ECDSA keys
  kind: fact
  owner: Let's Encrypt
  source_url: https://letsencrypt.org/2026/12/03/crypto-algorithms
  passage: Let’s Encrypt’s ECDSA roots and intermediates use 384 bit keys.
- text: Let's Encrypt recommends ACME clients default to 384-bit ECDSA certificates
  kind: fact
  owner: Let's Encrypt
  source_url: https://letsencrypt.org/2026/12/03/crypto-algorithms
  passage: We recommend that all ACME clients requesting ECDSA certificates default to requesting 384 bit certificates.
- text: Mozilla is evaluating interim mitigations against P-256 in the Web PKI and will coordinate with affected
    CAs first
  kind: fact
  owner: Mozilla
  source_url: https://blog.mozilla.org/en/mozilla/post-quantum-transition/
  passage: In parallel, we are evaluating interim mitigations to move away from weaker cryptosystems like P-256
    in the Web PKI.
- text: Mozilla says the nature of the cryptanalytic advance was not disclosed to it
  kind: assessment
  owner: Mozilla
  source_url: https://blog.mozilla.org/en/mozilla/post-quantum-transition/
  passage: The nature of the discoveries has not been disclosed to Mozilla, but we understand there has been a substantial
    advance in classical cryptanalysis of at least one widely deployed public-key cryptosystem.
- text: No public statement establishes a practical attack on P-256
  kind: assessment
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html
  passage: None of the public statements so far establish a practical attack on P-256, and Chrome's announcement
    claims none exists.
- text: ONCD, NSA and CISA assess the advances as not an immediate and widespread threat
  kind: assessment
  owner: ONCD, NSA and CISA joint statement, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html
  passage: do not present an immediate and widespread threat
evidence:
- quote: As of March 15, 2027, Chrome intends to stop trusting Certification Authority (CA) keys using ECDSA P-256
    (secp256r1).
  attribution: Google Chrome Security Team
  source_url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
- quote: Websites whose certificates chain to a P-256 CA will need a new certificate to stay trusted by default
    in Chrome.
  attribution: Google Chrome Security Team
  source_url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
region_nexus: Global browser policy. Applies to every public Swiss federal, cantonal and communal website and API
  whose served TLS chain contains an ECDSA P-256 CA key. Whether any Swiss public-sector CA (SwissSign, the federal
  PKI, hosting or CDN issuers) uses such a key was not checked this run.
primary_sector_nexus: direct (conditional on the chain of each public hostname)
sector: public-sector
cves: []
techniques: []
affected_products:
- Google Chrome (certificate validation)
- TLS certificates chaining to ECDSA P-256 CA keys
- Google Trust Services WE1 intermediate
- ZeroSSL ECC DV SSL CA 2
- Cloudflare TLS Issuing ECC CA 3 and 4
- Sectigo DV E36
- Amazon ECDSA 256 intermediates
entity_keys:
- product:google-chrome
- product:mozilla-firefox
new_entities:
- key: trend:chrome-p-256-ca-key-distrust-2027-03
  type: trend
  name: Chrome distrust of ECDSA P-256 CA keys (2027-03-15)
  aliases: []
  summary: Chrome Security Team announcement of 2026-12-03 that Chrome stops trusting CA keys using ECDSA P-256
    from 2027-03-15, issued the day after the NSA advice to move to post-quantum cryptography (Google, 2026-12-03).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'Recency: the Google post is dated 2026-12-03 and was revised 2026-12-04; the ctlogs.dev analysis
  was also revised on 2026-12-04 and the trade-press pickup is 2026-12-04. Earlier drops of the NSA advisory, the
  BACS note and the BSI release (2026-12-02 and 2026-12-04 fires) set the reopen condition "a deadline or a named
  weakness in a deployed algorithm": a dated browser deadline is the first deadline that reaches web operators,
  though it names no weakness and none is established.

  Hardening lever and hunt concept (mechanism, not from a source): for each public hostname, read the served chain
  (a TLS client that prints all certificates, or a CT-log issuer search such as ctlogs.dev) and check the public-key
  algorithm of every CA certificate in it, intermediates included; the check belongs in the certificate inventory
  of cloud load balancers, CDNs and managed-certificate services, because the issuer, not the operator, chooses
  the intermediate. The leaf key is a separate decision (Let''s Encrypt and ctlogs.dev recommend P-384 or RSA 3072,
  Certbot defaults to P-256).

  Unknowns: Google has published no list of affected CAs; Mozilla names no date; the underlying cryptanalysis is
  undisclosed, and Filippo Valsorda''s reading that 256-bit curves are weaker is his inference from the NSA wording,
  not knowledge of the finding (as relayed by The Hacker News).

  '

# S4#1
title: Infomaniak (Geneva web host) detects an unauthorised download of the daily database backups of hosted sites
  on 2026-12-04; customers get an e-mail listing each database that was 'potentially' downloaded
sources:
- url: https://fuitesinfos.fr/article/2026-12-04-infomaniak
  publisher: Fuites Infos (relays Infomaniak's customer e-mail)
  date: '2026-12-05'
  role: primary
- url: https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj
  publisher: French Breaches
  date: '2026-12-04'
  role: corroborating
- url: https://infomaniakstatus.com/fr/2ZE4rAKKx9
  publisher: Infomaniak status page (same-day shared-hosting incident, no security wording)
  date: '2026-12-04'
  role: context
discovery_trace: 'first seen at: fuitesinfos (S4 slice probe), URL https://fuitesinfos.fr/article/2026-12-04-infomaniak
  → corroborating: frenchbreaches (slice probe), URL https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj
  → context: Infomaniak status history, URL https://infomaniakstatus.com/fr/ → event page https://infomaniakstatus.com/fr/2ZE4rAKKx9.
  Infomaniak''s own customer e-mail is not public: WebSearch (''Infomaniak sauvegardes bases de données téléchargement
  non autorisé clients informés 4 décembre'' and ''Infomaniak piraté bases de données sauvegardes fuite hébergeur
  Genève'') surfaced only the September 2025 incident and support pages, and news-search for Infomaniak over 1-3
  days returns no Swiss outlet, so no primary beyond the two relays.'
summary: 'Infomaniak Network SA, the Geneva hosting provider, told its customers by e-mail on 2026-12-04 that its
  security systems detected an unauthorised download from the storage space that holds the daily copies of web-hosting
  databases (Fuites Infos, relaying the e-mail). Fuites Infos reports Infomaniak says it blocked the access at once
  and corrected the origin of the problem, and that each customer''s e-mail lists the databases that were "potentially"
  downloaded, so theft of each copy is not established. Infomaniak does not state how many customers, sites or people
  are affected, and the part of the notification Fuites Infos saw neither dates the intrusion nor names a data-protection
  authority. What a stolen copy holds depends on the site: user accounts with password hashes, form submissions,
  orders and, in many CMS and shop setups, application secrets stored in settings tables (mechanism, not a source
  statement). FrenchBreaches states the roughly 300,000 customers include public institutions in France, Switzerland
  and Belgium (FrenchBreaches'' statement, not Infomaniak''s); no source names a Swiss public body. Entry vector,
  actor, dwell time and whether data left are unknown. Both outlets relay the same customer notification, so this
  is one victim-sourced account with two carriers, not two independent sources.

  '
claims:
- text: Infomaniak informed its customers by e-mail on 2026-12-04 that an unauthorised download had taken place
    on the storage space holding the database copies
  kind: claim
  owner: Fuites Infos, relaying Infomaniak's customer e-mail
  source_url: https://fuitesinfos.fr/article/2026-12-04-infomaniak
  passage: Le 4 décembre 2026, l'hébergeur genevois a informé ses clients par courriel qu'un téléchargement non
    autorisé avait eu lieu sur l'espace où ces copies sont stockées.
- text: Each web server or hosting makes a daily copy of its databases, kept on a protected storage space
  kind: claim
  owner: Fuites Infos, relaying Infomaniak's customer e-mail
  source_url: https://fuitesinfos.fr/article/2026-12-04-infomaniak
  passage: chaque serveur ou hébergement web fait chaque jour une copie de ses bases de données
- text: Infomaniak says it blocked the access and corrected the origin of the problem
  kind: claim
  owner: Fuites Infos, relaying Infomaniak
  source_url: https://fuitesinfos.fr/article/2026-12-04-infomaniak
  passage: Infomaniak indique avoir immédiatement bloqué l'accès et corrigé l'origine du problème.
- text: Copies of the listed databases were 'potentially' downloaded; actual theft of each copy is not established
  kind: claim
  owner: Fuites Infos, relaying Infomaniak
  source_url: https://fuitesinfos.fr/article/2026-12-04-infomaniak
  passage: le vol effectif de chaque copie n'est donc pas établi à ce stade
- text: Infomaniak does not state how many customers, sites or people are affected
  kind: fact
  owner: Fuites Infos
  source_url: https://fuitesinfos.fr/article/2026-12-04-infomaniak
  passage: Infomaniak ne communique pas le nombre de clients, de sites ou de personnes concernés.
- text: The part of the notification Fuites Infos saw neither dates the intrusion nor mentions a data-protection
    authority
  kind: fact
  owner: Fuites Infos
  source_url: https://fuitesinfos.fr/article/2026-12-04-infomaniak
  passage: La partie de la notification consultée ne date pas l'intrusion et ne mentionne aucune autorité de protection
    des données.
- text: FrenchBreaches states Infomaniak has about 300,000 customers including public institutions in France, Switzerland
    and Belgium
  kind: claim
  owner: French Breaches
  source_url: https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj
  passage: propose ses services à des particuliers, entreprises, associations, médias et institutions publiques
- text: Infomaniak's status page logged a shared-hosting incident on 2026-12-04 08:00 to 19:12 affecting the database
    restore and download functions in the Manager; the entry carries no security wording and no source links it
    to the intrusion
  kind: fact
  owner: Infomaniak status page
  source_url: https://infomaniakstatus.com/fr/2ZE4rAKKx9
  passage: Des dysfonctionnements sont constatés sur les fonctions de restauration et de téléchargement de bases
    de données depuis le Manager.
evidence:
- quote: Le 4 décembre 2026, l'hébergeur genevois a informé ses clients par courriel qu'un téléchargement non autorisé
    avait eu lieu sur l'espace où ces copies sont stockées.
  attribution: Fuites Infos, relaying Infomaniak's customer e-mail
  source_url: https://fuitesinfos.fr/article/2026-12-04-infomaniak
region_nexus: 'Switzerland: Geneva-based hosting provider; hosts customer sites in Switzerland and France'
primary_sector_nexus: 'indirect: any Swiss communal, cantonal or institutional site on Infomaniak web hosting holds
  its database copy in the affected backup space (FrenchBreaches says public institutions are customers; no source
  names one)'
sector: public-sector
cves: []
techniques:
- T1530
affected_products:
- Infomaniak web hosting (shared and managed hosting database backups)
entity_keys: []
new_entities:
- key: incident:infomaniak-webhosting-database-backup-download-2026-12
  type: incident
  name: Infomaniak web-hosting database backup download (2026-12-04)
  aliases: []
  summary: Geneva host Infomaniak told customers on 2026-12-04 that an unauthorised download took place on the storage
    space holding daily web-hosting database copies; databases listed per customer as potentially downloaded (Fuites
    Infos, French Breaches, 2026-12-04/05).
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: MEDIUM
novelty: new
extended_notes: 'Single-source reason: both carriers (Fuites Infos, French Breaches) relay Infomaniak''s customer
  e-mail, and Infomaniak''s own wording is not published; no Swiss outlet carried it in the sweep. Access technique
  is unstated, so T1530 (unauthorised download from backup storage) is the mechanism class only.

  Absences worth stating: no actor, no date of first access, no customer count, no regulator named, and no statement
  on whether the copies were encrypted at rest.

  Exposure check for a Swiss public body: look in the registered contact''s mailbox (and spam) for Infomaniak''s
  2026-12-04 notice naming the databases; hosted CMS, shop and form databases are the ones to treat as readable.

  Post-incident checks: for each listed database, force password resets for accounts stored in it and rotate any
  API keys, SMTP or integration credentials kept in settings tables; review web authentication logs of the affected
  sites for credential stuffing and logins from new networks after 2026-12-04; warn site users about phishing that
  quotes their account or order data.

  The status page shows an unrelated-looking same-day incident (shared hosting, database restore and download functions
  in the Manager, 08:00 to 19:12, ended without security wording) and a 2026-12-02 to 12-03 ''security operation''
  upgrading Ceph clusters behind S3 and SwissTransfer (event page https://infomaniakstatus.com/fr/VPjWzgP6E9); no
  source connects either to the backup download, so treat both as coincidence until Infomaniak says otherwise.

  '

