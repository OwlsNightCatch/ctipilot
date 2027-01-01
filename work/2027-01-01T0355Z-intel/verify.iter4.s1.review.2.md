# review entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md against e4cd3bd4a124d889596de03000515144923f436e for 2027-01-01T0355Z-intel: current state and every change whole; collapsed: sources 6/7, evidence 1/1, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-156569, Webmin full PAM conversation login: unauthenticated bypass to root (CVSS 9.3)"
    5  headline: "Webmin: root login bypass with full PAM conversations on now listed as exploited; upgrade to 2.691"
    6  summary: >
    7    With full PAM conversations (off by default) plus PAM-only users or sudo logins, whitespace in the login name or Host header can turn a failed Webmin login into root. VulnCheck lists it as exploited; upgrade to 2.691, which fixes newer root flaws too.
    8  discovered_at: "2026-12-23T04:28:00Z"
    9  updated_at: "2027-01-01T04:36:21Z"
   10  event_date: "2026-12-21"
   11  run_id: 2026-12-23T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, rce, auth-bypass, pre-auth, patch-available]
   15  regions: [global]
   16  sectors: [technology, public-sector]
   17  entities: []
   18  techniques: [T1190, T1059.004, T1068, T1189]
   19  affected_products: ["Webmin", "Usermin"]
   20  cves:
   21    - id: CVE-2026-156569
   22      cvss: "9.3"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available]
   28      affected: "Webmin through 2.680 with full PAM conversations and PAM-only users or sudo logins enabled"
   29      fixed: "2.690"
   30    - id: CVE-2026-158983
   31      type: priv-esc
   32      vector: zero-click
   33      auth: post-auth
   34      status: [patch-available]
   35      affected: "Webmin before 2.690 and Usermin before 2.590 with sudo login enabled together with full PAM conversations or local authentication"
   36      fixed: "Webmin 2.690, Usermin 2.590"
   37  sources:
        … 6 sources record(s) unchanged since e4cd3bd4a124d889596de03000515144923f436e, lines 38-61
   62    - url: "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5623"
   63      publisher: "BSI CERT-Bund"
   64      date: "2026-12-30"
   65      role: corroborating
   66  closed_sources: []
   67  evidence:
        … 1 evidence record(s) unchanged since e4cd3bd4a124d889596de03000515144923f436e, lines 68-69
   70  verification: multi-source
   71  sourcing_note: >
   72    VulnCheck assigned the id and score; the precondition and the non-default status come from the project's commit and security page, the mitigation and hunting hint from Planck's analysis, which withholds its proof of concept.
   73  confidence: high
   74  references: []
   75  deep_dive: false
   76  deep_dive_category: null
   77  org_triage: null
   78  classification:
   79    reliability: A
   80    credibility: 2
   81  watchlist_hit: false
   82  actions:
   83    - "Upgrade every Webmin server to 2.691 or later (Usermin 2.591); until then turn off 'Support full PAM conversations?' after confirming another login path, and limit the Webmin port to trusted addresses; those steps do not replace the upgrade."
   84  updates:
   85  … 2026-12-31T04:45:21Z update: VulnCheck now lists the login bypass in its known-exploited database and Webmin 2.690 fixes it; Webmin also lists CVE-2026-158983, a sudo-check bypass.
   95    - at: "2027-01-01T04:36:21Z"
   96      run_id: 2027-01-01T0355Z-intel
   97      type: update
   98      change:
   99        kind: action
  100        line: "Newer Webmin flaws reach root, some through an opened email or a clicked link: upgrade to 2.691 (Usermin 2.591), not 2.690."
  101      summary: >
  102        Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no longer enough. Sudo logins, not
  103        only PAM-only users, also open the login bypass fixed in 2.690.
  104      fields: [actions, affected_products, body, cves, headline, sources, summary, techniques]
  105  migrated_from: null
  106  ---
  107  Webmin through 2.680 has an authentication bypass in miniserv's full PAM conversation login: spaces and extra fields in the username or Host header make a failed login parse as success, giving a root session with OS command execution ([VulnCheck, 2026-12-21](https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection)). The project's fix commit names only PAM conversation logins with PAM-only users ([Webmin project, 2026-11-29](https://github.com/webmin/webmin/commit/c65f8296)). Webmin's security page adds sudo logins and says full PAM conversations are not on by default ([Webmin, 2026-11-16](https://webmin.com/security/)). Webmin's security page also lists a remote root via full PAM conversations in releases before 2.680 and recommends upgrading immediately ([Webmin, 2026-11-16](https://webmin.com/security/)). Webmin 2.690 includes the fix ([Webmin project, 2026-12-26](https://github.com/webmin/webmin/releases/tag/2.690)), and VulnCheck lists the flaw in its known-exploited database ([VulnCheck, 2026-12-21](https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection)). Planck, which built a proof of concept, said it would release it once a patched Webmin release was published ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
  108  
  109  **Exposure:** a Webmin server whose Authentication settings have "Support full PAM conversations?" switched on, with PAM-only users (`pam_conv=1` and `pamany=<user>` in `/etc/webmin/miniserv.conf`), and whose login page an attacker can reach ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)). Sudo logins expose it too ([Webmin, 2026-11-16](https://webmin.com/security/)).
  110  
  111  **Detection:** requests to `/pam_login.cgi` in the miniserv log, then the Webmin Actions Log, new accounts, SSH keys and cron jobs for changes or commands you do not recognise; a normal PAM login uses the same page, so a request is not proof of an attack, and an attacker with root can alter these logs ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
  112  
  113  **Defender takeaway:** upgrade now and keep access to Webmin restricted; if the vulnerable settings were on, check the logs for earlier use ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)).
  114  
  115  ## Update — 2026-12-31T04:45:21Z   … unchanged since e4cd3bd4a124d889596de03000515144923f436e, 62 words, lines 115-118
  119  ## Update — 2027-01-01T04:36:21Z
  120  
  121  Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no longer enough. A malicious HTML email that a Webmin administrator opens in Read User Mail, or a link on another website clicked while logged in, can run commands as root; restricted users holding certain rights can also reach root through help pages, database names or the Nginx module, and any Usermin user with File Manager access can run commands as root through their GnuPG configuration. Besides PAM-only users, sudo logins also open the login bypass fixed in 2.690 ([Webmin, 2026-11-16](https://webmin.com/security/); [BSI CERT-Bund, 2026-12-30](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5623)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain e4cd3bd4a124d889596de03000515144923f436e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-156569, Webmin full PAM conversation login: unauthenticated byp
… full PAM conversations on now listed as exploited; upgrade to [-2.690"-]{+2.691"+}
@@ -7 +7 @@ summary: >
  With full PAM conversations (off by default) [-and-]{+plus+} PAM-only users [-enabled,-]{+or sudo logins,+} whitespace in the login name or Host header can turn a failed Webmin login into [-a root session.-]{+root.+} VulnCheck lists [-the flaw-]{+it+} as [-exploited, and Webmin 2.690-]{+exploited; upgrade to 2.691, which+} fixes [-it.-]{+newer root flaws too.+}
@@ -9 +9 @@ discovered_at: "2026-12-23T04:28:00Z"
updated_at: [-"2026-12-31T04:45:21Z"-]{+"2027-01-01T04:36:21Z"+}
@@ -18,2 +18,2 @@ entities: []
techniques: [T1190, [-T1059.004]-]{+T1059.004, T1068, T1189]+}
affected_products: [-["Webmin"]-]{+["Webmin", "Usermin"]+}
@@ -28 +28 @@ cves:
… "Webmin through 2.680 with full PAM conversations and PAM-only users {+or sudo logins+} enabled"
@@ -61,0 +62,4 @@ sources:
  {+- url: "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5623"+}
{+    publisher: "BSI CERT-Bund"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
@@ -79 +83 @@ actions:
  - "Upgrade every Webmin server to [-2.690-]{+2.691+} or later (Usermin [-2.590);-]{+2.591);+} until then turn off 'Support full PAM conversations?' after confirming … login path, and limit the Webmin port to trusted addresses; [-that step does-]{+those steps do+} not [-cover CVE-2026-158983."-]{+replace the upgrade."+}
@@ -90,0 +95,10 @@ updates:
  {+- at: "2027-01-01T04:36:21Z"+}
{+    run_id: 2027-01-01T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Newer Webmin flaws reach root, some through an opened email or a clicked link: upgrade to 2.691 (Usermin 2.591), not 2.690."+}
{+    summary: >+}
{+      Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no longer enough. Sudo logins, not+}
{+      only PAM-only users, also open the login bypass fixed in 2.690.+}
{+    fields: [actions, affected_products, body, cves, headline, sources, summary, techniques]+}
@@ -93 +107 @@ migrated_from: null
… session with OS command execution ([VulnCheck, 2026-12-21](https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection)). The project's fix [-says it can happen-]{+commit names+} only[-when-] PAM conversation logins [-and-]{+with+} PAM-only users[-are both enabled-] ([Webmin project, [-2026-11-29](https://github.com/webmin/webmin/commit/c65f8296)),-]{+2026-11-29](https://github.com/webmin/webmin/commit/c65f8296)). Webmin's security page adds sudo logins+} and {+says+} full PAM conversations are not on by default ([Webmin, 2026-11-16](https://webmin.com/security/)). …
@@ -95 +109 @@ Webmin through 2.680 has an authentication bypass in miniserv's full PAM convers
… page an attacker can reach ([Planck Defense and Aerospace, 2026-12-21](https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md)). {+Sudo logins expose it too ([Webmin, 2026-11-16](https://webmin.com/security/)).+}
@@ -103,0 +118,4 @@ As of 31 December, VulnCheck lists the login bypass in its known-exploited datab

{+## Update — 2027-01-01T04:36:21Z+}

{+Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no … (95 words, whole in the current state above) … open the login bypass fixed in 2.690 ([Webmin, 2026-11-16](https://webmin.com/security/); [BSI CERT-Bund, 2026-12-30](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5623)).+}
