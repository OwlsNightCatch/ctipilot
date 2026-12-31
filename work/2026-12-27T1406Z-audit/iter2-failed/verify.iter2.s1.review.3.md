# review entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 4/5, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-156569, Webmin full PAM conversation login: unauthenticated bypass to root, fixed in 2.690 (CVSS 9.3)"
    5  headline: "Webmin 2.690 fixes the login bypass to root with full PAM conversations on; proof of concept announced"
    6  summary: >
    7    VulnCheck reports that in Webmin through 2.680 whitespace in the login name or Host header can turn a failed full-PAM-conversation login into a root session. The option is off by default, Webmin 2.690 of 2026-12-25 carries the fix, and no exploitation is reported as of 2026-12-21; Planck, which built its own proof of concept, said it would publish it once a fixed release is out.
    8  discovered_at: "2026-12-23T04:28:00Z"
    9  updated_at: "2026-12-27T15:08:43Z"
   10  event_date: "2026-12-21"
   11  run_id: 2026-12-23T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, auth-bypass, pre-auth, patch-available]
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
   27      status: [patch-available]
   28      affected: "Webmin through 2.680 with full PAM conversations and PAM-only users enabled"
   29      fixed: "2.690 (2026-12-25)"
   30  sources:
        … 1 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 31-34
   35    - url: "https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/"
   36      publisher: "Webmin"
   37      date: "2026-12-25"
   38      role: primary
        … 3 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 39-50
   51  closed_sources: []
   52  evidence:
        … 1 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 53-54
   55  verification: multi-source
   56  sourcing_note: >
   57    VulnCheck assigned the id and score; the precondition and the non-default status come from the project's commit and security page, the mitigation and hunting hint from Planck's analysis, which withholds its proof of concept.
   58  confidence: high
   59  references: []
   60  deep_dive: false
   61  deep_dive_category: null
   62  org_triage: null
   63  classification:
   64    reliability: A
   65    credibility: 2
   66  watchlist_hit: false
   67  actions:
   68    - "Update every Webmin server to 2.690 and Usermin to 2.590. Where that has to wait, confirm another way to log in, turn off 'Support full PAM conversations?' and limit access to Webmin's port to a VPN or trusted addresses."
   69  updates:
   70    - at: "2026-12-27T15:08:43Z"
   71      run_id: 2026-12-27T1406Z-audit
   72      type: update
   73      change:
   74        kind: fix
   75        line: "Webmin 2.690 of 25 December is the first fixed release. Install it now: Planck announced its proof of concept for when a fix exists."
   76      summary: >
   77        Webmin 2.690 and Usermin 2.590 of 25 December 2026 fix failed PAM logins being accepted as another
   78        user when PAM conversation mode and PAM-only users are both enabled.
   79      fields: [actions, body, cves, headline, sources, summary, tags, title]
   80  migrated_from: null
   81  ---
   82  Webmin through 2.680 has an authentication bypass in miniserv's full PAM conversation login: spaces and extra fields in the username or Host header make a failed login parse as success, giving a root session with OS command execution ([VulnCheck, 2026-12-21](https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection)). The project's fix says it can happen only when PAM conversation logins and PAM-only users are both enabled ([Webmin project, 2026-11-29](https://github.com/webmin/webmin/commit/c65f8296)), and full PAM conversations are not on by default ([Webmin, 2026-11-16](https://webmin.com/security/)). Webmin's security page also lists a remote root via full PAM conversations in releases before 2.680 and recommends upgrading immediately ([Webmin, 2026-11-16](https://webmin.com/security/)). Webmin 2.690 fixes it ([Webmin, 2026-12-25](https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/)); Planck, which built a proof of concept, said it would publish it as soon as a patched release exists ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
   83  
   84  **Exposure:** a Webmin server whose Authentication settings have "Support full PAM conversations?" switched on, with PAM-only users (`pam_conv=1` and `pamany=<user>` in `/etc/webmin/miniserv.conf`), and whose login page an attacker can reach ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
   85  
   86  **Detection:** requests to `/pam_login.cgi` in the miniserv log, then the Webmin Actions Log, new accounts, SSH keys and cron jobs for changes or commands you do not recognise; a normal PAM login uses the same page, so a request is not proof of an attack, and an attacker with root can alter these logs ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
   87  
   88  **Defender takeaway:** install 2.690 ([Webmin, 2026-12-25](https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/)) now, before the announced proof of concept appears, and limit access to Webmin's port to a VPN or trusted addresses ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
   89  
   90  ## Update — 2026-12-27T15:08:43Z
   91  
   92  Webmin 2.690 and Usermin 2.590 of 25 December 2026 fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users are both enabled ([Webmin, 2026-12-25](https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/)). The release note does not name the CVE.
   93  
   94  Planck said it would publish its full proof of concept as soon as a patched release exists ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)). Webmin's security page, read on 27 December 2026, also lists a flaw where a logged-in user who opens a malicious link can have commands run as root ([Webmin, 2026-11-16](https://webmin.com/security/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
