**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:08:05Z · ended_at=2026-12-31T05:19:37Z · duration_seconds=692

## Verification report: 2026-12-31T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#2 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · claim 56b5858c8a, e3ce9fdc07 · "summary "Intrusions use the older Jolokia flaw with default logins." / change line "Intrusions hit ActiveMQ through the older Jolokia flaw: ...""
  Only the AI-agent intrusion is tied to CVE-2026-34197. For the 19-broker mining crew https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s says "We do not know which of the two bugs the crew used against each broker; the payload works with both", and that bug may be the new unauthenticated WebSocket one. Fix: "One intrusion used the older Jolokia flaw with the default login; which flaw a mining crew used on 19 brokers is unknown" in the summary, and word the change line the same way (naming the WS/WSS connectors beside Jolokia).
  class: modality

#3 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · claim 255a131ea5 · "sourcing_note "the intrusions and the mining crew rest on Lupovis sensor observations.""
  Neither intrusion rests on sensor observations. The AI-agent post says "We obtained the operator's working files from that server on 27 December", and the crew post says "We obtained the files on 164.52.193[.]95 the same day, including the crew's own web server log". Fix: "the intrusions and the mining crew rest on files and logs Lupovis took from the attackers' servers".
  class: attribution

### F4 Unsupported / hallucinated facts

#1 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · "gadget titles from 3.0-milestone-1 and notification preferences from 13.2-rc-1 (...); the second flaw only on instances that authenticate users with the authenticator from 2.8.1 before 2.26.0"
  This run inserted two flaws into the Exposure line, so "the second flaw" (before the update: the OIDC flaw CVE-2026-160938) now reads as the gadget-title flaw, and says it affects only instances using the authenticator. GHSA-wf4j-mqqr-3jm2 says it "impacts all XWiki Standard since 3.0-milestone-1". Fix: replace "the second flaw" with "the OpenID Connect flaw (CVE-2026-160938)".
  class: scope

#4 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · claim c7ddf32cd0 · "techniques: [T1190, T1078.001, T1059.004, T1053.003, T1496]"
  T1053.003 (cron) is contradicted for ActiveMQ. The crew post says that on the brokers the payload "quits before it writes the cron job or starts the wrapper", and the AI-agent intrusion used no cron. The body names no cron either. Fix: remove T1053.003 (T1496 is at most attempted, the same page says "the miner most likely never started on them").
  class: exploitation

#17 · runs/2026-12-31/2026-12-31T0355Z-intel · "No deep dive: the exploited items of the window (GLPI, OTRS) give a patch or a restriction to make, and no source describes an intrusion chain that a long-form part would add to the entries"
  Both statements fail on disk. The window's exploited items are not only GLPI and OTRS (the new UI-TARS entry has status exploited, and this run moved PaperCut, vCenter, YOOtheme and others to exploited), and sources do describe intrusion chains (Lupovis broker to database to Alfresco two-factor, and Ransom-ISAC's Hyflock chain, a new entry of this run). Fix: keep only the decision and a true reason.
  class: exploitation

#18 · runs/2026-12-31/2026-12-31T0355Z-intel · "borderline-drop: CVE-2026-88773 NetScaler smuggling used for version fingerprinting — reconnaissance only, the parent entry already says exploited."
  The parent entry 2026-09-28/cve-2026-88771-citrix-netscaler-preauth-rce-zero-day-kev does not say this of CVE-2026-88773: its cves[] status is [poc-public, patch-available] and its summary ends "CVE-2026-88773 has a public proof of concept with no exploitation seen". Fix the reason (for example: reconnaissance use only, and the builds that fix CVE-2026-88771 already cover it), or record the use on the entry as an internal record.
  class: exploitation

### F5 Claims missing inline citation

#8 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · claim a974054f3e · "Process creation: the broker's Java process fetching XML or starting `bash`."
  New detection facts with no citation: the Lupovis link ends the bullet before and covers nothing after it, and no narrative sentence states them. Fetching XML is also network telemetry, not process creation. Fix: cite https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118 on this bullet and word it "Proxy logs: the broker's Java process fetching XML. Process creation: it starting bash".
  class: uncited

#14 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim bc9f520fd3 · "Delete the attacker files before changing passwords."
  This directive follows the last citation of the section and carries none, and no cited narrative sentence states it. Fix: move it before the citation or cite https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/ ("If a web shell is still on the site when you change the passwords, the attacker can read the new ones").
  class: uncited

### F8 Needs more research

