# review entries/2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-40138/-40139/-40140/-40141 — BeyondTrust Remote Support / Privileged Remote Access: critical pre-auth bypass, flagged by NCSC-CH"
    5  headline: "BeyondTrust RS/PRA: critical pre-auth bypasses in a non-default sign-in configuration (CVE-2026-40138/-40139)"
    6  summary: >
    7    BeyondTrust advisory BT26-03, flagged by NCSC-CH on 7 July, discloses four flaws in Remote Support and Privileged Remote Access appliances, including two critical pre-authentication bypasses (CVE-2026-40138/-40139) that could give administrative appliance access where a non-default authentication configuration is enabled. Affected RS/PRA ≤ 25.3.2, fixed in 25.3.3; no confirmed exploitation as of 2026-07-08, but the product family has a documented history of exploitation to deploy web shells and backdoors.
    8  discovered_at: "2026-07-08T20:35:00Z"
    9  updated_at: null
   10  event_date: 2026-07-07
   11  run_id: 2026-07-08T2009Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags:
   15    - vulnerabilities
   16    - auth-bypass
   17    - pre-auth
   18    - patch-available
   19    - identity
   20  regions:
   21    - global
   22    - switzerland
   23  sectors:
   24    - public-sector
   25    - technology
   26  entities: []
   27  techniques: [T1190]
   28  cves:
   29    - id: CVE-2026-40138
   30      cvss: "9.2"
   31      epss: null
   32      type: auth-bypass
   33      vector: zero-click
   34      auth: pre-auth
   35      status:
   36        - patch-available
   37      affected: "RS/PRA ≤ 25.3.2"
   38      fixed: "25.3.3"
   39    - id: CVE-2026-40139
   40      cvss: "9.2"
   41      epss: null
   42      type: auth-bypass
   43      vector: zero-click
   44      auth: pre-auth
   45      status:
   46        - patch-available
   47      affected: "RS/PRA ≤ 25.3.2"
   48      fixed: "25.3.3"
   49    - id: CVE-2026-40140
   50      cvss: "8.7"
   51      epss: null
   52      type: dos
   53      vector: zero-click
   54      auth: pre-auth
   55      status:
   56        - patch-available
   57      affected: "RS/PRA ≤ 25.3.2"
   58      fixed: "25.3.3"
   59    - id: CVE-2026-40141
   60      cvss: "8.5"
   61      epss: null
   62      type: info-disclosure
   63      vector: zero-click
   64      auth: post-auth
   65      status:
   66        - patch-available
   67      affected: "RS/PRA ≤ 25.3.2"
   68      fixed: "25.3.3"
   69  sources:
        … 3 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 70-81
   82  closed_sources: []
   83  evidence:
        … 2 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 84-87
   88  verification: multi-source
   89  sourcing_note: null
   90  confidence: high
   91  references: []
   92  deep_dive: false
   93  deep_dive_category: null
   94  org_triage: null
   95  classification:
   96    reliability: B
   97    credibility: 2
   98  watchlist_hit: false
   99  actions:
  100    - "Patch BeyondTrust Remote Support / Privileged Remote Access to ≥ 25.3.3 now (self-hosted); cloud instances were fixed 2026-04-21."
  101    - "Until patched, restrict access to the appliance to trusted networks: BeyondTrust has not published which non-default authentication configuration the two bypasses need, so you cannot rule yourself out."
  102  updates:
  103    - at: "2026-12-31T07:44:21Z"
  104      run_id: 2026-12-27T1406Z-audit
  105      type: correction
  106      summary: >
  107        A SAML or OIDC link was a guess that no source supports, so do not use it to rule yourself out. The
  108        two bypasses need a specific, non-default authentication configuration, which BeyondTrust has not
  109        named.
  110      fields: [actions, body, classification, headline, summary, techniques]
  111  migrated_from: null
  112  ---
  113  
  114  NCSC-CH's Cyber Security Hub flagged BeyondTrust's 7 July 2026 advisory BT26-03 on Remote Support (RS) and Privileged Remote Access (PRA) appliances and its two critical pre-authentication flaws ([NCSC-CH, 2026-07-07](https://security-hub.ncsc.admin.ch/#/posts/12751)). CVE-2026-40138 and CVE-2026-40139 (both CVSS 4.0 9.2, CRITICAL) sit in the authentication subsystem: CVE-2026-40138 stems from improper validation of authentication data and CVE-2026-40139 from improper processing of authentication requests ([The Hacker News, 2026-07-07](https://thehackernews.com/2026/07/beyondtrust-patches-critical-auth.html)). Both could let an unauthenticated attacker obtain administrative access, but only where a specific, non-default authentication configuration, which the vendor has not named, is enabled ([NCSC-CH, 2026-07-07](https://security-hub.ncsc.admin.ch/#/posts/12751)). CVE-2026-40140 is an unauthenticated DoS in the network-communication subsystem, and CVE-2026-40141 could let an authenticated user with limited privileges, and specific permissions, reach resources or data not meant for them ([The Hacker News, 2026-07-07](https://thehackernews.com/2026/07/beyondtrust-patches-critical-auth.html)). Affected versions are RS/PRA 25.3.2 and earlier, fixed in 25.3.3; BeyondTrust cloud-hosted customers were already patched on 21 April 2026, so self-hosted customers not on auto-update must apply the April security rollup or upgrade to RS 25.3.3 ([BleepingComputer, 2026-07-07](https://www.bleepingcomputer.com/news/security/beyondtrust-warns-of-critical-flaws-in-remote-access-software/)). Neither BeyondTrust nor NCSC-CH reports confirmed in-the-wild exploitation or a public proof of concept as of 2026-07-08. **Defender takeaway:** this is a home-authority advisory on a high-value target class — remote-support/PAM appliances broker privileged sessions into the estate, and BeyondTrust RS/PRA flaws have come under repeated exploitation in the past to deploy web shells and backdoors ([The Hacker News, 2026-07-07](https://thehackernews.com/2026/07/beyondtrust-patches-critical-auth.html)); prioritise patching and, given the pre-auth admin-access impact, audit appliance authentication logs for administrative sessions created without a corresponding interactive login.
  115  
  116  ## Correction — 2026-12-31T07:44:21Z
  117  
  118  The two bypasses work only where a specific, non-default authentication configuration is enabled, and BeyondTrust has not said which one ([NCSC-CH, 2026-07-07](https://security-hub.ncsc.admin.ch/#/posts/12751)). A SAML or OIDC link was a guess that no source supports, so do not use it to rule yourself out. Self-hosted appliances can take the April rollup or upgrade to 25.3.3 ([BleepingComputer, 2026-07-07](https://www.bleepingcomputer.com/news/security/beyondtrust-warns-of-critical-flaws-in-remote-access-software/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-40138/-40139/-40140/-40141 — BeyondTrust Remote Support / Pri
headline: [-"NCSC-CH flags-]{+"BeyondTrust RS/PRA:+} critical pre-auth [-bypass-]{+bypasses+} in [-BeyondTrust RS/PRA appliances-]{+a non-default sign-in configuration+} (CVE-2026-40138/-40139)"
@@ -7 +7 @@ summary: >
… Remote Access appliances, including two critical pre-authentication bypasses (CVE-2026-40138/-40139) that [-yield-]{+could give+} administrative appliance [-access.-]{+access where a non-default authentication configuration is enabled.+} Affected RS/PRA ≤ 25.3.2, fixed in 25.3.3; no confirmed exploitation [-yet,-]{+as of 2026-07-08,+} but the product family has a documented history of exploitation …
@@ -8,0 +9 @@ discovered_at: "2026-07-08T20:35:00Z"
{+updated_at: null+}
@@ -25,0 +27 @@ entities: []
{+techniques: [T1190]+}
@@ -89 +90,0 @@ confidence: high
[-update_of: null-]
@@ -94 +95,3 @@ org_triage: null
classification:
  [-null-]{+reliability: B+}
{+  credibility: 2+}
@@ -98 +101,10 @@ actions:
  - "Until patched, [-determine whether-]{+restrict access to+} the {+appliance to trusted networks: BeyondTrust has not published which+} non-default authentication configuration [-required for CVE-2026-40138/-40139 (likely-]{+the two bypasses need, so you cannot rule yourself out."+}
{+updates:+}
{+  - at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      A SAML or OIDC link was+} a [-SAML/OIDC integration) is enabled and disable it if-]{+guess that no source supports, so do+} not [-operationally required; restrict appliance management-plane access-]{+use it+} to {+rule yourself out. The+}
{+      two bypasses need+} a [-trusted admin segment."-]{+specific, non-default authentication configuration, which BeyondTrust has not+}
{+      named.+}
{+    fields: [actions, body, classification, headline, summary, techniques]+}
@@ -102 +114,5 @@ migrated_from: null
NCSC-CH's Cyber Security Hub[-(GovCERT.ch, TLP:CLEAR)-] flagged BeyondTrust's 7 July 2026 advisory BT26-03 [-covering four vulnerabilities in-]{+on+} Remote Support (RS) and Privileged Remote Access (PRA) appliances [-— the vendor's remote-support/PAM software used by IT service desks including government administrations-]{+and its two critical pre-authentication flaws+} ([NCSC-CH, 2026-07-07](https://security-hub.ncsc.admin.ch/#/posts/12751)). CVE-2026-40138 and CVE-2026-40139 (both CVSS 4.0 9.2, CRITICAL) sit in the[-shared-] authentication subsystem: CVE-2026-40138 stems from improper validation of authentication data and CVE-2026-40139 from improper processing of authentication [-requests, both letting a network-positioned-]{+requests ([The Hacker News, 2026-07-07](https://thehackernews.com/2026/07/beyondtrust-patches-critical-auth.html)). Both could let an+} unauthenticated attacker[-bypass access controls and-] obtain administrative [-access —-]{+access,+} but only where a specific, non-default authentication [-configuration (unspecified by-]{+configuration, which+} the [-vendor)-]{+vendor has not named,+} is [-enabled.-]{+enabled ([NCSC-CH, 2026-07-07](https://security-hub.ncsc.admin.ch/#/posts/12751)).+} CVE-2026-40140 is an unauthenticated DoS in the network-communication subsystem, and CVE-2026-40141 [-lets a low-privilege-]{+could let an+} authenticated user {+with limited privileges, and specific permissions,+} reach resources [-beyond their authorization scope.-]{+or data not meant for them ([The Hacker News, 2026-07-07](https://thehackernews.com/2026/07/beyondtrust-patches-critical-auth.html)).+} Affected versions are RS/PRA 25.3.2 and earlier, fixed in 25.3.3; … customers not on auto-update must apply the April security rollup {+or upgrade to RS 25.3.3+} ([BleepingComputer, 2026-07-07](https://www.bleepingcomputer.com/news/security/beyondtrust-warns-of-critical-flaws-in-remote-access-software/)). Neither BeyondTrust nor NCSC-CH reports confirmed in-the-wild exploitation or a public [-PoC-]{+proof of concept+} as of [-this run.-]{+2026-07-08.+} **Defender takeaway:** this is a home-authority advisory on a high-value …

{+## Correction — 2026-12-31T07:44:21Z+}

{+The two bypasses work only where a specific, non-default authentication configuration is … (56 words, whole in the current state above) … appliances can take the April rollup or upgrade to 25.3.3 ([BleepingComputer, 2026-07-07](https://www.bleepingcomputer.com/news/security/beyondtrust-warns-of-critical-flaws-in-remote-access-software/)).+}
