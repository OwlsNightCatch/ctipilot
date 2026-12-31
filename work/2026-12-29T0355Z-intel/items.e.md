# S4#2
title: 'Datasport (Swiss sports-event registration service): about 100,000 registrations and over one million athlete
  entries copied, IBANs among them'
sources:
- url: https://datasport.com/en/cyberangriff
  publisher: Datasport
  date: '2026-12-28'
  role: primary
- url: https://www.swissinfo.ch/fre/plus-d%27un-million-de-donn%c3%a9es-d%c3%a9rob%c3%a9es-chez-datasport/92608055
  publisher: swissinfo (Keystone-ATS)
  date: '2026-12-28'
  role: corroborating
- url: https://www.bluewin.ch/de/sport/hacker-stehlen-ueber-eine-million-daten-bei-datasport-li.3733142
  publisher: blue News (Keystone-SDA)
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: home-country press sweep (slice.S4.md), Keystone lines on Datasport → swissinfo
  and blue News → primary: Datasport incident page, URL https://datasport.com/en/cyberangriff'
summary: 'Datasport says unknown attackers targeted its online systems on the morning of 2026-12-28, reached the
  platform organisers use to handle registrations and the myDS athlete database, and had copied data before the
  attack was stopped. About 100,000 online registrations (name, date of birth, nationality, address, e-mail, phone,
  race, fee, answers; IBAN for some) and the myDS entries of more than one million people (public results data plus
  non-public address, date of birth, e-mail and mobile where stored) are affected; card data and login credentials
  are not. The company took the registration platform offline, says it closed the vulnerability, reported to the
  Federal Data Protection and Information Commissioner and filed a criminal complaint; it had a cyberattack in January
  2024. The vulnerability and actor are not named. Datasport warns that the copied data can be used to fake e-mails,
  text messages and calls that look genuine.

  '
claims:
- text: Attack on the morning of 2026-12-28 copied about 100,000 online registrations and the myDS database with
    more than one million entries
  kind: claim
  owner: Datasport
  source_url: https://datasport.com/en/cyberangriff
  passage: 'On the morning of 28 December 2026, unknown attackers targeted Datasport''s online systems. We stopped
    the attack. By then, the attackers had copied data: around 100,000 online registrations and the myDS athlete
    database with more than one million entries.'
- text: Attackers reached the organisers' registration platform and the myDS database; the vulnerability was closed
    and the platform taken offline
  kind: fact
  owner: Datasport
  source_url: https://datasport.com/en/cyberangriff
  passage: The attackers gained access to the platform organisers use to handle their online registrations, and
    to the myDS athlete database. We stopped the attack, took the registration platform offline and closed the vulnerability
    immediately.
- text: IBAN copied for some participants
  kind: fact
  owner: Datasport
  source_url: https://datasport.com/en/cyberangriff
  passage: For some participants, the IBAN was also copied.
- text: Card data and login credentials not affected
  kind: fact
  owner: Datasport
  source_url: https://datasport.com/en/cyberangriff
  passage: Credit card details and login credentials are not affected.
- text: Reported to the FDPIC and criminal complaint filed
  kind: fact
  owner: Datasport
  source_url: https://datasport.com/en/cyberangriff
  passage: We have reported the incident to the Federal Data Protection and Information Commissioner (FDPIC). We
    have filed a criminal complaint.
- text: 'Second incident: attackers obtained data again after the January 2024 attack'
  kind: fact
  owner: Datasport
  source_url: https://datasport.com/en/cyberangriff
  passage: Nevertheless, attackers have again managed to obtain data.
- text: Copied data can be used for convincing phishing, smishing and calls
  kind: exposure
  owner: Datasport
  source_url: https://datasport.com/en/cyberangriff
  passage: the copied information can be used to fake emails, text messages and calls that look genuine
evidence:
- quote: The attackers gained access to the platform organisers use to handle their online registrations, and to
    the myDS athlete database.
  attribution: Datasport
  source_url: https://datasport.com/en/cyberangriff
region_nexus: 'Switzerland: sports-event registration service provider'
primary_sector_nexus: 'indirect: personal data of over a million people; no public body named'
sector: technology
cves: []
techniques:
- T1190
- T1213
affected_products: []
entity_keys: []
new_entities:
- key: incident:datasport-cyberattack-2026-12
  type: incident
  name: Datasport data theft (December 2026)
  aliases:
  - Cyberangriff Datasport
  summary: Theft of about 100,000 event registrations and more than one million myDS athlete entries from Datasport
    on 2026-12-28 (Datasport, 2026-12-28).
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: new
extended_notes: 'The ''What happened'' section of the victim page is only in the raw HTML body, not in the trafilatura
  extract.

  '