#5 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · "**Exposure:** 5.14.0 before 5.19.13 and 6.0.0 before 6.4.1, only where a WS or WSS connector is enabled and reachable."
  The entry now leads with intrusions through CVE-2026-34197, but the only Exposure line still describes the WebSocket flaw, so a team without WS connectors reads "not exposed". https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118: the Jolokia bridge "needs a login, but ActiveMQ ships with admin:admin. Fixed in 5.19.4 and 6.2.3". Fix: add to Exposure "for the exploited flaw, any broker before 5.19.4 or 6.2.3 whose console or /api/jolokia/ is reachable and still accepts the default or a stolen login".
  class: scope

#6 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · "Debian's trixie security build is still listed vulnerable to CVE-2026-149118"
  This drops the two facts that change what a Debian user does. https://security-tracker.debian.org/tracker/CVE-2026-34197 (read this pass) lists bookworm, trixie and trixie (security) 5.17.6+dfsg-2+deb13u1 as vulnerable to the exploited Jolokia flaw too, and the CVE-2026-149118 page lists bookworm as vulnerable as well. Only sid is fixed, and the action "Upgrade to 5.19.13 or 6.4.1" has no Debian package behind it. The research item S1#6 carried this. Fix: replace the sentence with "As of 31 December Debian lists its bookworm and trixie ActiveMQ packages, security builds included, as vulnerable to both CVE-2026-34197 and CVE-2026-149118", citing both tracker pages.
  class: fix

#7 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · "cves[CVE-2026-149112] affected "... with LDAP login and an empty userSearchMatching""
  Dropped condition that limits who is exposed. The announcement says "a missing or empty userSearchMatching setting", so a broker with the setting absent is affected too. Fix: "with LDAP login and a missing or empty userSearchMatching".
  class: scope

#13 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · "**Detection:** web access logs for guest requests to the theme's customizer and preview routes, and on disk files that no update or administrator placed"
  The entry now says sites are compromised, but the Detection line gives no sign a responder can run ("files that no update or administrator placed" has no baseline). The same post gives behaviour signs: "Joomla has no PHP file of its own directly in /templates/, so any PHP file there deserves a look", and a .user.ini whose auto_prepend_file names a hidden file (grep -H auto_prepend_file .user.ini templates/.user.ini). Fix: replace "files that no update or administrator placed" with those two checks, plus a .txt file under /templates/ containing "class JConfig".
  class: fix

### F9 Surface contradiction

#12 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · "Exposure: "Joomla 3 sites on 4.5.x are offered no update and need the 4.5.38 zip installed by hand" vs actions[0] "(4.5.39 by manual zip install on Joomla 3)""
  This run moved actions[0] and cves[].fixed to 4.5.39 and left the Exposure line at 4.5.38, so the entry names two different zips. The cited page says "download the 4.5.39 zip" and "4.5.39 has since replaced it". Fix: "need the 4.5.39 zip installed by hand" (the first 4.5 release with the fix is 4.5.37, if cves[].fixed should name it).
  class: version

#16 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · "they are fixed in 16.10.18, 17.10.9 and 18.4.0"
  (low confidence) Both advisories' package tables list 16.10.18, but their Patches prose names only "XWiki 18.4.0 and 17.10.9". The entry takes the table without saying so. A 16.10 operator would want to know, or the clause could name the package table.
  class: version

### F10 Missed angles

#20 · runs/2026-12-31/2026-12-31T0355Z-intel · "borderline-drop: France PM warning on a cyberattack wave — no vector, actor or technique."
  (low confidence) The dropped item holds more than a warning: on 29 to 30 December the French National Assembly and election-results sites were defaced (a hacker calling itself 0xRuby claims a data theft), DGFiP disclosed data theft from cadastre.gouv.fr (intrusion of 23 to 24 December), and the Prime Minister announced further preventive shutdowns of public services. That is primary-sector targeting next door, and "no actor or technique" is not quite true. Search: "DGFiP cadastre intrusion Assemblée nationale 0xRuby décembre 2026".

### F11 Editorial / less-is-more flags

#9 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · "updates[] 2026-12-31T04:46:04Z summary: "Lupovis reports intrusions into ActiveMQ brokers ... on 19 brokers.""
  The record summary states less than its section, which also adds CVE-2026-149112 and CVE-2026-154292 (both newly in cves[]). Fix: add one sentence on the two bypasses fixed in the same releases.

#15 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · "Since 24 December mySites.guru has found web shells ... ([mySites.guru, 2026-12-23](...))"
  Events of 24 December and later are cited to a post labelled 23 December without naming its update (the page prints "Update, 29 December 2026"). Fix: "mySites.guru's post, updated 29 December, says that since 24 December ...", in the analysis and in the section.
  class: revision