… "CVE-2026-156569, Webmin full PAM conversation login: unauthenticated bypass to root,[-no-] fixed [-release-]{+in 2.690+} (CVSS 9.3)"
headline: [-"Webmin:-]{+"Webmin 2.690 fixes the+} login bypass to root with full PAM conversations on; [-switch that option off"-]{+proof of concept announced"+}
@@ -7 +7 @@ summary: >
… into a root session. The option is off by default, {+Webmin 2.690 of 2026-12-25 carries+} the [-upstream fixes are commits after 2.680 with no fixed release,-]{+fix,+} and no exploitation is reported as of 2026-12-21; [-turn the option off and restrict access to Webmin.-]{+Planck, which built its own proof of concept, said it would publish it once a fixed release is out.+}
@@ -9 +9 @@ discovered_at: "2026-12-23T04:28:00Z"
updated_at: [-null-]{+"2026-12-27T15:08:43Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, rce, auth-bypass, pre-auth, [-no-patch]-]{+patch-available]+}
@@ -27 +27 @@ cves:
    status: [-[no-patch, mitigation-only]-]{+[patch-available]+}
@@ -29 +29 @@ cves:
    fixed: [-"no fixed release as of 2026-12-21; upstream commits only"-]{+"2.690 (2026-12-25)"+}
@@ -34,0 +35,4 @@ sources:
  {+- url: "https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/"+}
{+    publisher: "Webmin"+}
{+    date: "2026-12-25"+}
{+    role: primary+}
@@ -64,2 +68,12 @@ actions:
  - [-"On-]{+"Update+} every Webmin [-server, after confirming-]{+server to 2.690 and Usermin to 2.590. Where that has to wait, confirm+} another way to log in, turn off 'Support full PAM conversations?'[-(or, alternatively, PAM-only logins)-] and limit access to Webmin's port to a VPN or trusted [-addresses until you have installed a release above 2.680 that includes the upstream fixes."-]{+addresses."+}
updates:
  [-[]-]{+- at: "2026-12-27T15:08:43Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "Webmin 2.690 of 25 December is the first fixed release. Install it now: Planck announced its proof of concept for when a fix exists."+}
{+    summary: >+}
{+      Webmin 2.690 and Usermin 2.590 of 25 December 2026 fix failed PAM logins being accepted as another+}
{+      user when PAM conversation mode and PAM-only users are both enabled.+}
{+    fields: [actions, body, cves, headline, sources, summary, tags, title]+}
@@ -68 +82 @@ migrated_from: null
… in releases before 2.680 and recommends upgrading immediately ([Webmin, 2026-11-16](https://webmin.com/security/)). [-The latest release on 2026-12-21 was still 2.680;-]{+Webmin 2.690 fixes it ([Webmin, 2026-12-25](https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/));+} Planck, which built a proof of concept, [-withholds-]{+said it would publish+} it [-until-]{+as soon as+} a patched release [-is published-]{+exists+} ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
@@ -74 +88,7 @@ Webmin through 2.680 has an authentication bypass in miniserv's full PAM convers
**Defender takeaway:** [-switch-]{+install 2.690 ([Webmin, 2026-12-25](https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/)) now, before+} the [-option off-]{+announced proof of concept appears,+} and [-restrict-]{+limit+} access to {+Webmin's port to a VPN or trusted addresses ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).+}

{+## Update — 2026-12-27T15:08:43Z+}

Webmin [-now rather than waiting for-]{+2.690 and Usermin 2.590 of 25 December 2026 fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users are both enabled ([Webmin, 2026-12-25](https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/)). The release note does not name the CVE.+}

{+Planck said it would publish its full proof of concept as soon as+} a {+patched+} release {+exists+} ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)). {+Webmin's security page, read on 27 December 2026, also lists a flaw where a logged-in user who opens a malicious link can have commands run as root ([Webmin, 2026-11-16](https://webmin.com/security/)).+}
