# review entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 3/4, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-146670, Evidian Web Access Manager: unauthenticated WebAuthn API lets an attacker enrol a key on any account, exploited (CVSS 9.3)"
    5  headline: "Evidian Web Access Manager: exploited flaw lets a remote attacker register a FIDO2 key on any account"
    6  summary: >
    7    CERT-FR knows of exploitation, dated 2026-12-05, of a missing authentication check in Evidian Web Access Manager's WebAuthn/FIDO2 REST API, which lets a remote attacker register an authenticator of their own on any existing account and sign in as that user. On-premise 9.0.7.5 to 9.0.9.10 and SaaS up to 2026-12-14 are affected. Install the 9.0.10 Evolution 10 HotFix for your patch level and revoke FIDO2 credentials no user enrolled.
    8  discovered_at: "2026-12-23T04:28:00Z"
    9  updated_at: "2026-12-29T04:45:02Z"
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
   29      fixed: "9.0.10 Evolution 10 HotFix builds per patch level, listed in Orange Cyberdefense advisory 170"
   30  sources:
        … 4 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 31-46
   47    - url: "https://advisories.orangecyberdefense.com/api/advisories/170/"
   48      publisher: "Orange Cyberdefense"
   49      date: "2026-12-08"
   50      role: corroborating
   51  closed_sources: []
   52  evidence:
        … 3 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 53-61
   62    - quote: "9.0.10.8 Evolution 10 HotFix 2"
   63      publisher: "Orange Cyberdefense"
   64      source_url: "https://advisories.orangecyberdefense.com/api/advisories/170/"
   65  verification: multi-source
   66  sourcing_note: "ENISA gives the description and score, CERT-FR alone reports exploitation, and Orange Cyberdefense, the CNA, lists the fixed builds; Evidian's advisory needs a login."
   67  confidence: medium
   68  references: []
   69  deep_dive: false
   70  deep_dive_category: null
   71  org_triage: null
   72  classification:
   73    reliability: B
   74    credibility: 2
   75  watchlist_hit: false
   76  actions:
   77    - "Install the 9.0.10 Evolution 10 HotFix listed for your patch level, or apply the interim workaround CERT-FR points to until then, then revoke FIDO2 authenticators no user enrolled, privileged accounts first, reviewing registrations since at least 2026-12-05."
   78  updates:
   79  … 2026-12-24T04:46:04Z update: CERT-FR says it knows of exploitation of the flaw dating to 2026-12-05 and points to interim workarounds, and the Centre for Cybersecurity Belgium urges updating with highest priority and relays Evidian's advice to revoke illegitimate FIDO2 credentials.
   87    - at: "2026-12-29T04:45:02Z"
   88      run_id: 2026-12-29T0355Z-intel
   89      type: update
   90      change:
   91        kind: fix
   92        line: "Fixed builds are public. Install the 9.0.10 Evolution 10 HotFix for your patch level, then revoke FIDO2 keys no user enrolled."
   93      summary: >
   94        Fixed builds for CVE-2026-146670 are public: Orange Cyberdefense's advisory, revised 2026-12-28,
   95        lists a 9.0.10 Evolution 10 HotFix for each patch level.
   96      fields: [actions, body, cves, evidence, sources, sourcing_note, summary]
   97  migrated_from: null
   98  ---
   99  A missing authentication check in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager, on-premise and SaaS, could let a remote attacker register an authenticator they control on any existing account and then sign in as that user ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)). The record scores it CVSS 4.0 9.3 and lists on-premise 9.0.7.5 through 9.0.9.10 and SaaS up to 2026-12-14 as affected ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)). Evidian's advisory q009697, titled "WAM: WebAuthn credential management API accessible without authentication", shows only its title without a customer login ([Evidian Customer Care, 2026-12-22](https://customercare.evidian.com/page/q009697)). Orange Cyberdefense, which assigned the CVE, lists the fixed Evolution 10 HotFix builds for each patch level in its public advisory, revised 2026-12-28 ([Orange Cyberdefense, 2026-12-08](https://advisories.orangecyberdefense.com/api/advisories/170/)). CERT-FR says it knows of exploitation dated 2026-12-05 ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).
  100  
  101  **Exposure:** an Evidian Web Access Manager deployment, on-premise in the listed range or SaaS up to 2026-12-14, whose API an attacker can reach ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033)).
  102  
  103  **Detection:** FIDO2 authenticator-registration events in the access manager's logs that no user initiated, especially from outside the addresses that account normally uses, followed by sign-ins with the new authenticator. A key enrolled this way survives a patch ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)), so review registrations made since at least 2026-12-05, the exploitation date CERT-FR gives ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).
  104  
  105  **Defender takeaway:** install the fixed HotFix now, then revoke FIDO2 credentials no user enrolled, privileged accounts first; patching does not undo a compromise already made, and SaaS tenants should review registrations up to 2026-12-14 ([Centre for Cybersecurity Belgium, 2026-12-23](https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch)).
  106  
  107  ## Update — 2026-12-24T04:46:04Z   … unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, 73 words, lines 107-110
  111  ## Update — 2026-12-29T04:45:02Z
  112  
  113  Fixed builds for CVE-2026-146670 are public: Orange Cyberdefense's advisory, revised 2026-12-28, lists a 9.0.10 Evolution 10 HotFix for each patch level ([Orange Cyberdefense, 2026-12-08](https://advisories.orangecyberdefense.com/api/advisories/170/)). The listed affected range ends at 9.0.9.10, so older installs move to the 9.0.10 line.

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… 9.0.9.10 and SaaS up to 2026-12-14 are affected. Install the [-vendor's fix (its advisory needs a login)-]{+9.0.10 Evolution 10 HotFix for your patch level+} and revoke FIDO2 credentials no user enrolled.
@@ -9 +9 @@ discovered_at: "2026-12-23T04:28:00Z"
updated_at: [-"2026-12-24T04:46:04Z"-]{+"2026-12-29T04:45:02Z"+}
@@ -29 +29 @@ cves:
    fixed: [-"vendor fix available, build numbers-]{+"9.0.10 Evolution 10 HotFix builds+} per [-Evidian-]{+patch level, listed in Orange Cyberdefense+} advisory [-q009697 (login required)"-]{+170"+}
@@ -46,0 +47,4 @@ sources:
  {+- url: "https://advisories.orangecyberdefense.com/api/advisories/170/"+}
{+    publisher: "Orange Cyberdefense"+}
{+    date: "2026-12-08"+}
{+    role: corroborating+}
@@ -57,0 +62,3 @@ evidence:
  {+- quote: "9.0.10.8 Evolution 10 HotFix 2"+}
{+    publisher: "Orange Cyberdefense"+}
{+    source_url: "https://advisories.orangecyberdefense.com/api/advisories/170/"+}
@@ -59,2 +66 @@ verification: multi-source
sourcing_note: [->-]
[-  The description and score come from ENISA's record, assigned by a third-party numbering authority, and the Belgian centre restates-]{+"ENISA gives+} the [-flaw-]{+description+} and [-Evidian's advice;-]{+score,+} CERT-FR alone reports exploitation, [-dated 2026-12-05.-]{+and Orange Cyberdefense, the CNA, lists the fixed builds;+} Evidian's[-own-] advisory [-shows only its title publicly, prints no date (the date is the record's) and keeps its content behind-]{+needs+} a [-customer login.-]{+login."+}
@@ -71 +77 @@ actions:
  - "Install the [-fix from Evidian advisory q009697 (customer login) or, until then,-]{+9.0.10 Evolution 10 HotFix listed for your patch level, or+} apply the interim workaround CERT-FR points to [-(published in the CVE record),-]{+until then,+} then revoke FIDO2 authenticators no user enrolled, privileged accounts first, reviewing registrations since at least [-2026-12-05: a key an attacker registered survives the patch."-]{+2026-12-05."+}
@@ -80,0 +87,10 @@ updates:
  {+- at: "2026-12-29T04:45:02Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "Fixed builds are public. Install the 9.0.10 Evolution 10 HotFix for your patch level, then revoke FIDO2 keys no user enrolled."+}
{+    summary: >+}
{+      Fixed builds for CVE-2026-146670 are public: Orange Cyberdefense's advisory, revised 2026-12-28,+}
{+      lists a 9.0.10 Evolution 10 HotFix for each patch level.+}
{+    fields: [actions, body, cves, evidence, sources, sourcing_note, summary]+}
@@ -83 +99 @@ migrated_from: null
… its title without a customer login ([Evidian Customer Care, 2026-12-22](https://customercare.evidian.com/page/q009697)). {+Orange Cyberdefense, which assigned the CVE, lists the fixed Evolution 10 HotFix builds for each patch level in its public advisory, revised 2026-12-28 ([Orange Cyberdefense, 2026-12-08](https://advisories.orangecyberdefense.com/api/advisories/170/)).+} CERT-FR says it knows of exploitation dated 2026-12-05 ([CERT-FR, 2026-12-23](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/)).
@@ -89 +105 @@ A missing authentication check in the WebAuthn/FIDO2 REST API of Evidian Web Acc
**Defender takeaway:** install the [-vendor's fix-]{+fixed HotFix+} now, then revoke FIDO2 credentials no user enrolled, privileged accounts …
@@ -93,0 +110,4 @@ CERT-FR's advisory of 2026-12-23 records that it has knowledge of exploitation d

{+## Update — 2026-12-29T04:45:02Z+}

{+Fixed builds for CVE-2026-146670 are public: Orange Cyberdefense's advisory, revised 2026-12-28, lists a 9.0.10 Evolution 10 HotFix for each patch level ([Orange Cyberdefense, 2026-12-08](https://advisories.orangecyberdefense.com/api/advisories/170/)). The listed affected range ends at 9.0.9.10, so older installs move to the 9.0.10 line.+}
