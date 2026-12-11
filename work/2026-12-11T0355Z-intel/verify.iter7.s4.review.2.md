# review entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 3/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Mitel MISA-2026-0015: MiCollab 10.3 and earlier and MiVB SVI R2.1.0.9 and earlier vulnerabilities exploited, no CVE ids, no security update as of 2026-12-10"
    5  headline: "Mitel MiCollab and MiVB SVI flaws exploited, no update as of 2026-12-10; apply the service-impacting hardening"
    6  summary: >
    7    Mitel advisory MISA-2026-0015 of 2026-12-02 says vulnerabilities affecting MiCollab 10.3 (10.3.0.18) and earlier and MiVoice Business Solution Virtual Instance R2.1.0.9 and earlier are being actively exploited, names no CVE ids, rates the overall severity critical, and as of 2026-12-10 (revision 2.0) still has no security update. Until updates ship, Mitel offers hardening guidance and scripts (KB000129466), the MiCollab script now also supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, that restrict access to the affected services and that it says are service impacting; CERT-FR and the Canadian Cyber Centre relay the advisory.
    8  discovered_at: "2026-12-04T04:27:57Z"
    9  updated_at: "2026-12-11T04:40:27Z"
   10  event_date: "2026-12-02"
   11  run_id: 2026-12-04T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, no-patch]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:mitel-micollab", "product:mitel-mivoice-business-solution-virtual-instance-mivb-svi"]
   18  techniques: [T1190]
   19  affected_products: ["Mitel MiCollab", "Mitel MiVoice Business Solution Virtual Instance (MiVB SVI)"]
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 22-33
   34  closed_sources: []
   35  evidence:
        … 2 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 36-41
   42  verification: single-source
   43  sourcing_note: >
   44    Mitel is the vendor and the exploitation statement is its own; CERT-FR and the Canadian Cyber Centre restate it without adding an independent assessment. The advisory carries no CVE ids and no score.
   45  confidence: high
   46  references:
   47    - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
   48  deep_dive: false
   49  deep_dive_category: null
   50  org_triage: null
   51  classification:
   52    reliability: A
   53    credibility: 2
   54  watchlist_hit: false
   55  actions:
   56    - "Apply the Mitel hardening guidance from KB000129466 (scripts for MiCollab, supported on v10.3, v10.2 SP1 FP2 and v9.8 SP3 FP2) on every MiCollab 10.3 (10.3.0.18) or earlier and MiVB SVI R2.1.0.9 or earlier system, those reachable from untrusted networks first, accepting the service impact Mitel states, and install the security updates once MISA-2026-0015 lists them."
   57  updates:
   58    - at: "2026-12-11T04:40:27Z"
   59      run_id: 2026-12-11T0355Z-intel
   60      type: update
   61      summary: >
   62        Mitel revised MISA-2026-0015 to revision 2.0 on 2026-12-10: the MiCollab hardening script is now
   63        supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, the MiVB SVI affected-version row reads R2.1.0.9 and
   64        earlier where CERT-FR's relay of revision 1.0 gave R2.1.0.9-2 and earlier, and security updates are
   65        still in development.
   66      fields: [actions, body, headline, summary, title]
   67  migrated_from: null
   68  ---
   69  
   70  Mitel's advisory MISA-2026-0015, first issued on 2026-12-02 and last updated on 2026-12-10 (revision 2.0), says Mitel has become aware that vulnerabilities affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited, and rates the overall severity as critical ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Affected are MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9 and earlier ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)); CERT-FR's relay of 2026-12-03 gave the MiVB SVI boundary as R2.1.0.9-2 and earlier ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)). The advisory names no CVE ids, actor, victim or exploitation technique, and says security updates are in development and will be released through Mitel Security Advisories; as of 2026-12-10 the page, now revision 2.0, still says so ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). CERT-FR states that Mitel reports actively exploited vulnerabilities without CVE ids and that fixes for MiCollab 10.3.x and MiVB SVI are pending ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)), and the Canadian Cyber Centre relays that they are being exploited in the wild ([Canadian Cyber Centre, 2026-12-03](https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1227)).
   71  
   72  Until updates ship, Mitel offers configuration hardening guidance and scripts in Knowledge Base article KB000129466 that restrict access to the affected services, and states that the mitigations are service impacting to MiCollab and MiVB SVI functionality, so customers should weigh the operational impact against their exposure ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
   73  
   74  **Exposure:** MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9 and earlier, above all systems accessible from untrusted networks, which is where Mitel directs the mitigations ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The advisory does not say which services are affected.
   75  
   76  **Detection:** the advisory and the two relays describe no exploitation behavior, indicator or log source, so nothing beyond a review of which MiCollab and MiVB SVI services are reachable from untrusted networks can be derived from them.
   77  
   78  **Defender takeaway:** apply the hardening measures from KB000129466 now on every affected system, those reachable from untrusted networks first, and accept the stated service impact until Mitel ships updates, then install them; Mitel says the advisory and the knowledge-base article will be updated as new information becomes available ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
   79  
   80  ## Update — 2026-12-11T04:40:27Z
   81  
   82  Mitel revised the advisory on 2026-12-10 (revision 2.0, "Solution updated with additional compatibility for MiCollab hardening script"): the MiCollab hardening script is now stated as supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, with instructions in KB000129466, beside the guidance and scripts for MiCollab v10.3 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The affected-version row for MiVB SVI now reads R2.1.0.9 and earlier, where revision 1.0, as CERT-FR relayed it, read R2.1.0.9-2 and earlier ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)) ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)). The page still says Mitel is aware the vulnerabilities are being actively exploited and that security updates are in development ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "Mitel MISA-2026-0015: MiCollab 10.3 and earlier and MiVB SVI [-R2.1.0.9-2-]{+R2.1.0.9+} and earlier vulnerabilities[-actively-] exploited, no CVE ids, no {+security+} update as of [-2026-12-04"-]{+2026-12-10"+}
… MiCollab and MiVB SVI flaws exploited, no update as of [-2026-12-04;-]{+2026-12-10;+} apply the service-impacting hardening"
@@ -7 +7 @@ summary: >
… 10.3 (10.3.0.18) and earlier and MiVoice Business Solution Virtual Instance [-R2.1.0.9-2-]{+R2.1.0.9+} and earlier are being actively exploited, names no CVE ids, rates the overall severity critical, and as of [-2026-12-04 is-]{+2026-12-10 (revision 2.0)+} still [-revision 1.0 with-]{+has+} no security update. Until updates ship, Mitel offers hardening guidance and scripts [-(KB000129466)-]{+(KB000129466), the MiCollab script now also supported on v10.2 SP1 FP2 and v9.8 SP3 FP2,+} that restrict access to the affected services and that it …
@@ -9 +9 @@ discovered_at: "2026-12-04T04:27:57Z"
updated_at: [-null-]{+"2026-12-11T04:40:27Z"+}
@@ -56,2 +56,11 @@ actions:
  - "Apply the Mitel hardening guidance from KB000129466 (scripts for [-MiCollab)-]{+MiCollab, supported on v10.3, v10.2 SP1 FP2 and v9.8 SP3 FP2)+} on every MiCollab 10.3 (10.3.0.18) or earlier and MiVB SVI [-R2.1.0.9-2-]{+R2.1.0.9+} or earlier system, those reachable from untrusted networks first, accepting …
updates:
  [-[]-]{+- at: "2026-12-11T04:40:27Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Mitel revised MISA-2026-0015 to revision 2.0 on 2026-12-10: the MiCollab hardening script is now+}
{+      supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, the MiVB SVI affected-version row reads R2.1.0.9 and+}
{+      earlier where CERT-FR's relay of revision 1.0 gave R2.1.0.9-2 and earlier, and security updates are+}
{+      still in development.+}
{+    fields: [actions, body, headline, summary, title]+}
@@ -61 +70 @@ migrated_from: null
Mitel's advisory MISA-2026-0015, first issued {+on 2026-12-02+} and last updated on [-2026-12-02-]{+2026-12-10+} (revision [-1.0),-]{+2.0),+} says Mitel has become aware that vulnerabilities affecting MiCollab and … Affected are MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI [-R2.1.0.9-2-]{+R2.1.0.9+} and earlier ([Mitel, [-2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).-]{+2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)); CERT-FR's relay of 2026-12-03 gave the MiVB SVI boundary as R2.1.0.9-2 and earlier ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)).+} The advisory names no CVE ids, actor, victim or exploitation … and will be released through Mitel Security Advisories; as of [-2026-12-04-]{+2026-12-10+} the [-page is still-]{+page, now+} revision [-1.0-]{+2.0, still says so+} ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). CERT-FR states that Mitel reports actively exploited vulnerabilities …
@@ -65 +74 @@ Until updates ship, Mitel offers configuration hardening guidance and scripts in
**Exposure:** MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI [-R2.1.0.9-2-]{+R2.1.0.9+} and earlier, above all systems accessible from untrusted networks, which …
@@ -69,0 +79,4 @@ Until updates ship, Mitel offers configuration hardening guidance and scripts in

{+## Update — 2026-12-11T04:40:27Z+}

{+Mitel revised the advisory on 2026-12-10 (revision 2.0, "Solution updated with additional … (96 words, whole in the current state above) … being actively exploited and that security updates are in development ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).+}
