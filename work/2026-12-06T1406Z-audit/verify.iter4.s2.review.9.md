# review entries/2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 5/6, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Cacti Core 1.2.31 (4HTTP2ROOT): an anonymous guest session reaches a stored SQL injection and command execution as the web or poller account in four requests, exploited in the wild per watchTowr, public proof of concept, no CVE id; Cacti has merged branch fixes ahead of 1.2.32, and a GitHub advisory describes the same flaw for any logged-in Normal User"
    5  headline: "Cacti 1.2.31 4HTTP2ROOT exploited per watchTowr: apply the 1.2.31 branch fix, disable guest, restrict the UI"
    6  summary: >
    7    A researcher published a proof of concept on 2026-11-26 that takes Cacti Core 1.2.31 from an anonymous guest session to command execution as the web or poller account in four requests; the chain needs the guest account enabled, which Cacti's documentation says is off by default, and no CVE id exists. watchTowr reports exploitation in the wild, captured on 2026-11-27, and Previdian counted 1,841 attempts from 111 addresses by 2026-11-30, none confirmed successful. Cacti confirmed on 2026-11-28 that a fix is merged into the 1.2.31 maintenance branch, with the official fix expected in 1.2.32, and its GitHub advisory describes the same unvalidated setting reaching the query for any logged-in user with the default Normal User permissions. Cacti stores SNMP strings and device logins, so a compromised server is a pivot into the monitored network.
    8  discovered_at: "2026-11-28T04:55:00Z"
    9  updated_at: "2026-12-06T15:01:01Z"
   10  event_date: "2026-11-26"
   11  run_id: 2026-11-28T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, sqli, pre-auth, zero-day, poc-public, actively-exploited, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:cacti", "tool:4http2root"]
   18  techniques: [T1190, T1059]
   19  affected_products: ["Cacti"]
   20  cves: []
   21  sources:
   22    - url: "https://github.com/ekomsSavior/Sad-Girls-0day-Club/tree/main/4http2shell"
   23      publisher: "ek0ms savi0r (Church of Malware)"
   24      date: "2026-11-26"
   25      role: primary
   26    - url: "https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/"
   27      publisher: "watchTowr"
   28      date: "2026-11-26"
   29      role: corroborating
   30    - url: "https://ravenai.sh/blog/four-requests-to-shell-cacti"
   31      publisher: "RavenAI"
   32      date: "2026-11-26"
   33      role: corroborating
   34    - url: "https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html"
   35      publisher: "The Hacker News"
   36      date: "2026-11-27"
   37      role: corroborating
   38    - url: "https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/"
   39      publisher: "BleepingComputer"
   40      date: "2026-11-27"
   41      role: corroborating
   42    - url: "https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/"
   43      publisher: "Previdian Research"
   44      date: "2026-11-26"
   45      role: corroborating
   46    - url: "https://previdian.com/VULN-2026-0010"
   47      publisher: "Previdian (VULN-2026-0010)"
   48      date: "2026-11-26"
   49      role: corroborating
   50    - url: "https://github.com/Cacti/documentation/blob/develop/User-Management.md"
   51      publisher: "Cacti documentation (User Management, as read)"
   52      date: "2026-11-28"
   53      role: corroborating
   54    - url: "https://github.com/Cacti/cacti/releases"
   55      publisher: "Cacti releases (as read)"
   56      date: "2026-11-28"
   57      role: corroborating
   58    - url: "https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53"
   59      publisher: "Cacti (GitHub security advisory GHSA-5x85-g4vc-gq53)"
   60      date: "2026-11-29"
   61      role: corroborating
   62  closed_sources: []
   63  evidence:
        … 5 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 64-78
   79    - quote: "The initial 22 attempts used time-based SQL injection payloads. Subsequent requests attempted to manipulate Cacti's configuration in ways consistent with attempts to obtain command execution."
   80      publisher: "Previdian Research"
   81      source_url: "https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/"
   82  verification: multi-source
   83  sourcing_note: >-
   84    The technical claims rest on one researcher's lab test of 1.2.31, restated by watchTowr and the
   85    press, and exploitation on watchTowr's Attacker Eye capture and on Previdian's honeypot counts,
   86    which grew between reads (216 attempts from 21 addresses on its tracker's counters as read on 2026-11-28, 1,841 from 111 for 27 to
   87    30 November in the blog revised on 2026-12-01). Cacti confirmed the fix and published an advisory
   88    for the authenticated variant, no cited source names a CVE id, and Previdian labels its 9.8 score
   89    AI-generated.
   90  confidence: medium
   91  references: []
   92  deep_dive: false
   93  deep_dive_category: null
   94  org_triage: null
   95  classification:
   96    reliability: B
   97    credibility: 2
   98  watchlist_hit: false
   99  actions:
  100    - "Apply Cacti's 1.2.31 maintenance-branch fix (pull request 9013) to every Cacti 1.2.31 server, or disable the guest account and restrict the web interface to trusted networks until it is in, and check each server's poller entries for unexpected commands, since watchTowr reports exploitation and the authenticated variant needs only a default Normal User login."
  101  updates:
  102  … 2026-11-29T14:42:02Z update: watchTowr reports 4HTTP2ROOT exploited in the wild from 2026-11-27; Cacti has merged the fix into the 1.2.31 maintenance branch ahead of 1.2.32, and its GitHub advisory covers an authenticated variant open to any user with default Normal User permissions, so disabling the guest account no longer closes the exposure.
  111    - at: "2026-12-06T15:01:01Z"
  112      run_id: 2026-12-06T1406Z-audit
  113      type: update
  114      summary: >
  115        Previdian's write-up, revised on 2026-12-01, counts 1,841 exploitation attempts from 111 addresses
  116        between 27 and 30 November, moving from SQL-injection probes to configuration changes consistent
  117        with seeking command execution, with no success confirmed; 1.2.32 was not yet released, so the
  118        1.2.31 maintenance patch remains the fix.
  119      fields: [body, evidence, sourcing_note, summary]
  120  migrated_from: null
  121  ---
  122  
  123  A researcher using the handle ek0ms savi0r published a write-up and proof of concept on 2026-11-26 for unauthenticated command execution on Cacti Core 1.2.31 in four HTTP requests that start from an anonymous guest session, a chain its repository calls 4HTTP2SHELL ([ek0ms savi0r, 2026-11-26](https://github.com/ekomsSavior/Sad-Girls-0day-Club/tree/main/4http2shell)) and watchTowr named 4HTTP2ROOT ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)). No release carries a fix: the project's releases page lists 1.2.31 as its newest release on 2026-11-28 ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/); [watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/); [Cacti releases, 2026-11-28](https://github.com/Cacti/cacti/releases)).
  124  
  125  As RavenAI and The Hacker News describe the chain, the guest profile page stores a non-numeric graph page size; a graph-preview request concatenates it into a query that accepts a second statement, which rewrites a poller entry's command; and a realtime-graph request runs that command inside the web request as the web server and poller account, often a low-privileged web user according to watchTowr ([RavenAI, 2026-11-26](https://ravenai.sh/blog/four-requests-to-shell-cacti); [The Hacker News, 2026-11-27](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html); [watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)). The guest account must be enabled for the chain to work, and Cacti's documentation says guest access is disabled by default ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/); [Cacti documentation, 2026-11-28](https://github.com/Cacti/documentation/blob/develop/User-Management.md)). Cacti stores SNMP strings and device logins, so a compromised server is a foothold into the monitored network ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)).
  126  
  127  watchTowr reports that 4HTTP2ROOT is being exploited in the wild, captured through its Attacker Eye platform on 2026-11-27 ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)); Previdian's honeypots recorded 1,841 attempts from 111 addresses between 27 and 30 November, SQL-injection probes first and then configuration changes consistent with seeking command execution, none confirmed successful ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/); [Previdian tracker, 2026-11-26](https://previdian.com/VULN-2026-0010)). Cacti developer Sean Mancini confirmed to BleepingComputer that the fix is merged into the 1.2.31 maintenance branch ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/)); The Hacker News lists the commits for the 1.2.31 maintenance branch (pull request 9013), the 1.2.x branch and develop, with the official fix expected in 1.2.32 ([The Hacker News, 2026-11-27](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html)). Cacti's GitHub advisory describes the same flaw for any logged-in user with the default Normal User realms, ending in full administrator ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53)).
  128  
  129  **Exposure:** Cacti Core 1.2.31 with the Guest user enabled and set as the anonymous user, reachable by an attacker; with the guest account off, any account holding the default Normal User permissions reaches the same flaw ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53)).
  130  
  131  **Detection:** in web access logs, one client requesting the guest profile page, a profile update, a graph preview and a realtime graph in sequence; in the application log, a PHP warning about a non-numeric value in a graph display setting; in the Cacti database, a poller entry whose command is anything other than a normal poller command; on the host, new files written by the poller or web account, a shell or marker file among them ([RavenAI, 2026-11-26](https://ravenai.sh/blog/four-requests-to-shell-cacti); [watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)). Treat stored SNMP strings and device logins as exposed on a hit.
  132  
  133  **Triage:** each request alone is ordinary guest behavior, so the stronger pivots are the non-numeric display-setting warning and a changed poller entry followed by a realtime-graph request ([RavenAI, 2026-11-26](https://ravenai.sh/blog/four-requests-to-shell-cacti)).
  134  
  135  **Defender takeaway:** apply the 1.2.31 maintenance-branch fix out of cycle, since exploitation is reported and 1.2.32 is not out; until then disable the guest account, restrict the web interface to trusted internal networks and review poller entries for unexpected commands ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/); [The Hacker News, 2026-11-27](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html)). A disabled guest account does not remove the authenticated variant, so treat every Normal User login as a path to administrator until the fix is in.
  136  
  137  ## Update — 2026-11-29T14:42:02Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 141 words, lines 137-140
  141  ## Update — 2026-12-06T15:01:01Z
  142  
  143  Previdian revised its write-up on 2026-12-01 with larger figures: its honeypots recorded 1,841 exploitation attempts from 111 distinct source addresses between 27 and 30 November ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/)). The first 22 attempts used time-based SQL-injection payloads, and later requests tried to change Cacti's configuration in ways consistent with seeking command execution; Previdian says successful command execution has not been confirmed from these observations ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/)). It also notes that 1.2.32, the release Cacti names as fixed, was not yet available from the official release repository as of 2026-12-01, so the 1.2.31 maintenance patch remains the fix to apply ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -7 +7 @@ summary: >
  A researcher published a proof of concept on 2026-11-26 that takes Cacti Core 1.2.31 from an anonymous guest session to command execution as the web or poller account in four requests; the chain needs the guest account enabled, which Cacti's documentation says is off by default, and no CVE id exists. watchTowr reports exploitation in the wild, captured on [-2026-11-27.-]{+2026-11-27, and Previdian counted 1,841 attempts from 111 addresses by 2026-11-30, none confirmed successful.+} Cacti confirmed on 2026-11-28 that a fix is merged into the 1.2.31 maintenance branch, with the official fix expected in 1.2.32, and its GitHub advisory describes the same unvalidated setting reaching the query for any logged-in user with the default Normal User permissions. Cacti stores SNMP strings and device logins, so a compromised server is a pivot into the monitored network.
