# review entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md against 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87 for 2026-12-24T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 1/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-146670, Evidian Web Access Manager: unauthenticated WebAuthn API lets an attacker enrol a key on any account, exploited (CVSS 9.3)"
    5  headline: "Evidian Web Access Manager: exploited flaw lets a remote attacker register a FIDO2 key on any account"
    6  summary: >
    7    CERT-FR knows of exploitation, dated 2026-12-05, of a missing authentication check in Evidian Web Access Manager's WebAuthn/FIDO2 REST API, which lets a remote attacker register an authenticator of their own on any existing account and sign in as that user. On-premise 9.0.7.5 to 9.0.9.10 and SaaS up to 2026-12-14 are affected. Install the vendor's fix (its advisory needs a login) and revoke FIDO2 credentials no user enrolled.
    8  discovered_at: "2026-12-23T04:28:00Z"
    9  updated_at: "2026-12-24T04:46:04Z"
   10  event_date: "2026-12-22"
   11  run_id: 2026-12-23T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, identity, actively-exploited, patch-available]
   15  regions: [europe]
   16  sectors: [technology, public-sector]
   17  entities: []
   18  techniques: [T1190, T1098.005]
   19  affected_products: ["Evidian Web Access Manager"]
   20  cves:
   21    - id: CVE-2026-146670
   22      cvss: "9.3"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, enisa-critical, patch-available]
   28      affected: "on-premise 9.0.7.5 to 9.0.9.10; SaaS up to 2026-12-14"
   29      fixed: "vendor fix available, build numbers per Evidian advisory q009697 (login required)"
   30  sources:
        … 2 sources record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 31-38
   39    - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/"
   40      publisher: "CERT-FR"
   41      date: "2026-12-23"
   42      role: corroborating
   43    - url: "https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch"
   44      publisher: "Centre for Cybersecurity Belgium"
   45      date: "2026-12-23"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
   49    - quote: "CERT-FR has knowledge of exploitation (translated from French)"
   50      original: "Le CERT-FR à connaissance d'exploitation"
   51      publisher: "CERT-FR"
   52      source_url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/"
   53    - quote: "Evidian also recommends auditing the WebAuthn credential store and revoking any illegitimate FIDO2 credentials."
   54      publisher: "Centre for Cybersecurity Belgium"
   55      source_url: "https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch"
        … 1 evidence record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 56-57
   58  verification: multi-source
   59  sourcing_note: >
   60    The description and score come from ENISA's record, assigned by a third-party numbering authority, and the Belgian centre restates the flaw and Evidian's advice; CERT-FR alone reports exploitation, dated 2026-12-05. Evidian's own advisory shows only its title publicly, prints no date (the date is the record's) and keeps its content behind a customer login.
   61  confidence: medium
   62  references: []
   63  deep_dive: false
   64  deep_dive_category: null
   65  org_triage: null
   66  classification:
   67    reliability: B
   68    credibility: 2
   69  watchlist_hit: false
   70  actions:
   71    - "Install the fix from Evidian advisory q009697 (customer login) or, until then, apply the interim workaround CERT-FR points to (published in the CVE record), then revoke FIDO2 authenticators no user enrolled, privileged accounts first, reviewing registrations since at least 2026-12-05: a key an attacker registered survives the patch."
   72  updates:
   73    - at: "2026-12-24T04:46:04Z"
   74      run_id: 2026-12-24T0355Z-intel
   75      type: update
   76      summary: >
   77        CERT-FR says it knows of exploitation of the flaw dating to 2026-12-05 and points to interim
   78        workarounds, and the Centre for Cybersecurity Belgium urges updating with highest priority and
   79        relays Evidian's advice to revoke illegitimate FIDO2 credentials.
   80      fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title, verification]
   81  migrated_from: null
   82  ---
   83  A missing authentication check in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager, on-premise and SaaS, could let a remote attacker register an authenticator they control on any existing account and then sign in as that user ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)). The record scores it CVSS 4.0 9.3 and lists on-premise 9.0.7.5 through 9.0.9.10 and SaaS up to 2026-12-14 as affected ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)). Evidian's advisory q009697, titled "WAM: WebAuthn credential management API accessible without authentication", shows only its title without a customer login ([Evidian Customer Care, 2026-12-22](https://customercare.evidian.com/page/q009697)). CERT-FR says it knows of exploitation dated 2026-12-05 ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).
   84  
   85  **Exposure:** an Evidian Web Access Manager deployment, on-premise in the listed range or SaaS up to 2026-12-14, whose API an attacker can reach ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)).
   86  
   87  **Detection:** FIDO2 authenticator-registration events in the access manager's logs that no user initiated, especially from outside the addresses that account normally uses, followed by sign-ins with the new authenticator. A key enrolled this way survives a patch ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)), so review registrations made since at least 2026-12-05, the exploitation date CERT-FR gives ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).
   88  
   89  **Defender takeaway:** install the vendor's fix now, then revoke FIDO2 credentials no user enrolled, privileged accounts first; patching does not undo a compromise already made, and SaaS tenants should review registrations up to 2026-12-14 ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)).
   90  
   91  ## Update — 2026-12-24T04:46:04Z
   92  
   93  CERT-FR's advisory of 2026-12-23 records that it has knowledge of exploitation dated 2026-12-05, marked as validated ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)). CERT-FR also points to interim workarounds published in the CVE record for hosts that cannot install the fix at once ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)). The Centre for Cybersecurity Belgium urges installing updates with the highest priority and relays Evidian's recommendation to audit the WebAuthn credential store and revoke any illegitimate FIDO2 credentials; patching does not remediate a compromise that already happened ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-146670, Evidian Web Access Manager: unauthenticated WebAuthn API [-could let-]{+lets+} an attacker enrol [-their own-]{+a+} key on any [-account-]{+account, exploited+} (CVSS 9.3)"
