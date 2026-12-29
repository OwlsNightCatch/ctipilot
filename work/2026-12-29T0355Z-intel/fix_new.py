import pathlib, sys
D = pathlib.Path('entries/2026-12-29')
LM = "[Le Matin, 2026-12-28](https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989)"
NOTICE = "https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/"
CN = f"[Citrix, 2026-12-28]({NOTICE})"
CTX = "[Citrix, 2026-12-28](https://support.citrix.com/external/article/CTX697472)"
THN = "[The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html)"
KEV = "[CISA KEV, 2026-11-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)"
MC = "[mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)"
MTHN = "[The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)"
SS = "[StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)"
LAVA = "[Lava Security, 2026-12-28](https://lava.security/blog/ansible-galaxy-compromise)"

E = {}
E['citrix-endpoint-management-cloud-breached-through-apache'] = [
 ('  Attackers exploited CVE-2026-90436 to copy customer data from Citrix\'s Endpoint Management cloud and against unmitigated\n  self-hosted XenMobile Server. Cloud customers must rotate every configured secret; self-hosted servers need the Rolling\n  Patch Hotfix.\n',
  '  Attackers exploited CVE-2026-90436 to copy customer data from Citrix\'s Endpoint Management cloud; the flaw is also\n  exploited against unmitigated self-hosted XenMobile Server. Cloud customers must rotate every configured secret;\n  self-hosted servers need the Rolling Patch Hotfix.\n'),
 ('event_date: "2026-12-28"', 'event_date: "2026-12-24"'),
 ('sources:\n  - url: "https://support.citrix.com/external/article/CTX697472"',
  f'sources:\n  - url: "{NOTICE}"\n    publisher: "Citrix (Cloud Software Group)"\n    date: "2026-12-28"\n    role: primary\n  - url: "https://support.citrix.com/external/article/CTX697472"'),
 ('verification: single-source\n', 'verification: single-source-victim\n'),
 ('sourcing_note: "Citrix speaks for its own products; the cloud incident details are from its incident notice as reported by The Hacker News."',
  'sourcing_note: "Citrix\'s incident notice and bulletin are first-hand; The Hacker News corroborates and adds the re-enrolment caution."'),
 ('  reliability: A\n', '  reliability: B\n'),
 ('replace certificates (APNs included), reset', 'replace certificates (renew APNs under the same Apple ID), reset'),
 ('then check servers that were reachable before the fix for compromise."', 'then check servers that were reachable before the fix: web and proxy logs for requests carrying a SOAP Fault, and shells or download tools started by the Java process."'),
 ('copied customer data on 24 December 2026. Depending on the customer this includes user',
  f'copied customer data on 24 December 2026 ({CN}). Depending on the customer this can include user'),
 ('It also includes configured credentials', 'It can also include configured credentials'),
 (f'**Exposure:** CEM cloud customers (Citrix has not said how many are affected and says it notified those it identified), and self-hosted XenMobile Server before 10.15 Rolling Patch 15 or before 10.16 Rolling Patch 10 ({CTX}).',
  f'**Exposure:** CEM cloud customers (Citrix says some are affected and that it notified them directly, {CN}; it gives no number, {THN}), and self-hosted XenMobile Server before 10.15 Rolling Patch 15 or before 10.16 Rolling Patch 10 ({CTX}). The data theft did not involve self-hosted servers ({CN}).'),
 ('Look at web and proxy logs of SOAP requests reaching the server, and processes started by its Java application server.',
  f'Look for inbound requests carrying a SOAP Fault element ({KEV}), and for shells or download tools started by the Java application server.'),
 (f'**Defender takeaway:** Citrix has fixed the hosted service, but customer-configured secrets stay the customer\'s job. Renew the APNs certificate under the same organisation name and Apple ID, or user devices must be re-enrolled ({THN}).',
  f'**Defender takeaway:** updated NetScaler Web App Firewall signatures help mitigate CVE-2026-90436 but do not replace the Hotfix ({CTX}). Renew the APNs certificate under the same organisation name and Apple ID; a different Apple ID means re-enrolling devices ({THN}).'),
]
E['city-of-lausanne-detected-a-cyberattack-website-and-velobox'] = [
 (f'A group calling itself Wasp listed it without naming data or showing samples ({LM}).\n\n**Defender takeaway:** Peer communes: know which resident services, bike lockers included, stop when municipal IT is disrupted, and how you reach their users without the website.',
  f'A group calling itself Wasp claims to hold city data without saying what; no theft of residents\' data is confirmed ({LM}).'),
]
E['ew-berikon-attack-on-an-external-service-provider-exposed'] = [
 ('and invoice data including amounts, due dates and payment status.\n\nBank details, card data and PDF invoices were not taken as far as known, and power supply was never at risk. The commune asks',
  'and invoice data including amounts, due dates and payment status, but as far as known no bank details, card data or PDF invoices, and power supply was never at risk. The commune asks'),
 ('\n\n**Defender takeaway:** Treat requests quoting real invoice data as possible fraud, and ask your billing or IT provider which of your data it holds and can reach.', ''),
]
E['datasport-attackers-copied-online-registrations-and-the-myds'] = [
 ('and for some participants the IBAN.\n\nCard data', 'and for some participants the IBAN ([Datasport, 2026-12-28](https://datasport.com/en/cyberangriff)).\n\nCard data'),
]
E['sogo-in-mailcow-unauthenticated-file-read-reported'] = [
 ('confirm the sogo 5.12.14-2 and dovecot 2.3.21.1-7 images run, and change DOVECOT_MASTER_PASS if you set it by hand."',
  'confirm the sogo 5.12.14-2 and dovecot 2.3.21.1-7 images run, and if you set DOVECOT_MASTER_PASS by hand change it and run docker compose up -d."'),
 ('set SKIP_SOGO=y (turns off webmail, CalDAV, CardDAV and ActiveSync) or add the project\'s nginx rules, then restart."',
  'set SKIP_SOGO=y and run docker compose up -d (turns off webmail, CalDAV, CardDAV and ActiveSync), or add the project\'s nginx rules and run docker compose restart."'),
 ('and for Dovecot master-user logins not made by SOGo."', 'and for Dovecot master-user logins from anywhere other than the SOGo container or localhost."'),
 (f', the flaw has no CVE identifier, and SOGo servers outside mailcow have no fixed release from the maintainer ({MTHN}).',
  f' and the flaw has no CVE identifier ({MTHN}).'),
 ('**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a.',
  '**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a, and SOGo outside mailcow, for which the maintainer has no fixed release.'),
 ('- Web access logs: request URIs with backslashes, encoded null bytes, encoded dot-dot segments or an encoded leading slash, which the interim nginx rules reject',
  '- Web access logs: request URIs with, before any `?`, a backslash (raw or encoded) or an encoded null byte, a dot-dot segment (plain or encoded), or an encoded slash in the first path segment, which the interim nginx rules reject'),
 ('- Dovecot logs: master-user logins from anything other than SOGo.',
  f'- Dovecot logs: master-user logins from anywhere other than the SOGo container or localhost, apart from your own use of a hand-set master password ({MTHN}).'),
 (f'\n\n**Defender takeaway:** updating does not change a password you set yourself. Where DOVECOT_MASTER_PASS was set by hand, change it after the update ({MC}).', ''),
]
E['cve-2026-160954-sogo-unauthenticated-sql-injection-through'] = [
 ('  - url: "https://security-tracker.debian.org/tracker/CVE-2026-160954"\n    publisher: "Debian Security Tracker (as read)"\n    date: "2026-12-29"\n    role: corroborating\n',
  '  - url: "https://security-tracker.debian.org/tracker/CVE-2026-160954"\n    publisher: "Debian Security Tracker (as read)"\n    date: "2026-12-29"\n    role: corroborating\n  - url: "https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b"\n    publisher: "mailcow"\n    date: "2026-12-28"\n    role: corroborating\n  - url: "https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html"\n    publisher: "The Hacker News"\n    date: "2026-12-29"\n    role: corroborating\n'),
 ('references: []', 'references: ["2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported"]'),
 ('  - "Upgrade every SOGo server to 5.12.14 (5.12.13 at minimum); a distribution package listed as vulnerable needs an upstream or fixed build."',
  '  - "Upgrade every SOGo server to 5.12.14 (5.12.13 at minimum); a distribution package listed as vulnerable needs an upstream or fixed build. This does not close the separate SOGo file-read flaw, for which no SOGo release has a fix yet."'),
 ('The later release 5.12.14 fixes further flaws, some critical ([Alinto, 2026-11-24](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.14)).',
  f'The later release 5.12.14 fixes further flaws, some critical ([Alinto, 2026-11-24](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.14)), but not the separate file-read flaw mailcow reports exploited: no SOGo release carries that fix yet ({MC}, {MTHN}).'),
 ('SOGo database logs for unexpected statements on session records, and sessions without a matching login, are the places to look.',
  'Look in database query logs, where enabled, for session-record lookups whose session-key value contains quotes or SQL syntax, and for sessions without a matching login.'),
]
E['ansible-galaxy-compromised-through-a-zero-day'] = [
 ('event_date: "2026-12-28"', 'event_date: "2026-12-07"'),
 ('compare archive SHA-256 checksums with those recorded at approval; treat hosts that ran an unexplained difference as potentially compromised and rotate',
  'compare archive SHA-256 checksums with those recorded at approval, or where none was recorded with the publisher\'s git tag or release; where a collection with an unexplained difference ran, treat the hosts as potentially compromised and rotate'),
 ('The Ansible Community has taken the site offline, rotated credentials and invalidated all Galaxy sessions, and the site stays offline during the investigation',
  'As updated on 28 December, the Ansible Community says it has taken the site offline, rotated credentials and invalidated all Galaxy sessions, and the site stays offline during the investigation'),
 ('It found no malicious change to any installable collection among', 'It found no malicious change to any collection a user would install among'),
 (f'**Exposure:** organisations that downloaded collections since 7 December, directly or through a mirror or cache. Pinning a version does not prove the code matches what was reviewed ({LAVA}).',
  f'**Exposure:** organisations that downloaded collections since 7 December, directly or through a mirror or cache ({LAVA}), accounts that signed in to Galaxy with GitHub, and self-hosted galaxy_ng or Private Automation Hub instances that accept uploads, for which no Red Hat fix is out ({SS}).'),
 (f'**Detection:** compare saved archive checksums with those recorded at approval, since a fresh download only shows what Galaxy serves now ({LAVA}).',
  f'**Detection:** proxy, CI and process network logs since 7 December show Galaxy downloads as two connections from the `ansible-galaxy` process (shown as `python3`), one to `galaxy.ansible.com` for the API and one to `ansible-galaxy-ng.s3.dualstack.us-east-1.amazonaws.com` for the archive ({SS}).'),
]
E['unit-42-rogue-screenconnect-and-anydesk-hunting'] = [
 ('techniques: [T1219, T1036, T1053.005, T1547.001, T1685, T1505.003, T1105]', 'techniques: [T1190, T1219, T1036, T1053.005, T1547.001, T1685, T1505.003, T1105]'),
 ('references: []', 'references: ["2026-05-28/microsoft-defender-experts-ai-chatbot-search-poisoning-exten"]'),
 ('It weakens the host\'s defences, persists through a Run key and a scheduled task,', 'An operator-pushed PowerShell script weakens the host\'s defences and persists through a Run key and a scheduled task,'),
 ('the Digger RAT and miner manager,', 'the Digger RAT, which manages miners and steals credentials,'),
 ('attackers holding web shells on a Southeast Asian government web server had the IIS worker process fetch AnyDesk',
  'attackers who had uploaded web shells through a Southeast Asian government\'s IIS document portal, whose upload form did not validate file types and ran them as SYSTEM, had the IIS worker process fetch AnyDesk'),
 ('- An installer running under `w3wp.exe` or PowerShell.', '- An installer running under `w3wp.exe` or PowerShell.\n- PowerShell or `cmd.exe` started by the remote-access client that disables Defender or logging, or adds Run keys and scheduled tasks.'),
]
E['cve-2026-145722-and-cve-2026-145723-systancia-cyberelements'] = [
 ('lets a remote attacker without credentials run commands as the zope user', 'could let a remote attacker without credentials run commands as the zope user'),
 ('Orange Cyberdefense states both flaws have been exploited in the wild ([Orange Cyberdefense, 2026-12-28](https://advisories.orangecyberdefense.com/api/advisories/172/)).',
  'Orange Cyberdefense states both flaws have been exploited in the wild ([Orange Cyberdefense, 2026-12-28](https://advisories.orangecyberdefense.com/api/advisories/171/), [Orange Cyberdefense, 2026-12-28](https://advisories.orangecyberdefense.com/api/advisories/172/)).'),
]
E['cve-2026-149118-apache-activemq-classic-websocket'] = [
 ('unrestricted transport-factory selection in WebSocket connectors', 'insufficiently restricted transport-factory selection in WebSocket connectors'),
 ('**Detection:** firewall or proxy logs for upgrade requests to the WebSocket ports from outside the expected client networks, and process creation under the broker\'s Java process.',
  '**Detection:** connections to the WebSocket ports (61614 in the shipped configuration) from outside the expected client networks, in firewall or proxy logs, and process creation under the broker\'s Java process.'),
]
E['claude-desktop-shipped-a-server-unlocked-device-check-module'] = [
 ('and no reading of conversations was found.', 'and no reading of conversations was found, although some of the module\'s requests could not be decrypted.'),
]
E['cve-2026-160819-and-cve-2026-160938-xwiki-guest-code'] = [
 ('  Unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki,', '  By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki,'),
 (', then review administrator sign-ins since it was deployed."', '."'),
 (f'**Defender takeaway:** aim above the minimum. A hosting provider reports that current XWiki releases list further security fixes still under embargo ([WZ-IT, 2026-12-18](https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/)).',
  '**Defender takeaway:** aim above the minimum. Move off 16.10, which has no fix for four of the December flaws; 17.10.11, 18.4.3 or 18.10.0 and later fix all 13 advisories of 15 to 17 December, three of them guest code execution, and current releases list further fixes still under embargo ([WZ-IT, 2026-12-18](https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/)).'),
]
E['cve-2026-160357-hitachi-content-platform'] = [
 ('disabling the query API affects applications that use the HCP Search API (',
  'disabling the query API affects applications that use the HCP Search API. The advisory adds a second mitigation, restricting gateway forwarded headers and external XML access on every node with Hitachi\'s Global Support Center, and says to contact it first where the API cannot be disabled ('),
 ('since stopping only the indexer is not enough; before any cleanup,', 'since stopping only the indexer is not enough, and restrict gateway forwarded headers and external XML access with Hitachi support; before any cleanup,'),
 ('for requests to `/query`', 'for suspicious requests to `/query`'),
]
E['cacti-behind-nginx-with-php-fpm-unauthenticated'] = [
 ('title: "Cacti 1.2.31 behind nginx with PHP-FPM:', 'title: "Cacti 1.2.0 to 1.2.31 behind nginx with PHP-FPM:'),
 ('(or set cgi.fix_pathinfo=0 for the pool), then', '(or set cgi.fix_pathinfo=0 for the pool after testing the other applications on it), then'),
 ('verification: multi-source\nsourcing_note: null\n', 'verification: single-source\nsourcing_note: "The flaw rests on the Cacti project\'s advisory with the reporter\'s research; Field Effect restates it."\n'),
 ('  credibility: 1\n', '  credibility: 2\n'),
 ('Cacti decides which pages skip the login check from the script name, so a request', 'Behind nginx with PHP-FPM and without a file check, a request'),
 ('runs it without authentication and can create a permanent administrator account.', 'runs it without authentication and can create a permanent administrator account, because Cacti decides which pages skip the login check from the script name.'),
 (', which includes the packaged default server of Rocky 9; the Fedora, CentOS Stream and Alma PHP packages ship the same configuration text ',
  ', which includes the packaged default server of Rocky 9 (the Fedora, CentOS Stream and Alma PHP packages ship the same text), nginx\'s published PHP example and a server set up by Cacti\'s nginx guide for Rocky 9/10; the EPEL package 1.2.30-2.el9 with its own nginx file is not exposed '),
 ('**Defender takeaway:** fixing nginx does not remove an account already created through the bypass (',
  '**Defender takeaway:** fixing nginx does not remove an account already created through the bypass, and the application log does not record account creation, so where the pattern shows, treat SNMP community strings as exposed and rotate them ('),
]

fails = []
for slug, reps in E.items():
    p = D / f'{slug}.md'
    t = p.read_text()
    for old, new in reps:
        n = t.count(old)
        if n != 1:
            fails.append((slug, n, old[:90]))
            continue
        t = t.replace(old, new)
    p.write_text(t)
print('failed:', len(fails))
for f in fails:
    print(f)
