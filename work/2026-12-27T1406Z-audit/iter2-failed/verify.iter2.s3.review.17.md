# review entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 7/7, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "authentik: session takeover and authentication bypasses fixed on 25 November, among them CVE-2026-160086 and CVE-2026-160087"
    5  headline: "authentik releases of 25 November fix session takeover and sign-in bypasses: upgrade every deployment"
    6  summary: >
    7    authentik's 25 November releases fix a session takeover affecting every deployment, plus sign-in bypasses,
    8    two with CVE ids since 26 December. Upgrade to 2026.5.9 or 2026.8.7.
    9  discovered_at: "2026-12-26T04:27:00Z"
   10  updated_at: null
   11  event_date: "2026-11-25"
   12  run_id: 2026-12-26T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, auth-bypass, identity, patch-available]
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
   28      status: [patch-available]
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
        … 7 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 41-68
   69  closed_sources: []
   70  evidence:
        … 2 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 71-76
   77  verification: single-source
   78  sourcing_note: >
   79    The flaws are documented by authentik's own security advisories. The ENISA EUVD records restate the CVE entries assigned by VulnCheck and add no independent confirmation.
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
   90    - "Upgrade every authentik deployment to 2026.5.9 or 2026.8.7."
   91    - "Until upgraded: stop using nginx forward-auth, stop federated OIDC users from setting their own username or nickname, limit Unauthenticated Paths and URLs to exact paths and keep the database disk from filling; none of this stops the session takeover."
   92  updates:
   93    - at: "2026-12-27T15:10:03Z"
   94      run_id: 2026-12-27T1406Z-audit
   95      type: correction
   96      change:
   97        kind: priority
   98        line: "Anyone who reaches an unpatched authentik server could take over active sessions, with no workaround. Upgrade within days."
   99      summary: >
  100        An attacker who reaches an unpatched authentik server over the network could take over other users'
  101        active sessions. That holds for every deployment, with no workaround, so upgrade within days.
  102      fields: [priority, body]
  103  migrated_from: null
  104  ---
  105  
  106  authentik's 2026.5.9 and 2026.8.7 releases of 25 November fix several security flaws. Request smuggling through forwarded headers could let an attacker with network access to the server take over other active users' sessions; all deployments are affected and there is no workaround ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-hp5v-fgcf-jhrh)). While errors occur during policy execution, for example on a full database disk, anyone who knows a username or email address can sign in without password or second factor where policies decide whether a flow stage is shown, as in the default authentication flow ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-jw8g-8f5p-9pwm)). Proxy providers with non-exact Unauthenticated Paths or URLs can be bypassed ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-j3px-vjgh-6p6f)).
  107  
  108  Two more flaws have since got CVE ids. In nginx forward-auth mode, nginx and the proxy outpost resolve paths differently, so a crafted request can be served a protected resource ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p)); this is CVE-2026-160086 ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330)). A JWT from a federated OIDC source could be matched to any existing user by username alone, so whoever can get the source to issue a chosen username can act as that user wherever that provider's tokens are accepted, and the account turns into a service account ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-6v2c-352p-ghmw)); this is CVE-2026-160087 ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167329)).
  109  
  110  **Exposure:** releases before 2026.5.9, and 2026.8.0 to 2026.8.6 ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330)). The session takeover reaches every deployment; the other four described here need policy-driven flows, proxy providers, nginx forward-auth or federated JWT sources.
  111  
  112  **Detection:** reverse-proxy access logs for requests under `/outpost.goauthentik.io` containing encoded traversal sequences ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330)); a person's user account that has turned into a service account.
  113  
  114  ## Correction — 2026-12-27T15:10:03Z
  115  
  116  An attacker who reaches an unpatched authentik server over the network could take over other users' active sessions. That holds for every deployment, and there is no workaround ([authentik, 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-hp5v-fgcf-jhrh)). authentik signs people in to other systems, so upgrade within days.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -13 +13 @@ run_id: 2026-12-26T0355Z-intel
priority: [-notable-]{+high+}
@@ -92 +92,11 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-27T15:10:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    change:+}
{+      kind: priority+}
{+      line: "Anyone who reaches an unpatched authentik server could take over active sessions, with no workaround. Upgrade within days."+}
{+    summary: >+}
{+      An attacker who reaches an unpatched authentik server over the network could take over other users'+}
{+      active sessions. That holds for every deployment, with no workaround, so upgrade within days.+}
{+    fields: [priority, body]+}
@@ -102,0 +113,4 @@ Two more flaws have since got CVE ids. In nginx forward-auth mode, nginx and the

{+## Correction — 2026-12-27T15:10:03Z+}

{+An attacker who reaches an unpatched authentik server over the network could … (41 words, whole in the current state above) … 2026-11-25](https://github.com/goauthentik/authentik/security/advisories/GHSA-hp5v-fgcf-jhrh)). authentik signs people in to other systems, so upgrade within days.+}