headline: "Evidian Web Access Manager: {+exploited flaw lets+} a remote attacker[-could-] register a FIDO2 key on any account"
@@ -7 +7 @@ summary: >
  [-ENISA's record says-]{+CERT-FR knows of exploitation, dated 2026-12-05, of+} a missing authentication check in Evidian Web Access Manager's WebAuthn/FIDO2 REST [-API could let-]{+API, which lets+} a remote attacker register an authenticator of their own on … On-premise 9.0.7.5 to 9.0.9.10 and SaaS up to 2026-12-14 are [-listed;-]{+affected. Install+} the [-vendor-]{+vendor's fix (its+} advisory [-is login-only.-]{+needs a login) and revoke FIDO2 credentials no user enrolled.+}
@@ -9 +9 @@ discovered_at: "2026-12-23T04:28:00Z"
updated_at: [-null-]{+"2026-12-24T04:46:04Z"+}
@@ -12 +12 @@ run_id: 2026-12-23T0355Z-intel
priority: [-notable-]{+high+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, auth-bypass, pre-auth, [-identity]-]{+identity, actively-exploited, patch-available]+}
@@ -27 +27 @@ cves:
    status: [-[enisa-critical]-]{+[exploited, enisa-critical, patch-available]+}
@@ -29 +29 @@ cves:
    fixed: [-"no public on-premise fixed version (vendor-]{+"vendor fix available, build numbers per Evidian+} advisory [-needs a login)"-]{+q009697 (login required)"+}
@@ -38,0 +39,8 @@ sources:
  {+- url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/"+}
{+    publisher: "CERT-FR"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
{+  - url: "https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch"+}
{+    publisher: "Centre for Cybersecurity Belgium"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
@@ -40,0 +49,7 @@ evidence:
  {+- quote: "CERT-FR has knowledge of exploitation (translated from French)"+}
{+    original: "Le CERT-FR à connaissance d'exploitation"+}
{+    publisher: "CERT-FR"+}
{+    source_url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/"+}
{+  - quote: "Evidian also recommends auditing the WebAuthn credential store and revoking any illegitimate FIDO2 credentials."+}
{+    publisher: "Centre for Cybersecurity Belgium"+}
{+    source_url: "https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch"+}
@@ -43 +58 @@ evidence:
verification: [-single-source-]{+multi-source+}
@@ -45 +60 @@ sourcing_note: >
… score come from ENISA's record, assigned by a third-party numbering [-authority.-]{+authority, and the Belgian centre restates the flaw and Evidian's advice; CERT-FR alone reports exploitation, dated 2026-12-05.+} Evidian's own advisory shows only its title publicly, prints no …
@@ -56,2 +71,10 @@ actions:
  - [-"Get-]{+"Install the fix from+} Evidian advisory q009697 [-through your support login,-]{+(customer login) or, until then,+} apply the [-fix or restrict the WebAuthn/FIDO2 API-]{+interim workaround CERT-FR points+} to [-trusted networks, and review WebAuthn registrations for-]{+(published in the CVE record), then revoke FIDO2+} authenticators no user enrolled, privileged accounts [-first."-]{+first, reviewing registrations since at least 2026-12-05: a key an attacker registered survives the patch."+}
updates:
  [-[]-]{+- at: "2026-12-24T04:46:04Z"+}
{+    run_id: 2026-12-24T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CERT-FR says it knows of exploitation of the flaw dating to 2026-12-05 and points to interim+}
{+      workarounds, and the Centre for Cybersecurity Belgium urges updating with highest priority and+}
{+      relays Evidian's advice to revoke illegitimate FIDO2 credentials.+}
{+    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title, verification]+}
@@ -60 +83 @@ migrated_from: null
… only its title without a customer login ([Evidian Customer Care, [-2026-12-22](https://customercare.evidian.com/page/q009697)), and no exploitation is reported as-]{+2026-12-22](https://customercare.evidian.com/page/q009697)). CERT-FR says it knows+} of [-2026-12-23.-]{+exploitation dated 2026-12-05 ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).+}
@@ -64 +87,5 @@ A missing authentication check in the WebAuthn/FIDO2 REST API of Evidian Web Acc
… the new authenticator. A key enrolled this way survives a [-patch,-]{+patch ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)),+} so review registrations made since {+at least 2026-12-05,+} the [-deployment was reachable.-]{+exploitation date CERT-FR gives ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).+}

{+**Defender takeaway:** install the vendor's fix now, then revoke FIDO2 credentials no user enrolled, privileged accounts first; patching does not undo a compromise already made, and SaaS tenants should review registrations up to 2026-12-14 ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)).+}

{+## Update — 2026-12-24T04:46:04Z+}
@@ -66 +93 @@ A missing authentication check in the WebAuthn/FIDO2 REST API of Evidian Web Acc
[-**Defender takeaway:** treat this-]{+CERT-FR's advisory of 2026-12-23 records that it has knowledge of exploitation dated 2026-12-05, marked+} as [-an account-takeover exposure on an identity front end: obtain-]{+validated ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)). CERT-FR also points to interim workarounds published in+} the [-vendor fix, limit who can reach-]{+CVE record for hosts that cannot install+} the [-API and check enrolled authenticators on privileged accounts; SaaS tenants should review-]{+fix at once ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)). The Centre for Cybersecurity Belgium urges installing updates with+} the [-registrations made up-]{+highest priority and relays Evidian's recommendation+} to [-2026-12-14.-]{+audit the WebAuthn credential store and revoke any illegitimate FIDO2 credentials; patching does not remediate a compromise that already happened ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)).+}
