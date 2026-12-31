# review entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 4/4, evidence 2/2, updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-145717, F5 BIG-IP Access Policy Manager: unauthenticated code execution with a VDI profile configured, exploited (CVSS 9.8)"
    5  headline: "F5 BIG-IP APM CVE-2026-145717 exploited: unauthenticated code execution when a VDI profile is configured"
    6  summary: >
    7    CVE-2026-145717 (CVSS 3.1 9.8) lets an unauthenticated attacker run code on a BIG-IP Access Policy Manager that has a Virtual Desktop Infrastructure (VDI) profile configured; NCSC-NL and CERT-FR relay F5's statement that it is exploited, and CISA added it to KEV on 2026-12-09.
    8    Install F5's engineering hotfix or its mitigation on every APM with a VDI profile and check the systems against the indicators of compromise in F5's bulletin.
    9  discovered_at: "2026-12-10T04:45:20Z"
   10  updated_at: null
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Hotfix or mitigate every BIG-IP APM that has a VDI profile, then check it for compromise"
   16    action: >
   17      F5 states that CVE-2026-145717 is actively exploited: unauthenticated network traffic runs code on a BIG-IP Access Policy Manager that has a VDI profile configured.
   18      Install the engineering hotfix for the running branch (17.1, 17.5 or 21.1), or apply F5's mitigation where that cannot happen today, then check each such system against the indicators of compromise in F5's bulletin K000163963.
   19  tags: [vulnerabilities, rce, pre-auth, actively-exploited, cisa-kev, patch-available]
   20  regions: [global]
   21  sectors: [technology]
   22  entities: ["product:f5-big-ip-access-policy-manager-apm", "product:f5-big-ip"]
   23  techniques: [T1190]
   24  affected_products: ["F5 BIG-IP Access Policy Manager (APM)"]
   25  cves:
   26    - id: CVE-2026-145717
   27      cvss: "9.8"
   28      epss: null
   29      type: rce
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, cisa-kev, patch-available]
   33      affected: "BIG-IP APM 17.1.0 to 17.1.3, 17.5.0 to 17.5.1 and 21.1.0 without the engineering hotfix, with a Virtual Desktop Infrastructure (VDI) profile configured"
   34      fixed: "Hotfix-BIGIP-17.1.3.7.0.57.4-ENG.iso or Hotfix-BIGIP-17.1.3.6.0.17.20-ENG.iso (17.1); Hotfix-BIGIP-17.5.1.11.0.177.12-ENG.iso or Hotfix-BIGIP-17.5.1.10.0.104.35-ENG.iso (17.5); Hotfix-BIGIP-21.1.0.4.0.48.3-ENG.iso (21.1)"
   35  sources:
        … 4 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 36-51
   52  closed_sources: []
   53  evidence:
        … 2 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 54-61
   62  verification: multi-source
   63  sourcing_note: >
   64    F5's own bulletin (K000163963) could not be read, so the exploitation statement is relayed by two national CERTs that attribute it to F5, CISA's catalogue confirms the listing and F5's CNA record in EUVD gives the impact. CERT-FR is the source of the affected builds and hotfix names.
   65  confidence: high
   66  references: []
   67  deep_dive: false
   68  deep_dive_category: null
   69  org_triage: null
   70  classification:
   71    reliability: A
   72    credibility: 2
   73  watchlist_hit: false
   74  actions:
   75    - "Install the engineering hotfix for the running branch on every BIG-IP APM that has a VDI profile (17.1.0 to 17.1.3, 17.5.0 to 17.5.1, 21.1.0), or apply F5's mitigation where that cannot happen today, then check each such system against the indicators of compromise in F5's bulletin K000163963."
   76  updates:
   77  … 2026-12-13T15:24:53Z correction: ENISA's EUVD record for CVE-2026-145717, updated after the entry was filed, dates exploitation from 2024-12-05, before the CVE was published, not from 2026-12-09; no other cited source gives a start date.
   85  … 2026-12-20T15:25:21Z improvement internal: The EUVD record's revision stamp has moved since (last updated 2026-12-16, same exploitation date), so the Detection line names the new stamp.
   93    - at: "2026-12-27T15:05:03Z"
   94      run_id: 2026-12-27T1406Z-audit
   95      type: correction
   96      summary: >
   97        ENISA has changed its EUVD record: as read on 27 December 2026 it says "Exploited since Dec 5,
   98        2026", where it gave 5 December 2024 before.
   99      fields: [body]
  100  migrated_from: null
  101  ---
  102  
  103  F5 released fixes on 2026-12-09 for CVE-2026-145717 in BIG-IP Access Policy Manager (APM). NCSC-NL writes that an unauthenticated attacker can run code by sending malicious network traffic to the vulnerable system, and that a Virtual Desktop Infrastructure (VDI) profile must be configured ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)). NCSC-NL lists it as CVSS 3.1 9.8 and quotes the CVE description of undisclosed requests that may lead to remote code execution on an APM configured with a VDI profile ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)); the EUVD copy of F5's CNA record scores it CVSS 4.0 9.3 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540)).
  104  
  105  Exploitation is relayed from F5: NCSC-NL writes that F5 states the flaw is actively exploited ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)), CERT-FR writes that F5 indicates CVE-2026-145717 and a second flaw in the same CERT-FR advisory, CVE-2026-144435, are actively exploited ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)), and CISA added CVE-2026-145717 to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). No cited source says how the exploitation was observed or by whom.
  106  
  107  CERT-FR lists BIG-IP APM 17.1.0 to 17.1.3, 17.5.0 to 17.5.1 and 21.1.0 as affected without an engineering hotfix: Hotfix-BIGIP-17.1.3.7.0.57.4-ENG.iso or Hotfix-BIGIP-17.1.3.6.0.17.20-ENG.iso for 17.1, Hotfix-BIGIP-17.5.1.11.0.177.12-ENG.iso or Hotfix-BIGIP-17.5.1.10.0.104.35-ENG.iso for 17.5 and Hotfix-BIGIP-21.1.0.4.0.48.3-ENG.iso for 21.1 ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)). NCSC-NL adds that F5 has mitigating measures for organisations that cannot install the updates soon ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)).
  108  
  109  **Exposure:** an APM with a VDI profile configured is in scope on the builds above; NCSC-NL names no other condition and no default state ([NCSC-NL, 2026-12-09](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552)). F5's CNA record says an unauthenticated remote attacker can make the Traffic Management Microkernel run attacker-supplied code, that this is a data-plane issue with no control-plane exposure, and that releases past End of Technical Support are not evaluated ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540)).
  110  
  111  **Detection:** F5's bulletin K000163963 carries indicators of compromise to search for ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)). The EUVD record dates exploitation from 2026-12-05, four days before the CVE was published, and no other cited source gives a start date ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540)), so check every APM with a VDI profile that was reachable before the hotfix, since a hotfix does not remove an attacker already in.
  112  
  113  **Defender takeaway:** install the engineering hotfix on every APM with a VDI profile today (F5's mitigation where that is not possible), then run F5's indicators of compromise over the system, because the fix closes the flaw and does not show whether it was used ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)).
  114  
  115  ## Correction — 2026-12-13T15:24:53Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 58 words, lines 115-118
  119  ## Correction — 2026-12-27T15:05:03Z
  120  
  121  ENISA has changed its EUVD record: as read on 27 December 2026 it says "Exploited since Dec 5, 2026", where it gave 5 December 2024 before ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540)). Exploitation is therefore dated four days before the CVE was published, not two years. The check of every APM with a VDI profile that was reachable before the hotfix stays the same.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -92,0 +93,7 @@ updates:
  {+- at: "2026-12-27T15:05:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      ENISA has changed its EUVD record: as read on 27 December 2026 it says "Exploited since Dec 5,+}
{+      2026", where it gave 5 December 2024 before.+}
{+    fields: [body]+}
@@ -104 +111 @@ CERT-FR lists BIG-IP APM 17.1.0 to 17.1.3, 17.5.0 to 17.5.1 and 21.1.0 as affect
… indicators of compromise to search for ([CERT-FR, 2026-12-09](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/)). The EUVD [-record, as updated on 2026-12-16,-]{+record+} dates exploitation from [-2024-12-05, two years-]{+2026-12-05, four days+} before the CVE was published, and no other cited source …
@@ -110,0 +118,4 @@ ENISA's EUVD record for CVE-2026-145717, updated on 2026-12-10, reads "Exploited

{+## Correction — 2026-12-27T15:05:03Z+}

{+ENISA has changed its EUVD record: as read on 27 December 2026 … (61 words, whole in the current state above) … a VDI profile that was reachable before the hotfix stays the same.+}
