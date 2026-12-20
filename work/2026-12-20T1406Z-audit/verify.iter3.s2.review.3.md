# review entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 32/46, evidence 16/16, updates 10/11, sections 8/10 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: >
    5    N-able N-central: 33 alleged flaws with public PoCs, 4EverAble2Shell (CVE-2026-90436) exploited,
    6    N-able says 2026.4.2 completes the November 9 fixes
    7  headline: 'N-central: servers via Hotfix 5 to 2026.4.2, Agents and Probes to 2026.4.2.8; 4EverAble2Shell exploited, PoCs public'
    8  summary: 'An independent researcher published proof-of-concept code in November 2026 for what Huntress counts as 33 critical flaws in N-able''s N-central appliance, and a second disclosure added 4EverAble2Shell, a chain through Apache Axis (CVE-2026-90436) that Huntback reports exploited on at least 21 production servers, and Agent2Shell, SYSTEM commands on managed Windows endpoints. After Hotfixes 2 to 5 (2026-11-10 to 2026-12-07), N-able released N-central 2026.4.2 on 2026-12-14 and says it completes the remediation of the issues reported in the November 9 disclosures: servers move through Hotfix 5 (build 2026.4.1.57) to 2026.4.2, and every Agent and Probe to 2026.4.2.8.'
    9  discovered_at: '2026-11-10T03:51:00Z'
   10  updated_at: "2026-12-20T15:39:57Z"
   11  event_date: '2026-11-09'
   12  run_id: 2026-11-10T0255Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags:
   16    - vulnerabilities
   17    - supply-chain
   18    - rce
   19    - pre-auth
   20    - poc-public
   21    - actively-exploited
   22    - cisa-kev
   23    - patch-available
   24  regions:
   25    - global
   26  sectors:
   27    - technology
   28  entities:
   29    - incident:n-able-n-central-able2shell-disclosure-2026-11
   30  techniques:
   31    - T1190
   32    - T1059
   33    - T1068
   34    - T1136
   35    - T1552
   36    - T1070
   37    - T1070.004
   38    - T1105
   39    - T1496.001
   40    - T1543.002
   41    - T1053.003
   42    - T1072
   43  affected_products:
   44    - N-able N-central
   45    - Apache Axis
   46  cves:
   47    - id: CVE-2026-125883
   48      cvss: '9.3'
   49      epss: null
   50      type: logic-flaw
   51      vector: zero-click
   52      auth: pre-auth
   53      status:
   54        - poc-public
   55        - patch-available
   56      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); multiple XML external entity flaws'
   57      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
   58    - id: CVE-2026-125881
   59      cvss: '9.3'
   60      epss: null
   61      type: ssrf
   62      vector: zero-click
   63      auth: pre-auth
   64      status:
   65        - poc-public
   66        - patch-available
   67      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); schema-hint SSRF through service-import schema validation'
   68      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
   69    - id: CVE-2026-125878
   70      cvss: '8.7'
   71      epss: null
   72      type: rce
   73      vector: zero-click
   74      auth: post-auth
   75      status:
   76        - poc-public
   77        - patch-available
   78      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); multiple OGNL injection flaws per Huntress'
   79      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
   80    - id: CVE-2026-125882
   81      cvss: '8.6'
   82      epss: null
   83      type: path-traversal
   84      vector: zero-click
   85      auth: admin-required
   86      status:
   87        - poc-public
   88        - patch-available
   89      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); remote code execution through a file-repository upload path traversal per Huntress'
   90      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
   91    - id: CVE-2026-125879
   92      cvss: '8.6'
   93      epss: null
   94      type: priv-esc
   95      vector: local
   96      auth: admin-required
   97      status:
   98        - poc-public
   99        - patch-available
  100      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); local privilege escalation to root through a writable syslog-ng configuration per Huntress'
  101      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
  102    - id: CVE-2026-91000
  103      cvss: '8.4'
  104      epss: null
  105      type: priv-esc
  106      vector: local
  107      auth: post-auth
  108      status:
  109        - poc-public
  110        - patch-available
  111      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 2026.4.1); insecure inter-process channels lead to local privilege escalation per Huntress'
  112      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
  113    - id: CVE-2026-125880
  114      cvss: '8.3'
  115      epss: null
  116      type: xss
  117      vector: user-interaction
  118      auth: admin-required
  119      status:
  120        - poc-public
  121        - patch-available
  122      affected: 'N-central before 2026.4 Hotfix 2 (CNA wording: before 26.4.1); stored XSS through patch metadata in an administrator context per Huntress'
  123      fixed: N-central 2026.4 Hotfix 2, build 2026.4.1.26
  124    - id: CVE-2026-90436
  125      cvss: null
  126      epss: null
  127      type: deserialization
  128      vector: zero-click
  129      auth: pre-auth
  130      status:
  131        - exploited
  132        - cisa-kev
  133        - mitigation-only
  134      affected: Apache Axis 1.x through 1.4 as embedded in on-premises N-central with the Legacy API turned on and reachable, builds through 2026.4.1.26 (Hotfix 2)
  135      fixed: 'Hotfix 3 (build 2026.4.1.39) blocks the Legacy API that the chain needs permanently, but N-able does not say it fixes the Axis flaw, and the Apache Axis project offers a source patch but does not expect to release an Axis 1.x fix'
  136    - id: CVE-2026-129271
  137      cvss: '8.5'
  138      epss: null
  139      type: priv-esc
  140      vector: local
  141      auth: post-auth
  142      status:
  143        - poc-public
  144        - patch-available
  145      affected: 'N-central Patch Management Component before 2.14.4.5829 per the CNA record; Patch Management Engine local privilege escalation through attacker-controlled metadata'
  146      fixed: 'Patch Management Component 2.14.4.5829 or later; N-able lists the id under N-central 2026.4 Hotfix 3, build 2026.4.1.39'
  147    - id: CVE-2026-129272
  148      cvss: '9.3'
  149      epss: null
  150      type: auth-bypass
  151      vector: zero-click
  152      auth: pre-auth
  153      status:
  154        - poc-public
  155        - patch-available
  156      affected: 'N-central builds before 2026.4 Hotfix 3; appliance authentication to an agent-facing API with a predictable credential, which lets an unauthenticated attacker impersonate an appliance'
  157      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  158    - id: CVE-2026-129273
  159      cvss: '8.6'
  160      epss: null
  161      type: rce
  162      vector: zero-click
  163      auth: admin-required
  164      status:
  165        - poc-public
  166        - patch-available
  167      affected: 'N-central builds before 2026.4 Hotfix 3; Audit Export setting injected into the syslog configuration, command execution as root by a product administrator'
  168      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  169    - id: CVE-2026-129274
  170      cvss: '8.7'
  171      epss: null
  172      type: auth-bypass
  173      vector: zero-click
  174      auth: pre-auth
  175      status:
  176        - poc-public
  177        - patch-available
  178      affected: 'N-central builds before 2026.4 Hotfix 3; ServerMMS2 RemoteExecutionTaskSubmit without authentication, forged task results for any customer'
  179      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  180    - id: CVE-2026-129275
  181      cvss: '8.2'
  182      epss: null
  183      type: info-disclosure
  184      vector: zero-click
  185      auth: pre-auth
  186      status:
  187        - poc-public
  188        - patch-available
  189      affected: 'N-central builds before 2026.4 Hotfix 3; repositoryItemGet without authentication, download of any customer''s Automation Manager policy with embedded scripts and parameters'
  190      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  191    - id: CVE-2026-129276
  192      cvss: '6.9'
  193      epss: null
  194      type: auth-bypass
  195      vector: zero-click
  196      auth: pre-auth
  197      status:
  198        - poc-public
  199        - patch-available
  200      affected: 'N-central builds before 2026.4 Hotfix 3; ServerMMS2 asset data submission without authentication, overwrite of asset data'
  201      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  202    - id: CVE-2026-129277
  203      cvss: '6.9'
  204      epss: null
  205      type: auth-bypass
  206      vector: zero-click
  207      auth: pre-auth
  208      status:
  209        - poc-public
  210        - patch-available
  211      affected: 'N-central builds before 2026.4 Hotfix 3; reading or cancelling pending maintenance actions without authentication'
  212      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  213    - id: CVE-2026-129278
  214      cvss: '6.9'
  215      epss: null
  216      type: auth-bypass
  217      vector: zero-click
  218      auth: pre-auth
  219      status:
  220        - poc-public
  221        - patch-available
  222      affected: 'N-central builds before 2026.4 Hotfix 3; unauthenticated tampering with Take Control session records and audit log entries'
  223      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  224    - id: CVE-2026-129279
  225      cvss: '6.9'
  226      epss: null
  227      type: info-disclosure
  228      vector: zero-click
  229      auth: pre-auth
  230      status:
  231        - poc-public
  232        - patch-available
  233      affected: 'N-central builds before 2026.4 Hotfix 3; password reset responses that distinguish valid accounts, user enumeration'
  234      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  235    - id: CVE-2026-129280
  236      cvss: '9.3'
  237      epss: null
  238      type: auth-bypass
  239      vector: zero-click
  240      auth: pre-auth
  241      status:
  242        - poc-public
  243        - patch-available
  244      affected: 'N-central builds before 2026.4 Hotfix 3; ServerUI and ServerUI2 SOAP operations that do not verify session, permissions or customer scope, in some cases without authentication'
  245      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  246    - id: CVE-2026-129281
  247      cvss: '8.5'
  248      epss: null
  249      type: priv-esc
  250      vector: zero-click
  251      auth: post-auth
  252      status:
  253        - poc-public
  254        - patch-available
  255      affected: 'N-central builds before 2026.4 Hotfix 3; view-only users can write device execution configuration that the Windows agent acts on'
  256      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  257    - id: CVE-2026-129282
  258      cvss: '8.7'
  259      epss: null
  260      type: rce
  261      vector: zero-click
  262      auth: post-auth
  263      status:
  264        - poc-public
  265        - patch-available
  266      affected: 'N-central builds before 2026.4 Hotfix 3; test email delivery passes option characters to the mail program, argument injection by an authenticated attacker'
  267      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  268    - id: CVE-2026-129283
  269      cvss: '7.1'
  270      epss: null
  271      type: info-disclosure
  272      vector: zero-click
  273      auth: post-auth
  274      status:
  275        - poc-public
  276        - patch-available
  277      affected: 'N-central builds before 2026.4 Hotfix 3; XML external entity injection in the custom service import, file read and outbound requests by an authenticated attacker'
  278      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  279    - id: CVE-2026-129284
  280      cvss: '5.3'
  281      epss: null
  282      type: ssrf
  283      vector: zero-click
  284      auth: post-auth
  285      status:
  286        - poc-public
  287        - patch-available
  288      affected: 'N-central builds before 2026.4 Hotfix 3; Report Manager and Data Export settings connect to arbitrary hosts, loopback and internal addresses included'
  289      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  290    - id: CVE-2026-129285
  291      cvss: '5.3'
  292      epss: null
  293      type: logic-flaw
  294      vector: zero-click
  295      auth: post-auth
  296      status:
  297        - poc-public
  298        - patch-available
  299      affected: 'N-central builds before 2026.4 Hotfix 3; XMPP action responses not tied to the appliance that received the request, forged responses between appliances'
  300      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  301    - id: CVE-2026-129286
  302      cvss: '9.2'
  303      epss: null
  304      type: path-traversal
  305      vector: zero-click
  306      auth: pre-auth
  307      status:
  308        - poc-public
  309        - patch-available
  310      affected: 'N-central builds before 2026.4 Hotfix 3; software update metadata version and download location not validated, file write and code execution as the service account by an attacker who can supply the metadata'
  311      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  312    - id: CVE-2026-129287
  313      cvss: '8.3'
  314      epss: null
  315      type: info-disclosure
  316      vector: zero-click
  317      auth: pre-auth
  318      status:
  319        - poc-public
  320        - patch-available
  321      affected: 'N-central builds before 2026.4 Hotfix 3; XML external entity injection in software repository files, file read and outbound requests by an attacker who can supply the files'
  322      fixed: N-central 2026.4 Hotfix 3, build 2026.4.1.39, with Agents and Probes at 2026.4.1 HF3
  323    - id: CVE-2026-125958
  324      cvss: '7.5'
  325      epss: null
  326      type: priv-esc
  327      vector: zero-click
  328      auth: admin-required
  329      status:
  330        - poc-public
  331        - patch-available
  332      affected: "N-central appliances that accept an .nsp update package from an authenticated administrator; N-able's CNA record says N-central through 24.6.1, while Rapid7 says every version before 2026.4.1.57 is vulnerable (CVSS 4.0 7.5 per both)"
  333      fixed: N-central 2026.4 Hotfix 5 (version 2026.4.1.57 per Rapid7), released 2026-12-07, which N-able's blog lists among the CVEs it addresses
  334    - id: CVE-2026-148703
  335      cvss: '8.7'
  336      epss: null
  337      type: sqli
  338      vector: zero-click
  339      auth: post-auth
  340      status:
  341        - poc-public
  342        - patch-available
  343      affected: 'N-central before 2026.4.1 HF5 (CNA wording); the device filter import does not validate filter column names, so a low-privileged user runs SQL against the N-central database'
  344      fixed: N-central 2026.4 Hotfix 5
  345    - id: CVE-2026-148704
  346      cvss: '8.6'
  347      epss: null
  348      type: rce
  349      vector: zero-click
  350      auth: admin-required
  351      status:
  352        - poc-public
  353        - patch-available
  354      affected: 'N-central before 2026.4.1 HF5 (CNA wording); root scripts use the stored UI Port setting unvalidated, so an attacker who can modify it runs operating system commands as root'
  355      fixed: N-central 2026.4 Hotfix 5
  356    - id: CVE-2026-148705
  357      cvss: '8.7'
  358      epss: null
  359      type: rce
  360      vector: zero-click
  361      auth: post-auth
  362      status:
  363        - poc-public
  364        - patch-available
  365      affected: 'N-central before 2026.4.1 HF5 (CNA wording); web interface functions evaluate user text as OGNL expressions, an authenticated attacker writes files and runs code as the service account'
  366      fixed: N-central 2026.4 Hotfix 5
  367    - id: CVE-2026-148706
  368      cvss: '8.7'
  369      epss: null
  370      type: rce
  371      vector: zero-click
  372      auth: post-auth
  373      status:
  374        - poc-public
  375        - patch-available
  376      affected: 'N-central before 2026.4.1 HF5 (CNA wording); a profile setting loads a Java class named by its stored value type, which a low-privileged user can change, giving code execution as the service account'
  377      fixed: N-central 2026.4 Hotfix 5
  378    - id: CVE-2026-148707
  379      cvss: '8.6'
  380      epss: null
  381      type: rce
  382      vector: zero-click
  383      auth: admin-required
  384      status:
  385        - poc-public
  386        - patch-available
  387      affected: 'N-central before 2026.4.1 HF5 (CNA wording); custom branding passes user values unvalidated to the LESS stylesheet compiler, so an attacker who can edit branding settings runs code on the server'
  388      fixed: N-central 2026.4 Hotfix 5
  389    - id: CVE-2026-148708
  390      cvss: '8.6'
  391      epss: null
  392      type: priv-esc
  393      vector: zero-click
  394      auth: post-auth
  395      status:
  396        - poc-public
  397        - patch-available
  398      affected: 'N-central before 2026.4.1 HF5 (CNA wording); missing permission checks on the outbound mail relay and disk diagnostics pages and on automation policy information, so a low-privileged user changes mail relay settings and reads other customers automation policies'
  399      fixed: N-central 2026.4 Hotfix 5
  400    - id: CVE-2026-148709
  401      cvss: '6.3'
  402      epss: null
  403      type: xss
  404      vector: user-interaction
  405      auth: pre-auth
  406      status:
  407        - poc-public
  408        - patch-available
  409      affected: 'N-central before 2026.4.1 HF5 (CNA wording); reflected cross-site scripting in several web interface pages and a main panel loader that accepts another origin, script runs in the browser of an authenticated user who opens a crafted link'
  410      fixed: N-central 2026.4 Hotfix 5
  411    - id: CVE-2026-148710
  412      cvss: '6.3'
  413      epss: null
  414      type: xss
  415      vector: user-interaction
  416      auth: post-auth
  417      status:
  418        - poc-public
  419        - patch-available
  420      affected: 'N-central before 2026.4.1 HF5 (CNA wording); stored text, including device and agent data and PSA integration data, is shown as HTML, script runs in the browser of an authenticated user who views the page'
  421      fixed: N-central 2026.4 Hotfix 5
  422  sources:
        … 32 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 423-550
  551    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961
  552      publisher: N-able CNA record CVE-2026-129276, via ENISA EUVD
  553      date: '2026-11-17'
  554      role: corroborating
  555    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126962
  556      publisher: N-able CNA record CVE-2026-129277, via ENISA EUVD
  557      date: '2026-11-17'
  558      role: corroborating
  559    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126963
  560      publisher: N-able CNA record CVE-2026-129278, via ENISA EUVD
  561      date: '2026-11-17'
  562      role: corroborating
  563    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126964
  564      publisher: N-able CNA record CVE-2026-129279, via ENISA EUVD
  565      date: '2026-11-17'
  566      role: corroborating
  567    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126965
  568      publisher: N-able CNA record CVE-2026-129280, via ENISA EUVD
  569      date: '2026-11-17'
  570      role: corroborating
  571    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126966
  572      publisher: N-able CNA record CVE-2026-129281, via ENISA EUVD
  573      date: '2026-11-17'
  574      role: corroborating
  575    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126967
  576      publisher: N-able CNA record CVE-2026-129282, via ENISA EUVD
  577      date: '2026-11-17'
  578      role: corroborating
  579    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126968
  580      publisher: N-able CNA record CVE-2026-129283, via ENISA EUVD
  581      date: '2026-11-17'
  582      role: corroborating
  583    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126969
  584      publisher: N-able CNA record CVE-2026-129284, via ENISA EUVD
  585      date: '2026-11-17'
  586      role: corroborating
  587    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126970
  588      publisher: N-able CNA record CVE-2026-129285, via ENISA EUVD
  589      date: '2026-11-17'
  590      role: corroborating
  591    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126971
  592      publisher: N-able CNA record CVE-2026-129286, via ENISA EUVD
  593      date: '2026-11-17'
  594      role: corroborating
  595    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126972
  596      publisher: N-able CNA record CVE-2026-129287, via ENISA EUVD
  597      date: '2026-11-17'
  598      role: corroborating
  599    - url: https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/
  600      publisher: N-able Status
  601      date: '2026-12-14'
  602      role: primary
  603    - url: https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available
  604      publisher: N-able
  605      date: '2026-12-18'
  606      role: primary
  607  closed_sources: []
  608  evidence:
        … 16 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 609-656
  657  verification: multi-source
  658  sourcing_note: >
  659    N-able's release notes and blog posts, cited directly, carry the builds, scope and upgrade order,
  660    and the CVE descriptions are Huntress's, with CVSS 4.0 scores and affected versions from N-able's
  661    CNA records in ENISA's database. The 33-flaw count and every technical claim are the researcher's
  662    and unvalidated, and exploitation of the second chain rests on Huntback's mining-pool count and
  663    Previdian's honeypot as BleepingComputer and Tenable report them.
  664  confidence: medium
  665  references:
  666    - 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  667    - 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  668    - 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain
  669  deep_dive: false
  670  deep_dive_category: null
  671  org_triage: null
  672  classification:
  673    reliability: B
  674    credibility: 2
  675  watchlist_hit: false
  676  actions:
  677    - Upgrade every on-premises N-central server to 2026.4 Hotfix 5 (build 2026.4.1.57) and then to 2026.4.2, and every Agent and Probe to 2026.4.2.8, whichever earlier hotfix it was upgraded for.
  678  updates:
  679  … 2026-11-11T03:49:03Z update: N-able released N-central 2026.4 Hotfix 2 (build 2026.4.1.26) on 2026-11-10 with seven CVE ids, which replaces the entry's statements that no fix, no CVE ids and no affected or fixed builds existed, and reports scanning activity associated with the public proof-of-concept code but no evidence of successful exploitation; on-premises servers must be upgraded and every Agent and Probe upgraded too.
  694  … 2026-11-13T03:54:38Z update: The researcher's second exploit set, 4EverAble2Shell, chains Apache Axis CVE-2026-90436 with a root escalation, works against Hotfix 2 when the Legacy API is on and is exploited on at least 21 production servers per Huntback, with attempts recorded on Previdian's honeypot; N-able has no fix yet and says it has seen no signs of compromise.
  712  … 2026-11-14T04:00:03Z update: N-able confirmed via Huntress that Agent2Shell, the researcher's other chain set that gives an unauthenticated attacker SYSTEM commands on managed Windows endpoints, also needs the non-default Legacy API, and N-able has published indicators of compromise for customers that have not disabled it; N-able still has no fix, and its earlier statement that it saw no signs of compromise predates the indicators.
  722  … 2026-11-15T15:01:23Z correction internal: N-able requires every customer to upgrade Agents and Probes and recommends Agents first; the summary and the 2026-11-11 section no longer present the order as mandatory.
  730  … 2026-11-18T05:12:35Z update: N-able released Hotfix 3 (build 2026.4.1.39, 2026-11-16): 17 more CVE ids fixed, Agent and Probe authentication hardened, the Legacy API permanently blocked, and every Agent and Probe must be upgraded even from Hotfix 2. N-able does not say Hotfix 3 fixes 4EverAble2Shell or Agent2Shell, and Huntress reports public proof-of-concept code for all 17 ids.
  739  … 2026-11-22T14:52:29Z update: CISA listed the Apache Axis flaw CVE-2026-90436 behind 4EverAble2Shell as exploited on 2026-11-18. N-able's remediation page reads agent impersonation more narrowly than Huntress reads Agent2Shell: it needs an existing foothold on an endpoint and yields only what an agent receives.
  747  … 2026-12-01T04:40:56Z update: Rapid7 disclosed CVE-2026-125958 on 2026-11-30, the third flaw of its unauthenticated root chain: an N-central administrator can upload an unsigned update package that runs as root, N-able's advisory lists no resolution per Rapid7, and a public proof of concept chains it with CVE-2026-86206 and CVE-2026-86207 against a 2026.3.1.10 appliance.
  756  … 2026-12-06T14:54:49Z update: N-able's Hotfix 4 (build 2026.4.1.40, 2026-11-20) is now the target for on-premises servers and for every Agent and Probe, and N-able confirmed on 2026-12-02 that CVE-2026-125958 is distinct from CVE-2026-129271 and will be fixed in Hotfix 5. N-able itself says it temporarily disabled the Intune integration and direct Remote Control, and Tenable's revised FAQ no longer says N-able had no fix for the new exploits.
  766  … 2026-12-11T04:43:08Z update: N-able released N-central 2026.4 Hotfix 5 on 2026-12-07, fixing CVE-2026-125958 and eight newer ids, CVE-2026-148703 to CVE-2026-148710, for which N-able says proof-of-concept exploits are public. On-premises customers upgrade the server to Hotfix 5 with no Agent or Probe upgrade required, and, as of 2026-12-09, N-able has no definitive indicator-of-compromise procedure for them.
  775  … 2026-12-13T15:17:19Z correction: Rapid7's revised CVE-2026-125958 post says Hotfix 5 (2026.4.1.57) remediates the upgrade-package flaw and every N-central version before it is vulnerable, and records N-able's 2026-12-02 answer that CVE-2026-129271 is a distinct flaw; the 2026-12-01 section no longer calls the remediation and the affected range unconfirmed.
  784    - at: "2026-12-20T15:39:57Z"
  785      run_id: 2026-12-20T1406Z-audit
  786      type: update
  787      summary: >
  788        N-able released N-central 2026.4.2 on 2026-12-14 and says it completes the remediation of the issues
  789        reported in the November 9 disclosures; servers reach it through Hotfix 5, and Agents and Probes
  790        move to 2026.4.2.8. N-able's CNA records for twelve of the Hotfix 3 ids are now cited for each
  791        flaw's description and authentication requirement.
  792      fields: [actions, body, cves, headline, sources, summary, title]
  793  migrated_from: null
  794  ---
  795  An independent researcher published what Huntress counts as 33 critical flaws in the N-central appliance, chaining into four exploits, and N-able took its hosted environments offline on 2026-11-09 ([Huntress, 2026-11-09](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  796  
  797  On 2026-11-10 N-able released N-central 2026.4 Hotfix 2, build 2026.4.1.26, for which Huntress lists seven CVE ids ([N-able, 2026-11-10](https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/); [Huntress, 2026-11-10](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains); [N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122942); [N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122961)).
  798  
  799  On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthenticated command execution as root that requires the Legacy API to be enabled, per BleepingComputer; it chains CVE-2026-90436, an Apache Axis 1.x deserialization flaw for which Apache does not expect a fix, with a root escalation in N-central's maintenance helper ([BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/); [Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12); [Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)). Huntback counts at least 21 servers, 19 of them on Hotfix 2, in North America, South Africa and Europe but not Switzerland, and Previdian's sensors recorded attempts at the chain ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009)). Agent2Shell is a set of more than ten issues in how the server talks to Windows Agents and Probes, two chains of which let an unauthenticated attacker who can reach the server run commands as SYSTEM on managed endpoints; N-able confirmed it also requires the non-default Legacy API ([The Hacker News, 2026-11-12](https://thehackernews.com/2026/11/new-n-central-exploits-work-against.html); [Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). N-able has published indicators of compromise for customers that have not disabled the Legacy API ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). Hotfix 3 of 2026-11-16 fixes 17 more CVE ids, hardens how Agents and Probes authenticate and blocks the Legacy API permanently, without naming 4EverAble2Shell or Agent2Shell or saying either is fixed ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)); Huntress reports public proof-of-concept code for all 17 and no exploitation of them in its partners' environments ([Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  800  
  801  **Exposure:** an on-premises N-central server, yours or an IT provider's, below 2026.4.2 ([N-able, 2026-12-18](https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available)), and for the second set any build up to Hotfix 2 when the Legacy API, off by default, is on and reachable ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)); an Agent or Probe not on Hotfix 3 can be impersonated ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)), and every one needs 2026.4.2.8 ([N-able Status, 2026-12-14](https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/)). A compromised server reaches the systems N-central manages ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)).
  802  
  803  **Detection:** in N-central's authentication and audit logs from 2026-11-08 onward, unexpected logins, new administrator accounts and changes to stored credentials or API integrations; on managed endpoints, unscheduled software deployments, scripts and remote-control sessions ([Huntress, 2026-11-09](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains); [Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). For 4EverAble2Shell, Huntback names POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file path, a systemd unit or cron entry relaunching a miner and a hidden miner directory under /tmp or /var/tmp ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)). Huntress's Agent2Shell indicators are static analysis only: SYSTEM PowerShell with an encoded command spawned by the Agent, where an Agent child PowerShell is common and the command is what matters ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  804  
  805  **Defender takeaway:** upgrade on-premises servers through Hotfix 5 (build 2026.4.1.57) to 2026.4.2 and every Agent and Probe to 2026.4.2.8 ([N-able Status, 2026-12-14](https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/)), and, on a server not yet upgraded, confirm the Legacy API is disabled and not internet-reachable, because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)); treat a hit as a full compromise and rotate the administrator, service and integration credentials the platform holds where activity looks unauthorised ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). Ask each IT provider managing your endpoints through N-central whether its on-premises server is upgraded.
  806  
  807  ## Update — 2026-11-11T03:49:03Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 119 words, lines 807-810
  811  ## Update — 2026-11-13T03:54:38Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 117 words, lines 811-814
  815  ## Update — 2026-11-14T04:00:03Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 200 words, lines 815-818
  819  ## Update — 2026-11-18T05:12:35Z
  820  
  821  N-able released N-central 2026.4 Hotfix 3, build 2026.4.1.39, on 2026-11-16 as a critical security update that builds on and supersedes Hotfix 2; it fixes 17 further CVE ids, adds missing authentication and permission checks to server operations, hardens how Agents and Probes authenticate with the server, adds validation to file publishing, path and XML import handling, and permanently blocks the legacy APIs ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)). N-able's CNA records for twelve of these ids, CVE-2026-129276 to CVE-2026-129287, describe each flaw and state whether it needs authentication ([N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126962); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126963); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126964); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126965); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126966); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126967); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126968); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126969); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126970); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126971); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126972)). Agents and Probes that are not upgraded are susceptible to impersonation, and all customers, hosted and on-premises, must upgrade every Agent and Probe to 2026.4.1 HF3 whether or not they already run Hotfix 2 ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)).
  822  
  823  The release notes name neither 4EverAble2Shell nor Agent2Shell nor the Apache Axis flaw and do not say they are fixed; what changes is the Legacy API, which N-able itself said both chains need and which is now blocked permanently ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/); [Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). Among the 17 ids, the release notes title CVE-2026-129272 "MMS3 appliance authentication bypass via predictable passcode", CVE-2026-129280 "ServerUI SOAP operations missing authorisation checks" and CVE-2026-129286 "SIS GenericFiles version path traversal leads to RCE", and Huntress counts three critical, eight high and six medium scores, all assigned by N-able as CVE numbering authority ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/); [Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  824  
  825  Huntress reports that public proof-of-concept code for all 17 CVE ids appeared on the evening of 2026-11-16, shortly after the hotfix, says any unpatched server should be treated as exposed, and has not observed exploitation of them in its partners' environments ([Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). Field Effect reports that technical details on 24 further N-central vulnerabilities were published and are reported to be addressed by Hotfix 3, a count that the 17 CVE ids in N-able's notes do not reconcile ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). Huntress advises confirming the Patch Management Engine is at 2.14.4.5829 or later, rotating secrets embedded in Automation Manager policies on a server that was exposed before patching, not relying on Take Control audit records from an unpatched server, and enforcing MFA on all N-central accounts ([Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  826  
  827  ## Update — 2026-11-22T14:52:29Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 91 words, lines 827-830
  831  ## Update — 2026-12-01T04:40:56Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 222 words, lines 831-834
  835  ## Update — 2026-12-06T14:54:49Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 128 words, lines 835-838
  839  ## Update — 2026-12-11T04:43:08Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 356 words, lines 839-846
  847  ## Correction — 2026-12-13T15:17:19Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 70 words, lines 847-850
  851  ## Update — 2026-12-20T15:39:57Z
  852  
  853  N-able released N-central 2026.4.2 (build 2026.4.2.8) on 2026-12-14 and tells customers to upgrade their servers to it as soon as possible, after first upgrading to 2026.4 Hotfix 5 (build 2026.4.1.57); hosted and on-premises customers alike must upgrade every Agent and Probe to 2026.4.2.8, whichever earlier hotfix they come from ([N-able Status, 2026-12-14](https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/)). N-able says the release completes the remediation of the security issues reported in the November 9 disclosures ([N-able, 2026-12-18](https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available)). It also fixes CVE-2026-151699, which could let an authenticated attacker run commands on managed Windows devices when legacy API protections are not enabled, and the Linux kernel flaw CVE-2026-99288 ([N-able Status, 2026-12-14](https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,3 +4,5 @@ kind: vulnerability
title: [-'N-able-]{+>+}
{+  N-able+} N-central: 33 alleged flaws with public [-proof-of-concept code,-]{+PoCs,+} 4EverAble2Shell [-(Apache Axis CVE-2026-90436)-]{+(CVE-2026-90436)+} exploited,
  [-Hotfix 5-]{+N-able says 2026.4.2 completes+} the [-current fix target'-]{+November 9 fixes+}
headline: 'N-central: servers [-to-]{+via+} Hotfix [-5,-]{+5 to 2026.4.2,+} Agents and Probes to [-Hotfix 4;-]{+2026.4.2.8;+} 4EverAble2Shell exploited, PoCs public'
summary: 'An independent researcher published proof-of-concept code [-on 2026-11-08 and 2026-11-09-]{+in November 2026+} for what Huntress counts as 33 critical flaws in N-able''s N-central appliance, and a second disclosure[-on 2026-11-12-] added 4EverAble2Shell, a chain through Apache Axis (CVE-2026-90436) that [-works against Hotfix 2 when the Legacy API is on and is-]{+Huntback reports+} exploited on at least 21 production servers, and Agent2Shell, SYSTEM commands on managed Windows endpoints. [-Hotfix-]{+After Hotfixes+} 2 [-(build 2026.4.1.26, 2026-11-10) fixed seven CVE ids and Hotfix 3 (build 2026.4.1.39, 2026-11-16) fixes 17 more, hardens how Agents and Probes authenticate and blocks the Legacy API permanently, but-]{+to 5 (2026-11-10 to 2026-12-07),+} N-able [-does not name either chain or say it is fixed; Huntress reports public proof-of-concept code for all 17-]{+released N-central 2026.4.2 on 2026-12-14+} and [-no exploitation-]{+says it completes the remediation+} of [-them-]{+the issues reported+} in [-its partners'' environments.-]{+the November 9 disclosures: servers move through+} Hotfix [-4-]{+5+} (build [-2026.4.1.40, 2026-11-20) builds on Hotfix 3, updates N-central''s Java for CVE-2026-114938 and re-enables remote control and Intune, and N-able tells customers-]{+2026.4.1.57)+} to [-move every on-premises server-]{+2026.4.2,+} and every Agent and Probe to [-it, including those upgraded for an earlier hotfix. Hotfix 5 (2026-12-07) fixes CVE-2026-125958 and eight newer ids, CVE-2026-148703 to CVE-2026-148710, for which N-able says proof-of-concept exploits are public, and N-able asks on-premises customers to upgrade their server to it, with no Agent or Probe upgrade required for that hotfix.'-]{+2026.4.2.8.'+}
@@ -8 +10 @@ discovered_at: '2026-11-10T03:51:00Z'
updated_at: [-"2026-12-11T04:43:08Z"-]{+"2026-12-20T15:39:57Z"+}
@@ -154 +156 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} appliance authentication to an agent-facing API with a predictable credential, …
@@ -165 +167 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} Audit Export setting injected into the syslog configuration, command execution …
@@ -176 +178 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} ServerMMS2 RemoteExecutionTaskSubmit without authentication, forged task results for any customer'
@@ -187 +189 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} repositoryItemGet without authentication, download of any customer''s Automation Manager policy …
@@ -198 +200 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} ServerMMS2 [-AssetDiscoSimplifiedInfoSubmit-]{+asset data submission+} without authentication, overwrite of asset data'
@@ -209 +211 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3); MaintActionGet without authentication, read and cancel of-]{+3; reading or cancelling+} pending maintenance [-actions'-]{+actions without authentication'+}
@@ -220 +222 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3); remoteControlMSPAStartEndTimeSubmit without authentication, alteration of-]{+3; unauthenticated tampering with+} Take Control [-task state, times-]{+session records+} and audit log entries'
@@ -231 +233 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} password reset responses that distinguish valid accounts, user enumeration'
@@ -242 +244 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} ServerUI and ServerUI2 SOAP operations that do not verify session, …
@@ -253 +255 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} view-only users can write device execution configuration that the Windows …
@@ -264 +266 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} test email delivery passes option characters to the mail program, …
@@ -275 +277 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} XML external entity injection in the custom service import, file …
@@ -286 +288 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} Report Manager and Data Export settings connect to arbitrary hosts, …
@@ -297 +299 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} XMPP action responses not tied to the appliance that received …
@@ -308 +310 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} software update metadata version and download location not validated, file …
@@ -319 +321 @@ cves:
    affected: 'N-central builds before 2026.4 Hotfix [-3 (CNA wording: before 2026.4.1 HF3);-]{+3;+} XML external entity injection in software repository files, file read …