# S4#3
title: 'Elektrizitätswerk Berikon (AG): external IT service provider hit by a targeted attack, customer and contact
  data taken'
sources:
- url: https://www.berikon.ch/_rte/information/3100099
  publisher: Gemeinde Berikon
  date: '2026-12-27'
  role: primary
- url: https://www.berikon.ch/_rte/information/3099892
  publisher: Gemeinde Berikon
  date: '2026-12-23'
  role: corroborating
discovery_trace: 'first seen at: home-country press sweep (slice.S4.md), press line on a Berikon cyberattack → news-search
  ''Berikon Cyberangriff Elektrizitätswerk'' → primary: commune notices, URL https://www.berikon.ch/_rte/information/3100099
  and 3099892'
summary: 'The commune of Berikon says an external service provider of its municipal electricity utility was the
  victim of a targeted cyberattack and that data of customers and other contacts were taken: e-mail directories
  with senders, recipients and subject lines, user accounts with name, e-mail and phone, and invoice data including
  number, address, amount, due date and payment status. Bank connections, card data, PDF invoices and particularly
  sensitive data were not taken according to current knowledge, and the power supply was never at risk. The vulnerabilities
  were closed and the accesses to third-party systems switched off. The commune asks people who receive utility
  or commune invoices these days not to pay and to contact it in the new year. Neither notice names the provider
  or the actor.

  '
claims:
- text: External service provider of the utility was hit by a targeted attack and customer and contact data were
    taken
  kind: fact
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3099892
  passage: Ein externer Dienstleister des Elektrizitätswerks Berikon ist Opfer eines gezielten Cyberangriffs geworden.
    Dabei wurden auch Daten von Kundinnen und Kunden sowie weiteren Kontaktpersonen entwendet.
- text: 'Update confirms the scope of the data loss: customer and other contact data were taken'
  kind: fact
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: Nach heutigem Wissensstand kann der Umfang des Datenverlustes vom 23. Dezember 2026 bestätigt werden.
    Insbesondere wurden Daten von Kundinnen und Kunden sowie weiteren Kontaktpersonen entwendet.
- text: Commune is in contact with cantonal specialist bodies and the software operators
  kind: fact
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: Der Gemeinderat und die Gemeindeverwaltung sind im Kontakt mit den zuständigen kantonalen Fachstellen
    sowie den Softwarebetreibern
- text: 'Stolen data can be used for targeted fraud: fake invoices, e-mails, calls and SMS asking for security codes'
  kind: exposure
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: Die entwendeten Daten können für gezielte Betrugsversuche verwendet werden.
- text: E-mail directories with senders, recipients and subject lines taken
  kind: fact
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: E-Mail-Verzeichnisse mit Absendern, Empfängern und Betreffzeilen.
- text: User accounts with names, e-mail addresses and phone numbers taken
  kind: fact
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: Benutzerkonten mit Namen, E-Mail-Adressen und Telefonnummern.
- text: Invoice data including number, address, amount, due date and payment status taken
  kind: fact
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: Rechnungsdaten wie Rechnungsnummer, Name, Adresse, E-Mail-Adresse, Betrag, Fälligkeit und Zahlungsstatus.
- text: Vulnerabilities closed and third-party system accesses switched off
  kind: fact
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: Die Sicherheitslücken wurden geschlossen und die betroffenen Zugänge zu Drittsysteme abgeschaltet.
- text: No bank, card, PDF invoice or particularly sensitive data taken as far as known; power supply never at risk
  kind: claim
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: Nicht entwendet wurden nach aktuellem Kenntnisstand Kundenbankverbindungen, Kreditkartendaten, PDF-Rechnungen
    und besonders schützenswerte Daten. Die Stromversorgung der Gemeinde Berikon war zu keinem Zeitpunkt gefährdet.
- text: Commune asks recipients of utility or commune invoices not to pay for now
  kind: interim-mitigation
  owner: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3100099
  passage: Sollten Sie in diesen Tagen Rechnungen des Elektrizitätswerks oder der Gemeinde erhalten, verzichten
    Sie auf eine Zahlung und nehmen bitte im neuen Jahr mit uns Kontakt auf.
