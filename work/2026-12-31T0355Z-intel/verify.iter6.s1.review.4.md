# review entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-156569, Webmin full PAM conversation login: unauthenticated bypass to root (CVSS 9.3)"
    5  headline: "Webmin: root login bypass with full PAM conversations on now listed as exploited; upgrade to 2.690"
    6  summary: >
    7    With full PAM conversations (off by default) and PAM-only users enabled, whitespace in the login name or Host header can turn a failed Webmin login into a root session. VulnCheck lists the flaw as exploited, and Webmin 2.690 fixes it.
    8  discovered_at: "2026-12-23T04:28:00Z"
    9  updated_at: "2026-12-31T04:45:21Z"
   10  event_date: "2026-12-21"
   11  run_id: 2026-12-23T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, rce, auth-bypass, pre-auth, patch-available]
   15  regions: [global]
   16  sectors: [technology, public-sector]
   17  entities: []
   18  techniques: [T1190, T1059.004]
   19  affected_products: ["Webmin"]
   20  cves:
   21    - id: CVE-2026-156569
   22      cvss: "9.3"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available]
   28      affected: "Webmin through 2.680 with full PAM conversations and PAM-only users enabled"
   29      fixed: "2.690"
   30    - id: CVE-2026-158983
   31      type: priv-esc
   32      vector: zero-click
   33      auth: post-auth
   34      status: [patch-available]
   35      affected: "Webmin before 2.690 and Usermin before 2.590 with sudo login enabled together with full PAM conversations or local authentication"
   36      fixed: "Webmin 2.690, Usermin 2.590"
   37  sources:
        … 4 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 38-53
   54    - url: "https://github.com/webmin/webmin/releases/tag/2.690"
   55      publisher: "Webmin project"
   56      date: "2026-12-26"
   57      role: corroborating
   58    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   59      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   60      date: "2026-12-30"
   61      role: corroborating
   62  closed_sources: []
   63  evidence:
        … 1 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 64-65
   66  verification: multi-source
   67  sourcing_note: >
   68    VulnCheck assigned the id and score; the precondition and the non-default status come from the project's commit and security page, the mitigation and hunting hint from Planck's analysis, which withholds its proof of concept.
   69  confidence: high
   70  references: []
   71  deep_dive: false
   72  deep_dive_category: null
   73  org_triage: null
   74  classification:
   75    reliability: A
   76    credibility: 2
   77  watchlist_hit: false
   78  actions:
   79    - "Upgrade every Webmin server to 2.690 or later (Usermin 2.590); until then turn off 'Support full PAM conversations?' after confirming another login path, and limit the Webmin port to trusted addresses; that step does not cover CVE-2026-158983."
   80  updates:
   81    - at: "2026-12-31T04:45:21Z"
   82      run_id: 2026-12-31T0355Z-intel
   83      type: update
   84      change:
   85        kind: exploited
   86        line: "VulnCheck lists the login bypass as exploited and Webmin 2.690 fixes it: upgrade now."
   87      summary: >
   88        VulnCheck now lists the login bypass in its known-exploited database and Webmin 2.690 fixes it;
   89        Webmin also lists CVE-2026-158983, a sudo-check bypass.
   90      fields: [actions, body, cves, headline, sources, summary, tags, title]
   91  migrated_from: null
   92  ---
   93  Webmin through 2.680 has an authentication bypass in miniserv's full PAM conversation login: spaces and extra fields in the username or Host header make a failed login parse as success, giving a root session with OS command execution ([VulnCheck, 2026-12-21](https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection)). The project's fix says it can happen only when PAM conversation logins and PAM-only users are both enabled ([Webmin project, 2026-11-29](https://github.com/webmin/webmin/commit/c65f8296)), and full PAM conversations are not on by default ([Webmin, 2026-11-16](https://webmin.com/security/)). Webmin's security page also lists a remote root via full PAM conversations in releases before 2.680 and recommends upgrading immediately ([Webmin, 2026-11-16](https://webmin.com/security/)). Webmin 2.690 includes the fix ([Webmin project, 2026-12-26](https://github.com/webmin/webmin/releases/tag/2.690)), and VulnCheck lists the flaw in its known-exploited database ([VulnCheck, 2026-12-21](https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection)). Planck, which built a proof of concept, said it would release it once a patched Webmin release was published ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
   94  
   95  **Exposure:** a Webmin server whose Authentication settings have "Support full PAM conversations?" switched on, with PAM-only users (`pam_conv=1` and `pamany=<user>` in `/etc/webmin/miniserv.conf`), and whose login page an attacker can reach ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
   96  
   97  **Detection:** requests to `/pam_login.cgi` in the miniserv log, then the Webmin Actions Log, new accounts, SSH keys and cron jobs for changes or commands you do not recognise; a normal PAM login uses the same page, so a request is not proof of an attack, and an attacker with root can alter these logs ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
   98  
   99  **Defender takeaway:** upgrade now and keep access to Webmin restricted; if the vulnerable settings were on, check the logs for earlier use ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
  100  
  101  ## Update — 2026-12-31T04:45:21Z
  102  
  103  As of 31 December, VulnCheck lists the login bypass in its known-exploited database ([VulnCheck, 2026-12-21](https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection)), and Webmin 2.690 fixes it ([Webmin project, 2026-12-26](https://github.com/webmin/webmin/releases/tag/2.690)). As of 31 December, Webmin's security page also lists CVE-2026-158983: with sudo login enabled together with full PAM conversations or local authentication, all users are treated as sudo-capable; fixed in Webmin 2.690 and Usermin 2.590 ([Webmin, 2026-11-16](https://webmin.com/security/)). CISA KEV lists neither flaw as of 31 December ([CISA, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-156569, Webmin full PAM conversation login: unauthenticated bypass to [-root, no fixed release-]{+root+} (CVSS 9.3)"
headline: "Webmin: {+root+} login bypass[-to root-] with full PAM conversations [-on; switch that option off"-]{+on now listed as exploited; upgrade to 2.690"+}
@@ -7 +7 @@ summary: >
  [-VulnCheck reports that in Webmin through 2.680-]{+With full PAM conversations (off by default) and PAM-only users enabled,+} whitespace in the login name or Host header can turn a failed [-full-PAM-conversation-]{+Webmin+} login into a root session. [-The option is off by default,-]{+VulnCheck lists+} the [-upstream fixes are commits after 2.680 with no fixed release, and no exploitation is reported-]{+flaw+} as [-of 2026-12-21; turn the option off-]{+exploited,+} and [-restrict access to Webmin.-]{+Webmin 2.690 fixes it.+}
@@ -9 +9 @@ discovered_at: "2026-12-23T04:28:00Z"
updated_at: [-null-]{+"2026-12-31T04:45:21Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, {+actively-exploited,+} rce, auth-bypass, pre-auth, [-no-patch]-]{+patch-available]+}
@@ -27 +27 @@ cves:
    status: [-[no-patch, mitigation-only]-]{+[exploited, patch-available]+}
@@ -29 +29,8 @@ cves:
    fixed: [-"no fixed release as of 2026-12-21; upstream commits only"-]{+"2.690"+}
{+  - id: CVE-2026-158983+}
{+    type: priv-esc+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [patch-available]+}
{+    affected: "Webmin before 2.690 and Usermin before 2.590 with sudo login enabled together with full PAM conversations or local authentication"+}
{+    fixed: "Webmin 2.690, Usermin 2.590"+}
@@ -46,0 +54,8 @@ sources:
  {+- url: "https://github.com/webmin/webmin/releases/tag/2.690"+}
{+    publisher: "Webmin project"+}
{+    date: "2026-12-26"+}
{+    role: corroborating+}
{+  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
@@ -64,2 +79,12 @@ actions:
  - [-"On-]{+"Upgrade+} every Webmin [-server, after confirming another way-]{+server+} to [-log in,-]{+2.690 or later (Usermin 2.590); until then+} turn off 'Support full PAM conversations?' [-(or, alternatively, PAM-only logins)-]{+after confirming another login path,+} and limit [-access to Webmin's-]{+the Webmin+} port to[-a VPN or-] trusted [-addresses until you have installed a release above 2.680-]{+addresses;+} that [-includes the upstream fixes."-]{+step does not cover CVE-2026-158983."+}
updates:
  [-[]-]{+- at: "2026-12-31T04:45:21Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "VulnCheck lists the login bypass as exploited and Webmin 2.690 fixes it: upgrade now."+}
{+    summary: >+}
{+      VulnCheck now lists the login bypass in its known-exploited database and Webmin 2.690 fixes it;+}
{+      Webmin also lists CVE-2026-158983, a sudo-check bypass.+}
{+    fields: [actions, body, cves, headline, sources, summary, tags, title]+}
@@ -68 +93 @@ migrated_from: null
… in releases before 2.680 and recommends upgrading immediately ([Webmin, 2026-11-16](https://webmin.com/security/)). [-The latest release on 2026-12-21 was still 2.680;-]{+Webmin 2.690 includes the fix ([Webmin project, 2026-12-26](https://github.com/webmin/webmin/releases/tag/2.690)), and VulnCheck lists the flaw in its known-exploited database ([VulnCheck, 2026-12-21](https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection)).+} Planck, which built a proof of concept, [-withholds-]{+said+} it [-until-]{+would release it once+} a patched {+Webmin+} release [-is-]{+was+} published ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
@@ -74 +99,5 @@ Webmin through 2.680 has an authentication bypass in miniserv's full PAM convers
**Defender takeaway:** [-switch the option off-]{+upgrade now+} and [-restrict-]{+keep+} access to Webmin [-now rather than waiting-]{+restricted; if the vulnerable settings were on, check the logs+} for [-a release-]{+earlier use+} ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).

{+## Update — 2026-12-31T04:45:21Z+}

{+As of 31 December, VulnCheck lists the login bypass in its known-exploited … (71 words, whole in the current state above) … 2026-11-16](https://webmin.com/security/)). CISA KEV lists neither flaw as of 31 December ([CISA, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}