@@ -9 +9 @@ discovered_at: "2026-11-28T04:55:00Z"
updated_at: [-"2026-11-29T14:42:02Z"-]{+"2026-12-06T15:01:01Z"+}
@@ -79 +79 @@ evidence:
  - quote: "The [-requests contained-]{+initial 22 attempts used+} time-based SQL injection [-payloads designed-]{+payloads. Subsequent requests attempted to manipulate Cacti's configuration in ways consistent with attempts+} to [-test whether the newly disclosed vulnerability was exploitable. Successful remote-]{+obtain+} command [-execution has not been confirmed."-]{+execution."+}
@@ -83,2 +83,7 @@ verification: multi-source
sourcing_note: [->-]{+>-+}
  The technical claims rest on one researcher's lab test of 1.2.31, restated by [-watchTowr, RavenAI, The Hacker News-]{+watchTowr and the+}
{+  press,+} and[-BleepingComputer. The-] exploitation [-statement is-]{+on+} watchTowr's[-alone, from its-] Attacker Eye [-capture, with no victim or volume given.-]{+capture and on Previdian's honeypot counts,+}
{+  which grew between reads (216 attempts from 21 addresses on its tracker's counters as read on 2026-11-28, 1,841 from 111 for 27 to+}
{+  30 November in the blog revised on 2026-12-01).+} Cacti confirmed the fix[-to BleepingComputer-] and published [-a GitHub-]{+an+} advisory
  for the authenticated [-variant;-]{+variant,+} no cited source names a CVE [-id. Previdian's two pages disagree on its honeypot counts (22 attempts from one address in its blog, 216 attempts from 21 addresses on its tracker page read on 2026-11-28 at about 04:35 UTC),-]{+id,+} and [-its counts keep changing. Previdian's tracker states a CVSS of 9.8 that it-]{+Previdian+} labels[-AI-generated, while-] its [-blog says no official-]{+9.8+} score
  [-is available.-]{+AI-generated.+}
@@ -105,0 +111,9 @@ updates:
  {+- at: "2026-12-06T15:01:01Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Previdian's write-up, revised on 2026-12-01, counts 1,841 exploitation attempts from 111 addresses+}
{+      between 27 and 30 November, moving from SQL-injection probes to configuration changes consistent+}
{+      with seeking command execution, with no success confirmed; 1.2.32 was not yet released, so the+}
{+      1.2.31 maintenance patch remains the fix.+}
{+    fields: [body, evidence, sourcing_note, summary]+}
@@ -113 +127 @@ As RavenAI and The Hacker News describe the chain, the guest profile page stores
watchTowr reports that 4HTTP2ROOT is being exploited in the wild, captured through its Attacker Eye platform on 2026-11-27 ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)); Previdian's honeypots recorded [-SQL-injection-]{+1,841+} attempts from [-2026-11-27 that it says do not show the target was vulnerable or that an attempt succeeded-]{+111 addresses between 27 and 30 November, SQL-injection probes first and then configuration changes consistent with seeking command execution, none confirmed successful+} ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/); [Previdian tracker, 2026-11-26](https://previdian.com/VULN-2026-0010)). Cacti developer Sean Mancini confirmed to BleepingComputer that the fix is merged into the 1.2.31 maintenance branch ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/)); The Hacker News lists the commits for the 1.2.31 maintenance branch (pull request 9013), the 1.2.x branch and develop, with the official fix expected in 1.2.32 ([The Hacker News, 2026-11-27](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html)). Cacti's GitHub advisory describes the same flaw for any logged-in user with the default Normal User realms, ending in full administrator ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53)).
@@ -115 +129 @@ watchTowr reports that 4HTTP2ROOT is being exploited in the wild, captured throu
**Exposure:** Cacti Core 1.2.31 with the Guest user enabled and set as the anonymous user, reachable [-from wherever-]{+by+} an [-attacker can load the web interface;-]{+attacker;+} with the guest account off, any account holding the default Normal User permissions reaches the same flaw ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53)).
@@ -125,0 +140,4 @@ watchTowr now reports that 4HTTP2ROOT is being exploited in the wild and lists a

{+## Update — 2026-12-06T15:01:01Z+}

{+Previdian revised its write-up on 2026-12-01 with larger figures: its honeypots recorded 1,841 exploitation attempts from 111 distinct source addresses between 27 and 30 November ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/)). The first 22 attempts used time-based SQL-injection payloads, and later requests tried to change Cacti's configuration in ways consistent with seeking command execution; Previdian says successful command execution has not been confirmed from these observations ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/)). It also notes that 1.2.32, the release Cacti names as fixed, was not yet available from the official release repository as of 2026-12-01, so the 1.2.31 maintenance patch remains the fix to apply ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/)).+}
