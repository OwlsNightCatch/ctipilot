# review entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 32/32, evidence 15/16, updates 9/10, sections 7/9 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: 'N-able N-central: 33 alleged flaws with public proof-of-concept code, 4EverAble2Shell (Apache Axis CVE-2026-90436) exploited, Hotfix 5 the current fix target'
    5  headline: 'N-central: servers to Hotfix 5, Agents and Probes to Hotfix 4; 4EverAble2Shell exploited, PoCs public'
    6  summary: 'An independent researcher published proof-of-concept code on 2026-11-08 and 2026-11-09 for what Huntress counts as 33 critical flaws in N-able''s N-central appliance, and a second disclosure on 2026-11-12 added 4EverAble2Shell, a chain through Apache Axis (CVE-2026-90436) that works against Hotfix 2 when the Legacy API is on and is exploited on at least 21 production servers, and Agent2Shell, SYSTEM commands on managed Windows endpoints. Hotfix 2 (build 2026.4.1.26, 2026-11-10) fixed seven CVE ids and Hotfix 3 (build 2026.4.1.39, 2026-11-16) fixes 17 more, hardens how Agents and Probes authenticate and blocks the Legacy API permanently, but N-able does not name either chain or say it is fixed; Huntress reports public proof-of-concept code for all 17 and no exploitation of them in its partners'' environments. Hotfix 4 (build 2026.4.1.40, 2026-11-20) builds on Hotfix 3, updates N-central''s Java for CVE-2026-114938 and re-enables remote control and Intune, and N-able tells customers to move every on-premises server and every Agent and Probe to it, including those upgraded for an earlier hotfix. Hotfix 5 (2026-12-07) fixes CVE-2026-125958 and eight newer ids, CVE-2026-148703 to CVE-2026-148710, for which N-able says proof-of-concept exploits are public, and N-able asks on-premises customers to upgrade their server to it, with no Agent or Probe upgrade required for that hotfix.'
    7  discovered_at: '2026-11-10T03:51:00Z'
    8  updated_at: "2026-12-11T04:43:08Z"
    9  event_date: '2026-11-09'
   10  run_id: 2026-11-10T0255Z-intel
   11  priority: high
   12  immediate_action: null
   13  tags:
   14    - vulnerabilities
   15    - supply-chain
   16    - rce
   17    - pre-auth
   18    - poc-public
   19    - actively-exploited
   20    - cisa-kev
   21    - patch-available
   22  regions:
   23    - global
   24  sectors:
   25    - technology
   26  entities:
   27    - incident:n-able-n-central-able2shell-disclosure-2026-11
   28  techniques:
   29    - T1190
   30    - T1059
   31    - T1068
   32    - T1136
   33    - T1552
   34    - T1070
   35    - T1070.004
   36    - T1105
   37    - T1496.001
   38    - T1543.002
   39    - T1053.003
   40    - T1072
   41  affected_products:
   42    - N-able N-central
   43    - Apache Axis
   44  cves:
   45    - id: CVE-2026-125883
   46      cvss: '9.3'
   47      epss: null
   48      type: logic-flaw
   49      vector: zero-click
   50      auth: pre-auth
   51      status:
   52        - poc-public
   53        - patch-available
   54      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); multiple XML external entity flaws'
   55      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
   56    - id: CVE-2026-125881
   57      cvss: '9.3'
   58      epss: null
   59      type: ssrf
   60      vector: zero-click
   61      auth: pre-auth
   62      status:
   63        - poc-public
   64        - patch-available
   65      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); schema-hint SSRF through service-import schema validation'
   66      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
   67    - id: CVE-2026-125878
   68      cvss: '8.7'
   69      epss: null
   70      type: rce
   71      vector: zero-click
   72      auth: post-auth
   73      status:
   74        - poc-public
   75        - patch-available
   76      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); multiple OGNL injection flaws per Huntress'
   77      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
   78    - id: CVE-2026-125882
   79      cvss: '8.6'
   80      epss: null
   81      type: path-traversal
   82      vector: zero-click
   83      auth: admin-required
   84      status:
   85        - poc-public
   86        - patch-available
   87      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); remote code execution through a file-repository upload path traversal per Huntress'
   88      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
   89    - id: CVE-2026-125879
   90      cvss: '8.6'
   91      epss: null
   92      type: priv-esc
   93      vector: local
   94      auth: admin-required
   95      status:
   96        - poc-public
   97        - patch-available
   98      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); local privilege escalation to root through a writable syslog-ng configuration per Huntress'
   99      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
  100    - id: CVE-2026-91000
  101      cvss: '8.4'
  102      epss: null
  103      type: priv-esc
  104      vector: local
  105      auth: post-auth
  106      status:
  107        - poc-public
  108        - patch-available
  109      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 2026.4.1); insecure inter-process channels lead to local privilege escalation per Huntress'
  110      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
  111    - id: CVE-2026-125880
  112      cvss: '8.3'
  113      epss: null
  114      type: xss
  115      vector: user-interaction
  116      auth: admin-required
  117      status:
  118        - poc-public
  119        - patch-available
  120      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); stored XSS through patch metadata in an administrator context per Huntress'
  121      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
  122    - id: CVE-2026-90436
  123      cvss: null
  124      epss: null
  125      type: deserialization
  126      vector: zero-click
  127      auth: pre-auth
  128      status:
  129        - exploited
  130        - cisa-kev
  131        - mitigation-only
  132      affected: Apache Axis 1.x through 1.4 as embedded in on-premises N-central with the Legacy API turned on and reachable, builds through 2026.4.1.26 (Hotfix 2)
  133      fixed: 'Hotfix 3 (build 2026.4.1.39) blocks the Legacy API that the chain needs permanently, but N-able does not say it fixes the Axis flaw, and the Apache Axis project offers a source patch but does not expect to release an Axis 1.x fix'
  134    - id: CVE-2026-129271
  135      cvss: '8.5'
  136      epss: null
  137      type: priv-esc
  138      vector: local
  139      auth: post-auth
  140      status:
  141        - poc-public
  142        - patch-available
  143      affected: 'N-central Patch Management Component before 2.14.4.5829 per the CNA record; Patch Management Engine local privilege escalation through attacker-controlled metadata'
  144      fixed: 'Patch Management Component 2.14.4.5829 or later; N-able lists the id under N-central 2026.4 Hotfix 3, build 2026.4.1.39'
  145    - id: CVE-2026-129272
  146      cvss: '9.3'
  147      epss: null
  148      type: auth-bypass
  149      vector: zero-click
  150      auth: pre-auth
  151      status:
  152        - poc-public
  153        - patch-available
  154      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); appliance authentication to an agent-facing API with a predictable credential, which lets an unauthenticated attacker impersonate an appliance'
  155      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  156    - id: CVE-2026-129273
  157      cvss: '8.6'
  158      epss: null
  159      type: rce
  160      vector: zero-click
  161      auth: admin-required
  162      status:
  163        - poc-public
  164        - patch-available
  165      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); Audit Export setting injected into the syslog configuration, command execution as root by a product administrator'
  166      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  167    - id: CVE-2026-129274
  168      cvss: '8.7'
  169      epss: null
  170      type: auth-bypass
  171      vector: zero-click
  172      auth: pre-auth
  173      status:
  174        - poc-public
  175        - patch-available
  176      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); ServerMMS2 RemoteExecutionTaskSubmit without authentication, forged task results for any customer'
  177      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  178    - id: CVE-2026-129275
  179      cvss: '8.2'
  180      epss: null
  181      type: info-disclosure
  182      vector: zero-click
  183      auth: pre-auth
  184      status:
  185        - poc-public
  186        - patch-available
  187      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); repositoryItemGet without authentication, download of any customer''s Automation Manager policy with embedded scripts and parameters'
  188      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  189    - id: CVE-2026-129276
  190      cvss: '6.9'
  191      epss: null
  192      type: auth-bypass
  193      vector: zero-click
  194      auth: pre-auth
  195      status:
  196        - poc-public
  197        - patch-available
  198      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); ServerMMS2 AssetDiscoSimplifiedInfoSubmit without authentication, overwrite of asset data'
  199      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  200    - id: CVE-2026-129277
  201      cvss: '6.9'
  202      epss: null
  203      type: auth-bypass
  204      vector: zero-click
  205      auth: pre-auth
  206      status:
  207        - poc-public
  208        - patch-available
  209      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); MaintActionGet without authentication, read and cancel of pending maintenance actions'
  210      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  211    - id: CVE-2026-129278
  212      cvss: '6.9'
  213      epss: null
  214      type: auth-bypass
  215      vector: zero-click
  216      auth: pre-auth
  217      status:
  218        - poc-public
  219        - patch-available
  220      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); remoteControlMSPAStartEndTimeSubmit without authentication, alteration of Take Control task state, times and audit log entries'
  221      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  222    - id: CVE-2026-129279
  223      cvss: '6.9'
  224      epss: null
  225      type: info-disclosure
  226      vector: zero-click
  227      auth: pre-auth
  228      status:
  229        - poc-public
  230        - patch-available
  231      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); password reset responses that distinguish valid accounts, user enumeration'
  232      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  233    - id: CVE-2026-129280
  234      cvss: '9.3'
  235      epss: null
  236      type: auth-bypass
  237      vector: zero-click
  238      auth: pre-auth
  239      status:
  240        - poc-public
  241        - patch-available
  242      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); ServerUI and ServerUI2 SOAP operations that do not verify session, permissions or customer scope, in some cases without authentication'
  243      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  244    - id: CVE-2026-129281
  245      cvss: '8.5'
  246      epss: null
  247      type: priv-esc
  248      vector: zero-click
  249      auth: post-auth
  250      status:
  251        - poc-public
  252        - patch-available
  253      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); view-only users can write device execution configuration that the Windows agent acts on'
  254      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  255    - id: CVE-2026-129282
  256      cvss: '8.7'
  257      epss: null
  258      type: rce
  259      vector: zero-click
  260      auth: post-auth
  261      status:
  262        - poc-public
  263        - patch-available
  264      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); test email delivery passes option characters to the mail program, argument injection by an authenticated attacker'
  265      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  266    - id: CVE-2026-129283
  267      cvss: '7.1'
  268      epss: null
  269      type: info-disclosure
  270      vector: zero-click
  271      auth: post-auth
  272      status:
  273        - poc-public
  274        - patch-available
  275      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); XML external entity injection in the custom service import, file read and outbound requests by an authenticated attacker'
  276      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  277    - id: CVE-2026-129284
  278      cvss: '5.3'
  279      epss: null
  280      type: ssrf
  281      vector: zero-click
  282      auth: post-auth
  283      status:
  284        - poc-public
  285        - patch-available
  286      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); Report Manager and Data Export settings connect to arbitrary hosts, loopback and internal addresses included'
  287      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  288    - id: CVE-2026-129285
  289      cvss: '5.3'
  290      epss: null
  291      type: logic-flaw
  292      vector: zero-click
  293      auth: post-auth
  294      status:
  295        - poc-public
  296        - patch-available
  297      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); XMPP action responses not tied to the appliance that received the request, forged responses between appliances'
  298      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  299    - id: CVE-2026-129286
  300      cvss: '9.2'
  301      epss: null
  302      type: path-traversal
  303      vector: zero-click
  304      auth: pre-auth
  305      status:
  306        - poc-public
  307        - patch-available
  308      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); software update metadata version and download location not validated, file write and code execution as the service account by an attacker who can supply the metadata'
  309      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  310    - id: CVE-2026-129287
  311      cvss: '8.3'
  312      epss: null
  313      type: info-disclosure
  314      vector: zero-click
  315      auth: pre-auth
  316      status:
  317        - poc-public
  318        - patch-available
  319      affected: 'N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); XML external entity injection in software repository files, file read and outbound requests by an attacker who can supply the files'
  320      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  321    - id: CVE-2026-125958
  322      cvss: '7.5'
  323      epss: null
  324      type: priv-esc
  325      vector: zero-click
  326      auth: admin-required
  327      status:
  328        - poc-public
  329        - patch-available
  330      affected: "N-central appliances that accept an .nsp update package from an authenticated administrator; N-able's CNA record says N-central through 24.6.1, while Rapid7 says every version before 2026.4.1.57 is vulnerable (CVSS 4.0 7.5 per both)"
  331      fixed: N-central 2026.4 Hotfix 5 (version 2026.4.1.57 per Rapid7), released 2026-12-07, which N-able's blog lists among the CVEs it addresses
  332    - id: CVE-2026-148703
  333      cvss: '8.7'
  334      epss: null
  335      type: sqli
  336      vector: zero-click
  337      auth: post-auth
  338      status:
  339        - poc-public
  340        - patch-available
  341      affected: 'N-central before 2026.4.1 HF5 (CNA wording); the device filter import does not validate filter column names, so a low-privileged user runs SQL against the N-central database'
  342      fixed: N-central 2026.4 Hotfix 5
  343    - id: CVE-2026-148704
  344      cvss: '8.6'
  345      epss: null
  346      type: rce
  347      vector: zero-click
  348      auth: admin-required
  349      status:
  350        - poc-public
  351        - patch-available
  352      affected: 'N-central before 2026.4.1 HF5 (CNA wording); root scripts use the stored UI Port setting unvalidated, so an attacker who can modify it runs operating system commands as root'
  353      fixed: N-central 2026.4 Hotfix 5
  354    - id: CVE-2026-148705
  355      cvss: '8.7'
  356      epss: null
  357      type: rce
  358      vector: zero-click
  359      auth: post-auth
  360      status:
  361        - poc-public
  362        - patch-available
  363      affected: 'N-central before 2026.4.1 HF5 (CNA wording); web interface functions evaluate user text as OGNL expressions, an authenticated attacker writes files and runs code as the service account'
  364      fixed: N-central 2026.4 Hotfix 5
  365    - id: CVE-2026-148706
  366      cvss: '8.7'
  367      epss: null
  368      type: rce
  369      vector: zero-click
  370      auth: post-auth
  371      status:
  372        - poc-public
  373        - patch-available
  374      affected: 'N-central before 2026.4.1 HF5 (CNA wording); a profile setting loads a Java class named by its stored value type, which a low-privileged user can change, giving code execution as the service account'
  375      fixed: N-central 2026.4 Hotfix 5
  376    - id: CVE-2026-148707
  377      cvss: '8.6'
  378      epss: null
  379      type: rce
  380      vector: zero-click
  381      auth: admin-required
  382      status:
  383        - poc-public
  384        - patch-available
  385      affected: 'N-central before 2026.4.1 HF5 (CNA wording); custom branding passes user values unvalidated to the LESS stylesheet compiler, so an attacker who can edit branding settings runs code on the server'
  386      fixed: N-central 2026.4 Hotfix 5
  387    - id: CVE-2026-148708
  388      cvss: '8.6'
  389      epss: null
  390      type: priv-esc
  391      vector: zero-click
  392      auth: post-auth
  393      status:
  394        - poc-public
  395        - patch-available
  396      affected: 'N-central before 2026.4.1 HF5 (CNA wording); missing permission checks on the outbound mail relay and disk diagnostics pages and on automation policy information, so a low-privileged user changes mail relay settings and reads other customers automation policies'
  397      fixed: N-central 2026.4 Hotfix 5
  398    - id: CVE-2026-148709
  399      cvss: '6.3'
  400      epss: null
  401      type: xss
  402      vector: user-interaction
  403      auth: pre-auth
  404      status:
  405        - poc-public
  406        - patch-available
  407      affected: 'N-central before 2026.4.1 HF5 (CNA wording); reflected cross-site scripting in several web interface pages and a main panel loader that accepts another origin, script runs in the browser of an authenticated user who opens a crafted link'
  408      fixed: N-central 2026.4 Hotfix 5
  409    - id: CVE-2026-148710
  410      cvss: '6.3'
  411      epss: null
  412      type: xss
  413      vector: user-interaction
  414      auth: post-auth
  415      status:
  416        - poc-public
  417        - patch-available
  418      affected: 'N-central before 2026.4.1 HF5 (CNA wording); stored text, including device and agent data and PSA integration data, is shown as HTML, script runs in the browser of an authenticated user who views the page'
  419      fixed: N-central 2026.4 Hotfix 5
  420  sources:
        … 32 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 421-548
  549  closed_sources: []
  550  evidence:
        … 15 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 551-595
  596    - quote: "On December 7, 2026, the vendor released N-central 2026.4 Hotfix 5 (version 2026.4.1.57), which remediates CVE-2026-125958. All versions of N-central prior to 2026.4.1.57 are vulnerable."
  597      publisher: Rapid7
  598      source_url: https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/
  599  verification: multi-source
  600  sourcing_note: >
  601    N-able's release notes and blog posts, cited directly, carry the builds, scope and upgrade order,
  602    and the CVE descriptions are Huntress's, with CVSS 4.0 scores and affected versions from N-able's
  603    CNA records in ENISA's database. The 33-flaw count and every technical claim are the researcher's
  604    and unvalidated, and exploitation of the second chain rests on Huntback's mining-pool count and
  605    Previdian's honeypot as BleepingComputer and Tenable report them.
  606  confidence: medium
  607  references:
  608    - 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  609    - 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  610    - 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain
  611  deep_dive: false
  612  deep_dive_category: null
  613  org_triage: null
  614  classification:
  615    reliability: B
  616    credibility: 2
  617  watchlist_hit: false
  618  actions:
  619    - Upgrade every on-premises N-central server to 2026.4 Hotfix 5 and every Agent and Probe to 2026.4.1.40 even if upgraded for an earlier hotfix.
  620  updates:
  621  … 2026-11-11T03:49:03Z update: N-able released N-central 2026.4 Hotfix 2 (build 2026.4.1.26) on 2026-11-10 with seven CVE ids, which replaces the entry's statements that no fix, no CVE ids and no affected or fixed builds existed, and reports scanning activity associated with the public proof-of-concept code but no evidence of successful exploitation; on-premises servers must be upgraded and every Agent and Probe upgraded too.
  636  … 2026-11-13T03:54:38Z update: The researcher's second exploit set, 4EverAble2Shell, chains Apache Axis CVE-2026-90436 with a root escalation, works against Hotfix 2 when the Legacy API is on and is exploited on at least 21 production servers per Huntback, with attempts recorded on Previdian's honeypot; N-able has no fix yet and says it has seen no signs of compromise.
  654  … 2026-11-14T04:00:03Z update: N-able confirmed via Huntress that Agent2Shell, the researcher's other chain set that gives an unauthenticated attacker SYSTEM commands on managed Windows endpoints, also needs the non-default Legacy API, and N-able has published indicators of compromise for customers that have not disabled it; N-able still has no fix, and its earlier statement that it saw no signs of compromise predates the indicators.
  664  … 2026-11-15T15:01:23Z correction internal: N-able requires every customer to upgrade Agents and Probes and recommends Agents first; the summary and the 2026-11-11 section no longer present the order as mandatory.
  672  … 2026-11-18T05:12:35Z update: N-able released Hotfix 3 (build 2026.4.1.39, 2026-11-16): 17 more CVE ids fixed, Agent and Probe authentication hardened, the Legacy API permanently blocked, and every Agent and Probe must be upgraded even from Hotfix 2. N-able does not say Hotfix 3 fixes 4EverAble2Shell or Agent2Shell, and Huntress reports public proof-of-concept code for all 17 ids.
  681  … 2026-11-22T14:52:29Z update: CISA listed the Apache Axis flaw CVE-2026-90436 behind 4EverAble2Shell as exploited on 2026-11-18. N-able's remediation page reads agent impersonation more narrowly than Huntress reads Agent2Shell: it needs an existing foothold on an endpoint and yields only what an agent receives.
  689  … 2026-12-01T04:40:56Z update: Rapid7 disclosed CVE-2026-125958 on 2026-11-30, the third flaw of its unauthenticated root chain: an N-central administrator can upload an unsigned update package that runs as root, N-able's advisory lists no resolution per Rapid7, and a public proof of concept chains it with CVE-2026-86206 and CVE-2026-86207 against a 2026.3.1.10 appliance.
  698  … 2026-12-06T14:54:49Z update: N-able's Hotfix 4 (build 2026.4.1.40, 2026-11-20) is now the target for on-premises servers and for every Agent and Probe, and N-able confirmed on 2026-12-02 that CVE-2026-125958 is distinct from CVE-2026-129271 and will be fixed in Hotfix 5. N-able itself says it temporarily disabled the Intune integration and direct Remote Control, and Tenable's revised FAQ no longer says N-able had no fix for the new exploits.
  708  … 2026-12-11T04:43:08Z update: N-able released N-central 2026.4 Hotfix 5 on 2026-12-07, fixing CVE-2026-125958 and eight newer ids, CVE-2026-148703 to CVE-2026-148710, for which N-able says proof-of-concept exploits are public. On-premises customers upgrade the server to Hotfix 5 with no Agent or Probe upgrade required, and, as of 2026-12-09, N-able has no definitive indicator-of-compromise procedure for them.
  717    - at: "2026-12-13T15:17:19Z"
  718      run_id: 2026-12-13T1406Z-audit
  719      type: correction
  720      summary: >
  721        Rapid7's revised CVE-2026-125958 post says Hotfix 5 (2026.4.1.57) remediates the upgrade-package
  722        flaw and every N-central version before it is vulnerable, and records N-able's 2026-12-02 answer
  723        that CVE-2026-129271 is a distinct flaw; the 2026-12-01 section no longer calls the remediation and
  724        the affected range unconfirmed.
  725      fields: [body, cves, sourcing_note, evidence]
  726  migrated_from: null
  727  ---
  728  An independent researcher published what Huntress counts as 33 critical flaws in the N-central appliance, chaining into four exploits, and N-able took its hosted environments offline on 2026-11-09 ([Huntress, 2026-11-09](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  729  
  730  On 2026-11-10 N-able released N-central 2026.4 Hotfix 2, build 2026.4.1.26, for which Huntress lists seven CVE ids ([N-able, 2026-11-10](https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/); [Huntress, 2026-11-10](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains); [N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122942); [N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122961)).
  731  
  732  On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthenticated command execution as root that requires the Legacy API to be enabled, per BleepingComputer; it chains CVE-2026-90436, an Apache Axis 1.x deserialization flaw for which Apache does not expect a fix, with a root escalation in N-central's maintenance helper ([BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/); [Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12); [Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)). Huntback counts at least 21 servers, 19 of them on Hotfix 2, in North America, South Africa and Europe but not Switzerland, and Previdian's sensors recorded attempts at the chain ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009)). Agent2Shell is a set of more than ten issues in how the server talks to Windows Agents and Probes, two chains of which let an unauthenticated attacker who can reach the server run commands as SYSTEM on managed endpoints; N-able confirmed it also requires the non-default Legacy API ([The Hacker News, 2026-11-12](https://thehackernews.com/2026/11/new-n-central-exploits-work-against.html); [Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). N-able has published indicators of compromise for customers that have not disabled the Legacy API ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). Hotfix 3 of 2026-11-16 fixes 17 more CVE ids, hardens how Agents and Probes authenticate and blocks the Legacy API permanently, without naming 4EverAble2Shell or Agent2Shell or saying either is fixed ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)); Huntress reports public proof-of-concept code for all 17 and no exploitation of them in its partners' environments ([Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  733  
  734  **Exposure:** an on-premises N-central server, yours or an IT provider's, below Hotfix 5 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151498)), and for the second set any build up to Hotfix 2 when the Legacy API, off by default, is on and reachable ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)); an Agent or Probe not on Hotfix 3 can be impersonated ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)). A compromised server reaches the systems N-central manages ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)).
  735  
  736  **Detection:** in N-central's authentication and audit logs from 2026-11-08 onward, unexpected logins, new administrator accounts and changes to stored credentials or API integrations; on managed endpoints, unscheduled software deployments, scripts and remote-control sessions ([Huntress, 2026-11-09](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains); [Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). For 4EverAble2Shell, Huntback names POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file path, a systemd unit or cron entry relaunching a miner and a hidden miner directory under /tmp or /var/tmp ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)). Huntress's Agent2Shell indicators are static analysis only: SYSTEM PowerShell with an encoded command spawned by the Agent, where an Agent child PowerShell is common and the command is what matters ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  737  
  738  **Defender takeaway:** upgrade on-premises servers to Hotfix 5 ([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)), then every Agent and Probe to Hotfix 4's build 2026.4.1.40 ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)), and, on a server not yet upgraded, confirm the Legacy API is disabled and not internet-reachable, because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)); treat a hit as a full compromise and rotate the administrator, service and integration credentials the platform holds where activity looks unauthorised ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). Ask each IT provider managing your endpoints through N-central whether its on-premises server is upgraded.
  739  
  740  ## Update — 2026-11-11T03:49:03Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 119 words, lines 740-743
  744  ## Update — 2026-11-13T03:54:38Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 117 words, lines 744-747
  748  ## Update — 2026-11-14T04:00:03Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 200 words, lines 748-751
  752  ## Update — 2026-11-18T05:12:35Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 327 words, lines 752-759
  760  ## Update — 2026-11-22T14:52:29Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 91 words, lines 760-763
  764  ## Update — 2026-12-01T04:40:56Z
  765  
  766  Rapid7 disclosed CVE-2026-125958 on 2026-11-30, the third flaw of an unauthenticated root code-execution chain it reported to N-able in August; CVE-2026-86206 and CVE-2026-86207, the first two, were fixed in N-central 2026.3 Hotfix 3 in September ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)). CVE-2026-125958 (CWE-494, CVSS 4.0 7.5) is a package-authenticity flaw in the upgrade worker: an authenticated administrator uploads an .nsp update package through the version-management upload endpoint and starts it through the upgrade endpoint, the worker checks the archive against a checksum file taken from the same package and never verifies a vendor signature, and it then runs the package's upgrade script as root ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)). Rapid7 published a proof of concept that chains the three flaws into unauthenticated root code execution against a 2026.3.1.10 appliance and records that a third party had publicly disclosed the same issue by 2026-11-09 ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)). It also asked N-able on 2026-11-25 whether CVE-2026-129271, the patch-management local privilege escalation that N-able lists under Hotfix 3 ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)), duplicates it; its post, updated to reflect Hotfix 5 of 2026-12-07, records N-able's answer of 2026-12-02 that the two are distinct flaws with distinct root causes ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)). N-able's own CVE record says N-central through 24.6.1 ([N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122957)), while the updated Rapid7 post says Hotfix 5, version 2026.4.1.57, remediates the flaw and every N-central version before it is vulnerable ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)).
  767  
  768  ## Update — 2026-12-06T14:54:49Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 128 words, lines 768-771
  772  ## Update — 2026-12-11T04:43:08Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 356 words, lines 772-779
  780  ## Correction — 2026-12-13T15:17:19Z
  781  
  782  Rapid7's CVE-2026-125958 post, updated after N-able released Hotfix 5 on 2026-12-07, says N-central 2026.4 Hotfix 5, version 2026.4.1.57, remediates the flaw, and every N-central version before 2026.4.1.57 is vulnerable ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)). Its timeline adds that N-able answered on 2026-12-02 that CVE-2026-129271 and CVE-2026-125958 are distinct flaws with distinct root causes ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)). The 2026-12-01 section said the remediation and the affected range were unconfirmed; it now gives Rapid7's current statements.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -330 +330 @@ cves:
… administrator; N-able's CNA record says N-central through 24.6.1, while Rapid7 [-demonstrated the chain on 2026.3.1.10-]{+says every version before 2026.4.1.57 is vulnerable+} (CVSS 4.0 7.5 per both)"
@@ -596 +596 @@ evidence:
  - quote: [-but has not confirmed if remediation is available or not.-]{+"On December 7, 2026, the vendor released N-central 2026.4 Hotfix 5 (version 2026.4.1.57), which remediates CVE-2026-125958. All versions of N-central prior to 2026.4.1.57 are vulnerable."+}
@@ -600 +600,6 @@ verification: multi-source
sourcing_note: [-'N-able''s-]{+>+}
{+  N-able's+} release notes {+and blog posts, cited directly,+} carry the builds, scope and upgrade [-order;-]{+order,+}
{+  and+} the CVE descriptions are [-Huntress''s,-]{+Huntress's,+} with CVSS 4.0 scores and affected versions from [-N-able''s-]{+N-able's+}
  CNA records in [-ENISA''s-]{+ENISA's+} database. The 33-flaw count and every technical claim are the [-researcher''s-]{+researcher's+}
  and [-unvalidated; BleepingComputer dates the repository to the evening of 8 November, Censys the disclosure to 8 November-]{+unvalidated,+} and [-the proof of concept to 9 November. Exploitation-]{+exploitation+} of the second chain rests on [-Huntback''s-]{+Huntback's+} mining-pool count and
  [-Previdian''s-]{+Previdian's+} honeypot as BleepingComputer and Tenable [-report, the proof-of-concept claim for the 17 new ids on Huntress alone, and N-able''s statements are as those sources relay them.'-]{+report them.+}
@@ -711,0 +717,9 @@ updates:
  {+- at: "2026-12-13T15:17:19Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Rapid7's revised CVE-2026-125958 post says Hotfix 5 (2026.4.1.57) remediates the upgrade-package+}
{+      flaw and every N-central version before it is vulnerable, and records N-able's 2026-12-02 answer+}
{+      that CVE-2026-129271 is a distinct flaw; the 2026-12-01 section no longer calls the remediation and+}
{+      the affected range unconfirmed.+}
{+    fields: [body, cves, sourcing_note, evidence]+}
@@ -752 +766 @@ CISA added the Apache Axis flaw CVE-2026-90436 to its Known Exploited Vulnerabil
… three flaws into unauthenticated root code execution against a 2026.3.1.10 [-appliance, says N-able has published an advisory but has not confirmed whether remediation is available,-]{+appliance+} and records that a third party had publicly disclosed the … escalation that N-able lists under Hotfix 3 ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)), duplicates [-it, and-]{+it;+} its [-page-]{+post, updated to reflect Hotfix 5 of 2026-12-07,+} records [-no-]{+N-able's+} answer {+of 2026-12-02 that the two are distinct flaws with distinct root causes+} ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)).[-The sources disagree on the affected range:-] N-able's own CVE record says N-central through 24.6.1 ([N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122957)), while {+the updated+} Rapid7 [-demonstrated-]{+post says Hotfix 5, version 2026.4.1.57, remediates+} the [-chain on 2026.3.1.10-]{+flaw+} and [-tells customers to contact N-able about their exposure ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)), so whether builds after 2026.3 Hotfix 3 are affected-]{+every N-central version before it+} is [-unconfirmed.-]{+vulnerable ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)).+}
@@ -764,0 +779,4 @@ As of 2026-12-09 N-able has not yet published a definitive indicator-of-compromi

{+## Correction — 2026-12-13T15:17:19Z+}

{+Rapid7's CVE-2026-125958 post, updated after N-able released Hotfix 5 on 2026-12-07, says … (70 words, whole in the current state above) … and the affected range were unconfirmed; it now gives Rapid7's current statements.+}
