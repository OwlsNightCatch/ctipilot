# review entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 7/8, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "authentik: session takeover and authentication bypasses fixed on 25 November, among them CVE-2026-160086 and CVE-2026-160087"
    5  headline: "authentik releases of 25 November fix session takeover and sign-in bypasses: upgrade every deployment"
    6  summary: >
    7    authentik's 25 November releases fix a session takeover affecting every deployment, plus sign-in bypasses; public
    8    exploit code exists for CVE-2026-160086 (nginx forward-auth). Upgrade to 2026.5.9 or 2026.8.7.
    9  discovered_at: "2026-12-26T04:27:00Z"
   10  updated_at: "2026-12-29T04:45:02Z"
   11  event_date: "2026-11-25"
   12  run_id: 2026-12-26T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [vulnerabilities, auth-bypass, identity, patch-available, poc-public]
   16  regions: [global]
   17  sectors: [public-sector, technology]
   18  entities: ["product:authentik"]
   19  techniques: [T1190, T1078]
   20  affected_products: ["authentik"]
   21  cves:
   22    - id: CVE-2026-160086
   23      cvss: "9.3"
   24      epss: null
   25      type: auth-bypass
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [poc-public, patch-available]
   29      affected: "before 2026.5.9; 2026.8.0 to before 2026.8.7 (nginx forward-auth only)"
   30      fixed: "2026.5.9; 2026.8.7"
   31    - id: CVE-2026-160087
   32      cvss: "9.4"
   33      epss: null
   34      type: auth-bypass
   35      vector: zero-click
   36      auth: pre-auth
   37      status: [patch-available]
   38      affected: "before 2026.5.9; 2026.8.0 to before 2026.8.7 (OAuth2 providers accepting federated JWTs)"
   39      fixed: "2026.5.9; 2026.8.7"
   40  sources:
        … 7 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 41-68
   69    - url: "https://www.it-connect.fr/faille-authentik-cve-2026-160086/"
   70      publisher: "IT-Connect"
   71      date: "2026-12-28"
   72      role: corroborating
   73  closed_sources: []
   74  evidence:
        … 2 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 75-80
   81    - quote: "At least two exploits were put online on GitHub on 26 and 27 December 2026. (translated from French)"
   82      original: "Au moins deux exploits ont été mis en ligne sur GitHub, les 26 et 27 décembre 2026"
   83      publisher: "IT-Connect"
   84      source_url: "https://www.it-connect.fr/faille-authentik-cve-2026-160086/"
   85  verification: single-source
   86  sourcing_note: >
   87    The flaws are documented by authentik's own security advisories. The ENISA EUVD records restate the CVE entries assigned by VulnCheck and add no independent confirmation.
   88  confidence: high
   89  references: []
   90  deep_dive: false
   91  deep_dive_category: null
   92  org_triage: null
   93  classification:
   94    reliability: A
   95    credibility: 2
   96  watchlist_hit: false
   97  actions:
   98    - "Upgrade every authentik deployment to 2026.5.9 or 2026.8.7; 2026.5.9 is a stopgap on a branch that is no longer supported."
   99    - "Until upgraded: stop using nginx forward-auth, stop federated OIDC users from setting their own username or nickname, limit Unauthenticated Paths and URLs to exact paths and keep the database disk from filling; none of this stops the session takeover."
  100  updates:
  101    - at: "2026-12-29T04:45:02Z"
  102      run_id: 2026-12-29T0355Z-intel
  103      type: update
  104      summary: >
  105        Public exploit code for CVE-2026-160086 has been on GitHub since 26 December, one of the exploits
  106        able to test a list of servers, with no attack reported as of 28 December, and the 2026.5 branch is
  107        no longer supported, so 2026.5.9 is a stopgap before a branch change.
  108      fields: [actions, body, cves, evidence, sources, summary, tags]
  109  migrated_from: null
  110  ---
  111  
  112  authentik's 2026.5.9 and 2026.8.7 releases of 25 November fix several security flaws. Request smuggling through forwarded headers could let an attacker with network access to the server take over other active users' sessions; all deployments are affected and there is no workaround ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-hp5v-fgcf-jhrh)). While errors occur during policy execution, for example on a full database disk, anyone who knows a username or email address can sign in without password or second factor where policies decide whether a flow stage is shown, as in the default authentication flow ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-jw8g-8f5p-9pwm)). Proxy providers with non-exact Unauthenticated Paths or URLs can be bypassed ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-j3px-vjgh-6p6f)).
  113  
  114  Two more flaws have since got CVE ids. In nginx forward-auth mode, nginx and the proxy outpost resolve paths differently, so a crafted request can be served a protected resource ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p)); this is CVE-2026-160086 ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330)). Public exploit code for it has been on GitHub since 26 December, with no attack reported as of 28 December ([IT-Connect, 2026-12-28](https://www.it-connect.fr/faille-authentik-cve-2026-160086/)). A JWT from a federated OIDC source could be matched to any existing user by username alone, so whoever can get the source to issue a chosen username can act as that user wherever that provider's tokens are accepted, and the account turns into a service account ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-6v2c-352p-ghmw)); this is CVE-2026-160087 ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167329)).
  115  
  116  **Exposure:** releases before 2026.5.9, and 2026.8.0 to 2026.8.6 ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330)). The session takeover reaches every deployment; the other four described here need policy-driven flows, proxy providers, nginx forward-auth or federated JWT sources.
  117  
  118  **Detection:** reverse-proxy access logs for requests under `/outpost.goauthentik.io` containing encoded traversal sequences ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330)); a person's user account that has turned into a service account.
  119  
  120  ## Update — 2026-12-29T04:45:02Z
  121  
  122  Public exploit code for CVE-2026-160086 has been on GitHub since 26 December, one of the exploits able to test a list of servers, with no attack reported as of 28 December, and the 2026.5 branch is no longer supported, so 2026.5.9 is a stopgap before a branch change ([IT-Connect, 2026-12-28](https://www.it-connect.fr/faille-authentik-cve-2026-160086/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,2 +7,2 @@ summary: >
… releases fix a session takeover affecting every deployment, plus sign-in [-bypasses,-]
[-  two with CVE ids since 26 December.-]{+bypasses; public+}
{+  exploit code exists for CVE-2026-160086 (nginx forward-auth).+} Upgrade to 2026.5.9 or 2026.8.7.
@@ -10 +10 @@ discovered_at: "2026-12-26T04:27:00Z"
updated_at: [-null-]{+"2026-12-29T04:45:02Z"+}
@@ -15 +15 @@ immediate_action: null
tags: [vulnerabilities, auth-bypass, identity, [-patch-available]-]{+patch-available, poc-public]+}
@@ -28 +28 @@ cves:
    status: [-[patch-available]-]{+[poc-public, patch-available]+}
@@ -68,0 +69,4 @@ sources:
  {+- url: "https://www.it-connect.fr/faille-authentik-cve-2026-160086/"+}
{+    publisher: "IT-Connect"+}
{+    date: "2026-12-28"+}
{+    role: corroborating+}
@@ -76,0 +81,4 @@ evidence:
  {+- quote: "At least two exploits were put online on GitHub on 26 and 27 December 2026. (translated from French)"+}
{+    original: "Au moins deux exploits ont été mis en ligne sur GitHub, les 26 et 27 décembre 2026"+}
{+    publisher: "IT-Connect"+}
{+    source_url: "https://www.it-connect.fr/faille-authentik-cve-2026-160086/"+}
@@ -90 +98 @@ actions:
  - "Upgrade every authentik deployment to 2026.5.9 or [-2026.8.7."-]{+2026.8.7; 2026.5.9 is a stopgap on a branch that is no longer supported."+}
@@ -92 +100,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-29T04:45:02Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Public exploit code for CVE-2026-160086 has been on GitHub since 26 December, one of the exploits+}
{+      able to test a list of servers, with no attack reported as of 28 December, and the 2026.5 branch is+}
{+      no longer supported, so 2026.5.9 is a stopgap before a branch change.+}
{+    fields: [actions, body, cves, evidence, sources, summary, tags]+}
@@ -98 +114 @@ authentik's 2026.5.9 and 2026.8.7 releases of 25 November fix several security f
… protected resource ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p)); this is CVE-2026-160086 ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330)). {+Public exploit code for it has been on GitHub since 26 December, with no attack reported as of 28 December ([IT-Connect, 2026-12-28](https://www.it-connect.fr/faille-authentik-cve-2026-160086/)).+} A JWT from a federated OIDC source could be matched …
@@ -102,0 +119,4 @@ Two more flaws have since got CVE ids. In nginx forward-auth mode, nginx and the

{+## Update — 2026-12-29T04:45:02Z+}

{+Public exploit code for CVE-2026-160086 has been on GitHub since 26 December, … (50 words, whole in the current state above) … supported, so 2026.5.9 is a stopgap before a branch change ([IT-Connect, 2026-12-28](https://www.it-connect.fr/faille-authentik-cve-2026-160086/)).+}
