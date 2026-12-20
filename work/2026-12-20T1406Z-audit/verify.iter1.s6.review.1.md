# review entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 6/6, evidence 3/3, updates 2/3, sections 1/3 (Read the file at those lines for any of them)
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
        … 6 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 41-64
   65  closed_sources: []
   66  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 67-75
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
   91    - "On every BIG-IP whose iControl REST was reachable beyond the management network, review the control-plane audit log from 2026-11-23 onward, the exploitation start ENISA's EUVD gave before it revised the date to 2026-12-16, for configuration objects created through iControl REST by Manager-role accounts."
   92  migrated_from: briefs/2026-05-17.md
   93  updates:
   94  … 2026-10-21T20:23:39Z correction: CVE-2026-41225 affects BIG-IP, not BIG-IQ, and is fixed in versions 21.0.0.2, 17.5.1.6 and 17.1.3.2, with the 16.1 branch past end of technical support; F5 published the quarterly notification on 2026-05-13. The flaw needs an authenticated Manager-role account with network access to iControl REST and has no data-plane exposure; no source describes a credential-theft chain or a European public-sector deployment base, and the list of secondary CVE ids by flaw class did not match NCSC-NL's advisory. F5 scores it CVSS 4.0 8.6, and NCSC-NL's 9.1 is a CVSS 3.1 score with a changed scope.
  106  … 2026-12-17T04:35:42Z update: CISA added CVE-2026-41225 to its Known Exploited Vulnerabilities catalogue on 2026-12-16, so the earlier statement that none of the quarterly notification's flaws were exploited no longer holds for this one; ENISA's EUVD lists it as exploited since 2026-11-23.
  114    - at: "2026-12-20T15:31:00Z"
  115      run_id: 2026-12-20T1406Z-audit
  116      type: correction
  117      summary: >
  118        ENISA's EUVD record now dates exploitation from 2026-12-16, not 2026-11-23, so the 2026-12-17
  119        update's date and the audit-log action are corrected.
  120      fields: [actions, body]
  121  ---
  122  
  123  F5 announced on 2026-05-13 the fixes in its quarterly security notification ([F5 K000160932](https://my.f5.com/manage/s/article/K000160932); [SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)), among them CVE-2026-41225 in BIG-IP iControl REST: an authenticated attacker with at least the Manager role can create configuration objects that allow running arbitrary commands ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). F5 says the flaw may let a highly privileged attacker with network access to the iControl REST endpoint through the BIG-IP management port or self IP addresses escalate privileges or bypass Appliance mode restrictions, that in Appliance mode deployments a successful exploit can allow the attacker to cross a security boundary, and that there is no data-plane exposure ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)). F5 scores it CVSS 4.0 8.6 ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986); [SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)), and NCSC-NL lists a CVSS 3.1 score of 9.1 with a changed scope ([NCSC-NL NCSC-2026-0162, 2026-05-15](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0162.json)). Affected are BIG-IP 21.0.0 before version 21.0.0.2, 17.5.0 before version 17.5.1.6 and 17.1.0 before version 17.1.3.2, with the 16.1 branch listed from 16.1.0 with no fixed version and ENISA's record noting that versions past end of technical support are not evaluated ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). SecurityWeek counts over 19 high-severity and 32 medium-severity fixes across BIG-IP, BIG-IQ and NGINX in the same notification, none of them exploited in the wild as of 2026-05-14 ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)), and NCSC-NL's advisory lists 43 CVEs for BIG-IP and BIG-IQ ([NCSC-NL NCSC-2026-0162, 2026-05-15](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0162.json)).
  124  
  125  **Exposure:** BIG-IP systems on the affected branches whose iControl REST endpoint is reachable through the management port or a self IP address by an account holding the Manager role or higher ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986); [SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)); in Appliance mode deployments a successful exploit could cross a security boundary ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/)).
  126  
  127  **Detection:** in the BIG-IP control-plane audit log, configuration objects created through iControl REST by Manager-role accounts, especially from source addresses outside the management network or outside change windows, since creating such objects is how the flaw runs commands ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)).
  128  
  129  **Defender takeaway:** upgrade BIG-IP to version 21.0.0.2, 17.5.1.6 or 17.1.3.2 now, because CISA lists the flaw as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and first where Appliance mode is in use or where iControl REST is reachable beyond the management network ([SecurityWeek, 2026-05-14](https://www.securityweek.com/f5-patches-over-50-vulnerabilities/); [ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)); the 16.1 branch has no fix listed and needs a move to a fixed release ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)).
  130  
  131  ## Correction — 2026-10-21T20:23:39Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 167 words, lines 131-134
  135  ## Update — 2026-12-17T04:35:42Z
  136  
  137  CISA added CVE-2026-41225, listed as F5 BIG-IP Incorrect Use of Privileged APIs, to its Known Exploited Vulnerabilities catalogue on 2026-12-16, on evidence of active exploitation ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the Canadian Centre for Cyber Security records the listing in Update 1 (2026-12-16) of its F5 advisory AV26-461 ([CCCS, 2026-05-13](https://cyber.gc.ca/en/alerts-advisories/f5-security-advisory-av26-461)). The alert gives no actor, victim or technique, so the prerequisite stays the Manager-role account described above. ENISA's EUVD record lists the flaw as exploited since 2026-12-16 ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). SecurityWeek's report of 2026-05-14 that none of the quarterly notification's flaws appeared exploited is superseded for this one.
  138  
  139  ## Correction — 2026-12-20T15:31:00Z
  140  
  141  ENISA's EUVD record now lists the flaw as exploited since 2026-12-16, the day CISA added it to its catalogue, not since 2026-11-23 as it did when the previous update was written ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). Reviewing the audit log from 2026-11-23 still covers both dates.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -91 +91 @@ actions:
… beyond the management network, review the control-plane audit log from [-2026-11-23,-]{+2026-11-23 onward,+} the [-date-]{+exploitation start+} ENISA's EUVD [-gives for-]{+gave before it revised+} the [-start of exploitation,-]{+date to 2026-12-16,+} for configuration objects created through iControl REST by Manager-role accounts."
@@ -113,0 +114,7 @@ updates:
  {+- at: "2026-12-20T15:31:00Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      ENISA's EUVD record now dates exploitation from 2026-12-16, not 2026-11-23, so the 2026-12-17+}
{+      update's date and the audit-log action are corrected.+}
{+    fields: [actions, body]+}
@@ -130 +137,5 @@ CVE-2026-41225 is listed for BIG-IP only, in 21.0.0 before version 21.0.0.2, 17.
… the prerequisite stays the Manager-role account described above. ENISA's EUVD [-record, updated 2026-12-16,-]{+record+} lists the flaw as exploited since [-2026-11-23, the only source reviewed to say so-]{+2026-12-16+} ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). SecurityWeek's report of 2026-05-14 that none of the …

{+## Correction — 2026-12-20T15:31:00Z+}

{+ENISA's EUVD record now lists the flaw as exploited since 2026-12-16, the … (43 words, whole in the current state above) … ([ENISA EUVD-2026-29986](https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986)). Reviewing the audit log from 2026-11-23 still covers both dates.+}