#19 · runs/2026-12-31/2026-12-31T0355Z-intel · "Single-source: cve-2026-162564-upc-ravada ... cve-2026-113588-redcap ... and ncsc-nl-ai-tool-probing ... on a national CERT"
  The line reads as the full list but omits cve-2026-162357 UniFi OS (verification single-source-national-cert) and the single-source OTRS, Hyflock, Livewire, Mobiliar and Zabbix entries. Fix: add UniFi OS to the national-CERT group, or say which single-source cases the line lists.

### F16 Org-triage or priority miscalibration

#10 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · claim c7ddf32cd0 · "priority: notable, headline "ActiveMQ brokers under active intrusion: patch, change default logins and keep Jolokia closed""
  (low confidence) The entry now reports current intrusions through a KEV-listed flaw and default logins, a mining crew on 19 brokers and no fixed Debian package, and asks for action this week. That reads as the high bar (plausible exposure and a decision within 7 days), not notable. Against it: the exploited route needs an exposed console with default credentials.
  class: exploitation

### F18 Action-item discipline

#11 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim 130ac28d23 · ""... hunt all sites in the hosting account for web shells and readable configuration.php copies, remove them, then change ...""
  The action cannot be run safely as written. https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/: "The order matters because the kit restores itself, and removing its parts in the wrong order can take the site's PHP pages down" (first take the auto_prepend_file line out of both .user.ini files, wait 5 minutes, then delete everything together). Fix: "... first remove any auto_prepend_file line naming a hidden file from both .user.ini files and wait five minutes, then delete all attacker files together, then change ...".
  class: actions

### Verdict

NEEDS_FIXES (truth: 6, editorial: 8, advisory: 6)

Coverage: 1 F10 (low confidence): the French government incident wave dropped as a borderline item; no critical or high in-window item found missing
Claims: 52 in scope, 52 with a verdict row (F18 1, F3 3, F4 1, F5 2, ok 45)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  url_or_quote: 'gadget titles from 3.0-milestone-1 and notification preferences from 13.2-rc-1 (...); the second flaw only on instances that authenticate users with the authenticator from 2.8.1 before 2.26.0'
  summary: >-
    This run inserted two flaws into the Exposure line, so "the second flaw" (before the update: the OIDC flaw CVE-2026-160938) now reads as the gadget-title flaw, and says it affects only instances using the authenticator. GHSA-wf4j-mqqr-3jm2 says it "impacts all XWiki Standard since 3.0-milestone-1". Fix: replace "the second flaw" with "the OpenID Connect flaw (CVE-2026-160938)".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  claim_id: "56b5858c8a, e3ce9fdc07"
  url_or_quote: 'summary "Intrusions use the older Jolokia flaw with default logins." / change line "Intrusions hit ActiveMQ through the older Jolokia flaw: ..."'
  summary: >-
    Only the AI-agent intrusion is tied to CVE-2026-34197. For the 19-broker mining crew https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s says "We do not know which of the two bugs the crew used against each broker; the payload works with both", and that bug may be the new unauthenticated WebSocket one. Fix: "One intrusion used the older Jolokia flaw with the default login; which flaw a mining crew used on 19 brokers is unknown" in the summary, and word the change line the same way (naming the WS/WSS connectors beside Jolokia).
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  claim_id: "255a131ea5"
  url_or_quote: 'sourcing_note "the intrusions and the mining crew rest on Lupovis sensor observations."'
  summary: >-
    Neither intrusion rests on sensor observations. The AI-agent post says "We obtained the operator's working files from that server on 27 December", and the crew post says "We obtained the files on 164.52.193[.]95 the same day, including the crew's own web server log". Fix: "the intrusions and the mining crew rest on files and logs Lupovis took from the attackers' servers".
