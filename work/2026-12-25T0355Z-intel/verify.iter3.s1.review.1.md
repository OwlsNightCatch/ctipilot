# review entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md against c80cf156a4ec483829dbef5fd9e43e07bc09268c for 2026-12-25T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 8/8, updates 3/4, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Mitel MISA-2026-0015: MiCollab and MiVB SVI vulnerabilities, 15 CVEs of which eight are confirmed exploited (CVSS 3.1 up to 10.0)"
    5  headline: "Mitel MiCollab and MiVB SVI: 15 CVEs, eight confirmed exploited, fixed in MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06"
    6  summary: >
    7    Mitel's advisory MISA-2026-0015, revised to 3.0 on 2026-12-17, lists 15 CVEs in MiCollab 10.3 (10.3.0.18) and earlier, one of which also affects MiVB SVI R2.1.0.9-5 and earlier, and says Mitel has confirmed active exploitation of eight of them, among them the unauthenticated conferencing command injection CVE-2026-146888. Fixes are MiCollab 10.3 HF1 (10.3.0.105) and MiVB SVI R2.1.0.9-06; the hardening in KB000129466 remains and is service impacting. Previdian's sensors saw exploitation attempts from 24 December against a ninth, unauthenticated CVE-2026-155121, which Mitel does not list as exploited.
    8  discovered_at: "2026-12-04T04:27:57Z"
    9  updated_at: "2026-12-25T04:29:12Z"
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
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "MiCollab 10.3 (10.3.0.18) and earlier; MiVB SVI R2.1.0.9-5 and earlier"
   29      fixed: "MiCollab 10.3 HF1 (10.3.0.105); MiVB SVI R2.1.0.9-06"
   30    - id: CVE-2026-155121
   31      cvss: "10.0"
   32      epss: null
   33      type: rce
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available, poc-public]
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
   63      status: [exploited, patch-available, cisa-kev]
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
   99      status: [exploited, patch-available, cisa-kev]
  100      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  101      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  102    - id: CVE-2026-155112
  103      cvss: "8.8"
  104      epss: null
  105      type: rce
  106      vector: zero-click
  107      auth: post-auth
  108      status: [exploited, patch-available, cisa-kev]
  109      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  110      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  111    - id: CVE-2026-155111
  112      cvss: "8.1"
  113      epss: null
  114      type: rce
  115      vector: zero-click
  116      auth: pre-auth
  117      status: [exploited, patch-available, cisa-kev]
  118      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  119      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  120    - id: CVE-2026-146857
  121      cvss: "7.2"
  122      epss: null
  123      type: sqli
  124      vector: zero-click
  125      auth: admin-required
  126      status: [exploited, patch-available, cisa-kev]
  127      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  128      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  129    - id: CVE-2026-146859
  130      cvss: "7.2"
  131      epss: null
  132      type: rce
  133      vector: zero-click
  134      auth: admin-required
  135      status: [exploited, patch-available, cisa-kev]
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
  153      status: [exploited, patch-available, cisa-kev]
  154      affected: "MiCollab 10.3 (10.3.0.18) and earlier"
  155      fixed: "MiCollab 10.3 HF1 (10.3.0.105)"
  156  sources:
        … 3 sources record(s) unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, lines 157-168
  169    - url: "https://previdian.com/CVE-2026-155121"
  170      publisher: "Previdian"
  171      date: "2026-12-18"
  172      role: corroborating
  173  closed_sources: []
  174  evidence:
        … 8 evidence record(s) unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, lines 175-198
  199  verification: single-source
  200  sourcing_note: >
  201    Mitel is the vendor and the exploitation statement is its own; CERT-FR relayed the first revision, which carried no CVE ids, and adds no independent assessment. The 24 December attempts on CVE-2026-155121 rest on Previdian's sensors alone, and Previdian labels that page's summary assessment AI-generated.
  202  confidence: high
  203  references:
  204    - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  205  deep_dive: false
  206  deep_dive_category: null
  207  org_triage: null
  208  classification:
  209    reliability: A
  210    credibility: 2
  211  watchlist_hit: false
  212  actions:
  213    - "Upgrade every MiCollab 10.3 (10.3.0.18) and earlier to 10.3 HF1 (10.3.0.105) or later and every MiVB SVI R2.1.0.9-5 and earlier to R2.1.0.9-6 or later, systems reachable from untrusted networks first, applying the KB000129466 hardening where an upgrade must wait (Mitel says it is service impacting); on any system that was reachable from an untrusted network, before or after the 2026-12-02 advisory, check for unexpected commands from the web-server or NuPoint processes, unexpected uploaded files and unexpected conferences, because patching does not remove access already gained."
  214  updates:
  215  … 2026-12-11T04:40:27Z update: Mitel revised MISA-2026-0015 to revision 2.0 on 2026-12-10: the MiCollab hardening script is now supported on v10.2 SP1 FP2 and v9.8 SP3 FP2, the MiVB SVI affected-version row reads R2.1.0.9 and earlier where CERT-FR's relay of revision 1.0 gave R2.1.0.9-2 and earlier, and security updates are still in development.
  224  … 2026-12-18T04:35:54Z update: Mitel revised MISA-2026-0015 to revision 3.0 on 2026-12-17: the advisory now lists 15 CVEs, confirms active exploitation of eight of them and releases fixes (MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06), where the page had said updates were in development; the page also no longer names the MiCollab hardening script for v10.2 SP1 FP2 and v9.8 SP3 FP2.
  233  … 2026-12-19T04:45:52Z update internal: CISA lists CVE-2026-146857, CVE-2026-146859, CVE-2026-146868, CVE-2026-146879, CVE-2026-146888, CVE-2026-155111, CVE-2026-155112, CVE-2026-155117 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
  242    - at: "2026-12-25T04:29:12Z"
  243      run_id: 2026-12-25T0355Z-intel
  244      type: update
  245      summary: >
  246        Previdian reports exploitation attempts from 24 December, seen by its sensors, against the
  247        unauthenticated NuPoint command injection CVE-2026-155121 and lists an unverified public proof of
  248        concept; Mitel does not list the flaw among those it has confirmed exploited.
  249      fields: [actions, body, cves, sources, sourcing_note, summary]
  250  migrated_from: null
  251  ---
  252  
  253  Mitel's advisory MISA-2026-0015, first issued on 2026-12-02 and revised to 3.0 on 2026-12-17, says Mitel has become aware that vulnerabilities affecting MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited; revision 3.0 lists 15 CVEs with severity ratings and CVSS 3.1 base scores and rates the overall severity critical ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel has confirmed active exploitation of CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112, and says the remaining vulnerabilities came from internal testing or researchers and it has not confirmed their exploitation ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). The advisory names no actor, victim or technique.
  254  
  255  The confirmed set, as the advisory describes it: an unauthenticated command injection in the Audio, Web and Video Conferencing (AWV) component that needs prior knowledge of an active conference call identifier (CVE-2026-146888, CVSS 9.0); hard-coded embedded service-account credentials in AWV that could give an unauthenticated remote attacker unauthorized access to conferencing functionality (CVE-2026-146879, 6.5); an authenticated arbitrary file upload in the MiCollab Client Service of MiCollab and MiVB SVI (CVE-2026-146868, 9.9); an administrator-authenticated command injection and an administrator-authenticated SQL injection in AWV (CVE-2026-146859 and CVE-2026-146857, 7.2 each); an authenticated command injection in AWV (CVE-2026-155112, 8.8); execution of pre-staged content through an insecure web server configuration in AWV, unauthenticated (CVE-2026-155111, 8.1); and a local privilege escalation in NuPoint Unified Messaging through improperly validated externally supplied configuration files (CVE-2026-155117, 7.8) ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Not confirmed exploited are the unauthenticated NuPoint command injections CVE-2026-155121 and CVE-2026-155120 (10.0 each) and CVE-2026-155119 (9.8), the administrator-authenticated AWV command injection CVE-2026-155114 (9.1) and three lower-rated flaws, CVE-2026-155116, CVE-2026-155115 and CVE-2026-155104 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel adds that exploiting the vulnerabilities together can significantly amplify their impact ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
  256  
  257  Mitel lists MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9-5 and earlier as affected, MiVB SVI only through CVE-2026-146868, and says the issues are corrected in MiCollab 10.3 HF1 (10.3.0.105) and MiVB SVI R2.1.0.9-06; HF1 also includes the remediation for MISA-2026-0012 ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). HF1 adds hardening that restricts access to selected interfaces from untrusted networks, which Mitel says is service impacting to MiCollab functionality, and KB000129466 carries the hardening guidance and script for customers who cannot upgrade in time ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).
  258  
  259  **Exposure:** MiCollab 10.3 (10.3.0.18) and earlier, and MiVB SVI R2.1.0.9-5 and earlier for CVE-2026-146868, above all systems reachable from untrusted networks, which Mitel names as the priority ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Several confirmed conferencing flaws and the probed NuPoint injection need no login, so their reachability decides exposure.
  260  
  261  **Detection:** the advisory carries no indicators or log guidance; from the CVE descriptions, hunt for commands spawned by the web-server processes of AWV and the MiCollab Client Service, unexpected commands run by NuPoint processes, files uploaded through the MiCollab Client Service, and conferences created or scheduled that no user made, the use the hard-coded service account could allow ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Mitel already reported active exploitation in the advisory's first revision of 2026-12-02 ([CERT-FR, 2026-12-03](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/)), so patching does not tell you whether a system was entered earlier.
  262  
  263  **Defender takeaway:** upgrade to MiCollab 10.3 HF1 and MiVB SVI R2.1.0.9-06 now, systems reachable from untrusted networks first, and apply the KB000129466 hardening where the upgrade must wait, accepting the stated service impact ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Treat a system that was reachable from an untrusted network, including before 2026-12-02, as possibly entered until the checks above are clean.
  264  
  265  ## Update — 2026-12-11T04:40:27Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 96 words, lines 265-268
  269  ## Update — 2026-12-18T04:35:54Z   … unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, 150 words, lines 269-274
  275  ## Update — 2026-12-25T04:29:12Z
  276  
  277  Previdian's page, updated 24 December, reports that its sensors observed exploitation attempts starting that day against CVE-2026-155121, the unauthenticated command injection in MiCollab's NuPoint Unified Messaging component (CVSS 10.0); Previdian says the attempts do not show that a target was vulnerable or that an attempt succeeded, and lists an unverified public proof of concept ([Previdian, 2026-12-18](https://previdian.com/CVE-2026-155121)). Mitel's advisory, revision 3.0 as of 25 December, does not include this flaw among those it has confirmed exploited ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain c80cf156a4ec483829dbef5fd9e43e07bc09268c: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… R2.1.0.9-06; the hardening in KB000129466 remains and is service impacting. {+Previdian's sensors saw exploitation attempts from 24 December against a ninth, unauthenticated CVE-2026-155121, which Mitel does not list as exploited.+}
@@ -9 +9 @@ discovered_at: "2026-12-04T04:27:57Z"
updated_at: [-"2026-12-18T04:35:54Z"-]{+"2026-12-25T04:29:12Z"+}
@@ -36 +36 @@ cves:
    status: [-[patch-available]-]{+[patch-available, poc-public]+}
@@ -168,0 +169,4 @@ sources:
  {+- url: "https://previdian.com/CVE-2026-155121"+}
{+    publisher: "Previdian"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
@@ -197 +201 @@ sourcing_note: >
… which carried no CVE ids, and adds no independent assessment. {+The 24 December attempts on CVE-2026-155121 rest on Previdian's sensors alone, and Previdian labels that page's summary assessment AI-generated.+}
@@ -209 +213 @@ actions:
… untrusted network, before or after the 2026-12-02 advisory, check for [-web-server-spawned commands,-]{+unexpected commands from the web-server or NuPoint processes,+} unexpected uploaded files and unexpected conferences, because patching does not …
@@ -237,0 +242,8 @@ updates:
  {+- at: "2026-12-25T04:29:12Z"+}
{+    run_id: 2026-12-25T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Previdian reports exploitation attempts from 24 December, seen by its sensors, against the+}
{+      unauthenticated NuPoint command injection CVE-2026-155121 and lists an unverified public proof of+}
{+      concept; Mitel does not list the flaw among those it has confirmed exploited.+}
{+    fields: [actions, body, cves, sources, sourcing_note, summary]+}
@@ -247 +259 @@ Mitel lists MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9-5 and ea
… which Mitel names as the priority ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)). Several confirmed {+conferencing+} flaws {+and the probed NuPoint injection+} need no [-login and sit in conferencing,-]{+login,+} so [-for those flaws-]{+their+} reachability[-of the conferencing web components-] decides exposure.
@@ -249 +261 @@ Mitel lists MiCollab 10.3 (10.3.0.18) and earlier and MiVB SVI R2.1.0.9-5 and ea
… the web-server processes of AWV and the MiCollab Client Service, {+unexpected commands run by NuPoint processes,+} files uploaded through the MiCollab Client Service, and conferences created …
@@ -261,0 +274,4 @@ Security updates are now released: MiCollab 10.3 HF1 (10.3.0.105) for MiCollab 1

{+## Update — 2026-12-25T04:29:12Z+}

{+Previdian's page, updated 24 December, reports that its sensors observed exploitation attempts … (77 words, whole in the current state above) … not include this flaw among those it has confirmed exploited ([Mitel, 2026-12-02](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)).+}