evidence:
- quote: Ein externer Dienstleister des Elektrizitätswerks Berikon ist Opfer eines gezielten Cyberangriffs geworden.
  attribution: Gemeinde Berikon
  source_url: https://www.berikon.ch/_rte/information/3099892
region_nexus: 'Switzerland (Aargau): communal utility'
primary_sector_nexus: 'direct: communal public utility and its IT supplier'
sector: energy
cves: []
techniques: []
affected_products: []
entity_keys: []
new_entities:
- key: incident:ew-berikon-service-provider-attack-2026-12
  type: incident
  name: Elektrizitätswerk Berikon service-provider attack (December 2026)
  aliases:
  - Cyberangriff Elektrizitätswerk Berikon
  summary: Targeted attack on an external service provider of the Berikon municipal utility in which customer and
    contact data were taken (Gemeinde Berikon, 2026-12-27).
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: new
extended_notes: 'The entry 2026-12-25/oberentfelden-utility-customer-data-copied-at-software (attack on that utility''s
  software provider on 21 December) may be the same supplier, but no source readable from here says so (the Aargauer
  Zeitung article that may state it returned 403). Do not link the two without a source. The first notice refers
  to data loss of 23 December; do not state an attack date. Press coverage in the sweep exists but the commune notices
  are the facts.

  '

# S2#2
title: 'authentik CVE-2026-160086: public exploit code since 26-27 December for the nginx forward-auth bypass; upgrade
  to 2026.5.9 or 2026.8.7 now'
sources:
- url: https://www.it-connect.fr/faille-authentik-cve-2026-160086/
  publisher: IT-Connect
  date: '2026-12-28'
  role: primary
- url: https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p
  publisher: authentik (GitHub security advisory)
  date: '2026-11-25'
  role: corroborating
discovery_trace: 'first seen at: it-connect, URL https://www.it-connect.fr/faille-authentik-cve-2026-160086/ (probe
  item marked covered, opened for the new exploit statement) → primary: authentik GHSA-55mc-jpww-xm3p; CVE record
  lookup (CISA-ADP SSVC ''Exploitation none'' as of 2026-12-28); CISA KEV 2026.12.28 (not listed); GitHub repository
  search confirms two public repositories named for the CVE, created 2026-12-26 and 2026-12-27 (not cited, code
  not read).'
summary: 'Public exploit code now exists for CVE-2026-160086, the authentik proxy-outpost authentication bypass
  in nginx forward-auth mode: IT-Connect reports at least two exploits put on GitHub on 2026-12-26 and 2026-12-27,
  one able to test a list of servers, and that no attack had been reported. In that mode the outpost exempts its
  own endpoints from authentication while gateway and outpost resolve the path differently, so a crafted request
  is served as a protected resource and resources behind the integration can be read and modified anonymously. authentik
  fixed it on 2026-11-25 in 2026.5.9 and 2026.8.7; only the nginx forward-auth integration is affected, and the
  vendor offers no workaround beyond not using that integration until upgraded. Not in CISA KEV.

  '
claims:
- text: At least two public exploits on GitHub since 26 and 27 December, one able to test a list of servers
  kind: claim
  owner: IT-Connect
  source_url: https://www.it-connect.fr/faille-authentik-cve-2026-160086/
  passage: Au moins deux exploits ont été mis en ligne sur GitHub, les 26 et 27 décembre 2026, et l'un d'eux est
    capable de tester toute une liste de serveurs.
- text: No attack reported when IT-Connect wrote
  kind: claim
  owner: IT-Connect
  source_url: https://www.it-connect.fr/faille-authentik-cve-2026-160086/
  passage: À l'heure où j'écris ces lignes, aucune attaque n'a été signalée, et je n'ai pas testé ces exploits personnellement.
- text: Only the nginx forward-auth integration is affected
  kind: exposure
  owner: authentik
  source_url: https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p
  passage: Only the nginx forward-auth integration is affected.
- text: Anonymous read and modify of resources behind the integration
  kind: fact
  owner: authentik
  source_url: https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p
  passage: Resources behind the integration can be read and modified. Access is anonymous; no user is impersonated.
- text: No workaround; do not use nginx forward-auth until upgraded
  kind: interim-mitigation
  owner: authentik
  source_url: https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p
  passage: None. We recommend not using the nginx forward-auth integration until upgrading.
