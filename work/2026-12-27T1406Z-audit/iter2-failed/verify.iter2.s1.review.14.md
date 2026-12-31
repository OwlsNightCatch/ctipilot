# review entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 4/4, evidence 3/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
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
   29      fixed: "an Evolution 10 hotfix for each patch level, named in the CVE record, although the listed range stops at 9.0.9.10"
   30  sources:
        … 4 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 31-46
   47  closed_sources: []
   48  evidence:
        … 3 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 49-57
   58  verification: multi-source
   59  sourcing_note: >
   60    The description and score come from ENISA's record, assigned by a third-party numbering authority, the hotfix names and the workaround steps from the CVE record, and the Belgian centre restates the flaw and Evidian's advice; CERT-FR alone reports exploitation, dated 2026-12-05. Evidian's own advisory shows only its title publicly, prints no date (the date is the record's) and keeps its content behind a customer login.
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
   71    - "Install the fixed Evolution 10 hotfix of your patch level (Evidian advisory q009697), on releases newer than the listed 9.0.9.10 too, or, until then, apply the workaround in the CVE record: block /xpadmin/webauthn/api/ on every authentication server and lock the WebAuthn registration service, which turns WebAuthn sign-in off. Then revoke FIDO2 authenticators no user enrolled, privileged accounts first, reviewing registrations since at least 2026-12-05: a key an attacker registered survives the patch."
   72  updates:
   73  … 2026-12-24T04:46:04Z update: CERT-FR says it knows of exploitation of the flaw dating to 2026-12-05 and points to interim workarounds, and the Centre for Cybersecurity Belgium urges updating with highest priority and relays Evidian's advice to revoke illegitimate FIDO2 credentials.
   81    - at: "2026-12-27T15:13:50Z"
   82      run_id: 2026-12-27T1406Z-audit
   83      type: improvement
   84      internal: true
   85      summary: >
   86        The CVE record names the fixed hotfix of each patch level and spells out the workaround.
   87      fields: [actions, cves, sourcing_note]
   88  migrated_from: null
   89  ---
   90  A missing authentication check in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager, on-premise and SaaS, could let a remote attacker register an authenticator they control on any existing account and then sign in as that user ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)). The record scores it CVSS 4.0 9.3 and lists on-premise 9.0.7.5 through 9.0.9.10 and SaaS up to 2026-12-14 as affected ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)). Evidian's advisory q009697, titled "WAM: WebAuthn credential management API accessible without authentication", shows only its title without a customer login ([Evidian Customer Care, 2026-12-22](https://customercare.evidian.com/page/q009697)). CERT-FR says it knows of exploitation dated 2026-12-05 ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).
   91  
   92  **Exposure:** an Evidian Web Access Manager deployment, on-premise in the listed range or SaaS up to 2026-12-14, whose API an attacker can reach ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)).
   93  
   94  **Detection:** FIDO2 authenticator-registration events in the access manager's logs that no user initiated, especially from outside the addresses that account normally uses, followed by sign-ins with the new authenticator. A key enrolled this way survives a patch ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)), so review registrations made since at least 2026-12-05, the exploitation date CERT-FR gives ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).
   95  
   96  **Defender takeaway:** install the vendor's fix now, then revoke FIDO2 credentials no user enrolled, privileged accounts first; patching does not undo a compromise already made, and SaaS tenants should review registrations up to 2026-12-14 ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)).
   97  
   98  ## Update — 2026-12-24T04:46:04Z
   99  
  100  CERT-FR's advisory of 2026-12-23 records that it has knowledge of exploitation dated 2026-12-05, marked as validated ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)). CERT-FR also points to interim workarounds published in the CVE record for hosts that cannot install the fix at once ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)). The Centre for Cybersecurity Belgium urges installing updates with the highest priority and relays Evidian's recommendation to audit the WebAuthn credential store and revoke any illegitimate FIDO2 credentials; patching does not remediate a compromise that already happened ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -29 +29 @@ cves:
    fixed: [-"vendor fix available, build numbers per Evidian advisory q009697 (login required)"-]{+"an Evolution 10 hotfix for each patch level, named in the CVE record, although the listed range stops at 9.0.9.10"+}
@@ -60 +60 @@ sourcing_note: >
… come from ENISA's record, assigned by a third-party numbering authority, {+the hotfix names and the workaround steps from the CVE record,+} and the Belgian centre restates the flaw and Evidian's advice; …
@@ -71 +71 @@ actions:
  - "Install the [-fix from Evidian-]{+fixed Evolution 10 hotfix of your patch level (Evidian+} advisory [-q009697 (customer login)-]{+q009697), on releases newer than the listed 9.0.9.10 too,+} or, until then, apply the[-interim-] workaround[-CERT-FR points to (published-] in the CVE [-record), then-]{+record: block /xpadmin/webauthn/api/ on every authentication server and lock the WebAuthn registration service, which turns WebAuthn sign-in off. Then+} revoke FIDO2 authenticators no user enrolled, privileged accounts first, reviewing …
@@ -80,0 +81,7 @@ updates:
  {+- at: "2026-12-27T15:13:50Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The CVE record names the fixed hotfix of each patch level and spells out the workaround.+}
{+    fields: [actions, cves, sourcing_note]+}