@@ -548,0 +551,56 @@ sources:
  {+- url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961+}
{+    publisher: N-able CNA record CVE-2026-129276, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126962+}
{+    publisher: N-able CNA record CVE-2026-129277, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126963+}
{+    publisher: N-able CNA record CVE-2026-129278, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126964+}
{+    publisher: N-able CNA record CVE-2026-129279, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126965+}
{+    publisher: N-able CNA record CVE-2026-129280, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126966+}
{+    publisher: N-able CNA record CVE-2026-129281, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126967+}
{+    publisher: N-able CNA record CVE-2026-129282, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126968+}
{+    publisher: N-able CNA record CVE-2026-129283, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126969+}
{+    publisher: N-able CNA record CVE-2026-129284, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126970+}
{+    publisher: N-able CNA record CVE-2026-129285, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126971+}
{+    publisher: N-able CNA record CVE-2026-129286, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126972+}
{+    publisher: N-able CNA record CVE-2026-129287, via ENISA EUVD+}
{+    date: '2026-11-17'+}
{+    role: corroborating+}
{+  - url: https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/+}
{+    publisher: N-able Status+}
{+    date: '2026-12-14'+}
{+    role: primary+}
{+  - url: https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available+}
{+    publisher: N-able+}
{+    date: '2026-12-18'+}
{+    role: primary+}
@@ -619 +677 @@ actions:
  - Upgrade every on-premises N-central server to 2026.4 Hotfix 5 {+(build 2026.4.1.57) and then to 2026.4.2,+} and every Agent and Probe to [-2026.4.1.40 even if upgraded for an-]{+2026.4.2.8, whichever+} earlier [-hotfix.-]{+hotfix it was upgraded for.+}
