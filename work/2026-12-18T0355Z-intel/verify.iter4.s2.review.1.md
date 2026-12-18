# review entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 5/7, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Zimbra OnlyOffice document service: CVE-2026-93643 and CVE-2026-93646 run commands as zimbra from a document token, no complete fix for the first (CVSS 9.8)"
    5  headline: "Zimbra OnlyOffice flaws reach command execution; Rapid7 lists no complete fix for CVE-2026-93643 in ZCS 10.1.23"
    6  summary: >
    7    Rapid7's Zimbra tracker lists two 9.8-rated (CVSS 3.1) OnlyOffice document-service flaws in Zimbra Collaboration Suite that run commands as the zimbra user from an editor token an anonymous visitor can obtain through a public Briefcase document: CVE-2026-93646, fixed in ZCS 10.1.21, and CVE-2026-93643, for which Rapid7 states, as of 2026-12-17, no complete confirmed fix through 10.1.23. Rapid7's post of 2026-12-17 adds three escalations from zimbra to root command execution and a fourth that reads and writes root-owned files, three of the four with no public fix as of 10.1.23. Both need Document Editing and the public /zdocument proxy enabled.
    8  discovered_at: "2026-12-04T04:30:51Z"
    9  updated_at: "2026-12-18T04:37:55Z"
   10  event_date: "2026-12-02"
   11  run_id: 2026-12-04T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, priv-esc, pre-auth, poc-public, no-patch]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:zimbra-collaboration"]
   18  techniques: [T1190, T1574.006, T1068, T1548.003]
   19  affected_products: ["Zimbra Collaboration Suite"]
   20  cves:
   21    - id: CVE-2026-93643
   22      cvss: "9.8"
   23      epss: null
   24      type: path-traversal
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, no-patch]
   28      affected: "ZCS 10.1.16 through 10.1.23; the demonstrated loader route on 10.1.21 through 10.1.23 requires writable converter files, which extended permission repair can restore"
   29      fixed: "No complete confirmed fix as of 2026-12-17 (Rapid7); the CVE record, updated 2026-12-10, lists 10.1.16 through 10.1.21 as affected and Zimbra's release notes list an unnumbered OnlyOffice fix"
   30    - id: CVE-2026-93646
   31      cvss: "9.8"
   32      epss: null
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [poc-public, patch-available]
   37      affected: "ZCS 10.1.16 through 10.1.20 when OnlyOffice/Document Editing is enabled; exact introduced release unknown"
   38      fixed: "ZCS 10.1.21 for the public /zdocument route"
   39    - id: CVE-2026-50057
   40      cvss: "7.8"
   41      epss: null
   42      type: lpe
   43      vector: local
   44      auth: post-auth
   45      status: [poc-public, no-patch]
   46      affected: "ZCS as tested by Rapid7 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23; in multi-server deployments the host running the MTA"
   47      fixed: "No public fix as of 10.1.23 (Rapid7)"
   48    - id: CVE-2026-50056
   49      cvss: "7.8"
   50      epss: null
   51      type: lpe
   52      vector: local
   53      auth: post-auth
   54      status: [poc-public, no-patch]
   55      affected: "ZCS as tested by Rapid7 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23"
   56      fixed: "No public fix as of 10.1.23 (Rapid7)"
   57    - id: CVE-2026-93645
   58      cvss: "7.8"
   59      epss: null
   60      type: lpe
   61      vector: local
   62      auth: post-auth
   63      status: [poc-public, no-patch]
   64      affected: "ZCS 10.1.0 through 10.1.23; Rapid7 confirmed it on 10.1.16, 10.1.21, 10.1.22 and 10.1.23"
   65      fixed: "No public fix as of 10.1.23 (Rapid7)"
   66    - id: CVE-2026-93640
   67      cvss: "7.8"
   68      epss: null
   69      type: lpe
   70      vector: local
   71      auth: post-auth
   72      status: [poc-public]
   73      affected: "ZCS as tested by Rapid7 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23, with the optional DNS-cache package"
   74      fixed: "Incomplete fix in 10.1.23 (Rapid7); Zimbra's 10.1.23 release notes list a sudo restriction for the zmunbound utility"
   75  sources:
        … 4 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 76-91
   92    - url: "https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4"
   93      publisher: "Rapid7 (Zimbra privilege escalation and email to root, part 4)"
   94      date: "2026-12-17"
   95      role: primary
        … 1 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 96-99
  100    - url: "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23"
  101      publisher: "Zimbra (ZCS 10.1.23 release notes)"
  102      date: "2026-12-17"
  103      role: corroborating
  104  closed_sources: []
  105  evidence: []
  106  verification: single-source
  107  sourcing_note: >
  108    Rapid7, the discoverer and the CNA that assigned both ids and scores, is the source of the flaws, the affected ranges and the finding that the fix is incomplete; Zimbra's ZCS 10.1.21 release notes list OnlyOffice fixes without CVE ids, and the CVE record, updated 2026-12-10, lists 10.1.16 through 10.1.21 as affected, while Rapid7 lists 10.1.16 through 10.1.23 and no complete confirmed fix for CVE-2026-93643. The write-ups read describe no in-the-wild exploitation.
  109  confidence: medium
  110  references:
  111    - 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  112    - 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  113  deep_dive: false
  114  deep_dive_category: null
  115  org_triage: null
  116  classification:
  117    reliability: B
  118    credibility: 2
  119  watchlist_hit: false
  120  actions:
  121    - "On every self-hosted Zimbra Collaboration Suite with OnlyOffice Document Editing enabled, install ZCS 10.1.21 or later and make the OnlyOffice program tree non-writable by the zimbra user, checking it again after any extended permission repair, because Rapid7 lists no complete fix for CVE-2026-93643 in 10.1.23."
  122  updates:
  123    - at: "2026-12-18T04:37:55Z"
  124      run_id: 2026-12-18T0355Z-intel
  125      type: update
  126      summary: >
  127        Rapid7 reports that the CVE-2026-93643 converter-write route still worked on ZCS 10.1.23, so
  128        affected ZCS now runs through 10.1.23 with no complete fix, and its fourth post of 2026-12-17 adds
  129        four local flaws, three escalating from the zimbra account to root command execution and one reading
  130        and writing root-owned files (CVE-2026-50057, CVE-2026-50056, CVE-2026-93645, CVE-2026-93640), three
  131        with no public fix as of 10.1.23.
  132      fields: [actions, body, cves, headline, sources, sourcing_note, summary, tags, techniques]
  133  migrated_from: null
  134  ---
  135  
  136  Rapid7's Zimbra vulnerability tracker carries the technical write-ups and proofs of concept for Jonah Burgess's April and August 2026 findings ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker)); its commit history shows them published on 2026-12-02 ([Rapid7 tracker commits, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main)), while the CVE record for CVE-2026-93643 dates from 2026-09-25 ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)). Two 9.8-rated flaws sit in the OnlyOffice document service that Zimbra exposes through its public /zdocument proxy: CVE-2026-93643, scored CVSS 3.1 9.8 with Rapid7 as CNA ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)), and CVE-2026-93646, also 9.8 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md)). A mailbox user obtains an editor token from a document in their own Briefcase, and an anonymous visitor can obtain a guest editor token from an existing public Briefcase document using its public locator or the exact owner mailbox and a discoverable item ID ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)).
  137  
  138  CVE-2026-93646 is an authorization bypass: either token is accepted by the docbuilder route, whose attacker-supplied script can plant a library beside the document converter and run a command as the zimbra user, not root ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md)). It affects ZCS 10.1.16 through 10.1.20 with Document Editing and the public /zdocument proxy enabled, and Rapid7 lists it fixed in 10.1.21 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md)).
  139  
  140  CVE-2026-93643 is a path traversal and arbitrary file write in the downloadas handler: the save form lets an attacker write the request body outside document storage, and a later ordinary conversion loads the planted library and runs commands as zimbra; it needs Document Editing and the public /zdocument proxy enabled ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)). Zimbra's ZCS 10.1.21 release notes of 24 September 2026 list an OnlyOffice fix for unauthorized file writes and remote code execution ([Zimbra, 2026-09-24](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21)), and the CVE record, updated 2026-12-10, lists 10.1.16 through 10.1.21 as affected, while Rapid7 lists 10.1.16 through 10.1.23 as affected and, as of 2026-12-17, no complete confirmed fix: 10.1.21 normally makes the converter directory non-writable for zimbra, extended permission repair restores write access ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)), and Rapid7 says the writable converter was also exploitable after its upgrades to 10.1.22 and 10.1.23 ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)).
  141  
  142  **Exposure:** self-hosted ZCS with Document Editing and the public /zdocument proxy enabled: 10.1.16 through 10.1.20 for CVE-2026-93646 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md)) and 10.1.16 through 10.1.23 for CVE-2026-93643 ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)).
  143  
  144  **Detection:** Rapid7's OnlyOffice investigation guide gives a URL- and JSON-aware access-log hunt and the converter-library, process and cache evidence ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md)). The planted file is a previously absent libpthread.so.0 beside the x2t converter, written through a POST to the downloadas route with a traversal path in its JSON command or a POST to the docbuilder route with an editor token ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md)) ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)). Rapid7's command PoCs remove the planted library afterwards, so an absent file proves nothing, while the generated conversion cache remains until OnlyOffice's normal expiry ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)).
  145  
  146  **Defender takeaway:** install ZCS 10.1.21 or later, which fixes CVE-2026-93646, and treat CVE-2026-93643 as open: make the OnlyOffice program tree non-writable by the zimbra user and check it again after any extended permission repair. Below 10.1.21, where an upgrade must wait, Rapid7 advises blocking /zdocument/<server-id>/docbuilder before the catch-all proxy, notes that the editor tokens have no expiry claim, and, if Document Editing is disabled, asks operators to verify that previously issued editor tokens can no longer reach the document-service handlers ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md)).
  147  
  148  ## Update — 2026-12-18T04:37:55Z
  149  
  150  Rapid7's fourth post of 2026-12-17 says the writable converter was also exploitable after its upgrades to ZCS 10.1.22 and 10.1.23 ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)). It adds four local flaws, each rated CVSS 3.1 7.8 by Rapid7, three of which escalate from the zimbra account to root command execution and one of which reads and writes root-owned files: unrestricted Postfix administration commands that zimbra may run as root (CVE-2026-50057), JVM argument injection in the mailbox launcher (CVE-2026-50056), shell injection in statistics-log rotation (CVE-2026-93645) and root file access through the DNS-cache wrapper (CVE-2026-93640) ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)). Rapid7 marks the first three "No public fix as of 10.1.23" and the fourth "Incomplete fix in 10.1.23": ZCS 10.1.23 blocks the -c option, but root still loads the Unbound configuration file, which zimbra could replace on an upgraded server ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)). Zimbra's own ZCS 10.1.23 release notes list a fix for a local privilege escalation by restricting sudo permissions for the zmunbound utility ([Zimbra, 2026-12-17](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23)), which Rapid7 finds incomplete.
  151  
  152  The post pairs either document-service flaw with an applicable local escalation to reach root, and says the public-document route reaches root without a victim browser when the selected local flaw affects the converter host; the Postfix route needs the host running the MTA and the Unbound route the optional DNS-cache package ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)). Fixing one flaw in a demonstrated combination breaks that combination, while other routes to root remain wherever an attacker can reach an unpatched RCE and an applicable local escalation ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)). A restricted sudo rule for the statistics monitor blocked the tested log-path attacks on 10.1.22, and removing the other sudo grants can disrupt service administration ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)).
  153  
  154  For detection, Rapid7 says to preserve sudo logs, including /var/log/auth.log and its rotations on Ubuntu, together with available process and file evidence ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)). Its proofs of concept can remove payload files and restore configuration, so check historical logs for activity no longer evident on disk ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Zimbra OnlyOffice document service: CVE-2026-93643 and CVE-2026-93646 ru