- text: Fixed in 2026.5.9 and 2026.8.7
  kind: fact
  owner: authentik
  source_url: https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p
  passage: authentik 2026.5.9 and 2026.8.7 fix this issue.
- text: Deployments using Traefik or Caddy are not exposed to CVE-2026-160086
  kind: claim
  owner: IT-Connect
  source_url: https://www.it-connect.fr/faille-authentik-cve-2026-160086/
  passage: Si vous utilisez authentik avec Traefik ou Caddy, vous n'êtes pas exposé à la CVE-2026-160086.
evidence:
- quote: Au moins deux exploits ont été mis en ligne sur GitHub, les 26 et 27 décembre 2026
  attribution: IT-Connect
  source_url: https://www.it-connect.fr/faille-authentik-cve-2026-160086/
- quote: Only the nginx forward-auth integration is affected.
  attribution: authentik security advisory
  source_url: https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p
region_nexus: global; self-hosted identity provider
primary_sector_nexus: 'indirect: identity and SSO in front of public-sector web applications where deployed'
sector: public-sector
cves:
- CVE-2026-160086
cve_table:
- cve: CVE-2026-160086
  product: authentik
  cvss: '9.3'
  cvss_version: '4.0'
  kev: false
  exploited: no attack reported; public exploit code since 2026-12-26
  affected: before 2026.5.9; 2026.8.0 to before 2026.8.7 (nginx forward-auth only)
  fixed: 2026.5.9; 2026.8.7
  type: auth-bypass
  vector: network
  auth: pre-auth
  source: https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p
techniques:
- T1190
affected_products:
- authentik
entity_keys:
- product:authentik
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
extended_notes: 'Only the exploit-availability statement is single-source (IT-Connect); the flaw and fix are the
  vendor''s. Hunting idea, my inference and in no cited source: nginx access logs for requests whose path starts
  with the outpost prefix /outpost.goauthentik.io and carries encoded dot or slash sequences. A WebSearch summary
  of aggregator pages said no public PoC existed for 160086 and one repository targeted the sibling CVE-2026-160087;
  the GitHub search of this run shows two repositories named for 160086. GHSA page still prints ''No known CVE'';
  the CVE id was assigned by VulnCheck on 2026-12-26.

  '

# S1#3
title: 'Evidian Web Access Manager: the CVE record now names the fixed hotfix builds and a workaround for CVE-2026-146670'
sources:
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
  publisher: ENISA EUVD
  date: '2026-12-22'
  role: primary
- url: https://www.cve.org/CVERecord?id=CVE-2026-146670
  publisher: CVE Program record (CNA Orange Cyberdefense)
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: revision watch (EUVD-2026-165033 changed) -> cve-record CVE-2026-146670 (record
  updated 2026-12-28), URL https://www.cve.org/CVERecord?id=CVE-2026-146670'
summary: 'The CVE record for CVE-2026-146670 (updated 28 December) carries what the entry says needs a customer
  login: fixed builds 9.0.10.8 Evolution 10 HotFix 2, 9.0.10.9 Evolution 10 PL1 HotFix 4, 9.0.10.12 Evolution 10
  PL2 HotFix 8, 9.0.10.14 Evolution 10 PL3 HotFix 6 and 9.0.10.15 Evolution 10 PL4 HotFix 2. Its workaround blocks
  the path pattern xpadmin/webauthn/api/ with a rewrite rule on each WAM Authentication Server and sets the "WebAuthn
  registration" service to Locked (WebAuthn logins stop while it is in place), then audits and revokes illegitimate
  FIDO2 credentials. That path is also the place to look in access logs for registrations made through the missing
  check (assessment). Gap: the record and EUVD list 9.0.7.5 to 9.0.9.10 (and SaaS up to 2026-12-14) as affected,
  yet the fixes are all on the 9.0.10 line, so a 9.0.10.x install without the hotfix should be confirmed against
  Evidian''s advisory.

  '
claims:
- text: Fixed builds are 9.0.10.8 E10 HF2, 9.0.10.9 E10 PL1 HF4, 9.0.10.12 E10 PL2 HF8, 9.0.10.14 E10 PL3 HF6 and
    9.0.10.15 E10 PL4 HF2
  kind: fact
  owner: CNA Orange Cyberdefense (CVE record)
  source_url: https://www.cve.org/CVERecord?id=CVE-2026-146670
  passage: 9.0.10.8 Evolution 10 HotFix 2 / 9.0.10.9 Evolution 10 PL1 HotFix 4 / 9.0.10.12 Evolution 10 PL2 HotFix
    8 / 9.0.10.14 Evolution 10 PL3 HotFix 6 / 9.0.10.15 Evolution 10 PL4 HotFix 2
