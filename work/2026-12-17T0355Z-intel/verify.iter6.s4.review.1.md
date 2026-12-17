# review entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 2/3, updates 1/2, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-41225: F5 BIG-IP iControl REST may let an authenticated Manager-role account run arbitrary commands and bypass Appliance mode (May 2026 quarterly)"
    5  headline: "F5 BIG-IP: iControl REST flaw may let a Manager-role account run commands and escape Appliance mode (CVE-2026-41225)"
    6  summary: "F5's quarterly security notification of 2026-05-13 fixes CVE-2026-41225 in BIG-IP iControl REST, where an authenticated attacker with at least the Manager role and network access to the management port or self IP addresses can create configuration objects that run arbitrary commands, which F5 says may let it escalate privileges or bypass Appliance mode. F5 scores it CVSS 4.0 8.6 and calls it a control-plane issue only; fixed versions are 21.0.0.2, 17.5.1.6 and 17.1.3.2, the 16.1 branch has no fixed version listed, and CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-16."
    7  discovered_at: "2026-05-17T05:00:02Z"
    8  updated_at: "2026-12-17T04:35:42Z"
    9  event_date: 2026-05-13
   10  run_id: 2026-05-17-4381863a
   11  priority: high
   12  immediate_action: null
   13  tags:
   14    - vulnerabilities
   15    - rce
   16    - priv-esc
   17    - patch-available
   18    - actively-exploited
   19    - cisa-kev
   20  regions:
   21    - global
   22  sectors:
   23    - technology
   24  entities: []
   25  techniques: [T1078, T1059, T1068]
   26  affected_products: ["F5 BIG-IP"]
   27  cves:
   28    - id: CVE-2026-41225
   29      cvss: "8.6 (CVSS 4.0, F5 via ENISA EUVD); 9.1 (CVSS 3.1, NCSC-NL)"
   30      epss: null
   31      type: rce
   32      vector: zero-click
   33      auth: admin-required
   34      status:
   35        - exploited
   36        - cisa-kev
   37        - patch-available
   38      affected: "BIG-IP 21.0.0 before version 21.0.0.2, 17.5.0 before version 17.5.1.6 and 17.1.0 before version 17.1.3.2; the 16.1 branch from 16.1.0, listed with no fixed version (ENISA's record says versions past end of technical support are not evaluated)"
   39      fixed: "version 21.0.0.2, version 17.5.1.6, version 17.1.3.2; no fix listed for the 16.1 branch"
   40  sources:
        … 4 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 41-56
   57    - url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
   58      publisher: "CISA"
   59      date: "2026-12-16"
   60      role: corroborating
   61    - url: "https://cyber.gc.ca/en/alerts-advisories/f5-security-advisory-av26-461"
   62      publisher: "Canadian Centre for Cyber Security"
   63      date: "2026-05-13"
   64      role: corroborating
   65  closed_sources: []
   66  evidence:
        … 2 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 67-72
   73    - quote: "On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-41225 to their Known Exploited Vulnerabilities (KEV) Database."
   74      publisher: "Canadian Centre for Cyber Security"
   75      source_url: "https://cyber.gc.ca/en/alerts-advisories/f5-security-advisory-av26-461"
   76  verification: single-source
   77  sourcing_note: >
   78    F5 is the vendor and numbering authority; the description, versions and CVSS 4.0
   79    score come from F5's record in ENISA's EUVD and the quoted impact statement from SecurityWeek, while NCSC-NL restates the advisory with a CVSS 3.1 score. The exploitation status rests on CISA's catalogue listing of 2026-12-16, which CCCS repeats and which names no actor or victim; SecurityWeek's statement that no flaw of the notification appeared exploited dates from 2026-05-14.
   80  confidence: high
   81  references: []
   82  deep_dive: false
   83  deep_dive_category: null
   84  org_triage: null
   85  classification:
   86    reliability: A
   87    credibility: 2
   88  watchlist_hit: false
   89  actions:
   90    - "Upgrade BIG-IP 21.0.0 before 21.0.0.2, 17.5.0 before 17.5.1.6 and 17.1.0 before 17.1.3.2 to a fixed version now, because CISA lists CVE-2026-41225 as exploited, and move BIG-IP on the 16.1 branch, which has no fixed version listed, to a fixed release."
   91    - "On every BIG-IP whose iControl REST was reachable beyond the management network, review the control-plane audit log from 2026-11-23, the date ENISA's EUVD gives for the start of exploitation, for configuration objects created through iControl REST by Manager-role accounts."
   92  migrated_from: briefs/2026-05-17.md
   93  updates:
   94  … 2026-10-21T20:23:39Z correction: CVE-2026-41225 affects BIG-IP, not BIG-IQ, and is fixed in versions 21.0.0.2, 17.5.1.6 and 17.1.3.2, with the 16.1 branch past end of technical support; F5 published the quarterly notification on 2026-05-13. The flaw needs an authenticated Manager-role account with network access to iControl REST and has no data-plane exposure; no source describes a credential-theft chain or a European public-sector deployment base, and the list of secondary CVE ids by flaw class did not match NCSC-NL's advisory. F5 scores it CVSS 4.0 8.6, and NCSC-NL's 9.1 is a CVSS 3.1 score with a changed scope.
  106    - at: "2026-12-17T04:35:42Z"
  107      run_id: 2026-12-17T0355Z-intel
  108      type: update
  109      summary: >
  110        CISA added CVE-2026-41225 to its Known Exploited Vulnerabilities catalogue on 2026-12-16, so the
  111        earlier statement that none of the quarterly notification's flaws were exploited no longer holds for
  112        this one; ENISA's EUVD lists it as exploited since 2026-11-23.
  113      fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title]
  114  ---
  115  
  116  F5 announced on 2026-05-13 the fixes in its quarterly security notification ([F5 K000160932](https://my.f5.com/manage/s/article/K000160932); [SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)), among them CVE-2026-41225 in BIG-IP iControl REST: an authenticated attacker with at least the Manager role can create configuration objects that allow running arbitrary commands ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). F5 says the flaw may let a highly privileged attacker with network access to the iControl REST endpoint through the BIG-IP management port or self IP addresses escalate privileges or bypass Appliance mode restrictions, that in Appliance mode deployments a successful exploit can allow the attacker to cross a security boundary, and that there is no data-plane exposure ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)). F5 scores it CVSS 4.0 8.6 ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986); [SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)), and NCSC-NL lists a CVSS 3.1 score of 9.1 with a changed scope ([NCSC-NL NCSC-2026-0162, 2026-05-15](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0162.json)). Affected are BIG-IP 21.0.0 before version 21.0.0.2, 17.5.0 before version 17.5.1.6 and 17.1.0 before version 17.1.3.2, with the 16.1 branch listed from 16.1.0 with no fixed version and ENISA's record noting that versions past end of technical support are not evaluated ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). SecurityWeek counts over 19 high-severity and 32 medium-severity fixes across BIG-IP, BIG-IQ and NGINX in the same notification, none of them exploited in the wild as of 2026-05-14 ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)), and NCSC-NL's advisory lists 43 CVEs for BIG-IP and BIG-IQ ([NCSC-NL NCSC-2026-0162, 2026-05-15](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0162.json)).
  117  
  118  **Exposure:** BIG-IP systems on the affected branches whose iControl REST endpoint is reachable through the management port or a self IP address by an account holding the Manager role or higher ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986); [SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)); in Appliance mode deployments a successful exploit could cross a security boundary ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)).
  119  
  120  **Detection:** in the BIG-IP control-plane audit log, configuration objects created through iControl REST by Manager-role accounts, especially from source addresses outside the management network or outside change windows, since creating such objects is how the flaw runs commands ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)).
  121  
  122  **Defender takeaway:** upgrade BIG-IP to version 21.0.0.2, 17.5.1.6 or 17.1.3.2 now, because CISA lists the flaw as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and first where Appliance mode is in use or where iControl REST is reachable beyond the management network ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/); [ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)); the 16.1 branch has no fix listed and needs a move to a fixed release ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)).
  123  
  124  ## Correction — 2026-10-21T20:23:39Z
  125  
  126  CVE-2026-41225 is listed for BIG-IP only, in 21.0.0 before version 21.0.0.2, 17.5.0 before version 17.5.1.6 and 17.1.0 before version 17.1.3.2, with the 16.1 branch listed from 16.1.0 with no fixed version, and ENISA's record notes that versions past end of technical support are not evaluated ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)); F5 published it on 2026-05-13 ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)). The prerequisite is an authenticated account with at least the Manager role and network access to iControl REST through the management port or a self IP address, and F5 says there is no data-plane exposure ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)); no source describes a credential-theft chain, a European public-sector deployment base or monitoring guidance. The secondary list of CVE ids grouped by flaw class did not match NCSC-NL's advisory, which gives the cleartext SSH-password exposure and the SNMP-object privilege escalation as separate flaws with their own ids ([NCSC-NL NCSC-2026-0162, 2026-05-15](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0162.json)). F5's own score is CVSS 4.0 8.6 ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)); the 9.1 comes from NCSC-NL as a CVSS 3.1 score with a changed scope ([NCSC-NL NCSC-2026-0162, 2026-05-15](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0162.json)).
  127  
  128  ## Update — 2026-12-17T04:35:42Z
  129  
  130  CISA added CVE-2026-41225, listed as F5 BIG-IP Incorrect Use of Privileged APIs, to its Known Exploited Vulnerabilities catalogue on 2026-12-16, on evidence of active exploitation ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the Canadian Centre for Cyber Security records the listing in Update 1 (2026-12-16) of its F5 advisory AV26-461 ([CCCS, 2026-05-13](https://cyber.gc.ca/en/alerts-advisories/f5-security-advisory-av26-461)). The alert gives no actor, victim or technique, so the prerequisite stays the Manager-role account described above. ENISA's EUVD record, updated 2026-12-16, lists the flaw as exploited since 2026-11-23, the only source reviewed to say so ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). SecurityWeek's report of 2026-05-14 that none of the quarterly notification's flaws appeared exploited is superseded for this one.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,3 +4,3 @@ kind: vulnerability
title: "CVE-2026-41225: F5 BIG-IP iControl REST [-lets-]{+may let+} an authenticated Manager-role account run arbitrary commands and bypass Appliance …
headline: "F5 BIG-IP: iControl REST flaw [-lets-]{+may let+} a Manager-role account run commands and escape Appliance mode (CVE-2026-41225)"
… IP addresses can create configuration objects that run arbitrary commands, [-escalating-]{+which F5 says may let it escalate+} privileges or [-bypassing-]{+bypass+} Appliance mode. F5 scores it CVSS 4.0 8.6 and calls … fixed versions are 21.0.0.2, 17.5.1.6 and 17.1.3.2, the 16.1 branch [-is past end of technical support, and-]{+has+} no [-exploitation was reported as of 2026-05-14."-]{+fixed version listed, and CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-16."+}
@@ -7,0 +8 @@ discovered_at: "2026-05-17T05:00:02Z"
{+updated_at: "2026-12-17T04:35:42Z"+}
@@ -10 +11 @@ run_id: 2026-05-17-4381863a
priority: [-routine-]{+high+}
@@ -16,0 +18,2 @@ tags:
  {+- actively-exploited+}
{+  - cisa-kev+}
@@ -31,0 +35,2 @@ cves:
      {+- exploited+}
{+      - cisa-kev+}
@@ -33 +38 @@ cves:
… and 17.1.0 before version 17.1.3.2; the 16.1 branch from 16.1.0, {+listed with no fixed version (ENISA's record says versions+} past end of technical support [-and-]{+are+} not [-evaluated by F5"-]{+evaluated)"+}
@@ -51,0 +57,8 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://cyber.gc.ca/en/alerts-advisories/f5-security-advisory-av26-461"+}
{+    publisher: "Canadian Centre for Cyber Security"+}
{+    date: "2026-05-13"+}
{+    role: corroborating+}
@@ -60,3 +73,3 @@ evidence:
  - quote: [-"None of these vulnerabilities appears-]{+"On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-41225+} to [-have been exploited in the wild."-]{+their Known Exploited Vulnerabilities (KEV) Database."+}
    publisher: [-SecurityWeek-]{+"Canadian Centre for Cyber Security"+}
    source_url: [-"https://www.securityweek.com/f5-patches-over-50-vulnerabilities/"-]{+"https://cyber.gc.ca/en/alerts-advisories/f5-security-advisory-av26-461"+}
@@ -66 +79 @@ sourcing_note: >
… while NCSC-NL restates the advisory with a CVSS 3.1 score. {+The exploitation status rests on CISA's catalogue listing of 2026-12-16, which CCCS repeats and which names no actor or victim; SecurityWeek's statement that no flaw of the notification appeared exploited dates from 2026-05-14.+}
@@ -68 +80,0 @@ confidence: high
[-update_of: null-]
@@ -77 +89,3 @@ watchlist_hit: false
actions:
  [-[]-]{+- "Upgrade BIG-IP 21.0.0 before 21.0.0.2, 17.5.0 before 17.5.1.6 and 17.1.0 before … (41 words, whole in the current state above) … 16.1 branch, which has no fixed version listed, to a fixed release."+}
{+  - "On every BIG-IP whose iControl REST was reachable beyond the management network, review the control-plane audit log from 2026-11-23, the date ENISA's EUVD gives for the start of exploitation, for configuration objects created through iControl REST by Manager-role accounts."+}
@@ -91,0 +106,8 @@ updates:
  {+- at: "2026-12-17T04:35:42Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA added CVE-2026-41225 to its Known Exploited Vulnerabilities catalogue on 2026-12-16, so the+}
{+      earlier statement that none of the quarterly notification's flaws were exploited no longer holds for+}
{+      this one; ENISA's EUVD lists it as exploited since 2026-11-23.+}
{+    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title]+}
@@ -94 +116 @@ updates:
… allow running arbitrary commands ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). F5 says the flaw [-lets-]{+may let+} a highly privileged attacker with network access to the iControl … self IP addresses escalate privileges or bypass Appliance mode restrictions, [-crossing a security boundary-]{+that+} in Appliance mode [-deployments,-]{+deployments a successful exploit can allow the attacker to cross a security boundary,+} and that there is no data-plane exposure ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)). F5 … and 17.1.0 before version 17.1.3.2, with the 16.1 branch listed [-as affected and, being-]{+from 16.1.0 with no fixed version and ENISA's record noting that versions+} past end of technical [-support,-]{+support are+} not evaluated ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). SecurityWeek counts over 19 high-severity and …
@@ -96 +118 @@ F5 announced on 2026-05-13 the fixes in its quarterly security notification ([F5
… holding the Manager role or higher ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986); [SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)); {+in+} Appliance mode deployments [-lose the-]{+a successful exploit could cross a security+} boundary[-that mode is meant to enforce-] ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)).
@@ -100 +122 @@ F5 announced on 2026-05-13 the fixes in its quarterly security notification ([F5
**Defender takeaway:** upgrade BIG-IP to version 21.0.0.2, 17.5.1.6 or 17.1.3.2 [-in-]{+now, because CISA lists+} the [-regular cycle, earlier-]{+flaw as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and first+} where Appliance mode is [-the control that keeps administrators out of the shell-]{+in use+} or where iControl REST is reachable beyond the management network … the 16.1 branch has no fix listed and needs a [-supported-]{+move to a fixed+} release ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)).
@@ -104 +126,5 @@ F5 announced on 2026-05-13 the fixes in its quarterly security notification ([F5
… 17.5.1.6 and 17.1.0 before version 17.1.3.2, with the 16.1 branch {+listed from 16.1.0 with no fixed version, and ENISA's record notes that versions+} past end of technical support [-and-]{+are+} not evaluated ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)); F5 published it on 2026-05-13 ([SecurityWeek, …

{+## Update — 2026-12-17T04:35:42Z+}

{+CISA added CVE-2026-41225, listed as F5 BIG-IP Incorrect Use of Privileged APIs, … (104 words, whole in the current state above) … of the quarterly notification's flaws appeared exploited is superseded for this one.+}
