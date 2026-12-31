# review entries/2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 5/5, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "STARFACE phone systems: takeover without login, hotfixes do not clean a compromised system"
    5  headline: "STARFACE phone systems are being taken over without login; patching does not remove the attacker"
    6  summary: >
    7    Since 20 December 2026 attackers have taken over STARFACE telephone systems with an internet-reachable web
    8    interface, without login, Fluxpunkt, a module vendor, reports. STARFACE's 23 December hotfixes (9.0.3.13,
    9    10.0.2.10, 11.0.0.19) close the vector but leave an existing compromise in place. Take the web interface offline,
   10    patch, check for foreign modules and rotate stored credentials.
   11  discovered_at: "2026-12-24T04:34:29Z"
   12  updated_at: "2026-12-31T04:46:19Z"
   13  event_date: "2026-12-23"
   14  run_id: 2026-12-24T0355Z-intel
   15  priority: high
   16  immediate_action: null
   17  tags: [vulnerabilities, actively-exploited, pre-auth, patch-available, data-breach]
   18  regions: [dach, switzerland]
   19  sectors: [public-sector, technology]
   20  entities: [product:starface]
   21  techniques: [T1190, T1505, T1552]
   22  affected_products: ["STARFACE"]
   23  cves: []
   24  sources:
        … 5 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 25-44
   45  closed_sources: []
   46  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 47-52
   53  verification: multi-source
   54  sourcing_note: >
   55    The attack path and persistence are Fluxpunkt's analysis (it sells the Shield module it recommends). STARFACE confirms
   56    targeted attacks, ships the fix and, in a partner notice BornCity reproduces, reports SIP credentials read out.
   57  confidence: high
   58  references: []
   59  deep_dive: false
   60  deep_dive_category: null
   61  org_triage: null
   62  classification:
   63    reliability: B
   64    credibility: 2
   65  watchlist_hit: false
   66  actions:
   67    - "Take every STARFACE web interface off the internet (ports 80 and 443, VPN only) and install hotfix 9.0.3.13, 10.0.2.10 or 11.0.0.19; no hotfix is listed below version 9, so keep such a system offline and upgrade it."
   68    - "Check each system for modules, SIP peers, administrators, SSH keys and scheduled tasks nobody created and for unexplained calls since 20 December; on a hit, have the provider block the SIP trunk credentials at once, snapshot the VM and export logs and call lists before deleting anything, then reinstall, rotate every stored credential at its target system and, with STARFACE Connect, change the system's hardware ID."
   69  updates:
   70    - at: "2026-12-31T04:46:19Z"
   71      run_id: 2026-12-31T0355Z-intel
   72      type: update
   73      summary: >
   74        STARFACE's page, updated 30 December 2026, says its partners now have clean-up modules that remove
   75        the malware known so far; installation and checks are done only by the partner, so customers should
   76        contact theirs.
   77      fields: [body]
   78  migrated_from: null
   79  ---
   80  
   81  STARFACE, a German telephone-system vendor, confirms targeted attacks on its systems and published a security update on 2026-12-23 that closes the exploited vulnerability ([STARFACE, 2026-12-23](https://starface.com/sicherheitsvorfall-bei-starface-telefonanlagen/)); STARFACE names no CVE identifier, and its release notes say the update does not by itself remedy an existing compromise ([STARFACE release notes, 2026-12-23](https://www.starface.de/support/de/versionhistory.php)). Fluxpunkt, a vendor of STARFACE modules, reports that since the early evening of 20 December attackers have taken over systems whose web interface is reachable from the internet, with no login, and installed a malicious module as a backdoor able to run commands with full system rights; its code runs even where no module instance was created ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)). SIP credentials and user data were read out, and some systems placed test calls to 0800 numbers, in part with an attempt to spoof a bank's number; on a compromised system every other stored credential, Microsoft 365 secrets and mail and file-share accounts included, has to be treated as known ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)). BornCity, relaying information from the vendor passed on by a reader, puts the affected systems at those of about 600 partners ([BornCity, 2026-12-22](https://borncity.com/blog/2026/12/23/sicherheitsluecke-in-starface-telefonanlagen-anlagen-moeglicherweise-kompromittiert/)).
   82  
   83  **Exposure:** STARFACE systems of any version whose web interface is or was reachable from the internet; malicious modules were also found on systems older than version 9. STARFACE cloud systems without their own public address were largely shielded by the proxy in front of them, though the vendor reports isolated cloud cases ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)).
   84  
   85  **Detection:** in the module list, modules no administrator installed; in the telephony configuration, SIP peers and copies of Asterisk files nobody created; in call records and the provider's itemised bill since 20 December, calls nobody made, above all to 0800 numbers at night or weekends; on the system, unknown files in the web directory, new administrators, unknown SSH keys and scheduled tasks ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)). A clean module list is not proof.
   86  
   87  **Defender takeaway:** disconnect the web interface from the internet at once ([heise Security, 2026-12-23](https://www.heise.de/news/Jetzt-handeln-Angriffe-auf-Starface-Telefonanlagen-11570389.html)). An update alone leaves an attacker in place: on a compromised system have the provider block the SIP trunk credentials at once and issue new ones only after cleanup, snapshot the VM and export logs and call lists before deleting anything, remove the known malicious modules with Fluxpunkt's Shield module (STARFACE 10 and later), plan a reinstall (at once where protection needs are high, such as control rooms, critical infrastructure and health), restore only backups made on 19 December or earlier, and then change every other stored credential, Entra app secrets and directory service accounts included ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)); with STARFACE Connect, also change the system's hardware ID after cleanup, which renews the Connect credentials ([STARFACE release notes, 2026-12-23](https://www.starface.de/support/de/versionhistory.php); [Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)). STARFACE's release notes list hotfixes only for branches 9, 10 and 11 ([STARFACE release notes, 2026-12-23](https://www.starface.de/support/de/versionhistory.php)); for older systems Fluxpunkt advises isolating them and upgrading to STARFACE 11 ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)).
   88  
   89  ## Update — 2026-12-31T04:46:19Z
   90  
   91  STARFACE's page, updated 30 December 2026, says its partners now have clean-up modules that remove the malware known so far and that the vendor has reported the incident to the authorities. Installation and checks are done only by the partner, so customers should contact theirs ([STARFACE, 2026-12-23](https://starface.com/sicherheitsvorfall-bei-starface-telefonanlagen/)). Fluxpunkt's page, updated 29 December, says STARFACE released one module for systems and one for backups ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)). The modules cover only known malware, so the call, account and module checks still apply.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -12 +12 @@ discovered_at: "2026-12-24T04:34:29Z"
updated_at: [-null-]{+"2026-12-31T04:46:19Z"+}
@@ -69 +69,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-31T04:46:19Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      STARFACE's page, updated 30 December 2026, says its partners now have clean-up modules that remove+}
{+      the malware known so far; installation and checks are done only by the partner, so customers should+}
{+      contact theirs.+}
{+    fields: [body]+}
@@ -79,0 +88,4 @@ STARFACE, a German telephone-system vendor, confirms targeted attacks on its sys

{+## Update — 2026-12-31T04:46:19Z+}

{+STARFACE's page, updated 30 December 2026, says its partners now have clean-up … (80 words, whole in the current state above) … only known malware, so the call, account and module checks still apply.+}
