**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:42:58Z · ended_at=2026-12-31T05:50:12Z · duration_seconds=434

## Verification report: 2026-12-31T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 2 (F3 ActiveMQ summary/change line): confirmed fixed in summary and record; the change line has a separate section-width defect (see F3).
- 3 (F3 ActiveMQ sourcing_note): confirmed fixed.
- 4 (F4 T1053.003): confirmed removed.
- 5 (F8 ActiveMQ exposure): applied, but the new line omits the CVE-2026-45505 bypass and understates the exposed versions (see F8).
- 6 (F8 Debian): confirmed fixed, both tracker pages show the three suites vulnerable.
- 7 (F8 LDAP condition): confirmed fixed.
- 8 (F5 proxy bullet): confirmed fixed.
- 9 (F11 record summary): confirmed fixed.
- 10 (F16 priority): confirmed, priority high.
- 17 (F4 run note, deep dive): confirmed fixed.
- 18 (F4 run note, CVE-2026-88773): confirmed fixed, the parent entry's fixed builds for CVE-2026-88771 cover it.
- 19 (F11 run note, single-source line): confirmed fixed, the ten listed entries match the files on disk.
- 20 (F10 France drop): partial as recorded; the reopen trigger wording is off (see F11).
- 32 (F8 Ravada detection): confirmed fixed.
- 33 (F8 account holder): confirmed fixed.
- 34 (F4 triage premise): confirmed fixed.
- 35 (F5 Ravada description): half fixed, 'virtual desktop broker' still uncited (see F5).
- 36 (F11 exploitation date): confirmed fixed.
- 37 (F7 Ravada relevance): declined, accepted.
- 60 (F4 Lausanne sourcing_note): confirmed fixed.
- 61 (F3 Lausanne change line): confirmed fixed, no phishing claim remains.
- 62 (F3 STARFACE revision date): confirmed fixed.
- 67 (F8 Lausanne data limit): confirmed fixed.
- 71 (F8 STARFACE partner): confirmed fixed.
- 74 (F11 Lausanne duplication): confirmed trimmed.
- 157 (F3 SOPE): confirmed fixed, the GitHub release is in sources[] and says SOGo and SOPE.
- 158 (F8 upgrade breaks logins): confirmed fixed in the section; the unchanged action needs no change.
- 159 (F11 workflow wording): confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · claim d70f7156dc · "Intrusions hit ActiveMQ brokers: change default logins, block Jolokia and unused WS/WSS connectors, and search for vm:// connectors."
  The change line is wider than its section. The section says only that an operator used CVE-2026-34197 with the default login and moved into an Alfresco database, that a mining crew ran its payload on 19 brokers, and that two authentication bypasses are fixed; it says nothing about blocking Jolokia, removing WS/WSS connectors or searching for vm:// connectors (those stand only in actions[], Detection and headline). Fix: add one sentence to the section, cited to the Lupovis AI-agent post ("Change the console login and keep /admin and /api/jolokia/ off the internet. Remove the WS and WSS transport connectors ... if nothing uses them"; hunt "network connectors in activemq.log with vm:// and brokerConfig=xbean:"), or narrow the line.
  class: actions

#4 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · claim ca5063db14 · "reports police, fire, ambulance, utility and water services unaffected"
  (low confidence) blue News does not say "unaffected": the city "indique avoir tout mis en oeuvre pour garantir le bon fonctionnement des prestations essentielles comme la police, les pompiers, les ambulances, les services industriels et de l'eau" (subheading "Prestations essentielles maintenues"), then that the only concrete effect on the population so far is Velobox access. Fix: "says it has kept police, fire, ambulance, utility and water services running".
  class: modality

### F5 Claims missing inline citation

#3 · 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution · claim 9bf546b8b3 · "Ravada is a virtual desktop broker."
  Residual of finding 35: "open-source" was dropped but the virtual-desktop statement still has no source. The paragraph's citation, the Orange Cyberdefense advisory, names only "UPC Ravada" and its "rvd_front web frontend"; the issue's visible text says nothing about virtual desktops either. The headline's "Ravada VDI broker" rests on the same gap. Fix: add https://github.com/UPC/ravada to sources[] and cite it on this sentence (read this pass, titled "Remote Virtual Desktops Manager", "want to deploy a VDI project").
  class: uncited

### F8 Needs more research

