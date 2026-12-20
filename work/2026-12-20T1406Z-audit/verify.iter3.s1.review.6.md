# review entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 4/5, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-127227, Keycloak identity brokering: a brokered account can log in as any local user, realm administrators included, without password or MFA (CVSS 9.6)"
    5  headline: "Keycloak 26.8.3 fixes a brokered-login flaw that lets an attacker take over any realm user; PoC is public"
    6  summary: >
    7    Keycloak 26.8.3, released on 2026-12-15, fixes CVE-2026-127227 (CVSS 3.1 9.6, Red Hat CNA): where external identity brokering is configured, an attacker with a valid brokered account and the target's username can log in as any local user, realm administrators included, without the password or MFA. NCSC-NL reports a public proof of concept; as of 2026-12-18 Censys finds no vendor or government report of exploitation. Red Hat lists no mitigation and fixes Red Hat build of Keycloak 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15.
    8  discovered_at: "2026-12-19T04:45:18Z"
    9  updated_at: null
   10  event_date: "2026-12-15"
   11  run_id: 2026-12-19T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, identity, auth-bypass, poc-public, patch-available]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:keycloak", "product:red-hat-build-of-keycloak"]
   18  techniques: [T1190, T1078]
   19  affected_products: ["Keycloak", "Red Hat Build of Keycloak", "Red Hat Single Sign-On"]
   20  cves:
   21    - id: CVE-2026-127227
   22      cvss: "9.6"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: post-auth
   27      status: [poc-public, patch-available]
   28      affected: "Upstream Keycloak before 26.8.3 (the project names 26.8.2 and publishes no lower bound), Red Hat build of Keycloak 26.4 before 26.4.19 and 26.6 before 26.6.10, Red Hat Single Sign-On 7.6 before 7.6.15, in deployments with external identity brokering"
   29      fixed: "Keycloak 26.8.3 (2026-12-15); Red Hat build of Keycloak 26.4.19 and 26.6.10; Red Hat Single Sign-On 7.6.15"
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
        … 1 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 40-43
   44    - url: "https://access.redhat.com/security/cve/CVE-2026-114461"
   45      publisher: "Red Hat Product Security (CVE page, CVE-2026-114461)"
   46      date: "2026-12-15"
   47      role: corroborating
        … 3 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 48-59
   60  closed_sources: []
   61  evidence:
        … 2 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 62-68
   69  verification: multi-source
   70  sourcing_note: >
   71    Red Hat's CVE page carries 2026-12-15 as its public date in its page data, and Censys gives the same disclosure date. Red Hat's page data also lists the fixed builds, while the proof-of-concept dates and the statement that no exploitation is reported are Censys's reading, and Keycloak's release notes name the CVE without describing it.
   72  confidence: high
   73  references: []
   74  deep_dive: false
   75  deep_dive_category: null
   76  org_triage: null
   77  classification:
   78    reliability: A
   79    credibility: 2
   80  watchlist_hit: false
   81  actions:
   82    - "Update every Keycloak realm that brokers an external identity provider or uses the WebAuthn passwordless authenticator to 26.8.3 (Red Hat build of Keycloak to 26.4.19 or 26.6.10, Red Hat Single Sign-On to 7.6.15)."
   83  updates:
   84    - at: "2026-12-20T15:50:14Z"
   85      run_id: 2026-12-20T1406Z-audit
   86      type: improvement
   87      summary: >
   88        Red Hat's page for CVE-2026-114461 gives a CVSS 3.1 score of 8.1 with low privileges required and a
   89        severity of Important, while its statement assesses the flaw as Critical, a 0-click account takeover
   90        by a low-privileged attacker; it places the flaw in the WebAuthn Passwordless Authenticator and lists
   91        fixed Red Hat builds of Keycloak 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15.
   92      fields: [actions, body, cves, priority, sources]
   93  migrated_from: null
   94  ---
   95  
   96  Keycloak 26.8.3, released on 2026-12-15, lists a fix for CVE-2026-127227, an account takeover in the identity-provider broker login flow that the project titles as a post-broker login flag not bound to the user who completed it ([Keycloak, 2026-12-15](https://www.keycloak.org/2026/12/keycloak-2683-released)). Red Hat, the CNA, says Keycloak records that the broker login flow finished in the authentication session without tracking which user completed it, so a remote attacker with a valid brokered account can manipulate the active user in the session and log in as any local user, realm administrators included, without the victim's password or MFA ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)). Red Hat scores it CVSS 3.1 9.6 (network, low complexity, low privileges, no user interaction, changed scope) and lists no mitigation that meets its criteria ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)).
   97  
   98  NCSC-NL reports that a public proof of concept is available ([NCSC-NL, 2026-12-18](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0593)). Censys dates a manual exploitation write-up to 2026-12-15 and a Python proof of concept on GitHub to 2026-12-16, whose author reports reproducing the takeover on 26.8.2 but not on 26.8.3, a result Censys says has not been independently confirmed; as of 2026-12-18 Censys finds no vendor or government source reporting exploitation in the wild ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
   99  
  100  Censys lists upstream Keycloak before 26.8.3, Red Hat build of Keycloak 26.4 before 26.4.19 and 26.6 before 26.6.10, and Red Hat Single Sign-On 7.6 before 7.6.15 as vulnerable; the Keycloak project names only 26.8.2 and publishes no lower bound, and Red Hat also fixed products built on older lines, so earlier upstream releases are not safe to assume unaffected ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)). The same release lists a fix for CVE-2026-114461, titled an authentication bypass to zero-click account takeover in the WebAuthn passwordless authenticator ([Keycloak, 2026-12-15](https://www.keycloak.org/2026/12/keycloak-2683-released)), and Censys says the upstream fix for CVE-2026-127227 also closes it ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  101  
  102  **Exposure:** a realm on Keycloak, Red Hat build of Keycloak 26.4 or 26.6, or Red Hat Single Sign-On 7.6 that has an external identity provider configured for brokering and runs a build below the fixed ones above; the attacker needs a valid account at that identity provider and the target's username ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)). The same builds are exposed through CVE-2026-114461 where a realm uses the WebAuthn passwordless authenticator ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-114461)).
  103  
  104  **Detection:** in Keycloak login and admin event logs, logins as a local user, administrators first, in a session that began as a login through an external identity provider as a different identity (an inference from the mechanism Red Hat describes), followed by administrative changes to users, clients, identity providers or credentials. Censys's post-patch review covers administrator logins, new users, client and identity-provider changes and credentials issued while the instance was reachable and unpatched ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  105  
  106  **Defender takeaway:** update every realm that brokers an external identity provider outside the regular cycle, because a public proof of concept exists and Red Hat names no mitigation; patching does not undo changes made through a hijacked administrator session, so review the realm for the period it was reachable unpatched ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  107  
  108  ## Improvement — 2026-12-20T15:50:14Z
  109  
  110  Red Hat's page for CVE-2026-114461 heads it Important with CVSS 3.1 8.1, exploitable over the network with low privileges and no user interaction, while its statement assesses the severity as Critical because the flaw allows a 0-click account takeover by a low-privileged attacker ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-114461)). The page places the flaw in the WebAuthn Passwordless Authenticator component and lists fixed releases of Red Hat build of Keycloak 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15 ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-114461)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -12 +12 @@ run_id: 2026-12-19T0355Z-intel
priority: [-notable-]{+high+}
@@ -31 +31 @@ cves:
    cvss: [-null-]{+"8.1"+}
@@ -37,2 +37,2 @@ cves:
    affected: [-"Keycloak-]{+"Realms using the WebAuthn passwordless authenticator, on Keycloak+} builds without the 26.8.3 fix (the release notes state no [-range)"-]{+range), Red Hat build of Keycloak 26.4 before 26.4.19 and 26.6 before 26.6.10, and Red Hat Single Sign-On 7.6 before 7.6.15"+}
    fixed: "Keycloak 26.8.3 [-(2026-12-15)"-]{+(2026-12-15); Red Hat build of Keycloak 26.4.19 and 26.6.10; Red Hat Single Sign-On 7.6.15"+}
@@ -43,0 +44,4 @@ sources:
  {+- url: "https://access.redhat.com/security/cve/CVE-2026-114461"+}
{+    publisher: "Red Hat Product Security (CVE page, CVE-2026-114461)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
@@ -78,2 +82,11 @@ actions:
… "Update every Keycloak realm that brokers an external identity provider {+or uses the WebAuthn passwordless authenticator+} to 26.8.3 (Red Hat build of Keycloak to 26.4.19 or …
updates:
  [-[]-]{+- at: "2026-12-20T15:50:14Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      Red Hat's page for CVE-2026-114461 gives a CVSS 3.1 score of 8.1 with low privileges required and a+}
{+      severity of Important, while its statement assesses the flaw as Critical, a 0-click account takeover+}
{+      by a low-privileged attacker; it places the flaw in the WebAuthn Passwordless Authenticator and lists+}
{+      fixed Red Hat builds of Keycloak 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15.+}
{+    fields: [actions, body, cves, priority, sources]+}
@@ -89 +102 @@ Censys lists upstream Keycloak before 26.8.3, Red Hat build of Keycloak 26.4 bef
… that identity provider and the target's username ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)). {+The same builds are exposed through CVE-2026-114461 where a realm uses the WebAuthn passwordless authenticator ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-114461)).+}
@@ -93,0 +107,4 @@ Censys lists upstream Keycloak before 26.8.3, Red Hat build of Keycloak 26.4 bef

{+## Improvement — 2026-12-20T15:50:14Z+}

{+Red Hat's page for CVE-2026-114461 heads it Important with CVSS 3.1 8.1, … (79 words, whole in the current state above) … 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15 ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-114461)).+}
