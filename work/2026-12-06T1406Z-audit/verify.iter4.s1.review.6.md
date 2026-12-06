# review entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 6/7, updates 6/7, sections 4/6 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Mitel MiCollab 10.3 and earlier, MISA-2026-0012: five unauthenticated AWV flaws, among them a blind command injection (CVE-2026-133323, CVSS 3.1 10.0)"
    5  headline: "Mitel MiCollab AWV flaws exploited; CERT-FR knows of compromises, NCSC-NL says patched servers may be hit too"
    6  summary: >
    7    Mitel's advisory MISA-2026-0012 of 2026-11-16, revised on 2026-11-24 to list the CVE ids, covers five flaws in the Audio, Web and Video Conferencing (AWV) component of MiCollab 10.3 (10.3.0.18) and earlier, led by an unauthenticated blind command injection scored CVSS 3.1 10.0 (CVE-2026-133323) and an unauthenticated XML injection scored 9.0 that could run commands (CVE-2026-133303). CISA added all five to its Known Exploited Vulnerabilities catalogue on 2026-11-25 without naming an actor, victim or technique, while Mitel's own page says nothing on attacks; Accenture APEX Labs reports exploitation before Mitel's 2026-11-16 advisory, with web-shell activity at one victim before 23:00 UTC on 2026-11-15 and root within about 30 minutes, CERT-FR's alert of 2026-12-02 says it knows of several compromises and lists indicators to hunt, among them files in the Windows temp directory, and NCSC-NL raised its advisory to High/High on 2026-12-01, saying it sees signals that already-updated systems may also have been compromised and that the cause is unknown, so a patched server cannot be assumed clean. Mitel offers a patch through its portal (KB000129195) and says the risk may be mitigated by restricting external access to the AWV component; the 10.3.0.18 release that Mitel named as the fix for its July advisory is itself in the affected range.
    8  discovered_at: "2026-11-18T05:11:00Z"
    9  updated_at: "2026-12-06T14:55:25Z"
   10  event_date: "2026-11-16"
   11  run_id: 2026-11-18T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, actively-exploited, cisa-kev, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:mitel-micollab"]
   18  techniques: [T1190, T1059, T1505.003, T1558.003, T1685.006, T1078.002, T1560, T1068, T1041, T1105, T1087.002, T1552.001, T1572]
   19  affected_products: ["Mitel MiCollab"]
   20  cves:
   21    - id: CVE-2026-133323
   22      cvss: "10.0"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [cisa-kev, exploited, patch-available]
   28      affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
   29      fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
   30    - id: CVE-2026-133303
   31      cvss: "9.0"
   32      epss: null
   33      type: rce
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [cisa-kev, exploited, patch-available]
   37      affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
   38      fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
   39    - id: CVE-2026-133275
   40      cvss: "5.3"
   41      epss: null
   42      type: logic-flaw
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [cisa-kev, exploited, patch-available]
   46      affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
   47      fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
   48    - id: CVE-2026-133311
   49      cvss: "5.9"
   50      epss: null
   51      type: info-disclosure
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [cisa-kev, exploited, patch-available]
   55      affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
   56      fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
   57    - id: CVE-2026-133324
   58      cvss: "5.3"
   59      epss: null
   60      type: auth-bypass
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [cisa-kev, exploited, patch-available]
   64      affected: "MiCollab 10.3 (10.3.0.18) and earlier, Audio, Web and Video Conferencing component"
   65      fixed: "patch for release 10.3 (10.3.0.18), KB000129195, or a later release"
   66  sources:
   67    - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012"
   68      publisher: "Mitel (MISA-2026-0012)"
   69      date: "2026-11-16"
   70      role: primary
   71    - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0006"
   72      publisher: "Mitel (MISA-2026-0006)"
   73      date: "2026-07-22"
   74      role: corroborating
   75    - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1547/"
   76      publisher: "CERT-FR (CERTFR-2026-AVI-1547)"
   77      date: "2026-11-17"
   78      role: corroborating
   79    - url: "https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4608.json"
   80      publisher: "BSI CERT-Bund (WID-SEC-W-2026-4608, CSAF record revision 2)"
   81      date: "2026-11-25"
   82      role: corroborating
   83    - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130382"
   84      publisher: "ENISA EUVD (EUVD-2026-130382)"
   85      date: "2026-11-19"
   86      role: corroborating
   87    - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130376"
   88      publisher: "ENISA EUVD (EUVD-2026-130376)"
   89      date: "2026-11-19"
   90      role: corroborating
   91    - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130372"
   92      publisher: "ENISA EUVD (EUVD-2026-130372)"
   93      date: "2026-11-19"
   94      role: corroborating
   95    - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130381"
   96      publisher: "ENISA EUVD (EUVD-2026-130381)"
   97      date: "2026-11-19"
   98      role: corroborating
   99    - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130384"
  100      publisher: "ENISA EUVD (EUVD-2026-130384)"
  101      date: "2026-11-19"
  102      role: corroborating
  103    - url: "https://www.cisa.gov/news-events/alerts/2026/11/25/cisa-adds-10-known-exploited-vulnerabilities-catalog"
  104      publisher: "CISA"
  105      date: "2026-11-25"
  106      role: corroborating
  107    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  108      publisher: "CISA KEV catalogue"
  109      date: "2026-11-25"
  110      role: corroborating
  111    - url: "https://accenture.github.io/cyber-intelligence/micollab-exploitation/"
  112      publisher: "Accenture APEX Labs"
  113      date: "2026-11-24"
  114      role: corroborating
  115    - url: "https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json"
  116      publisher: "NCSC-NL (advisory NCSC-2026-0514, CSAF record, version 1.0.1)"
  117      date: "2026-12-01"
  118      role: corroborating
  119    - url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/"
  120      publisher: "CERT-FR (alert CERTFR-2026-ALE-018)"
  121      date: "2026-12-02"
  122      role: corroborating
  123  closed_sources: []
  124  evidence:
        … 6 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 125-143
  144    - quote: "CERT-FR is aware of several compromises in which these vulnerabilities were exploited, with strong suspicions that an automated agent was used"
  145      original: "Le CERT-FR a connaissance de plusieurs compromissions dans lesquelles ces vulnérabilités ont été exploitées avec de forts soupçons de l'utilisation d'un agent automatisé."
  146      publisher: "CERT-FR (alert CERTFR-2026-ALE-018)"
  147      source_url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/"
  148  verification: multi-source
  149  sourcing_note: >-
  150    Mitel discloses its own flaws and CERT-FR and BSI restate them, while exploitation rests on
  151    Accenture APEX Labs' evidence from two victims, which gives no flaw ids, NCSC-NL's assessment of
  152    2026-12-01, which names CVE-2026-133323, and CERT-FR's alert of 2026-12-02 (revised 2026-12-03),
  153    which ties its indicator list to no single flaw. Mitel's advisory, at revision 2.0 as of 2026-12-06, makes no exploitation statement, and the APEX
  154    page prints only "Published November 2026", so its 2026-11-24 date is the Last-Modified
  155    value the page carried when first read.
  156  confidence: high
  157  references: ["2026-07-24/mitel-micollab-awv-unauth-command-injection", "2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities"]
  158  deep_dive: false
  159  deep_dive_category: null
  160  org_triage: null
  161  classification:
  162    reliability: A
  163    credibility: 2
  164  watchlist_hit: false
  165  actions:
  166    - "On every MiCollab on 10.3 (10.3.0.18) or earlier whose AWV component was reachable from outside, including through a MiVoice Border Gateway web proxy and including servers already patched, take a forensic image first, then apply Mitel's patch KB000129195 (after moving to 10.3.0.18 where needed), restrict external access to the Audio, Web and Video Conferencing component, compare the server's logs with proxy and WAF logs, search the Windows hosts the server can reach for the temp-directory files CERT-FR lists, and on any sign of compromise reset the LDAP connector account and any Kerberoastable service accounts and rotate administrator, SIP trunk and file-share credentials, because APEX Labs found exploitation before Mitel's advisory, root within about 30 minutes and directory credentials taken from the LDAP configuration, and NCSC-NL reports signals that updated systems may also have been compromised."
  167  updates:
  168  … 2026-11-20T05:11:16Z improvement: MITRE assigned CVE ids to all five flaws on 2026-11-19: CVE-2026-133323 for the CVSS 10.0 command injection and CVE-2026-133303 for the 9.0 XML injection, with CVE-2026-133275, CVE-2026-133311 and CVE-2026-133324 for the three medium flaws. Mitel's advisory page still lists only its own tracking ids.
  177  … 2026-11-26T05:05:30Z update: CISA added all five MiCollab AWV flaws, among them the unauthenticated CVSS 10.0 command injection, to its Known Exploited Vulnerabilities catalogue on 2026-11-25 without naming an actor, victim or technique; Mitel's advisory, revised to version 2.0 on 2026-11-24, now lists the CVE ids and makes no exploitation statement. Priority moves to high.
  186  … 2026-11-27T04:52:00Z update: Accenture APEX Labs reports that the AWV flaws were exploited before Mitel's advisory and patch: web-shell activity at one victim before 23:00 UTC on 2026-11-15, root within about 30 minutes, directory credentials recovered from MiCollab's LDAP configuration and used against a domain controller, local logs edited, and a second organisation's server talking to the same actor since 2026-11-09. A patched server cannot be assumed clean.
  195  … 2026-11-29T14:38:37Z correction internal: A BSI CERT-Bund source record whose last citation an earlier record removed is dropped, and a dated sentence in the 2026-11-26 section loses a process word and is narrowed to what its sources state.
  203  … 2026-12-02T12:04:39Z update: NCSC-NL revised its MiCollab advisory on 2026-12-01 and raised it to High/High, citing observed exploitation of CVE-2026-133323 and security updates that may not be sufficient; it says it receives signals that already-updated systems may also have been compromised and does not yet know whether the same or other unfixed flaws are used. NCSC-NL names no actor, victim or technique, and Mitel's advisory is unchanged at revision 2.0.
  213  … 2026-12-02T19:01:35Z update: CERT-FR published alert CERTFR-2026-ALE-018 on 2026-12-02, saying it knows of several compromises in which the five AWV flaws were exploited and listing indicators to hunt, among them files named lsass.dmp and sec.hiv in the Windows temp directory. The alert names no actor, victim or vector, and as of 2026-12-02 Mitel's advisory is unchanged at revision 2.0.
  222    - at: "2026-12-06T14:55:25Z"
  223      run_id: 2026-12-06T1406Z-audit
  224      type: update
  225      summary: >
  226        CERT-FR's alert, revised on 2026-12-03, adds Mitel's MISA-2026-0015: new exploited flaws without CVE
  227        ids or a fix yet in MiCollab 10.3.0.18 and earlier and MiVoice Business SVI R2.1.0.9-2 and earlier.
  228        CERT-FR also says it strongly suspects an automated agent was used in the compromises it knows of.
  229        The Windows files in the 2026-12-02 update are described by type, among them an LSASS memory dump
  230        and a saved registry hive, the action points to the temp-directory files CERT-FR lists, and the
  231        sourcing note states what each exploitation source ties to a flaw.
  232      fields: [body, evidence, references, sourcing_note, actions]
  233  migrated_from: null
  234  ---
  235  
  236  Mitel's advisory MISA-2026-0012, first issued on 2026-11-16, covers five flaws in the Audio, Web and Video Conferencing (AWV) component of MiCollab 10.3 (10.3.0.18) and earlier; Mitel's revision 2.0 of 2026-11-24 lists the CVE identifiers against its tracking ids ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). MTLVULN-1864 lets an unauthenticated attacker conduct a blind command injection through insufficient parameter sanitization and is scored CVSS 3.1 10.0 with changed scope; MTLVULN-1862 lets an unauthenticated attacker leverage pre-staged malicious content for an XML injection that could run arbitrary commands, scored 9.0 with high attack complexity ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). Three further flaws are rated Medium: an unauthenticated arbitrary file upload (MTLVULN-1861, 5.3), unauthorized access that needs a random identifier or pre-staged content (MTLVULN-1863, 5.9) and an authentication bypass (MTLVULN-1877, 5.3) ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)).
  237  
  238  Accenture APEX Labs reports exploitation before the advisory: web-shell activity at one victim before 23:00 UTC on 2026-11-15, root within about 30 minutes, and the credentials stored for MiCollab's LDAP connector used against a domain controller 32 minutes after the first request ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)). APEX gives no flaw ids for these steps ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)).
  239  
  240  The fix is a patch for release 10.3 (10.3.0.18), delivered through knowledge-base article KB000129195, or an upgrade to a later release that Mitel does not name; Mitel directs customers without access to the article to an authorised partner ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). Mitel's July advisory named 10.3 (10.3.0.18) as the release that fixed its earlier AWV command injection, so a system moved there in July is inside the new affected range ([Mitel, 2026-07-22](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0006)). CERT-FR lists the advisory on 2026-11-17 ([CERT-FR, 2026-11-17](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1547/)) and, in its 2026-12-02 alert (translated from French), says it knows of several compromises through the five flaws ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)); BSI's revision of 2026-11-25 rates it critical and says active exploitation was reported ([BSI, 2026-11-25](https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4608.json)).
  241  
  242  **Exposure:** MiCollab 10.3 (10.3.0.18) and earlier whose AWV component external users can reach, including through a reverse proxy or MiVoice Border Gateway web proxy, which APEX says cannot be assumed to protect it ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)); Mitel assesses only supported versions and states no branch before 10.3 ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)).
  243  
  244  **Detection:** child processes of the AWV service, new files in the component's upload paths and unauthenticated requests to conferencing endpoints that carry shell metacharacters or XML payloads, which follow from the mechanisms the advisory names ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). APEX adds POSTs to AWV CGI scripts from unfamiliar sources followed by requests for new files in the web pictures directory, the LDAP connector account authenticating to many domain controllers, and system logs that suddenly shrink ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)). CERT-FR's indicator list adds an IP address, a hidden file in a Linux cache directory and Windows temp-directory files, among them two named for a memory dump and a registry hive ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).
  245  
  246  **Defender takeaway:** apply the patch now; where that waits, restrict external access to the AWV component, the mitigation Mitel names ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). APEX says patching alone will not close an intrusion that started earlier ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)), NCSC-NL adds that updated systems may also have been compromised ([NCSC-NL, 2026-12-01](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json)), and the actor filtered local logs: image the server first, patched or not, compare its logs with proxy and WAF logs, and treat a suspected compromise as a directory compromise by resetting the LDAP connector account and Kerberoastable service accounts ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)).
  247  
  248  ## Improvement — 2026-11-20T05:11:16Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 105 words, lines 248-251
  252  ## Update — 2026-11-26T05:05:30Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 151 words, lines 252-257
  258  ## Update — 2026-11-27T04:52:00Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 298 words, lines 258-263
  264  ## Update — 2026-12-02T12:04:39Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 191 words, lines 264-269
  270  ## Update — 2026-12-02T19:01:35Z
  271  
  272  CERT-FR published alert CERTFR-2026-ALE-018 on 2026-12-02 for the five AWV flaws and says, translated from French, that it knows of several compromises in which they were exploited ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)). Its indicator list holds a raw IP address and an sslip.io hostname, a hidden file in a Linux cache directory and, in the Windows temp directory, an executable, three batch scripts, a text file, an LSASS memory dump and a saved registry hive ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).
  273  
  274  CERT-FR names no actor, victim or flaw used, does not tie the checklist to one of the five CVEs, and repeats Mitel's interim measure of limiting access to the AWV component and the patch route through KB000129195, which CERT-FR says is obtained through a Mitel partner ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)). As of 2026-12-02 Mitel's advisory is unchanged at revision 2.0 ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)), so the affected range, the patch and the access restriction above stand.
  275  
  276  ## Update — 2026-12-06T14:55:25Z
  277  
  278  CERT-FR revised its alert on 2026-12-03 to add Mitel's MISA-2026-0015 of 2026-12-02: new vulnerabilities without CVE ids in MiCollab 10.3.0.18 and earlier and MiVoice Business Solution Virtual Instance R2.1.0.9-2 and earlier, which Mitel says are actively exploited, with fixes still pending and Mitel's KB000129466 configuration instructions and hardening scripts as the interim measure ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)). The alert's exploitation statement continues beyond what the 2026-12-02 update quoted: CERT-FR has strong suspicions that an automated agent was used in the compromises it knows of ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -9 +9 @@ discovered_at: "2026-11-18T05:11:00Z"