- text: 'Workaround: on each WAM Authentication Server add a rewrite rule that forbids the webauthn API path'
  kind: interim-mitigation
  owner: CNA Orange Cyberdefense (CVE record)
  source_url: https://www.cve.org/CVERecord?id=CVE-2026-146670
  passage: RewriteRule ^.*xpadmin/webauthn/api/.*$ - [NC,F]
- text: 'Workaround: also lock the WebAuthn registration service; while in place WebAuthn cannot be used'
  kind: interim-mitigation
  owner: CNA Orange Cyberdefense (CVE record)
  source_url: https://www.cve.org/CVERecord?id=CVE-2026-146670
  passage: 'While this workaround is in place, WebAuthn is not available: users cannot register new WebAuthn credentials,
    and users who log in with WebAuthn must use another authentication method.'
- text: Audit the WebAuthn credential store and revoke illegitimate FIDO2 credentials
  kind: post-compromise-check
  owner: CNA Orange Cyberdefense (CVE record)
  source_url: https://www.cve.org/CVERecord?id=CVE-2026-146670
  passage: Audit the WebAuthn credential store and revoke any illegitimate FIDO2 credentials.
- text: 'Affected: on-premise 9.0.7.5 to 9.0.9.10 and SaaS up to 2026-12-14'
  kind: fact
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
  passage: 'Affected products: Evidian Web Access Manager 9.0.7.5 ≤9.0.9.10; Evidian Web Access Manager (SaaS) ≤2026-12-14.'
evidence:
- quote: 9.0.10.8 Evolution 10 HotFix 2 / 9.0.10.9 Evolution 10 PL1 HotFix 4
  attribution: CVE record, CNA Orange Cyberdefense
  source_url: https://www.cve.org/CVERecord?id=CVE-2026-146670
region_nexus: Europe (French vendor; CERT-FR reports exploitation)
primary_sector_nexus: indirect (access management used by public bodies)
sector: public-sector
cves:
- CVE-2026-146670
techniques:
- T1190
- T1098.005
affected_products:
- Evidian Web Access Manager
entity_keys:
- product:evidian-web-access-manager
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
cve_table:
- cve: CVE-2026-146670
  product: Evidian Web Access Manager (WebAuthn/FIDO2 REST API)
  cvss: '9.3'
  cvss_version: '4.0'
  kev: false
  exploited: stated by the record and EUVD description; CERT-FR (entry) dates it to 2026-12-05
  affected: on-premise 9.0.7.5 to 9.0.9.10; SaaS up to 2026-12-14
  fixed: 9.0.10.8 E10 HF2; 9.0.10.9 E10 PL1 HF4; 9.0.10.12 E10 PL2 HF8; 9.0.10.14 E10 PL3 HF6; 9.0.10.15 E10 PL4
    HF2
  type: auth-bypass
  vector: network
  auth: pre-auth
  source: https://www.cve.org/CVERecord?id=CVE-2026-146670
extended_notes: 'Fix data rests on the CNA''s record (the fix-data exception); Evidian''s q009697 page is still
  login-only and the Orange Cyberdefense advisory (https://advisories.orangecyberdefense.com/advisories/170, new
  EUVD reference) renders empty to extract, url and WebFetch.

  '

# S1#4
title: 'F5 BIG-IP APM CVE-2026-145717: Lupovis sees a full unauthenticated chain to a root-level foothold, and operators
  patching the hole behind themselves'
sources:
- url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  publisher: Lupovis
  date: '2026-12-28'
  role: primary
discovery_trace: 'first seen at: lupovis-blog (page new to the sitemap), URL https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  -> primary (no pivot needed)'
summary: 'Lupovis reports that on 27 December a single unauthenticated request to one of its F5 APM sensors, carried
  in the SAMLart parameter of the VMware View launch URL, created a local administrator account and three seconds
  later used it to open a reverse shell (T1190, T1136.001, T1059.004), by injecting from the data plane into the
  iControl REST management API with a smuggled X-Forwarded-Host: localhost header. It also says operator files it
  obtained show a script run through the exploit that installs an iRule blocking the same bug and a tunnelling tool
  (T1572), so a box that looks mitigated may already be held by someone else. Checks it gives: administrator accounts
  you did not create (including service-like names), iRules you did not install, unexpected executables in /tmp,
  restjavad and iControl logs for POSTs to /mgmt/tm/auth/user and /mgmt/shared/tmsh-shell (especially with that
  header), outbound connections from the management or TMM context; assume any APM with a VDI/vIDM profile reachable
  and unpatched since 9 December may be compromised. It also reports that two operators'' mass scans confirmed no
  vulnerable hosts (assessment: the exploitable population is small but the chain works).

  '