- code: F4
  category: hallucinated-fact
  class: exploitation
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  claim_id: "c7ddf32cd0"
  url_or_quote: 'techniques: [T1190, T1078.001, T1059.004, T1053.003, T1496]'
  summary: >-
    T1053.003 (cron) is contradicted for ActiveMQ. The crew post says that on the brokers the payload "quits before it writes the cron job or starts the wrapper", and the AI-agent intrusion used no cron. The body names no cron either. Fix: remove T1053.003 (T1496 is at most attempted, the same page says "the miner most likely never started on them").
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  url_or_quote: '**Exposure:** 5.14.0 before 5.19.13 and 6.0.0 before 6.4.1, only where a WS or WSS connector is enabled and reachable.'
  summary: >-
    The entry now leads with intrusions through CVE-2026-34197, but the only Exposure line still describes the WebSocket flaw, so a team without WS connectors reads "not exposed". https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118: the Jolokia bridge "needs a login, but ActiveMQ ships with admin:admin. Fixed in 5.19.4 and 6.2.3". Fix: add to Exposure "for the exploited flaw, any broker before 5.19.4 or 6.2.3 whose console or /api/jolokia/ is reachable and still accepts the default or a stolen login".
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  url_or_quote: "Debian's trixie security build is still listed vulnerable to CVE-2026-149118"
  summary: >-
    This drops the two facts that change what a Debian user does. https://security-tracker.debian.org/tracker/CVE-2026-34197 (read this pass) lists bookworm, trixie and trixie (security) 5.17.6+dfsg-2+deb13u1 as vulnerable to the exploited Jolokia flaw too, and the CVE-2026-149118 page lists bookworm as vulnerable as well. Only sid is fixed, and the action "Upgrade to 5.19.13 or 6.4.1" has no Debian package behind it. The research item S1#6 carried this. Fix: replace the sentence with "As of 31 December Debian lists its bookworm and trixie ActiveMQ packages, security builds included, as vulnerable to both CVE-2026-34197 and CVE-2026-149118", citing both tracker pages.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  url_or_quote: 'cves[CVE-2026-149112] affected "... with LDAP login and an empty userSearchMatching"'
  summary: >-
    Dropped condition that limits who is exposed. The announcement says "a missing or empty userSearchMatching setting", so a broker with the setting absent is affected too. Fix: "with LDAP login and a missing or empty userSearchMatching".
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  claim_id: "a974054f3e"
  url_or_quote: "Process creation: the broker's Java process fetching XML or starting `bash`."
  summary: >-
    New detection facts with no citation: the Lupovis link ends the bullet before and covers nothing after it, and no narrative sentence states them. Fetching XML is also network telemetry, not process creation. Fix: cite https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118 on this bullet and word it "Proxy logs: the broker's Java process fetching XML. Process creation: it starting bash".
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  url_or_quote: 'updates[] 2026-12-31T04:46:04Z summary: "Lupovis reports intrusions into ActiveMQ brokers ... on 19 brokers."'
  summary: >-
    The record summary states less than its section, which also adds CVE-2026-149112 and CVE-2026-154292 (both newly in cves[]). Fix: add one sentence on the two bypasses fixed in the same releases.
- code: F16
  category: org-triage
  class: exploitation
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  claim_id: "c7ddf32cd0"
  url_or_quote: 'priority: notable, headline "ActiveMQ brokers under active intrusion: patch, change default logins and keep Jolokia closed"'
  summary: >-
    (low confidence) The entry now reports current intrusions through a KEV-listed flaw and default logins, a mining crew on 19 brokers and no fixed Debian package, and asks for action this week. That reads as the high bar (plausible exposure and a decision within 7 days), not notable. Against it: the exploited route needs an exposed console with default credentials.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: "130ac28d23"
  url_or_quote: '"... hunt all sites in the hosting account for web shells and readable configuration.php copies, remove them, then change ..."'
  summary: >-
    The action cannot be run safely as written. https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/: "The order matters because the kit restores itself, and removing its parts in the wrong order can take the site's PHP pages down" (first take the auto_prepend_file line out of both .user.ini files, wait 5 minutes, then delete everything together). Fix: "... first remove any auto_prepend_file line naming a hidden file from both .user.ini files and wait five minutes, then delete all attacker files together, then change ...".
