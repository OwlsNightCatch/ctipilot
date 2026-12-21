# review entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md against a44087da7f52835d40896c394b49e419e9274d48 for 2026-12-21T0355Z-intel: current state and every change whole; collapsed: sources 5/8, evidence 2/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-127227, Keycloak identity brokering: a brokered account can log in as any local user, realm administrators included, without password or MFA (CVSS 9.6)"
    5  headline: "Keycloak 26.8.3 fixes a realm-takeover flaw with a public PoC; BleepingComputer reports suspected exploitation"
    6  summary: >
    7    Keycloak 26.8.3, released on 2026-12-15, fixes CVE-2026-127227 (CVSS 3.1 9.6, Red Hat CNA): where external identity brokering is configured, an attacker with a valid brokered account and the target's username can log in as any local user, realm administrators included, without the password or MFA. NCSC-NL reports a public proof of concept. BleepingComputer reports on 2026-12-20, from unnamed incident responders, suspected exploitation as initial access, while CERT-EU's advisory and CISA's KEV catalogue (release of 2026-12-18) do not report exploitation. Red Hat lists no mitigation and fixes Red Hat build of Keycloak 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15.
    8  discovered_at: "2026-12-19T04:45:18Z"
    9  updated_at: "2026-12-21T04:18:37Z"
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
        … 5 sources record(s) unchanged since a44087da7f52835d40896c394b49e419e9274d48, lines 40-59
   60    - url: "https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/"
   61      publisher: "BleepingComputer"
   62      date: "2026-12-20"
   63      role: corroborating
   64    - url: "https://cert.europa.eu/publications/security-advisories/2026-029"
   65      publisher: "CERT-EU"
   66      date: "2026-12-17"
   67      role: corroborating
   68    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   69      publisher: "CISA KEV catalogue"
   70      date: "2026-12-18"
   71      role: corroborating
   72  closed_sources: []
   73  evidence:
        … 2 evidence record(s) unchanged since a44087da7f52835d40896c394b49e419e9274d48, lines 74-80
   81    - quote: "BleepingComputer has since learned that incident responders are investigating cyberattacks where the Keycloak vulnerability is suspected to have provided initial access."
   82      publisher: "BleepingComputer"
   83      source_url: "https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/"
   84  verification: multi-source
   85  sourcing_note: >
   86    Red Hat's CVE page carries 2026-12-15 as its public date in its page data, and Censys gives the same disclosure date. Red Hat's page data also lists the fixed builds, while the proof-of-concept dates and the statement that no exploitation is reported are Censys's reading, and Keycloak's release notes name the CVE without describing it; BleepingComputer is the only source for the suspected exploitation, which it attributes to unnamed incident responders.
   87  confidence: high
   88  references: []
   89  deep_dive: false
   90  deep_dive_category: null
   91  org_triage: null
   92  classification:
   93    reliability: A
   94    credibility: 2
   95  watchlist_hit: false
   96  actions:
   97    - "Update every Keycloak realm that brokers an external identity provider or uses the WebAuthn passwordless authenticator to 26.8.3 (Red Hat build of Keycloak to 26.4.19 or 26.6.10, Red Hat Single Sign-On to 7.6.15), then review the realm's login and admin events for the period it ran a build below the fixed ones, for administrator logins reached through a session that began at an external identity provider and for new administrators, client or identity-provider changes."
   98  updates:
   99  … 2026-12-20T15:50:14Z improvement: Red Hat's page for CVE-2026-114461 gives a CVSS 3.1 score of 8.1 with low privileges required and a severity of Important, while its statement assesses the flaw as Critical, a 0-click account takeover by a low-privileged attacker; it places the flaw in the WebAuthn Passwordless Authenticator and lists fixed Red Hat builds of Keycloak 26.4.19 and 26.6.10 and Red Hat Single Sign-On 7.6.15.
  108    - at: "2026-12-21T04:18:37Z"
  109      run_id: 2026-12-21T0355Z-intel
  110      type: update
  111      summary: >
  112        BleepingComputer reports on 2026-12-20, citing unnamed incident responders, that CVE-2026-127227 is
  113        suspected to have provided initial access in attacks, that limitations in Keycloak's logging make it
  114        difficult to determine conclusively whether the flaw was used, and that the identity-provider
  115        account an attacker needs can be easy to obtain where realms allow public identity providers or
  116        self-service registration. Neither CERT-EU's advisory of 2026-12-17 nor CISA's KEV catalogue
  117        (release of 2026-12-18) reports exploitation.
  118      fields: [actions, evidence, headline, sources, sourcing_note, summary, body]
  119  migrated_from: null
  120  ---
  121  
  122  Keycloak 26.8.3, released on 2026-12-15, lists a fix for CVE-2026-127227, an account takeover in the identity-provider broker login flow that the project titles as a post-broker login flag not bound to the user who completed it ([Keycloak, 2026-12-15](https://www.keycloak.org/2026/12/keycloak-2683-released)). Red Hat, the CNA, says Keycloak records that the broker login flow finished in the authentication session without tracking which user completed it, so a remote attacker with a valid brokered account can manipulate the active user in the session and log in as any local user, realm administrators included, without the victim's password or MFA ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)). Red Hat scores it CVSS 3.1 9.6 (network, low complexity, low privileges, no user interaction, changed scope) and lists no mitigation that meets its criteria ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)).
  123  
  124  NCSC-NL reports that a public proof of concept is available ([NCSC-NL, 2026-12-18](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0593)). Censys dates a manual exploitation write-up to 2026-12-15 and a Python proof of concept on GitHub to 2026-12-16, whose author reports reproducing the takeover on 26.8.2 but not on 26.8.3, a result Censys says has not been independently confirmed; as of 2026-12-18 Censys finds no vendor or government source reporting exploitation in the wild ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  125  
  126  Censys lists upstream Keycloak before 26.8.3, Red Hat build of Keycloak 26.4 before 26.4.19 and 26.6 before 26.6.10, and Red Hat Single Sign-On 7.6 before 7.6.15 as vulnerable; the Keycloak project names only 26.8.2 and publishes no lower bound, and Red Hat also fixed products built on older lines, so earlier upstream releases are not safe to assume unaffected ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)). The same release lists a fix for CVE-2026-114461, titled an authentication bypass to zero-click account takeover in the WebAuthn passwordless authenticator ([Keycloak, 2026-12-15](https://www.keycloak.org/2026/12/keycloak-2683-released)), and Censys says the upstream fix for CVE-2026-127227 also closes it ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  127  
  128  **Exposure:** a realm on Keycloak, Red Hat build of Keycloak 26.4 or 26.6, or Red Hat Single Sign-On 7.6 that has an external identity provider configured for brokering and runs a build below the fixed ones above; the attacker needs a valid account at that identity provider and the target's username ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-127227)). The same builds are exposed through CVE-2026-114461 where a realm uses the WebAuthn passwordless authenticator ([Red Hat, 2026-12-15](https://access.redhat.com/security/cve/CVE-2026-114461)).
  129  
  130  **Detection:** in Keycloak login and admin event logs, logins as a local user, administrators first, in a session that began as a login through an external identity provider as a different identity (an inference from the mechanism Red Hat describes), followed by administrative changes to users, clients, identity providers or credentials. Censys's post-patch review covers administrator logins, new users, client and identity-provider changes and credentials issued while the instance was reachable and unpatched ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  131  
  132  **Defender takeaway:** update every realm that brokers an external identity provider outside the regular cycle, because a public proof of concept exists and Red Hat names no mitigation; patching does not undo changes made through a hijacked administrator session, so review the realm for the period it was reachable unpatched ([Censys, 2026-12-18](https://censys.com/advisory/cve-2026-127227/)).
  133  
  134  ## Improvement — 2026-12-20T15:50:14Z   … unchanged since a44087da7f52835d40896c394b49e419e9274d48, 79 words, lines 134-137
  138  ## Update — 2026-12-21T04:18:37Z
  139  
  140  BleepingComputer reports on 2026-12-20 that it has learned incident responders are investigating cyberattacks in which the flaw is suspected to have provided initial access, and that limitations in Keycloak's logging have made it difficult for investigators to determine conclusively whether the flaw was used to breach the organizations ([BleepingComputer, 2026-12-20](https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/)). The article names no responder, victim or affected organisation. It adds that attackers need a valid account at an external identity provider configured in Keycloak, which can be easy to obtain in setups that allow users to log in with publicly available identity providers or offer self-service registration ([BleepingComputer, 2026-12-20](https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/)).
  141  
  142  CERT-EU's advisory of 2026-12-17 does not report exploitation ([CERT-EU, 2026-12-17](https://cert.europa.eu/publications/security-advisories/2026-029)), and CISA's KEV catalogue, in its release of 2026-12-18, does not list the flaw ([CISA KEV catalogue, 2026-12-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Exploitation is suspected, not confirmed, as of 2026-12-21.

## This fire's changes, word by word (git diff -U0 --word-diff=plain a44087da7f52835d40896c394b49e419e9274d48: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-127227, Keycloak identity brokering: a brokered account can log
headline: "Keycloak 26.8.3 fixes a [-brokered-login-]{+realm-takeover+} flaw [-that lets an attacker take over any realm user; PoC is public"-]{+with a public PoC; BleepingComputer reports suspected exploitation"+}
@@ -7 +7 @@ summary: >
… the password or MFA. NCSC-NL reports a public proof of [-concept;-]{+concept. BleepingComputer reports on 2026-12-20, from unnamed incident responders, suspected exploitation+} as {+initial access, while CERT-EU's advisory and CISA's KEV catalogue (release+} of [-2026-12-18 Censys finds no vendor or government-]{+2026-12-18) do not+} report[-of-] exploitation. Red Hat lists no mitigation and fixes Red Hat …
@@ -9 +9 @@ discovered_at: "2026-12-19T04:45:18Z"
updated_at: [-null-]{+"2026-12-21T04:18:37Z"+}
@@ -59,0 +60,12 @@ sources:
  {+- url: "https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/"+}
{+    publisher: "BleepingComputer"+}
{+    date: "2026-12-20"+}
{+    role: corroborating+}
{+  - url: "https://cert.europa.eu/publications/security-advisories/2026-029"+}
{+    publisher: "CERT-EU"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
{+  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA KEV catalogue"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
@@ -68,0 +81,3 @@ evidence:
  {+- quote: "BleepingComputer has since learned that incident responders are investigating cyberattacks where the Keycloak vulnerability is suspected to have provided initial access."+}
{+    publisher: "BleepingComputer"+}
{+    source_url: "https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/"+}
@@ -71 +86 @@ sourcing_note: >
… reading, and Keycloak's release notes name the CVE without describing [-it.-]{+it; BleepingComputer is the only source for the suspected exploitation, which it attributes to unnamed incident responders.+}
@@ -82 +97 @@ actions:
… Keycloak to 26.4.19 or 26.6.10, Red Hat Single Sign-On to [-7.6.15)."-]{+7.6.15), then review the realm's login and admin events for the period … (42 words, whole in the current state above) … an external identity provider and for new administrators, client or identity-provider changes."+}
@@ -92,0 +108,11 @@ updates:
  {+- at: "2026-12-21T04:18:37Z"+}
{+    run_id: 2026-12-21T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      BleepingComputer reports on 2026-12-20, citing unnamed incident responders, that CVE-2026-127227 is+}
{+      suspected to have provided initial access in attacks, that limitations in Keycloak's logging make it+}
{+      difficult to determine conclusively whether the flaw was used, and that the identity-provider+}
{+      account an attacker needs can be easy to obtain where realms allow public identity providers or+}
{+      self-service registration. Neither CERT-EU's advisory of 2026-12-17 nor CISA's KEV catalogue+}
{+      (release of 2026-12-18) reports exploitation.+}
{+    fields: [actions, evidence, headline, sources, sourcing_note, summary, body]+}
@@ -110,0 +137,6 @@ Red Hat's page for CVE-2026-114461 heads it Important with CVSS 3.1 8.1, exploit

{+## Update — 2026-12-21T04:18:37Z+}

{+BleepingComputer reports on 2026-12-20 that it has learned incident responders are investigating … (100 words, whole in the current state above) … in with publicly available identity providers or offer self-service registration ([BleepingComputer, 2026-12-20](https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/)).+}

{+CERT-EU's advisory of 2026-12-17 does not report exploitation ([CERT-EU, 2026-12-17](https://cert.europa.eu/publications/security-advisories/2026-029)), and CISA's KEV catalogue, in its release of 2026-12-18, does not list the flaw ([CISA KEV catalogue, 2026-12-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Exploitation is suspected, not confirmed, as of 2026-12-21.+}
