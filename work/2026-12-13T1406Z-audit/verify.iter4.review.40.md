# review entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 6/6, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-141170, Magnolia CMS: unauthenticated template injection in mail rendering runs code on the server; EUVD lists it exploited (CVSS 9.8)"
    5  headline: "Magnolia CMS CVE-2026-141170: unauthenticated code execution through public forms; apply the service packs"
    6  summary: >
    7    CVE-2026-141170 (CVSS 3.1 9.8) is a server-side template injection in the e-mail rendering of Magnolia DX Core and Magnolia CMS Community Edition that lets an unauthenticated attacker run code through public forms or the public user registration function. ENISA's EUVD lists it as exploited since 2026-12-11, the only source reviewed to say so; the fixes are 6.2.78-sp1, 6.3.28-sp1 and 6.4.11-sp1, and 6.4.12 is outside the CVE record's 6.4 range.
    8  discovered_at: "2026-12-12T04:23:10Z"
    9  updated_at: null
   10  event_date: "2026-12-11"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, rce, pre-auth, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: [product:magnolia-cms, product:magnolia-dx-core]
   18  techniques: [T1190]
   19  affected_products: ["Magnolia DX Core", "Magnolia CMS Community Edition"]
   20  cves:
   21    - id: CVE-2026-141170
   22      cvss: "9.8"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available]
   28      affected: "6.2 before 6.2.78-sp1; 6.3 before 6.3.28-sp1; 6.4 before 6.4.11-sp1"
   29      fixed: "6.2.78-sp1, 6.3.28-sp1, 6.4.11-sp1"
   30  sources:
        … 6 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 31-54
   55  closed_sources: []
   56  evidence:
        … 2 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 57-60
   61  verification: single-source
   62  sourcing_note: "ENISA's EUVD record is the only source reviewed that states exploitation, with a start date equal to the CVE's publication date; the vendor's pages do not mention exploitation. The vendor keeps security-fix details private and refers customers to support."
   63  confidence: low
   64  references: []
   65  deep_dive: false
   66  deep_dive_category: null
   67  org_triage: null
   68  classification:
   69    reliability: B
   70    credibility: 3
   71  watchlist_hit: false
   72  actions:
   73    - "Update every Magnolia 6.2, 6.3 and 6.4 instance that runs the Form or Public User Registration module to 6.2.78-sp1, 6.3.28-sp1, 6.4.11-sp1 or later, internet-facing instances first."
   74  updates:
   75    - at: "2026-12-13T15:26:34Z"
   76      run_id: 2026-12-13T1406Z-audit
   77      type: correction
   78      summary: >
   79        Magnolia 6.4.12 includes the mail-template change that 6.4.11-sp1 introduced and is outside the CVE
   80        record's 6.4 range; the 6.4.12-sp2 service pack fixes unnamed security vulnerabilities that Magnolia
   81        does not tie to this CVE.
   82      fields: [actions, body, summary]
   83  migrated_from: null
   84  ---
   85  
   86  Magnolia's 6.4.11 release notes call CVE-2026-141170 a critical security vulnerability in mail rendering, fixed by 6.4.11-sp1, and tell customers to apply the service pack as soon as possible; the page, as read on 2026-12-12, carries the note without dating it ([Magnolia, 2026-10-29](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.11/)); its known-issues page says the flaw affects the Form and Public User Registration modules ([Magnolia, 2026-11-12](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.11/magnolia-6.4.11-known-issues/)). The CVE record describes a server-side template injection in the FreeMarker-based e-mail rendering of Magnolia DX Core and Magnolia CMS Community Edition: an unauthenticated remote attacker who submits crafted input through public forms or the public user registration function can execute arbitrary code on the server, in Magnolia 6.2 before 6.2.78-sp1, 6.3 before 6.3.28-sp1 and 6.4 before 6.4.11-sp1 ([ENISA EUVD, 2026-12-11](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-153848)). The same record scores it CVSS 3.1 9.8 and lists it as exploited since 2026-12-11, the day it was published ([ENISA EUVD, 2026-12-11](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-153848)); no other source reviewed says whether it is exploited, and the CVE is not in CISA's KEV catalogue as of its 2026-12-11 release ([CISA KEV catalogue, 2026-12-11](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
   87  
   88  The 6.4.12 release notes say it includes the 6.4.11-sp1 mail-template change ([Magnolia, 2026-12-07](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/)), and the CVE record's 6.4 range ends before 6.4.11-sp1 ([ENISA EUVD, 2026-12-11](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-153848)). Separately, its known-issues page says Magnolia 6.4.12 and earlier have security vulnerabilities, which it does not name or tie to this CVE, that 6.4.12-sp2 fixes ([Magnolia, 2026-12-07](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/magnolia-6.4.12-known-issues/)).
   89  
   90  **Exposure:** Magnolia sites on an affected branch that expose a public form or user registration, which is how the flaw is reached; the vendor's notes do not give a way to read the installed version, so check the running build against the fixed service packs. Whether any site of the constituency runs an unpatched build is not known.
   91  
   92  **Detection:** Web access logs for POSTs to public form and registration endpoints whose field values carry FreeMarker template syntax; on the application server, process lineage where the Magnolia Java process spawns a shell or other child process. Where a site ran an affected build with those modules reachable, check for web shells and new accounts after patching.
   93  
   94  **Defender takeaway:** Apply the service pack for your branch now, internet-facing instances first, because the vendor calls it critical and EUVD lists exploitation; the exploitation claim rests on EUVD alone.
   95  
   96  ## Correction — 2026-12-13T15:26:34Z
   97  
   98  Magnolia 6.4.12 already includes the 6.4.11-sp1 mail-template change ([Magnolia, 2026-12-07](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/)), and the record for CVE-2026-141170 limits the 6.4 range to versions before 6.4.11-sp1 ([ENISA EUVD, 2026-12-11](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-153848)). The 6.4.12-sp2 service pack that the 6.4.12 known-issues page recommends addresses security vulnerabilities it does not name or tie to this CVE ([Magnolia, 2026-12-07](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/magnolia-6.4.12-known-issues/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… so; the fixes are 6.2.78-sp1, 6.3.28-sp1 and 6.4.11-sp1, and 6.4.12 [-needs its own service pack.-]{+is outside the CVE record's 6.4 range.+}
@@ -73,2 +73,10 @@ actions:
… runs the Form or Public User Registration module to 6.2.78-sp1, [-6.3.28-sp1-]{+6.3.28-sp1, 6.4.11-sp1+} or [-6.4.11-sp1, and every 6.4.12 instance to 6.4.12-sp2 whether or not it runs those modules,-]{+later,+} internet-facing instances first."
updates:
  [-[]-]{+- at: "2026-12-13T15:26:34Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Magnolia 6.4.12 includes the mail-template change that 6.4.11-sp1 introduced and is outside the CVE+}
{+      record's 6.4 range; the 6.4.12-sp2 service pack fixes unnamed security vulnerabilities that Magnolia+}
{+      does not tie to this CVE.+}
{+    fields: [actions, body, summary]+}
@@ -80 +88 @@ Magnolia's 6.4.11 release notes call CVE-2026-141170 a critical security vulnera
… say it includes the 6.4.11-sp1 mail-template change ([Magnolia, 2026-12-07](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/)), and {+the CVE record's 6.4 range ends before 6.4.11-sp1 ([ENISA EUVD, 2026-12-11](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-153848)). Separately,+} its known-issues page says Magnolia 6.4.12 and earlier have security [-vulnerabilities-]{+vulnerabilities, which it does not name or tie to this CVE,+} that 6.4.12-sp2 fixes ([Magnolia, 2026-12-07](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/magnolia-6.4.12-known-issues/)).
@@ -86,0 +95,4 @@ The 6.4.12 release notes say it includes the 6.4.11-sp1 mail-template change ([M

{+## Correction — 2026-12-13T15:26:34Z+}

{+Magnolia 6.4.12 already includes the 6.4.11-sp1 mail-template change ([Magnolia, 2026-12-07](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/)), and the … (50 words, whole in the current state above) … vulnerabilities it does not name or tie to this CVE ([Magnolia, 2026-12-07](https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/magnolia-6.4.12-known-issues/)).+}