claims:
- text: On 27 December one request to a Lupovis BIG-IP APM sensor created an administrator account and three seconds
    later opened a reverse shell, with no authentication
  kind: claim
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: a single HTTP request to one of our F5 BIG-IP APM sensors created a new administrator account, and three
    seconds later used it to open a reverse shell.
- text: The whole intrusion rode in the SAMLart parameter of a VMware View launch URL
  kind: claim
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: The whole intrusion rode inside the `SAMLart` parameter of a VMware View launch URL
- text: An installer that patches CVE-2026-145717 is delivered through CVE-2026-145717
  kind: claim
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: an installer that patches CVE-2026-145717, delivered through CVE-2026-145717, closing the door behind
    whoever ran it.
- text: A virtual patch you did not deploy means the box was exploited
  kind: post-compromise-check
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: A virtual patch you did not deploy means someone exploited the box and closed the door.
- text: Search restjavad and iControl logs for POSTs to the account and tmsh-shell endpoints, especially with a
    localhost forwarded-host header
  kind: detection
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: 'restjavad / iControl logs for POSTs to `/mgmt/tm/auth/user` and `/mgmt/shared/tmsh-shell`, especially
    carrying `X-Forwarded-Host: localhost`.'
- text: An APM virtual server with a VDI/vIDM profile is the exposed configuration
  kind: exposure
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: an APM virtual server with a VDI/vIDM profile
- text: Where patching cannot happen at once, disable the VDI/vIDM profile or block Tcl metacharacters in SAMLart
    with an iRule
  kind: interim-mitigation
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: If you cannot patch at once, disable the VDI/vIDM profile on the affected virtual server, or add an iRule
    that rejects SAMLart values containing Tcl metacharacters.
- text: Assume any box reachable and unpatched since 9 December may carry an account or iRule that is not yours
  kind: assessment
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: After patching, assume any box that was reachable and unpatched since 9 December may already carry an
    account or an iRule that is not yours.
- text: A crew's US-wide sweep confirmed no vulnerable host
  kind: claim
  owner: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
  passage: 1,005,711 hosts discovered, 705,769 fingerprinted, 1,119 F5 candidates, **zero confirmed vulnerable**.
evidence:
- quote: a single HTTP request to one of our F5 BIG-IP APM sensors created a new administrator account, and three
    seconds later used it to open a reverse shell.
  attribution: Lupovis
  source_url: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
region_nexus: global; the operator sweeps were US-focused
primary_sector_nexus: indirect (BIG-IP APM is used for remote access in public administration)
sector: public-sector
cves:
- CVE-2026-145717
techniques:
- T1190
- T1059.004
- T1136.001
- T1572
affected_products:
- F5 BIG-IP Access Policy Manager (APM)
entity_keys:
- product:f5-big-ip-access-policy-manager-apm
- product:f5-big-ip
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: MEDIUM
novelty: update-of:2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution
cve_table:
- cve: CVE-2026-145717
  product: F5 BIG-IP APM with a VDI/vIDM profile
  cvss: '9.8'
  cvss_version: '3.1'
  kev: true
  exploited: Lupovis sensor saw a full chain on 2026-12-27
  affected: 21.1.0; 17.5.0 to 17.5.1; 17.1.0 to 17.1.3
  fixed: engineering hotfix per branch
  type: rce
  vector: network
  auth: pre-auth
  source: https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders
extended_notes: 'Single source: Lupovis''s own sensors and operator staging data it says it obtained (provenance
  of the latter not explained). The post carries IOCs, not copied here. It says one staging server also held Rhysida
  ransomware tooling.

  '

# S8#5
title: CVE-2026-161211 assigned to the Nu Html Checker request-supplied schema remote code execution used in the
  W3C intrusion
sources:
- url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  publisher: validator/validator project advisory
  date: '2026-12-22'
  role: primary
