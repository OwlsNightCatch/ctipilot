# review entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 2/2, evidence 1/2, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Mitel MISA-2026-0015: MiCollab and MiVB SVI vulnerabilities, 15 CVEs of which eight are confirmed exploited (CVSS 3.1 up to 10.0)"
    5  headline: "Mitel MiCollab and MiVB SVI: 15 CVEs, eight confirmed exploited, fixed in MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06"
    6  summary: >
    7    Mitel's advisory MISA-2026-0015, revised to 3.0 on 2026-12-17, lists 15 CVEs in MiCollab 10.3 (10.3.0.18) and earlier, one of which also affects MiVB SVI R2.1.0.9-5 and earlier, and says Mitel has confirmed active exploitation of eight of them, among them the unauthenticated conferencing command injection CVE-2026-146888. Fixes are MiCollab 10.3 HF1 (10.3.0.105) and MiVB SVI R2.1.0.9-06; the hardening in KB000129466 remains and is service impacting.
    8  discovered_at: "2026-12-04T04:27:57Z"
    9  updated_at: "2026-12-18T04:35:54Z"
   10  event_date: "2026-12-02"
   11  run_id: 2026-12-04T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:mitel-micollab", "product:mitel-mivoice-business-solution-virtual-instance-mivb-svi"]
   18  techniques: [T1190, T1078.001, T1059]
   19  affected_products: ["Mitel MiCollab", "Mitel MiVoice Business Solution Virtual Instance (MiVB SVI)"]
   20  cves:
   21    - id: CVE-2026-146868
   22      cvss: "9.9"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: post-auth
   27      status: [exploited, patch-available]
   28      affected: "MiCollab 10.3 (10.3.0.18) and earlier; MiVB SVI R2.1.0.9-5 and earlier"
   29      fixed: "MiCollab 10.3 HF1 (10.3.0.105); MiVB SVI R2.1.0.9-06"
   30    - id: CVE-2026-155121
   31      cvss: "10.0"
   32      epss: null
   33      type: rce
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
   38      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
   39    - id: CVE-2026-155120
   40      cvss: "10.0"
   41      epss: null
   42      type: rce
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
   47      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
   48    - id: CVE-2026-155119
   49      cvss: "9.8"
   50      epss: null
   51      type: rce
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
   56      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
   57    - id: CVE-2026-155117
   58      cvss: "7.8"
   59      epss: null
   60      type: lpe
   61      vector: local
   62      auth: post-auth
   63      status: [exploited, patch-available]
   64      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
   65      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
   66    - id: CVE-2026-155116
   67      cvss: "7.7"
   68      epss: null
   69      type: auth-bypass
   70      vector: zero-click
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
   74      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
   75    - id: CVE-2026-155115
   76      cvss: "5.3"
   77      epss: null
   78      type: logic-flaw
   79      vector: zero-click
   80      auth: pre-auth
   81      status: [patch-available]
   82      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
   83      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
   84    - id: CVE-2026-155114
   85      cvss: "9.1"
   86      epss: null
   87      type: rce
   88      vector: zero-click
   89      auth: admin-required
   90      status: [patch-available]
   91      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
   92      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
   93    - id: CVE-2026-146888
   94      cvss: "9.0"
   95      epss: null
   96      type: rce
   97      vector: zero-click
   98      auth: pre-auth
   99      status: [exploited, patch-available]
  100      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  101      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  102    - id: CVE-2026-155112
  103      cvss: "8.8"
  104      epss: null
  105      type: rce
  106      vector: zero-click
  107      auth: post-auth
  108      status: [exploited, patch-available]
  109      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  110      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  111    - id: CVE-2026-155111
  112      cvss: "8.1"
  113      epss: null
  114      type: rce
  115      vector: zero-click
  116      auth: pre-auth
  117      status: [exploited, patch-available]
  118      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  119      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  120    - id: CVE-2026-146857
  121      cvss: "7.2"
  122      epss: null
  123      type: sqli
  124      vector: zero-click
  125      auth: admin-required
  126      status: [exploited, patch-available]
  127      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  128      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  129    - id: CVE-2026-146859
  130      cvss: "7.2"
  131      epss: null
  132      type: rce
  133      vector: zero-click
  134      auth: admin-required
  135      status: [exploited, patch-available]
  136      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  137      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  138    - id: CVE-2026-155104
  139      cvss: "6.7"
  140      epss: null
  141      type: rce
  142      vector: local
  143      auth: admin-required
  144      status: [patch-available]
  145      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  146      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  147    - id: CVE-2026-146879
  148      cvss: "6.5"
  149      epss: null
  150      type: auth-bypass
  151      vector: zero-click
  152      auth: pre-auth
  153      status: [exploited, patch-available]
  154      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  155      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  156  sources:
        … 2 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 157-164
  165  closed_sources: []
  166  evidence:
        … 1 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 167-169
  170    - quote: "Mitel has confirmed active exploitation of CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112."
  171      publisher: "Mitel (MISA-2026-0015)"
  172      source_url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015"
  173  verification: single-source
  174  sourcing_note: >
  175    Mitel is the vendor and the exploitation statement is its own; CERT-FR relayed the first revision, which carried no CVE ids, and adds no independent assessment.
  176  confidence: high
  177  references:
  178    - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  179  deep_dive: false
  180  deep_dive_category: null
  181  org_triage: null
  182  classification:
  183    reliability: A
  184    credibility: 2
  185  watchlist_hit: false
  186  actions:
  187    - "Upgrade every MiCollab 10.3 (10.3.0.18) and earlier to 10.3 HF1 (10.3.0.105) or later and every MiVB SVI R2.1.0.9-5 and earlier to R2.1.0.9-6 or later, systems reachable from untrusted networks first, applying the KB000129466 hardening where an upgrade must wait (Mitel says it is service impacting); on any system that was reachable from an untrusted network, before or after the 2026-12-02 advisory, check for web-server-spawned commands, unexpected uploaded files and unexpected conferences, because patching does not remove access already gained."
  188  updates:
  189  … 2026-12-11T04:40:27Z update: Mitel revised MISA-2026-0015 to revision 2.0 on 2026-12-10: the MiCollab hardening script is now supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, the MiVB SVI affected-version row reads R2.1.0.9 and earlier where CERT-FR's relay of revision 1.0 gave R2.1.0.9-2 and earlier, and security updates are still in development.
  198    - at: "2026-12-18T04:35:54Z"
  199      run_id: 2026-12-18T0355Z-intel
  200      type: update
  201      summary: >
  202        Mitel revised MISA-2026-0015 to revision 3.0 on 2026-12-17: the advisory now lists 15 CVEs, confirms
  203        active exploitation of eight of them and releases fixes (MiCollab 10.3 HF1 and MiVB SVI
  204        R2.1.0.9-06), where the page had said updates were in development; the page also no longer names the
  205        MiCollab hardening script for v10.2 SP1 FP2 and v9.8 SP3 FP2.
  206      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, title]
  207  migrated_from: null
  208  ---
  209  
  210  Mitel's advisory MISA-2026-0015, first issued on 2026-12-02 and revised to 3.0 on 2026-12-17, says Mitel has become aware that vulnerabilities affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited; revision 3.0 lists 15 CVEs with severity ratings and CVSS 3.1 base scores and rates the overall severity critical ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel has confirmed active exploitation of CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112, and says the remaining vulnerabilities came from internal testing or researchers and it has not confirmed their exploitation ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The advisory names no actor, victim or technique.
  211  
  212  The confirmed set, as the advisory describes it: an unauthenticated command injection in the Audio, Web and Video Conferencing (AWV) component that needs prior knowledge of an active conference call identifier (CVE-2026-146888, CVSS 9.0); hard-coded embedded service-account credentials in AWV that could give an unauthenticated remote attacker unauthorized access to conferencing functionality (CVE-2026-146879, 6.5); an authenticated arbitrary file upload in the MiCollab Client Service of MiCollab and MiVB SVI (CVE-2026-146868, 9.9); an administrator-authenticated command injection and an administrator-authenticated SQL injection in AWV (CVE-2026-146859 and CVE-2026-146857, 7.2 each); an authenticated command injection in AWV (CVE-2026-155112, 8.8); execution of pre-staged content through an insecure web server configuration in AWV, unauthenticated (CVE-2026-155111, 8.1); and a local privilege escalation in NuPoint Unified Messaging through improperly validated externally supplied configuration files (CVE-2026-155117, 7.8) ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Not confirmed exploited are the unauthenticated NuPoint command injections CVE-2026-155121 and CVE-2026-155120 (10.0 each) and CVE-2026-155119 (9.8), the administrator-authenticated AWV command injection CVE-2026-155114 (9.1) and three lower-rated flaws, CVE-2026-155116, CVE-2026-155115 and CVE-2026-155104 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel adds that exploiting the vulnerabilities together can significantly amplify their impact ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
  213  
  214  Mitel lists MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9-5 and earlier as affected, MiVB SVI only through CVE-2026-146868, and says the issues are corrected in MiCollab 10.3 HF1 (10.3.0.105) and MiVB SVI R2.1.0.9-06; HF1 also includes the remediation for MISA-2026-0012 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). HF1 adds hardening that restricts access to selected interfaces from untrusted networks, which Mitel says is service impacting to MiCollab functionality, and KB000129466 carries the hardening guidance and script for customers who cannot upgrade in time ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
  215  
  216  **Exposure:** MiCollab 10.3 (10.3.0.18) and earlier, and MiVB SVI R2.1.0.9-5 and earlier for CVE-2026-146868, above all systems reachable from untrusted networks, which Mitel names as the priority ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Several confirmed flaws need no login and sit in conferencing, so for those flaws reachability of the conferencing web components decides exposure.
  217  
  218  **Detection:** the advisory carries no indicators or log guidance; from the CVE descriptions, hunt for commands spawned by the web-server processes of AWV and the MiCollab Client Service, files uploaded through the MiCollab Client Service, and conferences created or scheduled that no user made, the use the hard-coded service account could allow ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel already reported active exploitation in the advisory's first revision of 2026-12-02 ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)), so patching does not tell you whether a system was entered earlier.
  219  
  220  **Defender takeaway:** upgrade to MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06 now, systems reachable from untrusted networks first, and apply the KB000129466 hardening where the upgrade must wait, accepting the stated service impact ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Treat a system that was reachable from an untrusted network, including before 2026-12-02, as possibly entered until the checks above are clean.
  221  
  222  ## Update — 2026-12-11T04:40:27Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 96 words, lines 222-225
  226  ## Update — 2026-12-18T04:35:54Z
  227  
  228  Mitel revised the advisory to revision 3.0 on 2026-12-17 ("Added vulnerability descriptions, severity ratings, and CVSS v3.1 base scores; updated affected products and solution information; and revised recommended actions") ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). It lists 15 CVEs and says Mitel has confirmed active exploitation of eight of them, CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
  229  
  230  Security updates are now released: MiCollab 10.3 HF1 (10.3.0.105) for MiCollab 10.3 (10.3.0.18) and earlier, and MiVB SVI R2.1.0.9-06 for MiVB SVI R2.1.0.9-5 and earlier, which the advisory lists as affected through CVE-2026-146868 alone ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The page no longer says updates are in development, and the hardening in KB000129466 stays as the step for systems that cannot upgrade yet, with the service impact Mitel states ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The revised page no longer names the hardening script for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2, which revision 2.0 had listed ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "Mitel MISA-2026-0015: MiCollab[-10.3 and earlier-] and MiVB SVI [-R2.1.0.9 and earlier vulnerabilities exploited, no CVE ids, no security update as-]{+vulnerabilities, 15 CVEs+} of [-2026-12-10"-]{+which eight are confirmed exploited (CVSS 3.1 up to 10.0)"+}
headline: "Mitel MiCollab and MiVB [-SVI flaws-]{+SVI: 15 CVEs, eight confirmed+} exploited, [-no update as of 2026-12-10; apply the service-impacting hardening"-]{+fixed in MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06"+}
@@ -7 +7 @@ summary: >
  [-Mitel-]{+Mitel's+} advisory [-MISA-2026-0015 of 2026-12-02 says vulnerabilities affecting-]{+MISA-2026-0015, revised to 3.0 on 2026-12-17, lists 15 CVEs in+} MiCollab 10.3 (10.3.0.18) and [-earlier-]{+earlier, one of which also affects MiVB SVI R2.1.0.9-5+} and [-MiVoice Business Solution Virtual Instance R2.1.0.9-]{+earlier,+} and [-earlier are being actively exploited, names no CVE ids, rates the overall severity critical, and as of 2026-12-10 (revision 2.0) still has no security update. Until updates ship,-]{+says+} Mitel [-offers hardening guidance and scripts (KB000129466),-]{+has confirmed active exploitation of eight of them, among them+} the {+unauthenticated conferencing command injection CVE-2026-146888. Fixes are+} MiCollab [-script now also supported on v10.2 SP1 FP2-]{+10.3 HF1 (10.3.0.105)+} and [-v9.8 SP3 FP2, that restrict access to-]{+MiVB SVI R2.1.0.9-06;+} the [-affected services-]{+hardening in KB000129466 remains+} and [-that it says are-]{+is+} service [-impacting; CERT-FR and the Canadian Cyber Centre relay the advisory.-]{+impacting.+}
@@ -9 +9 @@ discovered_at: "2026-12-04T04:27:57Z"
updated_at: [-"2026-12-11T04:40:27Z"-]{+"2026-12-18T04:35:54Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, {+rce, pre-auth,+} actively-exploited, [-no-patch]-]{+patch-available]+}
@@ -18 +18 @@ entities: ["product:mitel-micollab", "product:mitel-mivoice-business-solution-vi
techniques: [-[T1190]-]{+[T1190, T1078.001, T1059]+}
@@ -20 +20,136 @@ affected_products: ["Mitel MiCollab", "Mitel MiVoice Business Solution Virtual I
cves:
  [-[]-]{+- id: CVE-2026-146868+}
{+    cvss: "9.9"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier; MiVB SVI R2.1.0.9-5 and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105); MiVB SVI R2.1.0.9-06"+}
{+  - id: CVE-2026-155121+}
{+    cvss: "10.0"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155120+}
{+    cvss: "10.0"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155119+}
{+    cvss: "9.8"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155117+}
{+    cvss: "7.8"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155116+}
{+    cvss: "7.7"+}
{+    epss: null+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155115+}
{+    cvss: "5.3"+}
{+    epss: null+}
{+    type: logic-flaw+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155114+}
{+    cvss: "9.1"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status: [patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-146888+}
{+    cvss: "9.0"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155112+}
{+    cvss: "8.8"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155111+}
{+    cvss: "8.1"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-146857+}
{+    cvss: "7.2"+}
{+    epss: null+}
{+    type: sqli+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status: [exploited, patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-146859+}
{+    cvss: "7.2"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status: [exploited, patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-155104+}
{+    cvss: "6.7"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: local+}
{+    auth: admin-required+}
{+    status: [patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
{+  - id: CVE-2026-146879+}
{+    cvss: "6.5"+}
{+    epss: null+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "MiCollab 10.3 (10.3.0.18) and earlier"+}
{+    fixed: "MiCollab 10.3 HF1 (10.3.0.105)"+}
@@ -30,4 +164,0 @@ sources:
[-  - url: "https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1227"-]
[-    publisher: "Canadian Centre for Cyber Security (AV26-1227)"-]
[-    date: "2026-12-03"-]
[-    role: corroborating-]
@@ -39 +170 @@ evidence:
  - quote: [-"Security updates are in development-]{+"Mitel has confirmed active exploitation of CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111+} and [-will be released through Mitel Security Advisories as soon as they are available."-]{+CVE-2026-155112."+}
@@ -44 +175 @@ sourcing_note: >
… the vendor and the exploitation statement is its own; CERT-FR [-and-]{+relayed+} the [-Canadian Cyber Centre restate it without adding an independent assessment. The advisory carries-]{+first revision, which carried+} no CVE [-ids-]{+ids,+} and {+adds+} no [-score.-]{+independent assessment.+}
@@ -56 +187 @@ actions:
  - [-"Apply the Mitel hardening guidance from KB000129466 (scripts for MiCollab, supported on v10.3, v10.2 SP1 FP2 and v9.8 SP3 FP2) on-]{+"Upgrade+} every MiCollab 10.3 (10.3.0.18) [-or-]{+and+} earlier {+to 10.3 HF1 (10.3.0.105) or later+} and {+every+} MiVB SVI [-R2.1.0.9 or-]{+R2.1.0.9-5 and+} earlier [-system, those-]{+to R2.1.0.9-6 or later, systems+} reachable from untrusted networks first, [-accepting-]{+applying+} the {+KB000129466 hardening where an upgrade must wait (Mitel says it is+} service [-impact Mitel states, and install-]{+impacting); on any system that was reachable from an untrusted network, before or after+} the [-security updates once MISA-2026-0015 lists them."-]{+2026-12-02 advisory, check for web-server-spawned commands, unexpected uploaded files and unexpected conferences, because patching does not remove access already gained."+}
@@ -66,0 +198,9 @@ updates:
  {+- at: "2026-12-18T04:35:54Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Mitel revised MISA-2026-0015 to revision 3.0 on 2026-12-17: the advisory now lists 15 CVEs, confirms+}
{+      active exploitation of eight of them and releases fixes (MiCollab 10.3 HF1 and MiVB SVI+}
{+      R2.1.0.9-06), where the page had said updates were in development; the page also no longer names the+}
{+      MiCollab hardening script for v10.2 SP1 FP2 and v9.8 SP3 FP2.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, title]+}
@@ -70 +210 @@ migrated_from: null
Mitel's advisory MISA-2026-0015, first issued on 2026-12-02 and [-last updated-]{+revised to 3.0+} on [-2026-12-10 (revision 2.0),-]{+2026-12-17,+} says Mitel has become aware that vulnerabilities affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively [-exploited,-]{+exploited; revision 3.0 lists 15 CVEs with severity ratings and CVSS 3.1 base scores+} and rates the overall severity[-as-] critical ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). [-Affected are MiCollab 10.3 (10.3.0.18) and earlier-]{+Mitel has confirmed active exploitation of CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111+} and [-MiVB SVI R2.1.0.9-]{+CVE-2026-155112,+} and [-earlier ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)); CERT-FR's relay of 2026-12-03 gave-]{+says+} the [-MiVB SVI boundary as R2.1.0.9-2-]{+remaining vulnerabilities came from internal testing or researchers+} and [-earlier ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)).-]{+it has not confirmed their exploitation ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).+} The advisory names no[-CVE ids,-] actor, victim or [-exploitation technique, and says security updates are in development and will be released through Mitel Security Advisories; as of 2026-12-10 the page, now revision 2.0, still says so ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). CERT-FR states that Mitel reports actively exploited vulnerabilities without CVE ids and that fixes for MiCollab 10.3.x and MiVB SVI are pending ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)), and the Canadian Cyber Centre relays that they are being exploited in the wild ([Canadian Cyber Centre, 2026-12-03](https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1227)).-]{+technique.+}
@@ -72 +212 @@ Mitel's advisory MISA-2026-0015, first issued on 2026-12-02 and last updated on
[-Until updates ship, Mitel offers configuration hardening guidance-]{+The confirmed set, as the advisory describes it: an unauthenticated command injection in the Audio, Web+} and [-scripts-]{+Video Conferencing (AWV) component that needs prior knowledge of an active conference call identifier (CVE-2026-146888, CVSS 9.0); hard-coded embedded service-account credentials+} in [-Knowledge Base article KB000129466-]{+AWV+} that [-restrict-]{+could give an unauthenticated remote attacker unauthorized+} access to {+conferencing functionality (CVE-2026-146879, 6.5); an authenticated arbitrary file upload in+} the [-affected services, and states that the mitigations are service impacting to-]{+MiCollab Client Service of+} MiCollab and MiVB SVI [-functionality, so customers should weigh-]{+(CVE-2026-146868, 9.9); an administrator-authenticated command injection and an administrator-authenticated SQL injection in … (65 words, whole in the current state above) … externally supplied configuration files (CVE-2026-155117, 7.8) ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Not confirmed exploited are+} the [-operational impact against-]{+unauthenticated NuPoint command injections CVE-2026-155121 and CVE-2026-155120 (10.0 each) and CVE-2026-155119 (9.8), the administrator-authenticated AWV command injection CVE-2026-155114 (9.1) and three lower-rated flaws, CVE-2026-155116, CVE-2026-155115 and CVE-2026-155104 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel adds that exploiting the vulnerabilities together can significantly amplify+} their [-exposure-]{+impact+} ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
@@ -74 +214 @@ Until updates ship, Mitel offers configuration hardening guidance and scripts in
[-**Exposure:**-]{+Mitel lists+} MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI [-R2.1.0.9-]{+R2.1.0.9-5 and earlier as affected, MiVB SVI only through CVE-2026-146868,+} and [-earlier, above all systems accessible-]{+says the issues are corrected in MiCollab 10.3 HF1 (10.3.0.105) and MiVB SVI R2.1.0.9-06; HF1 also includes the remediation for MISA-2026-0012 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). HF1 adds hardening that restricts access to selected interfaces+} from untrusted networks, which[-is where-] Mitel [-directs-]{+says is service impacting to MiCollab functionality, and KB000129466 carries+} the [-mitigations-]{+hardening guidance and script for customers who cannot upgrade in time+} ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).[-The advisory does not say which services are affected.-]
@@ -76 +216 @@ Until updates ship, Mitel offers configuration hardening guidance and scripts in
[-**Detection:** the advisory and the two relays describe no exploitation behavior, indicator or log source, so nothing beyond a review of which-]{+**Exposure:**+} MiCollab {+10.3 (10.3.0.18) and earlier,+} and MiVB SVI [-services are-]{+R2.1.0.9-5 and earlier for CVE-2026-146868, above all systems+} reachable from untrusted [-networks can be derived from them.-]{+networks, which Mitel names as the priority ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Several confirmed flaws need no login and sit in conferencing, so for those flaws reachability of the conferencing web components decides exposure.+}
@@ -78 +218,3 @@ Until updates ship, Mitel offers configuration hardening guidance and scripts in
[-**Defender takeaway:** apply-]{+**Detection:**+} the [-hardening measures-]{+advisory carries no indicators or log guidance;+} from [-KB000129466 now on every affected system, those-]{+the CVE descriptions, hunt for commands spawned by the web-server processes of … (70 words, whole in the current state above) … so patching does not tell you whether a system was entered earlier.+}

{+**Defender takeaway:** upgrade to MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06 now, systems+} reachable from untrusted networks first, and [-accept-]{+apply the KB000129466 hardening where the upgrade must wait, accepting+} the stated service impact[-until Mitel ships updates, then install them; Mitel says the advisory and the knowledge-base article will be updated as new information becomes available-] ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). {+Treat a system that was reachable from an untrusted network, including before 2026-12-02, as possibly entered until the checks above are clean.+}
@@ -82,0 +225,6 @@ Mitel revised the advisory on 2026-12-10 (revision 2.0, "Solution updated with a

{+## Update — 2026-12-18T04:35:54Z+}

{+Mitel revised the advisory to revision 3.0 on 2026-12-17 ("Added vulnerability descriptions, … (57 words, whole in the current state above) … them, CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).+}

{+Security updates are now released: MiCollab 10.3 HF1 (10.3.0.105) for MiCollab 10.3 … (93 words, whole in the current state above) … FP2 and v9.8 SP3 FP2, which revision 2.0 had listed ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).+}
