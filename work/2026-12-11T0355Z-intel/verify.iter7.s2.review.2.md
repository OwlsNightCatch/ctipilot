# review entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 22/32, evidence 16/16, updates 8/9, sections 7/8 (Read the file at those lines for any of them)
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
  330      affected: "N-central appliances that accept an .nsp update package from an authenticated administrator; N-able's CNA record says N-central through 24.6.1, while Rapid7 demonstrated the chain on 2026.3.1.10 (CVSS 4.0 7.5 per both)"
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
        … 22 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 421-508
  509    - url: https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available
  510      publisher: N-able
  511      date: '2026-12-07'
  512      role: corroborating
  513    - url: https://ravenai.sh/blog/one-port-to-root-them-all
  514      publisher: RavenAI
  515      date: '2026-12-09'
  516      role: corroborating
  517    - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151498
  518      publisher: ENISA EUVD (N-able as CNA)
  519      date: '2026-12-09'
  520      role: corroborating
  521    - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151499
  522      publisher: ENISA EUVD (N-able as CNA)
  523      date: '2026-12-09'
  524      role: corroborating
  525    - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151500
  526      publisher: ENISA EUVD (N-able as CNA)
  527      date: '2026-12-09'
  528      role: corroborating
  529    - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151501
  530      publisher: ENISA EUVD (N-able as CNA)
  531      date: '2026-12-09'
  532      role: corroborating
  533    - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151502
  534      publisher: ENISA EUVD (N-able as CNA)
  535      date: '2026-12-09'
  536      role: corroborating
  537    - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151503
  538      publisher: ENISA EUVD (N-able as CNA)
  539      date: '2026-12-09'
  540      role: corroborating
  541    - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151504
  542      publisher: ENISA EUVD (N-able as CNA)
  543      date: '2026-12-09'
  544      role: corroborating
  545    - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151505
  546      publisher: ENISA EUVD (N-able as CNA)
  547      date: '2026-12-09'
  548      role: corroborating
  549  closed_sources: []
  550  evidence:
        … 16 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 551-598
  599  verification: multi-source
  600  sourcing_note: 'N-able''s release notes carry the builds, scope and upgrade order; the CVE descriptions are Huntress''s, with CVSS 4.0 scores and affected versions from N-able''s CNA records in ENISA''s database. The 33-flaw count and every technical claim are the researcher''s and unvalidated; BleepingComputer dates the repository to the evening of 8 November, Censys the disclosure to 8 November and the proof of concept to 9 November. Exploitation of the second chain rests on Huntback''s mining-pool count and Previdian''s honeypot as BleepingComputer and Tenable report, the proof-of-concept claim for the 17 new ids on Huntress alone, and N-able''s statements are as those sources relay them.'
  601  confidence: medium
  602  references:
  603    - 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  604    - 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  605    - 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain
  606  deep_dive: false
  607  deep_dive_category: null
  608  org_triage: null
  609  classification:
  610    reliability: B
  611    credibility: 2
  612  watchlist_hit: false
  613  actions:
  614    - Upgrade every on-premises N-central server to 2026.4 Hotfix 5 and every Agent and Probe to 2026.4.1.40 even if upgraded for an earlier hotfix.
  615  updates:
  616  … 2026-11-11T03:49:03Z update: N-able released N-central 2026.4 Hotfix 2 (build 2026.4.1.26) on 2026-11-10 with seven CVE ids, which replaces the entry's statements that no fix, no CVE ids and no affected or fixed builds existed, and reports scanning activity associated with the public proof-of-concept code but no evidence of successful exploitation; on-premises servers must be upgraded and every Agent and Probe upgraded too.
  631  … 2026-11-13T03:54:38Z update: The researcher's second exploit set, 4EverAble2Shell, chains Apache Axis CVE-2026-90436 with a root escalation, works against Hotfix 2 when the Legacy API is on and is exploited on at least 21 production servers per Huntback, with attempts recorded on Previdian's honeypot; N-able has no fix yet and says it has seen no signs of compromise.
  649  … 2026-11-14T04:00:03Z update: N-able confirmed via Huntress that Agent2Shell, the researcher's other chain set that gives an unauthenticated attacker SYSTEM commands on managed Windows endpoints, also needs the non-default Legacy API, and N-able has published indicators of compromise for customers that have not disabled it; N-able still has no fix, and its earlier statement that it saw no signs of compromise predates the indicators.
  659  … 2026-11-15T15:01:23Z correction internal: N-able requires every customer to upgrade Agents and Probes and recommends Agents first; the summary and the 2026-11-11 section no longer present the order as mandatory.
  667  … 2026-11-18T05:12:35Z update: N-able released Hotfix 3 (build 2026.4.1.39, 2026-11-16): 17 more CVE ids fixed, Agent and Probe authentication hardened, the Legacy API permanently blocked, and every Agent and Probe must be upgraded even from Hotfix 2. N-able does not say Hotfix 3 fixes 4EverAble2Shell or Agent2Shell, and Huntress reports public proof-of-concept code for all 17 ids.
  676  … 2026-11-22T14:52:29Z update: CISA listed the Apache Axis flaw CVE-2026-90436 behind 4EverAble2Shell as exploited on 2026-11-18. N-able's remediation page reads agent impersonation more narrowly than Huntress reads Agent2Shell: it needs an existing foothold on an endpoint and yields only what an agent receives.
  684  … 2026-12-01T04:40:56Z update: Rapid7 disclosed CVE-2026-125958 on 2026-11-30, the third flaw of its unauthenticated root chain: an N-central administrator can upload an unsigned update package that runs as root, N-able's advisory lists no resolution per Rapid7, and a public proof of concept chains it with CVE-2026-86206 and CVE-2026-86207 against a 2026.3.1.10 appliance.
  693  … 2026-12-06T14:54:49Z update: N-able's Hotfix 4 (build 2026.4.1.40, 2026-11-20) is now the target for on-premises servers and for every Agent and Probe, and N-able confirmed on 2026-12-02 that CVE-2026-125958 is distinct from CVE-2026-129271 and will be fixed in Hotfix 5. N-able itself says it temporarily disabled the Intune integration and direct Remote Control, and Tenable's revised FAQ no longer says N-able had no fix for the new exploits.
  703    - at: "2026-12-11T04:43:08Z"
  704      run_id: 2026-12-11T0355Z-intel
  705      type: update
  706      summary: >
  707        N-able released N-central 2026.4 Hotfix 5 on 2026-12-07, fixing CVE-2026-125958 and eight newer ids,
  708        CVE-2026-148703 to CVE-2026-148710, for which N-able says proof-of-concept exploits are public.
  709        On-premises customers upgrade the server to Hotfix 5 with no Agent or Probe upgrade required, and,
  710        as of 2026-12-09, N-able has no definitive indicator-of-compromise procedure for them.
  711      fields: [actions, body, cves, headline, sources, summary, title]
  712  migrated_from: null
  713  ---
  714  An independent researcher published what Huntress counts as 33 critical flaws in the N-central appliance, chaining into four exploits, and N-able took its hosted environments offline on 2026-11-09 ([Huntress, 2026-11-09](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  715  
  716  On 2026-11-10 N-able released N-central 2026.4 Hotfix 2, build 2026.4.1.26, for which Huntress lists seven CVE ids ([N-able, 2026-11-10](https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/); [Huntress, 2026-11-10](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains); [N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122942); [N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122961)).
  717  
  718  On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthenticated command execution as root that requires the Legacy API to be enabled, per BleepingComputer; it chains CVE-2026-90436, an Apache Axis 1.x deserialization flaw for which Apache does not expect a fix, with a root escalation in N-central's maintenance helper ([BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/); [Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12); [Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)). Huntback counts at least 21 servers, 19 of them on Hotfix 2, in North America, South Africa and Europe but not Switzerland, and Previdian's sensors recorded attempts at the chain ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009)). Agent2Shell is a set of more than ten issues in how the server talks to Windows Agents and Probes, two chains of which let an unauthenticated attacker who can reach the server run commands as SYSTEM on managed endpoints; N-able confirmed it also requires the non-default Legacy API ([The Hacker News, 2026-11-12](https://thehackernews.com/2026/11/new-n-central-exploits-work-against.html); [Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). N-able has published indicators of compromise for customers that have not disabled the Legacy API ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). Hotfix 3 of 2026-11-16 fixes 17 more CVE ids, hardens how Agents and Probes authenticate and blocks the Legacy API permanently, without naming 4EverAble2Shell or Agent2Shell or saying either is fixed ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)); Huntress reports public proof-of-concept code for all 17 and no exploitation of them in its partners' environments ([Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  719  
  720  **Exposure:** an on-premises N-central server, yours or an IT provider's, below Hotfix 5 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151498)), and for the second set any build up to Hotfix 2 when the Legacy API, off by default, is on and reachable ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)); an Agent or Probe not on Hotfix 3 can be impersonated ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)). A compromised server reaches the systems N-central manages ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)).
  721  
  722  **Detection:** in N-central's authentication and audit logs from 2026-11-08 onward, unexpected logins, new administrator accounts and changes to stored credentials or API integrations; on managed endpoints, unscheduled software deployments, scripts and remote-control sessions ([Huntress, 2026-11-09](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains); [Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). For 4EverAble2Shell, Huntback names POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file path, a systemd unit or cron entry relaunching a miner and a hidden miner directory under /tmp or /var/tmp ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)). Huntress's Agent2Shell indicators are static analysis only: SYSTEM PowerShell with an encoded command spawned by the Agent, where an Agent child PowerShell is common and the command is what matters ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  723  
  724  **Defender takeaway:** upgrade on-premises servers to Hotfix 5 ([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)), then every Agent and Probe to Hotfix 4's build 2026.4.1.40 ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)), and, on a server not yet upgraded, confirm the Legacy API is disabled and not internet-reachable, because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)); treat a hit as a full compromise and rotate the administrator, service and integration credentials the platform holds where activity looks unauthorised ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). Ask each IT provider managing your endpoints through N-central whether its on-premises server is upgraded.
  725  
  726  ## Update — 2026-11-11T03:49:03Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 119 words, lines 726-729
  730  ## Update — 2026-11-13T03:54:38Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 117 words, lines 730-733
  734  ## Update — 2026-11-14T04:00:03Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 200 words, lines 734-737
  738  ## Update — 2026-11-18T05:12:35Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 327 words, lines 738-745
  746  ## Update — 2026-11-22T14:52:29Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 91 words, lines 746-749
  750  ## Update — 2026-12-01T04:40:56Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 231 words, lines 750-753
  754  ## Update — 2026-12-06T14:54:49Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 128 words, lines 754-757
  758  ## Update — 2026-12-11T04:43:08Z
  759  
  760  N-able released N-central 2026.4 Hotfix 5 on 2026-12-07 and, in a blog post updated on 2026-12-09, lists the CVEs it addresses, among them CVE-2026-125958, a root remote code execution through an unsigned upgrade-package upload ([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)). ENISA's records, with N-able as the CNA, list eight newer ids, CVE-2026-148703 to CVE-2026-148710, all affecting N-central before 2026.4.1 HF5: an SQL injection in the device filter import (CVSS 4.0 8.7) ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151498)), a command injection as root through the stored UI Port setting (8.6) ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151499)), OGNL expression injection leading to code execution as the service account (8.7) ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151500)) and five more: an unsafe class load from a profile setting ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151501)), LESS injection through custom branding ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151502)), missing permission checks on mail relay settings and automation policies ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151503)) and reflected and stored cross-site scripting ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151504)) ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151505)).
  761  
  762  N-able says proof-of-concept exploits for the related CVEs have been publicly released, which increases the risk of exploitation, and asks partners to apply the hotfix as soon as possible; on-premises customers upgrade the server, no Agent or Probe upgrade is required for this hotfix, and N-able manages the upgrade for hosted environments ([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)). RavenAI, which reported the eight CVEs, says it built four exploit chains from them, each ending in code execution on the appliance and two reaching root ([RavenAI, 2026-12-09](https://ravenai.sh/blog/one-port-to-root-them-all)). Its chains start, among others, from anyone who can send a link to a logged-in Technician, which needs one click and ends as root, from any authenticated UI user with any role, and from an unauthenticated network attacker whose planted content runs when a ProductAdmin opens an ordinary page ([RavenAI, 2026-12-09](https://ravenai.sh/blog/one-port-to-root-them-all)).
  763  
  764  As of 2026-12-09 N-able has not yet published a definitive indicator-of-compromise procedure for the new claims, and warns that some exploit paths may resemble legitimate N-central traffic, so a partial list of indicators could give false assurance ([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)). Meanwhile it asks partners to preserve logs and other evidence, avoid changes that could destroy evidence, and contact N-able Support on suspicious administrator accounts, scripts, scheduled tasks, remote sessions or unexpected Agent or Probe activity ([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,3 +4,3 @@ kind: vulnerability
title: 'N-able N-central: 33 alleged flaws [-published, and Hotfix 3 (build 2026.4.1.39, 2026-11-16) now fixes 17 more CVE ids and blocks the Legacy API permanently, which-]{+with public proof-of-concept code,+} 4EverAble2Shell (Apache Axis [-CVE-2026-90436, exploited on at least 21 servers) and Agent2Shell need; N-able does not say either chain is fixed, and public proof-of-concept code exists for-]{+CVE-2026-90436) exploited, Hotfix 5+} the [-17'-]{+current fix target'+}
headline: 'N-central: [-move servers,-]{+servers to Hotfix 5,+} Agents and Probes to Hotfix [-4 (2026.4.1.40);-]{+4;+} 4EverAble2Shell exploited, PoCs public'
… and Probe to it, including those upgraded for an earlier {+hotfix. Hotfix 5 (2026-12-07) fixes CVE-2026-125958 and eight newer ids, CVE-2026-148703 to … (41 words, whole in the current state above) … server to it, with no Agent or Probe upgrade required for that+} hotfix.'
@@ -8 +8 @@ discovered_at: '2026-11-10T03:51:00Z'
updated_at: [-"2026-12-06T14:54:49Z"-]{+"2026-12-11T04:43:08Z"+}
@@ -329,3 +329,91 @@ cves:
      - [-no-patch-]{+patch-available+}
… says N-central through 24.6.1, while Rapid7 demonstrated the chain on [-2026.3.1.10, and neither names a fixed build-]{+2026.3.1.10+} (CVSS 4.0 7.5 per both)"
    fixed: [-"none yet; N-able told Rapid7-]{+N-central 2026.4 Hotfix 5 (version 2026.4.1.57 per Rapid7), released 2026-12-07, which N-able's blog lists among the CVEs it addresses+}
{+  - id: CVE-2026-148703+}
{+    cvss: '8.7'+}
{+    epss: null+}
{+    type: sqli+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status:+}
{+      - poc-public+}
{+      - patch-available+}
{+    affected: 'N-central before 2026.4.1 HF5 (CNA wording); the device filter import does not validate filter column names, so a low-privileged user runs SQL against the N-central database'+}
{+    fixed: N-central 2026.4 Hotfix 5+}
{+  - id: CVE-2026-148704+}
{+    cvss: '8.6'+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status:+}
{+      - poc-public+}
{+      - patch-available+}
{+    affected: 'N-central before 2026.4.1 HF5 (CNA wording); root scripts use the stored UI Port setting unvalidated, so an attacker who can modify it runs operating system commands as root'+}
{+    fixed: N-central 2026.4 Hotfix 5+}
{+  - id: CVE-2026-148705+}
{+    cvss: '8.7'+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status:+}
{+      - poc-public+}
{+      - patch-available+}
{+    affected: 'N-central before 2026.4.1 HF5 (CNA wording); web interface functions evaluate user text as OGNL expressions, an authenticated attacker writes files and runs code as the service account'+}
{+    fixed: N-central 2026.4 Hotfix 5+}
{+  - id: CVE-2026-148706+}
{+    cvss: '8.7'+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status:+}
{+      - poc-public+}
{+      - patch-available+}
{+    affected: 'N-central before 2026.4.1 HF5 (CNA wording); a profile setting loads a Java class named by its stored value type, which a low-privileged user can change, giving code execution as the service account'+}
{+    fixed: N-central 2026.4 Hotfix 5+}
{+  - id: CVE-2026-148707+}
{+    cvss: '8.6'+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status:+}
{+      - poc-public+}
{+      - patch-available+}
{+    affected: 'N-central before 2026.4.1 HF5 (CNA wording); custom branding passes user values unvalidated to the LESS stylesheet compiler, so an attacker who can edit branding settings runs code+} on [-2026-12-02-]{+the server'+}
{+    fixed: N-central 2026.4 Hotfix 5+}
{+  - id: CVE-2026-148708+}
{+    cvss: '8.6'+}
{+    epss: null+}
{+    type: priv-esc+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status:+}
{+      - poc-public+}
{+      - patch-available+}
{+    affected: 'N-central before 2026.4.1 HF5 (CNA wording); missing permission checks on the outbound mail relay and disk diagnostics pages and on automation policy information, so a low-privileged user changes mail relay settings and reads other customers automation policies'+}
{+    fixed: N-central 2026.4 Hotfix 5+}
{+  - id: CVE-2026-148709+}
{+    cvss: '6.3'+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status:+}
{+      - poc-public+}
{+      - patch-available+}
{+    affected: 'N-central before 2026.4.1 HF5 (CNA wording); reflected cross-site scripting in several web interface pages and a main panel loader+} that {+accepts another origin, script runs in+} the [-fix will ship-]{+browser of an authenticated user who opens a crafted link'+}
{+    fixed: N-central 2026.4 Hotfix 5+}
{+  - id: CVE-2026-148710+}
{+    cvss: '6.3'+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: post-auth+}
{+    status:+}
{+      - poc-public+}
{+      - patch-available+}
{+    affected: 'N-central before 2026.4.1 HF5 (CNA wording); stored text, including device and agent data and PSA integration data, is shown as HTML, script runs+} in {+the browser of an authenticated user who views the page'+}
{+    fixed:+} N-central 2026.4 Hotfix [-5"-]{+5+}
@@ -420,0 +509,40 @@ sources:
  {+- url: https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available+}
{+    publisher: N-able+}
{+    date: '2026-12-07'+}
{+    role: corroborating+}
{+  - url: https://ravenai.sh/blog/one-port-to-root-them-all+}
{+    publisher: RavenAI+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
{+  - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151498+}
{+    publisher: ENISA EUVD (N-able as CNA)+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
{+  - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151499+}
{+    publisher: ENISA EUVD (N-able as CNA)+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
{+  - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151500+}
{+    publisher: ENISA EUVD (N-able as CNA)+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
{+  - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151501+}
{+    publisher: ENISA EUVD (N-able as CNA)+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
{+  - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151502+}
{+    publisher: ENISA EUVD (N-able as CNA)+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
{+  - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151503+}
{+    publisher: ENISA EUVD (N-able as CNA)+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
{+  - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151504+}
{+    publisher: ENISA EUVD (N-able as CNA)+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
{+  - url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151505+}
{+    publisher: ENISA EUVD (N-able as CNA)+}
{+    date: '2026-12-09'+}
{+    role: corroborating+}
@@ -486 +614 @@ actions:
  - Upgrade every on-premises N-central server to 2026.4 Hotfix [-4 (build 2026.4.1.40)-]{+5+} and every Agent and Probe to 2026.4.1.40 even if upgraded for an earlier [-hotfix, confirm the Legacy API is disabled and not reachable from the internet, and on any server that had the Legacy API on check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path, treating a hit as a full compromise, because public proof-of-concept code exists for all 17 new CVE ids, Hotfix 2 did not stop 4EverAble2Shell and N-able does not say a later hotfix fixes it.-]{+hotfix.+}
@@ -574,0 +703,9 @@ updates:
  {+- at: "2026-12-11T04:43:08Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      N-able released N-central 2026.4 Hotfix 5 on 2026-12-07, fixing CVE-2026-125958 and eight newer ids,+}
{+      CVE-2026-148703 to CVE-2026-148710, for which N-able says proof-of-concept exploits are public.+}
{+      On-premises customers upgrade the server to Hotfix 5 with no Agent or Probe upgrade required, and,+}
{+      as of 2026-12-09, N-able has no definitive indicator-of-compromise procedure for them.+}
{+    fields: [actions, body, cves, headline, sources, summary, title]+}
@@ -583 +720 @@ On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthen
… an on-premises N-central server, yours or an IT provider's, below [-build 2026.4.1.39,-]{+Hotfix 5 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151498)),+} and for the second set any build up to Hotfix …
@@ -587 +724 @@ On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthen
**Defender takeaway:** upgrade on-premises servers to Hotfix [-4 (build 2026.4.1.40),-]{+5 ([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)),+} then every Agent and [-Probe, those on an earlier hotfix included-]{+Probe to Hotfix 4's build 2026.4.1.40+} ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)), [-and-]{+and, on a server not yet upgraded,+} confirm the Legacy API is disabled and not internet-reachable, because … 19 of the 21 compromised servers already ran it ([Huntback, [-2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)) and N-able does not say a later hotfix fixes it;-]{+2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers));+} treat a hit as a full compromise and rotate the … Ask each IT provider managing your endpoints through N-central whether [-it runs a-]{+its on-premises+} server [-on premises and has upgraded it.-]{+is upgraded.+}
@@ -619,0 +757,8 @@ N-able released N-central 2026.4 Hotfix 4, build 2026.4.1.40, on 2026-11-20: it

{+## Update — 2026-12-11T04:43:08Z+}

{+N-able released N-central 2026.4 Hotfix 5 on 2026-12-07 and, in a blog … (147 words, whole in the current state above) … and reflected and stored cross-site scripting ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151504)) ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151505)).+}

{+N-able says proof-of-concept exploits for the related CVEs have been publicly released, … (133 words, whole in the current state above) … planted content runs when a ProductAdmin opens an ordinary page ([RavenAI, 2026-12-09](https://ravenai.sh/blog/one-port-to-root-them-all)).+}

{+As of 2026-12-09 N-able has not yet published a definitive indicator-of-compromise procedure … (76 words, whole in the current state above) … scheduled tasks, remote sessions or unexpected Agent or Probe activity ([N-able, 2026-12-07](https://www.n-able.com/de/blog/continuing-to-strengthen-n-central-hotfix-5-now-available)).+}