discovery_trace: 'first seen at: S8 slice leads L11 (GHSA-h42g-x9f9-rgvr) and L14 (CVE-2026-161211), one flaw ->
  coverage_lookup: entry 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code -> primary: project
  advisory, URL https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr'
summary: The project advisory, updated on 28 December, now carries CVE-2026-161211 (CVSS 3.1 9.8) for the flaw the
  entry describes as having no CVE. Affected and fixed versions (before 26.12.22, fixed in 26.12.22), the service
  conditions and the workaround read the same as the entry. The only change for a defender is that scanners and
  advisories can now be correlated by CVE id.
claims:
- text: The advisory record now names CVE-2026-161211
  kind: fact
  owner: validator/validator project advisory
  source_url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  passage: 'CVE ID: CVE-2026-161211'
- text: Record updated 2026-12-28T21:05:08Z
  kind: fact
  owner: validator/validator project advisory
  source_url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  passage: 'Published: 2026-12-22T10:54:52Z · updated 2026-12-28T21:05:08Z'
- text: Fixed in 26.12.22
  kind: fact
  owner: validator/validator project advisory
  source_url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  passage: affected < 26.12.22 · patched 26.12.22
region_nexus: global
primary_sector_nexus: 'indirect: self-hosted HTML checker services'
sector: technology
cves:
- CVE-2026-161211
cve_table:
- cve: CVE-2026-161211
  product: Nu Html Checker (vnu) web service
  cvss: 9.8
  cvss_version: '3.1'
  kev: false
  exploited: the underlying flaw was used in the W3C intrusion per the existing entry
  affected: < 26.12.22
  fixed: 26.12.22
  type: remote code execution via request-supplied schemas (CWE-73, CWE-94)
  vector: network
  auth: none
  source: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
techniques:
- T1190
affected_products:
- Nu HTML Checker
entity_keys:
- incident:w3c-infrastructure-intrusion-2026-12
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
borderline: true
borderline_reason: 'Only a CVE id assignment: the entry title and text say "no CVE", which is now wrong, but no
  action changes. Single source is the project that owns the flaw.'

# S4#8
title: 'Update: CleverReach says the intrusion pattern was a generic attack on sending accounts used to send phishing
  mail; access window 06:02-06:52 on 22 December'
sources:
- url: https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall
  publisher: CleverReach
  date: '2026-12-28'
  role: primary
discovery_trace: 'first seen at: victim-channel revision watch (slice.S4.md), CleverReach notice changed → primary:
  URL above'
summary: 'CleverReach''s incident notice, dated as of 2026-12-28 13:20, now says that on current knowledge the attack
  pattern was a generic attack on sending accounts in order to send phishing e-mails. It also gives the access window:
  the foreign access was detected on 2026-12-22 at 06:02 on suspicious account activity and ended the same day at
  06:52. The published entry covers the unknown flaw and the stolen DKIM keys; this narrows what the attackers were
  after.

  '
claims:
- text: Attack pattern was a generic attack on sending accounts for sending phishing mail
  kind: claim
  owner: CleverReach
  source_url: https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall
  passage: Nach aktuellem Stand handelt es sich bei dem Angriffsmuster um einen generischen Angriff auf Versandzugänge
    für den Versand von Phishing-Mails.
- text: Access detected 22 December 06:02 on suspicious account activity and ended 06:52
  kind: fact
  owner: CleverReach
  source_url: https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall
  passage: Der Fremdzugriff wurde am 22.12.2026 um 06:02 Uhr aufgrund verdächtiger Account-Aktivitäten festgestellt.
    Beendet wurde dieser am 22.12.2026 um 06:52 Uhr.
evidence:
- quote: Nach aktuellem Stand handelt es sich bei dem Angriffsmuster um einen generischen Angriff auf Versandzugänge
    für den Versand von Phishing-Mails.
  attribution: CleverReach
  source_url: https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall
region_nexus: 'DACH: German e-mail marketing provider used by Swiss organisations'
primary_sector_nexus: indirect
sector: technology
cves: []
techniques:
- T1566
affected_products:
- CleverReach
entity_keys:
- incident:cleverreach-data-theft-2026-12
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: update-of:2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw
extended_notes: 'The entry''s evidence quote says ''kurzfristig'' where the page now reads ''kurzzeitig''. The entry
  states the DKIM keys were taken; whether phishing now passes DKIM is not stated by the source.

  '

