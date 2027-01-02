# review entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md against 4e010b28e2d99ffe84b37d56b59bb91a444a8f77 for 2027-01-02T0355Z-intel: current state and every change whole; collapsed: sources 8/9, evidence 3/4, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-127227, Keycloak identity brokering: a brokered account can log in as any local user, realm administrators included, without password or MFA (CVSS 9.6)"
    5  headline: "Keycloak exploitation suspected; Siemens Industrial Edge Management Pro has no fix for the flaw as of 2 January"
    6  summary: >
    7    Keycloak 26.8.3, released on 2026-12-15, fixes CVE-2026-127227 (CVSS 3.1 9.6, Red Hat CNA): where external identity brokering is configured, an attacker with a valid brokered account and the target's username can log in as any local user, realm administrators included, without the password or MFA. NCSC-NL reports a public proof of concept. BleepingComputer reports on 2026-12-20, from unnamed incident responders, suspected exploitation as initial access, while CERT-EU's advisory and CISA's KEV catalogue (release of 2026-12-18) do not report exploitation. Red Hat lists no mitigation and fixes Red Hat build of Keycloak 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15.
    8  discovered_at: "2026-12-19T04:45:18Z"
    9  updated_at: "2027-01-02T04:33:23Z"
   10  event_date: "2026-12-15"
   11  run_id: 2026-12-19T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, identity, auth-bypass, poc-public, patch-available]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:keycloak", "product:red-hat-build-of-keycloak", "product:siemens-industrial-edge-management-pro", "product:siemens-industrial-edge-management-virtual"]
   18  techniques: [T1190, T1078]
   19  affected_products: ["Keycloak", "Red Hat Build of Keycloak", "Red Hat Single Sign-On", "Siemens Industrial Edge Management Pro", "Siemens Industrial Edge Management Virtual"]
   20  cves:
   21    - id: CVE-2026-127227
   22      cvss: "9.6"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: post-auth
   27      status: [poc-public, patch-available]
   28      affected: "Upstream Keycloak before 26.8.3 (the project names 26.8.2 and publishes no lower bound), Red Hat build of Keycloak 26.4 before 26.4.19 and 26.6 before 26.6.10, Red Hat Single Sign-On 7.6 before 7.6.15, in deployments with external identity brokering; Siemens Industrial Edge Management Pro V1 and V2 and Industrial Edge Management Virtual with an external identity provider configured"
   29      fixed: "Keycloak 26.8.3 (2026-12-15); Red Hat build of Keycloak 26.4.19 and 26.6.10; Red Hat Single Sign-On 7.6.15; Siemens Industrial Edge Management Cloud fixed 2027-01-01, no fix yet for Pro V1, Pro V2 and Virtual"
   30    - id: CVE-2026-114461
   31      cvss: "8.1"
   32      epss: null
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: post-auth
   36      status: [patch-available]
   37      affected: "Realms using the WebAuthn passwordless authenticator, on Keycloak builds without the 26.8.3 fix (the release notes state no range), Red Hat build of Keycloak 26.4 before 26.4.19 and 26.6 before 26.6.10, and Red Hat Single Sign-On 7.6 before 7.6.15"
   38      fixed: "Keycloak 26.8.3 (2026-12-15); Red Hat build of Keycloak 26.4.19 and 26.6.10; Red Hat Single Sign-On 7.6.15"
   39  sources:
        … 8 sources record(s) unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, lines 40-71
   72    - url: "https://cert-portal.siemens.com/productcert/html/ssa-252411.html"
   73      publisher: "Siemens ProductCERT"
   74      date: "2027-01-01"
   75      role: corroborating
   76  closed_sources: []
   77  evidence:
        … 3 evidence record(s) unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, lines 78-87
   88    - quote: "Siemens is preparing further fixes and recommends specific mitigations for products where fixes are not or not yet available."
   89      publisher: "Siemens ProductCERT"
   90      source_url: "https://cert-portal.siemens.com/productcert/html/ssa-252411.html"
   91  verification: multi-source
   92  sourcing_note: >
   93    Red Hat's CVE page carries 2026-12-15 as its public date in its page data, and Censys gives the same disclosure date. Red Hat's page data also lists the fixed builds, while the proof-of-concept dates and the statement that no exploitation is reported are Censys's reading, and Keycloak's release notes name the CVE without describing it; BleepingComputer is the only source for the suspected exploitation, which it attributes to unnamed incident responders.
   94  confidence: high
   95  references: []
   96  deep_dive: false
   97  deep_dive_category: null
   98  org_triage: null
   99  classification:
  100    reliability: A
  101    credibility: 2
  102  watchlist_hit: false
  103  actions:
  104    - "Update every Keycloak realm that brokers an external identity provider or uses the WebAuthn passwordless authenticator to 26.8.3 (Red Hat build of Keycloak to 26.4.19 or 26.6.10, Red Hat Single Sign-On to 7.6.15), then review the realm's login and admin events for the period it ran a build below the fixed ones, for administrator logins reached through a session that began at an external identity provider and for new administrators, client or identity-provider changes."
  105    - "On Siemens Industrial Edge Management Pro or Virtual with an external identity provider, disable every external identity provider in its Keycloak until a release confirmed to contain the fix is installed; meanwhile administer with local accounts, review users created or linked through them and sign out all realm sessions."
  106  updates:
  107  … 2026-12-20T15:50:14Z improvement: Red Hat's page for CVE-2026-114461 gives a CVSS 3.1 score of 8.1 with low privileges required and a severity of Important, while its statement assesses the flaw as Critical, a 0-click account takeover by a low-privileged attacker; it places the flaw in the WebAuthn Passwordless Authenticator and lists fixed Red Hat builds of Keycloak 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15.
  116  … 2026-12-21T04:18:37Z update: BleepingComputer reports on 2026-12-20, citing unnamed incident responders, that CVE-2026-127227 is suspected to have provided initial access in attacks, that limitations in Keycloak's logging make it difficult to determine conclusively whether the flaw was used, and that the identity-provider account an attacker needs can be easy to obtain where realms allow public identity providers or self-service registration. Neither CERT-EU's advisory of 2026-12-17 nor CISA's KEV catalogue (release of 2026-12-18) reports exploitation.
  127    - at: "2027-01-02T04:33:23Z"
  128      run_id: 2027-01-02T0355Z-intel
  129      type: update
  130      change:
  131        kind: action
  132        line: "Siemens Industrial Edge Management Pro and Virtual carry the flaw with no fix: disable external identity providers there and review linked users."
  133      summary: >
  134        Siemens Industrial Edge Management embeds the vulnerable Keycloak component: Pro V1, Pro V2 and
  135        Virtual with an external identity provider are affected with no fix available, while the Cloud
  136        service is fixed from 1 January. Siemens advises disabling external identity providers.
  137      fields: [actions, affected_products, body, cves, entities, evidence, headline, sources]
  138  migrated_from: null
  139  ---
  140  
  141  Keycloak 26.8.3, released on 2026-12-15, lists a fix for CVE-2026-127227, an account takeover in the identity-provider broker login flow that the project titles as a post-broker login flag not bound to the user who completed it ([Keycloak, 2026-12-15](https://www.keycloak.org/2026/12/keycloak-2683-released)). Red Hat, the CNA, says Keycloak records that the broker login flow finished in the authentication session without tracking which user completed it, so a remote attacker with a valid brokered account can manipulate the active user in the session and log in as any local user, realm administrators included, without the victim's password or MFA ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)). Red Hat scores it CVSS 3.1 9.6 (network, low complexity, low privileges, no user interaction, changed scope) and lists no mitigation that meets its criteria ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)).
  142  
  143  NCSC-NL reports that a public proof of concept is available ([NCSC-NL, 2026-12-18](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0593)). Censys dates a manual exploitation write-up to 2026-12-15 and a Python proof of concept on GitHub to 2026-12-16, whose author reports reproducing the takeover on 26.8.2 but not on 26.8.3, a result Censys says has not been independently confirmed; as of 2026-12-18 Censys finds no vendor or government source reporting exploitation in the wild ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  144  
  145  Censys lists upstream Keycloak before 26.8.3, Red Hat build of Keycloak 26.4 before 26.4.19 and 26.6 before 26.6.10, and Red Hat Single Sign-On 7.6 before 7.6.15 as vulnerable; the Keycloak project names only 26.8.2 and publishes no lower bound, and Red Hat also fixed products built on older lines, so earlier upstream releases are not safe to assume unaffected ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)). The same release lists a fix for CVE-2026-114461, titled an authentication bypass to zero-click account takeover in the WebAuthn passwordless authenticator ([Keycloak, 2026-12-15](https://www.keycloak.org/2026/12/keycloak-2683-released)), and Censys says the upstream fix for CVE-2026-127227 also closes it ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  146  
  147  **Exposure:** a realm on Keycloak, Red Hat build of Keycloak 26.4 or 26.6, or Red Hat Single Sign-On 7.6 that has an external identity provider configured for brokering and runs a build below the fixed ones above; the attacker needs a valid account at that identity provider and the target's username ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)). The same builds are exposed through CVE-2026-114461 where a realm uses the WebAuthn passwordless authenticator ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-114461)). Siemens Industrial Edge Management Pro V1, Pro V2 and Virtual with an external identity provider are affected by CVE-2026-127227 with no fix yet ([Siemens ProductCERT, 2027-01-01](https://cert-portal.siemens.com/productcert/html/ssa-252411.html)).
  148  
  149  **Detection:** in Keycloak login and admin event logs, logins as a local user, administrators first, in a session that began as a login through an external identity provider as a different identity (an inference from the mechanism Red Hat describes), followed by administrative changes to users, clients, identity providers or credentials. Censys's post-patch review covers administrator logins, new users, client and identity-provider changes and credentials issued while the instance was reachable and unpatched ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  150  
  151  **Defender takeaway:** update every realm that brokers an external identity provider outside the regular cycle, because a public proof of concept exists and Red Hat names no mitigation; patching does not undo changes made through a hijacked administrator session, so review the realm for the period it was reachable unpatched ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  152  
  153  ## Improvement — 2026-12-20T15:50:14Z   … unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, 73 words, lines 153-156
  157  ## Update — 2026-12-21T04:18:37Z   … unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, 126 words, lines 157-162
  163  ## Update — 2027-01-02T04:33:23Z
  164  
  165  Siemens Industrial Edge Management embeds the vulnerable Keycloak component: Pro V1, Pro V2 and Virtual with an external identity provider are affected with no fix available, while the Cloud service is fixed from 1 January. Siemens advises disabling external identity providers in the IEM Pro Keycloak, reviewing users created or linked through them and signing out all realm sessions ([Siemens ProductCERT, 2027-01-01](https://cert-portal.siemens.com/productcert/html/ssa-252411.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4e010b28e2d99ffe84b37d56b59bb91a444a8f77: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-127227, Keycloak identity brokering: a brokered account can log
headline: "Keycloak [-26.8.3 fixes a realm-takeover-]{+exploitation suspected; Siemens Industrial Edge Management Pro has no fix for the+} flaw [-with a public PoC; BleepingComputer reports suspected exploitation"-]{+as of 2 January"+}
@@ -9 +9 @@ discovered_at: "2026-12-19T04:45:18Z"
updated_at: [-"2026-12-21T04:18:37Z"-]{+"2027-01-02T04:33:23Z"+}
@@ -17 +17 @@ sectors: []
entities: ["product:keycloak", [-"product:red-hat-build-of-keycloak"]-]{+"product:red-hat-build-of-keycloak", "product:siemens-industrial-edge-management-pro", "product:siemens-industrial-edge-management-virtual"]+}
@@ -19 +19 @@ techniques: [T1190, T1078]
affected_products: ["Keycloak", "Red Hat Build of Keycloak", "Red Hat Single [-Sign-On"]-]{+Sign-On", "Siemens Industrial Edge Management Pro", "Siemens Industrial Edge Management Virtual"]+}
@@ -28,2 +28,2 @@ cves:
… Single Sign-On 7.6 before 7.6.15, in deployments with external identity [-brokering"-]{+brokering; Siemens Industrial Edge Management Pro V1 and V2 and Industrial Edge Management Virtual with an external identity provider configured"+}
… build of Keycloak 26.4.19 and 26.6.10; Red Hat Single Sign-On [-7.6.15"-]{+7.6.15; Siemens Industrial Edge Management Cloud fixed 2027-01-01, no fix yet for Pro V1, Pro V2 and Virtual"+}
@@ -71,0 +72,4 @@ sources:
  {+- url: "https://cert-portal.siemens.com/productcert/html/ssa-252411.html"+}
{+    publisher: "Siemens ProductCERT"+}
{+    date: "2027-01-01"+}
{+    role: corroborating+}
@@ -83,0 +88,3 @@ evidence:
  {+- quote: "Siemens is preparing further fixes and recommends specific mitigations for products where fixes are not or not yet available."+}
{+    publisher: "Siemens ProductCERT"+}
{+    source_url: "https://cert-portal.siemens.com/productcert/html/ssa-252411.html"+}
@@ -97,0 +105 @@ actions:
  {+- "On Siemens Industrial Edge Management Pro or Virtual with an external … (50 words, whole in the current state above) … users created or linked through them and sign out all realm sessions."+}
@@ -118,0 +127,11 @@ updates:
  {+- at: "2027-01-02T04:33:23Z"+}
{+    run_id: 2027-01-02T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Siemens Industrial Edge Management Pro and Virtual carry the flaw with no fix: disable external identity providers there and review linked users."+}
{+    summary: >+}
{+      Siemens Industrial Edge Management embeds the vulnerable Keycloak component: Pro V1, Pro V2 and+}
{+      Virtual with an external identity provider are affected with no fix available, while the Cloud+}
{+      service is fixed from 1 January. Siemens advises disabling external identity providers.+}
{+    fields: [actions, affected_products, body, cves, entities, evidence, headline, sources]+}
@@ -128 +147 @@ Censys lists upstream Keycloak before 26.8.3, Red Hat build of Keycloak 26.4 bef
… a realm uses the WebAuthn passwordless authenticator ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-114461)). {+Siemens Industrial Edge Management Pro V1, Pro V2 and Virtual with an external identity provider are affected by CVE-2026-127227 with no fix yet ([Siemens ProductCERT, 2027-01-01](https://cert-portal.siemens.com/productcert/html/ssa-252411.html)).+}
@@ -142,0 +162,4 @@ CERT-EU's advisory of 2026-12-17 does not report exploitation ([CERT-EU, 2026-12

{+## Update — 2027-01-02T04:33:23Z+}

{+Siemens Industrial Edge Management embeds the vulnerable Keycloak component: Pro V1, Pro … (62 words, whole in the current state above) … linked through them and signing out all realm sessions ([Siemens ProductCERT, 2027-01-01](https://cert-portal.siemens.com/productcert/html/ssa-252411.html)).+}