#2 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · "**Exposure:** for CVE-2026-34197, any broker before 5.19.4 or 6.2.3 whose console or `/api/jolokia/` is reachable and accepts the default or a stolen login"
  This line (added by the fix for finding 5) drops the bypass, so a team on 5.19.4 to 5.19.6 or 6.2.3 to 6.2.5 reads "not exposed to the exploited Jolokia route" (the very releases The Hacker News says ship an active ws connector). The cited Lupovis page says "Fixed in 5.19.4 and 6.2.3 ..., and a later bypass of that fix is tracked as CVE-2026-45505", and its patch advice says 5.19.13/6.4.1 covers "CVE-2026-34197 and its bypass". https://www.rapid7.com/db/vulnerabilities/cve-2026-45505/ (read this pass; CVE record agrees): "allowing bypass of fix in CVE-2026-34197 ... before 5.19.7, from 6.0.0 before 6.2.6". Fix: "for the Jolokia route, any broker before 5.19.7 or 6.2.6 (CVE-2026-45505 bypasses the 5.19.4/6.2.3 fix of CVE-2026-34197)", replacing the current bound.
  class: scope

#5 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "STARFACE's page, updated 30 December 2026, says its partners now have clean-up modules that remove the malware known so far"
  (low confidence) The cited Fluxpunkt page's "Update 29.12." says STARFACE published "je ein Modul zur Bereinigung von Anlagen und Backups" (one module to clean systems and one for backups). The backup module touches the restore decision (the takeaway allows only backups of 19 December or earlier); STARFACE's own page does not mention it. Fix: if wanted, "clean-up modules for systems and, per Fluxpunkt, backups".
  class: fix

### F11 Editorial / less-is-more flags

#6 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · "expect notifications to affected people; the group threatens to publish the data"
  "The group" has no antecedent in the change line, the line a reader sees first, and the threat is press reporting that the entry's own sourcing_note says the city has not confirmed. Fix: "watson reports the Wasp extortion group threatens to publish the data".
  class: attribution

#7 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · "techniques: [T1005]"
  watson describes extortion ("wird erpresst"; "Die Kriminellen drohen damit, die erbeuteten Daten ... zu veröffentlichen") and no technique maps it. Fix: add T1657.

#8 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · "it will notify those affected and keeps all external access closed."
  The record summary states less than its section: it omits the undisclosed but confirmed entry point and watson's report of the Wasp threat to publish the data. Fix: add one sentence.

#9 · 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through · "memory corruption reachable by an unauthenticated request or a received mail, and the exploited unauthenticated file read."
  The record summary states less than its section, which (since the fix for finding 158) also says the update blocks logins at OpenID providers with self-signed or private-CA certificates and that SAML2/CAS logins need testing. Fix: add that clause.

#10 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "the malware known so far and that the vendor has reported the incident to the authorities."
  The record summary states less than its section, which (since the fix for finding 71) also says installation and checks are done only by the partner, so customers should contact theirs. Fix: add that sentence.

#11 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · "affected: "before 5.19.13 and 6.4.0, blocking TLS transports""
  Can be read as "before 6.4.0". Apache lists "6.4.0 before 6.4.1" and "before 5.19.13". Fix: "before 5.19.13, and 6.4.0; blocking TLS transports".

#12 · runs/2026-12-31/2026-12-31T0355Z-intel · "no intrusion vector published. Reopen on a named vector or actor, or a Swiss case."
  The reopen trigger reads as if no actor were named, but the run's own pages report a named claimant: franceinfo says 0xRuby defaced the two sites and had also claimed the cadastre theft (IT-Connect likewise; unconfirmed). Fix: "no vector published; the 0xRuby claim is unconfirmed; reopen on a named vector, a confirmed actor or a Swiss case".

### Verdict

NEEDS_FIXES (truth: 1, editorial: 2, advisory: 9)