- code: F9
  category: surface-contradiction
  class: version
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  url_or_quote: 'Exposure: "Joomla 3 sites on 4.5.x are offered no update and need the 4.5.38 zip installed by hand" vs actions[0] "(4.5.39 by manual zip install on Joomla 3)"'
  summary: >-
    This run moved actions[0] and cves[].fixed to 4.5.39 and left the Exposure line at 4.5.38, so the entry names two different zips. The cited page says "download the 4.5.39 zip" and "4.5.39 has since replaced it". Fix: "need the 4.5.39 zip installed by hand" (the first 4.5 release with the fix is 4.5.37, if cves[].fixed should name it).
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  url_or_quote: '**Detection:** web access logs for guest requests to the theme''s customizer and preview routes, and on disk files that no update or administrator placed'
  summary: >-
    The entry now says sites are compromised, but the Detection line gives no sign a responder can run ("files that no update or administrator placed" has no baseline). The same post gives behaviour signs: "Joomla has no PHP file of its own directly in /templates/, so any PHP file there deserves a look", and a .user.ini whose auto_prepend_file names a hidden file (grep -H auto_prepend_file .user.ini templates/.user.ini). Fix: replace "files that no update or administrator placed" with those two checks, plus a .txt file under /templates/ containing "class JConfig".
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: "bc9f520fd3"
  url_or_quote: "Delete the attacker files before changing passwords."
  summary: >-
    This directive follows the last citation of the section and carries none, and no cited narrative sentence states it. Fix: move it before the citation or cite https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/ ("If a web shell is still on the site when you change the passwords, the attacker can read the new ones").
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  url_or_quote: 'Since 24 December mySites.guru has found web shells ... ([mySites.guru, 2026-12-23](...))'
  summary: >-
    Events of 24 December and later are cited to a post labelled 23 December without naming its update (the page prints "Update, 29 December 2026"). Fix: "mySites.guru's post, updated 29 December, says that since 24 December ...", in the analysis and in the section.
- code: F9
  category: surface-contradiction
  class: version
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  url_or_quote: "they are fixed in 16.10.18, 17.10.9 and 18.4.0"
  summary: >-
    (low confidence) Both advisories' package tables list 16.10.18, but their Patches prose names only "XWiki 18.4.0 and 17.10.9". The entry takes the table without saying so. A 16.10 operator would want to know, or the clause could name the package table.
- code: F4
  category: hallucinated-fact
  class: exploitation
  entry: runs/2026-12-31/2026-12-31T0355Z-intel
  url_or_quote: "No deep dive: the exploited items of the window (GLPI, OTRS) give a patch or a restriction to make, and no source describes an intrusion chain that a long-form part would add to the entries"
  summary: >-
    Both statements fail on disk. The window's exploited items are not only GLPI and OTRS (the new UI-TARS entry has status exploited, and this run moved PaperCut, vCenter, YOOtheme and others to exploited), and sources do describe intrusion chains (Lupovis broker to database to Alfresco two-factor, and Ransom-ISAC's Hyflock chain, a new entry of this run). Fix: keep only the decision and a true reason.
- code: F4
  category: hallucinated-fact
  class: exploitation
  entry: runs/2026-12-31/2026-12-31T0355Z-intel
  url_or_quote: "borderline-drop: CVE-2026-88773 NetScaler smuggling used for version fingerprinting — reconnaissance only, the parent entry already says exploited."
  summary: >-
    The parent entry 2026-09-28/cve-2026-88771-citrix-netscaler-preauth-rce-zero-day-kev does not say this of CVE-2026-88773: its cves[] status is [poc-public, patch-available] and its summary ends "CVE-2026-88773 has a public proof of concept with no exploitation seen". Fix the reason (for example: reconnaissance use only, and the builds that fix CVE-2026-88771 already cover it), or record the use on the entry as an internal record.
- code: F11
  category: editorial-advisory
  entry: runs/2026-12-31/2026-12-31T0355Z-intel
  url_or_quote: "Single-source: cve-2026-162564-upc-ravada ... cve-2026-113588-redcap ... and ncsc-nl-ai-tool-probing ... on a national CERT"
  summary: >-
    The line reads as the full list but omits cve-2026-162357 UniFi OS (verification single-source-national-cert) and the single-source OTRS, Hyflock, Livewire, Mobiliar and Zabbix entries. Fix: add UniFi OS to the national-CERT group, or say which single-source cases the line lists.
- code: F10
  category: missed-angle
  entry: runs/2026-12-31/2026-12-31T0355Z-intel
  url_or_quote: "borderline-drop: France PM warning on a cyberattack wave — no vector, actor or technique."
  summary: >-
    (low confidence) The dropped item holds more than a warning: on 29 to 30 December the French National Assembly and election-results sites were defaced (a hacker calling itself 0xRuby claims a data theft), DGFiP disclosed data theft from cadastre.gouv.fr (intrusion of 23 to 24 December), and the Prime Minister announced further preventive shutdowns of public services. That is primary-sector targeting next door, and "no actor or technique" is not quite true. Search: "DGFiP cadastre intrusion Assemblée nationale 0xRuby décembre 2026".
```

## Retro

Costliest: reading the long mySites.guru post and the folded vCenter history to settle contradictions that the scope rows do not cover (unchanged lines next to changed ones).
The XWiki and YOOtheme defects sit in unchanged text that a fire's change made wrong; a scope row for each labelled line of an updated entry would surface them directly.
none for tools