updated_at: [-"2026-12-02T19:01:35Z"-]{+"2026-12-06T14:55:25Z"+}
@@ -144,2 +144,2 @@ evidence:
  - quote: "CERT-FR is aware of several compromises in which these vulnerabilities were [-exploited"-]{+exploited, with strong suspicions that an automated agent was used"+}
    original: "Le CERT-FR a connaissance de plusieurs compromissions dans lesquelles ces vulnérabilités ont été [-exploitées."-]{+exploitées avec de forts soupçons de l'utilisation d'un agent automatisé."+}
@@ -149,2 +149,7 @@ verification: multi-source
sourcing_note: [->-]{+>-+}
  Mitel [-is the disclosing vendor for-]{+discloses+} its own [-product;-]{+flaws and+} CERT-FR and BSI restate [-its advisory. CISA's catalogue names no actor, victim, scale or flaw used, and Mitel's revision 2.0 makes no-]{+them, while+} exploitation [-statement;-]{+rests on+}
  Accenture APEX [-Labs is the single source for the exploitation details, from incident-response-]{+Labs'+} evidence [-at one victim and network telemetry at a second, and-]{+from two victims, which+} gives no flaw [-ids for them. EUVD's exploited-since date mirrors the listing and is not independent. CERT-FR and BSI word the affected range as versions before 10.3.0.18, while Mitel's page says 10.3 (10.3.0.18) and earlier-]{+ids, NCSC-NL's assessment of+}
{+  2026-12-01, which names CVE-2026-133323,+} and [-asks customers to upgrade-]{+CERT-FR's alert of 2026-12-02 (revised 2026-12-03),+}
{+  which ties its indicator list+} to [-that release and apply the patch, so the vendor's wording is followed. BSI's-]{+no single flaw. Mitel's advisory, at+} revision [-2 says active-]{+2.0 as of 2026-12-06, makes no+} exploitation [-was reported-]{+statement,+} and [-names no source for it. The-]{+the+} APEX
  page [-carries-]{+prints+} only "Published November [-2026";-]{+2026", so+} its 2026-11-24 date is the[-HTTP-] Last-Modified
  value[-first read, which the host sets at deploy time and so may not be the publication date. Mitel's text for the 10.0 flaw is garbled in the original ("requires could allow") and may have lost a stated precondition. The patch article sits behind Mitel's customer portal. NCSC-NL's revision of 2026-12-01 is a national CERT's claim and assessment from signals it does not detail, names no actor, victim or technique; Mitel's page, still at revision 2.0, says nothing on exploitation or on updated systems. CERT-FR's alert of 2026-12-02 is a national CERT's statement that it knows of several compromises; it names no actor, victim or vector, does not tie its indicator list to a victim or to one of-] the[-five flaws, and its-] page [-prints 2 December 2026 as the date of its-]{+carried when+} first [-and last version.-]{+read.+}
@@ -152 +157 @@ confidence: high
references: [-["2026-07-24/mitel-micollab-awv-unauth-command-injection"]-]{+["2026-07-24/mitel-micollab-awv-unauth-command-injection", "2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities"]+}
@@ -161 +166 @@ actions:
  - "On every MiCollab on 10.3 (10.3.0.18) or earlier whose AWV component was reachable from outside, including through a MiVoice Border Gateway web proxy and including servers already patched, take a forensic image first, then apply Mitel's patch KB000129195 (after moving to 10.3.0.18 where needed), restrict external access to the Audio, Web and Video Conferencing component, compare the server's logs with proxy and WAF logs, search the Windows hosts the server can reach for the temp-directory files CERT-FR lists,[-among them lsass.dmp and sec.hiv,-] and on any sign of compromise reset the LDAP connector account and any Kerberoastable service accounts and rotate administrator, SIP trunk and file-share credentials, because APEX Labs found exploitation before Mitel's advisory, root within about 30 minutes and directory credentials taken from the LDAP configuration, and NCSC-NL reports signals that updated systems may also have been compromised."
@@ -216,0 +222,11 @@ updates:
  {+- at: "2026-12-06T14:55:25Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      CERT-FR's alert, revised on 2026-12-03, adds Mitel's MISA-2026-0015: new exploited flaws without CVE+}
{+      ids or a fix yet in MiCollab 10.3.0.18 and earlier and MiVoice Business SVI R2.1.0.9-2 and earlier.+}
{+      CERT-FR also says it strongly suspects an automated agent was used in the compromises it knows of.+}
{+      The Windows files in the 2026-12-02 update are described by type, among them an LSASS memory dump+}
{+      and a saved registry hive, the action points to the temp-directory files CERT-FR lists, and the+}
{+      sourcing note states what each exploitation source ties to a flaw.+}
{+    fields: [body, evidence, references, sourcing_note, actions]+}
@@ -228 +244 @@ The fix is a patch for release 10.3 (10.3.0.18), delivered through knowledge-bas
**Detection:** child processes of the AWV service, new files in the component's upload paths and unauthenticated requests to conferencing endpoints that carry shell metacharacters or XML payloads, which follow from the mechanisms the advisory names ([Mitel, 2026-11-16](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012)). APEX adds POSTs to AWV CGI scripts from unfamiliar sources followed by requests for new files in the web pictures directory, the LDAP connector account authenticating to many domain controllers, and system logs that suddenly shrink ([Accenture APEX Labs, 2026-11-24](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)). CERT-FR's indicator list adds [-a raw-]{+an+} IP address, a hidden file in a Linux cache directory[-and, in the Windows temp directory, an executable, batch scripts-] and [-files-]{+Windows temp-directory files, among them two+} named [-lsass.dmp-]{+for a memory dump+} and [-sec.hiv-]{+a registry hive+} ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).
@@ -256 +272 @@ NCSC-NL names no actor, victim or technique and details none of the signals, so
CERT-FR published alert CERTFR-2026-ALE-018 on 2026-12-02 for the five AWV flaws and says, translated from French, that it knows of several compromises in which they were exploited ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)). Its indicator list holds a raw IP address and an sslip.io hostname, a hidden file in a Linux cache directory and, in the Windows temp directory, an executable, three batch scripts, a text file, {+an LSASS memory dump+} and [-files named lsass.dmp and sec.hiv-]{+a saved registry hive+} ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).
@@ -258,0 +275,4 @@ CERT-FR names no actor, victim or flaw used, does not tie the checklist to one o

{+## Update — 2026-12-06T14:55:25Z+}

{+CERT-FR revised its alert on 2026-12-03 to add Mitel's MISA-2026-0015 of 2026-12-02: new vulnerabilities without CVE ids in MiCollab 10.3.0.18 and earlier and MiVoice Business Solution Virtual Instance R2.1.0.9-2 and earlier, which Mitel says are actively exploited, with fixes still pending and Mitel's KB000129466 configuration instructions and hardening scripts as the interim measure ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)). The alert's exploitation statement continues beyond what the 2026-12-02 update quoted: CERT-FR has strong suspicions that an automated agent was used in the compromises it knows of ([CERT-FR, 2026-12-02](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/)).+}