@@ -725,0 +784,9 @@ updates:
  {+- at: "2026-12-20T15:39:57Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      N-able released N-central 2026.4.2 on 2026-12-14 and says it completes the remediation of the issues+}
{+      reported in the November 9 disclosures; servers reach it through Hotfix 5, and Agents and Probes+}
{+      move to 2026.4.2.8. N-able's CNA records for twelve of the Hotfix 3 ids are now cited for each+}
{+      flaw's description and authentication requirement.+}
{+    fields: [actions, body, cves, headline, sources, summary, title]+}
@@ -734 +801 @@ On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthen
… an on-premises N-central server, yours or an IT provider's, below [-Hotfix 5 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151498)),-]{+2026.4.2 ([N-able, 2026-12-18](https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available)),+} and for the second set any build up to Hotfix … or Probe not on Hotfix 3 can be impersonated ([N-able, [-2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)).-]{+2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)), and every one needs 2026.4.2.8 ([N-able Status, 2026-12-14](https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/)).+} A compromised server reaches the systems N-central manages ([Field Effect, …
@@ -738 +805 @@ On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthen
**Defender takeaway:** upgrade on-premises servers [-to-]{+through+} Hotfix 5 [-([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)), then-]{+(build 2026.4.1.57) to 2026.4.2 and+} every Agent and Probe to [-Hotfix 4's build 2026.4.1.40 ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)),-]{+2026.4.2.8 ([N-able Status, 2026-12-14](https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/)),+} and, on a server not yet upgraded, confirm the Legacy …
@@ -754 +821 @@ The researcher's 2026-11-12 disclosure also includes Agent2Shell, which The Hack
… import handling, and permanently blocks the legacy APIs ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)). {+N-able's CNA records for twelve of these ids, CVE-2026-129276 to CVE-2026-129287, describe … (68 words, whole in the current state above) … [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126970); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126971); [N-able CNA record, 2026-11-17](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126972)).+} Agents and Probes that are not upgraded are susceptible to …
@@ -782,0 +850,4 @@ Rapid7's CVE-2026-125958 post, updated after N-able released Hotfix 5 on 2026-12

{+## Update — 2026-12-20T15:39:57Z+}

{+N-able released N-central 2026.4.2 (build 2026.4.2.8) on 2026-12-14 and tells customers to … (103 words, whole in the current state above) … are not enabled, and the Linux kernel flaw CVE-2026-99288 ([N-able Status, 2026-12-14](https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/)).+}