Coverage: no whole-run coverage check on a post-fix pass
Claims: 61 in scope, 61 with a verdict row (F3 2, F5 1, ok 58)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  claim_id: "d70f7156dc"
  url_or_quote: "Intrusions hit ActiveMQ brokers: change default logins, block Jolokia and unused WS/WSS connectors, and search for vm:// connectors."
  summary: >-
    The change line is wider than its section. The section says only that an operator used CVE-2026-34197 with the default login and moved into an Alfresco database, that a mining crew ran its payload on 19 brokers, and that two authentication bypasses are fixed; it says nothing about blocking Jolokia, removing WS/WSS connectors or searching for vm:// connectors (those stand only in actions[], Detection and headline). Fix: add one sentence to the section, cited to the Lupovis AI-agent post ("Change the console login and keep /admin and /api/jolokia/ off the internet. Remove the WS and WSS transport connectors ... if nothing uses them"; hunt "network connectors in activemq.log with vm:// and brokerConfig=xbean:"), or narrow the line.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  url_or_quote: "**Exposure:** for CVE-2026-34197, any broker before 5.19.4 or 6.2.3 whose console or `/api/jolokia/` is reachable and accepts the default or a stolen login"
  summary: >-
    This line (added by the fix for finding 5) drops the bypass, so a team on 5.19.4 to 5.19.6 or 6.2.3 to 6.2.5 reads "not exposed to the exploited Jolokia route" (the very releases The Hacker News says ship an active ws connector). The cited Lupovis page says "Fixed in 5.19.4 and 6.2.3 ..., and a later bypass of that fix is tracked as CVE-2026-45505", and its patch advice says 5.19.13/6.4.1 covers "CVE-2026-34197 and its bypass". https://www.rapid7.com/db/vulnerabilities/cve-2026-45505/ (read this pass; CVE record agrees): "allowing bypass of fix in CVE-2026-34197 ... before 5.19.7, from 6.0.0 before 6.2.6". Fix: "for the Jolokia route, any broker before 5.19.7 or 6.2.6 (CVE-2026-45505 bypasses the 5.19.4/6.2.3 fix of CVE-2026-34197)", replacing the current bound.
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution
  claim_id: "9bf546b8b3"
  url_or_quote: "Ravada is a virtual desktop broker."
  summary: >-
    Residual of finding 35: "open-source" was dropped but the virtual-desktop statement still has no source. The paragraph's citation, the Orange Cyberdefense advisory, names only "UPC Ravada" and its "rvd_front web frontend"; the issue's visible text says nothing about virtual desktops either. The headline's "Ravada VDI broker" rests on the same gap. Fix: add https://github.com/UPC/ravada to sources[] and cite it on this sentence (read this pass, titled "Remote Virtual Desktops Manager", "want to deploy a VDI project").
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  claim_id: "ca5063db14"
  url_or_quote: "reports police, fire, ambulance, utility and water services unaffected"
  summary: >-
    (low confidence) blue News does not say "unaffected": the city "indique avoir tout mis en oeuvre pour garantir le bon fonctionnement des prestations essentielles comme la police, les pompiers, les ambulances, les services industriels et de l'eau" (subheading "Prestations essentielles maintenues"), then that the only concrete effect on the population so far is Velobox access. Fix: "says it has kept police, fire, ambulance, utility and water services running".
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: "STARFACE's page, updated 30 December 2026, says its partners now have clean-up modules that remove the malware known so far"
  summary: >-
    (low confidence) The cited Fluxpunkt page's "Update 29.12." says STARFACE published "je ein Modul zur Bereinigung von Anlagen und Backups" (one module to clean systems and one for backups). The backup module touches the restore decision (the takeaway allows only backups of 19 December or earlier); STARFACE's own page does not mention it. Fix: if wanted, "clean-up modules for systems and, per Fluxpunkt, backups".
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  url_or_quote: "expect notifications to affected people; the group threatens to publish the data"
  summary: >-
    "The group" has no antecedent in the change line, the line a reader sees first, and the threat is press reporting that the entry's own sourcing_note says the city has not confirmed. Fix: "watson reports the Wasp extortion group threatens to publish the data".
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  url_or_quote: "techniques: [T1005]"
  summary: >-
    watson describes extortion ("wird erpresst"; "Die Kriminellen drohen damit, die erbeuteten Daten ... zu veröffentlichen") and no technique maps it. Fix: add T1657.
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  url_or_quote: "it will notify those affected and keeps all external access closed."
  summary: >-
    The record summary states less than its section: it omits the undisclosed but confirmed entry point and watson's report of the Wasp threat to publish the data. Fix: add one sentence.
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through
  url_or_quote: "memory corruption reachable by an unauthenticated request or a received mail, and the exploited unauthenticated file read."
  summary: >-
    The record summary states less than its section, which (since the fix for finding 158) also says the update blocks logins at OpenID providers with self-signed or private-CA certificates and that SAML2/CAS logins need testing. Fix: add that clause.
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: "the malware known so far and that the vendor has reported the incident to the authorities."
  summary: >-
    The record summary states less than its section, which (since the fix for finding 71) also says installation and checks are done only by the partner, so customers should contact theirs. Fix: add that sentence.
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  url_or_quote: "affected: \"before 5.19.13 and 6.4.0, blocking TLS transports\""
  summary: >-
    Can be read as "before 6.4.0". Apache lists "6.4.0 before 6.4.1" and "before 5.19.13". Fix: "before 5.19.13, and 6.4.0; blocking TLS transports".
- code: F11
  category: editorial-advisory
  entry: runs/2026-12-31/2026-12-31T0355Z-intel
  url_or_quote: "no intrusion vector published. Reopen on a named vector or actor, or a Swiss case."
  summary: >-
    The reopen trigger reads as if no actor were named, but the run's own pages report a named claimant: franceinfo says 0xRuby defaced the two sites and had also claimed the cadastre theft (IT-Connect likewise; unconfirmed). Fix: "no vector published; the 0xRuby claim is unconfirmed; reopen on a named vector, a confirmed actor or a Swiss case".
```

## Retro

Scope passages for the ActiveMQ entry would not have shown the CVE-2026-45505 bypass; only reading the whole cited post did.
Cheaper next time: have the scope list CVE ids that a cited page names but the entry does not, per entry.