… execution; Rapid7 lists no complete fix for CVE-2026-93643 in ZCS [-10.1.22"-]{+10.1.23"+}
@@ -7 +7 @@ summary: >
  Rapid7's Zimbra [-tracker, whose write-ups and proofs of concept were published on 2026-12-02,-]{+tracker+} lists two 9.8-rated (CVSS 3.1) OnlyOffice document-service flaws in Zimbra … ZCS 10.1.21, and CVE-2026-93643, for which Rapid7 states, as of [-2026-12-04,-]{+2026-12-17,+} no complete confirmed fix [-in 10.1.22 although the CVE record names 10.1.21 as-]{+through 10.1.23. Rapid7's post of 2026-12-17 adds three escalations from zimbra to root command execution and a fourth that reads and writes root-owned files, three of+} the {+four with no public+} fix [-and Zimbra's release notes list an unnumbered OnlyOffice fix.-]{+as of 10.1.23.+} Both need[-OnlyOffice-] Document Editing and the public /zdocument proxy enabled.
@@ -9 +9 @@ discovered_at: "2026-12-04T04:30:51Z"
updated_at: [-null-]{+"2026-12-18T04:37:55Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, rce, {+priv-esc,+} pre-auth, poc-public, no-patch]
@@ -18 +18 @@ entities: ["product:zimbra-collaboration"]
techniques: [T1190, [-T1574.006]-]{+T1574.006, T1068, T1548.003]+}
@@ -28,2 +28,2 @@ cves:
    affected: "ZCS 10.1.16 through [-10.1.22;-]{+10.1.23;+} the demonstrated loader route on 10.1.21 [-and 10.1.22-]{+through 10.1.23+} requires writable converter files, which extended permission repair can restore"
    fixed: "No complete confirmed fix as of [-2026-12-04 (Rapid7 tracker);-]{+2026-12-17 (Rapid7);+} the CVE [-record names-]{+record, updated 2026-12-10, lists 10.1.16 through+} 10.1.21 {+as affected+} and Zimbra's release notes list an unnumbered OnlyOffice fix"
@@ -38,0 +39,36 @@ cves:
  {+- id: CVE-2026-50057+}
{+    cvss: "7.8"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [poc-public, no-patch]+}
{+    affected: "ZCS as tested by Rapid7 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23; in multi-server deployments the host running the MTA"+}
{+    fixed: "No public fix as of 10.1.23 (Rapid7)"+}
{+  - id: CVE-2026-50056+}
{+    cvss: "7.8"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [poc-public, no-patch]+}
{+    affected: "ZCS as tested by Rapid7 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23"+}
{+    fixed: "No public fix as of 10.1.23 (Rapid7)"+}
{+  - id: CVE-2026-93645+}
{+    cvss: "7.8"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [poc-public, no-patch]+}
{+    affected: "ZCS 10.1.0 through 10.1.23; Rapid7 confirmed it on 10.1.16, 10.1.21, 10.1.22 and 10.1.23"+}
{+    fixed: "No public fix as of 10.1.23 (Rapid7)"+}
{+  - id: CVE-2026-93640+}
{+    cvss: "7.8"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [poc-public]+}
{+    affected: "ZCS as tested by Rapid7 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23, with the optional DNS-cache package"+}
{+    fixed: "Incomplete fix in 10.1.23 (Rapid7); Zimbra's 10.1.23 release notes list a sudo restriction for the zmunbound utility"+}
@@ -55,0 +92,4 @@ sources:
  {+- url: "https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4"+}
{+    publisher: "Rapid7 (Zimbra privilege escalation and email to root, part 4)"+}
{+    date: "2026-12-17"+}
{+    role: primary+}
@@ -59,0 +100,4 @@ sources:
  {+- url: "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23"+}
{+    publisher: "Zimbra (ZCS 10.1.23 release notes)"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
@@ -64 +108 @@ sourcing_note: >
… notes list OnlyOffice fixes without CVE ids, and the CVE [-record names-]{+record, updated 2026-12-10, lists 10.1.16 through+} 10.1.21 as [-fixed, which Rapid7's tracker does not confirm as-]{+affected, while Rapid7 lists 10.1.16 through 10.1.23 and no+} complete {+confirmed fix+} for CVE-2026-93643. The write-ups read describe no in-the-wild exploitation.
@@ -77,2 +121,12 @@ actions:
… repair, because Rapid7 lists no complete fix for CVE-2026-93643 in [-10.1.22."-]{+10.1.23."+}
updates:
  [-[]-]{+- at: "2026-12-18T04:37:55Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Rapid7 reports that the CVE-2026-93643 converter-write route still worked on ZCS 10.1.23, so+}
{+      affected ZCS now runs through 10.1.23 with no complete fix, and its fourth post of 2026-12-17 adds+}
{+      four local flaws, three escalating from the zimbra account to root command execution and one reading+}
{+      and writing root-owned files (CVE-2026-50057, CVE-2026-50056, CVE-2026-93645, CVE-2026-93640), three+}
{+      with no public fix as of 10.1.23.+}
{+    fields: [actions, body, cves, headline, sources, sourcing_note, summary, tags, techniques]+}
@@ -86 +140 @@ CVE-2026-93646 is an authorization bypass: either token is accepted by the docbu
… writes and remote code execution ([Zimbra, 2026-09-24](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21)), and the CVE [-record identifies-]{+record, updated 2026-12-10, lists 10.1.16 through+} 10.1.21 as [-fixed, but-]{+affected, while+} Rapid7 lists 10.1.16 through [-10.1.22-]{+10.1.23+} as affected and, as of [-2026-12-04,-]{+2026-12-17,+} no complete confirmed fix: 10.1.21 normally makes the converter directory non-writable for zimbra, extended permission repair restores write [-access,-]{+access ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)),+} and [-Rapid7's two public-document-to-root chain exploits, whose root step is a separate local vulnerability,-]{+Rapid7 says the writable converter was+} also [-succeeded on a vendor-upgraded-]{+exploitable after its upgrades to+} 10.1.22 [-installation whose converter directory remained writable ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)).-]{+and 10.1.23 ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)).+}
@@ -88 +142 @@ CVE-2026-93643 is a path traversal and arbitrary file write in the downloadas ha
… through 10.1.20 for CVE-2026-93646 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md)) and 10.1.16 through [-10.1.22-]{+10.1.23+} for CVE-2026-93643 ([Rapid7 tracker, 2026-09-25](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)).
@@ -92,0 +147,8 @@ CVE-2026-93643 is a path traversal and arbitrary file write in the downloadas ha

{+## Update — 2026-12-18T04:37:55Z+}

{+Rapid7's fourth post of 2026-12-17 says the writable converter was also exploitable … (161 words, whole in the current state above) … sudo permissions for the zmunbound utility ([Zimbra, 2026-12-17](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23)), which Rapid7 finds incomplete.+}

{+The post pairs either document-service flaw with an applicable local escalation to … (111 words, whole in the current state above) … and removing the other sudo grants can disrupt service administration ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)).+}

{+For detection, Rapid7 says to preserve sudo logs, including /var/log/auth.log and its … (48 words, whole in the current state above) … check historical logs for activity no longer evident on disk ([Rapid7, 2026-12-17](https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4)).+}
