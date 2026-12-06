# review entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 16/16, updates 7/8, sections 3/7 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: 'N-able N-central: 33 alleged flaws published, and Hotfix 3 (build 2026.4.1.39, 2026-11-16) now fixes 17 more CVE ids and blocks the Legacy API permanently, which 4EverAble2Shell (Apache Axis CVE-2026-90436, exploited on at least 21 servers) and Agent2Shell need; N-able does not say either chain is fixed, and public proof-of-concept code exists for the 17'
    5  headline: 'N-central: move servers, Agents and Probes to Hotfix 4 (2026.4.1.40); 4EverAble2Shell exploited, PoCs public'
    6  summary: 'An independent researcher published proof-of-concept code on 2026-11-08 and 2026-11-09 for what Huntress counts as 33 critical flaws in N-able''s N-central appliance, and a second disclosure on 2026-11-12 added 4EverAble2Shell, a chain through Apache Axis (CVE-2026-90436) that works against Hotfix 2 when the Legacy API is on and is exploited on at least 21 production servers, and Agent2Shell, SYSTEM commands on managed Windows endpoints. Hotfix 2 (build 2026.4.1.26, 2026-11-10) fixed seven CVE ids and Hotfix 3 (build 2026.4.1.39, 2026-11-16) fixes 17 more, hardens how Agents and Probes authenticate and blocks the Legacy API permanently, but N-able does not name either chain or say it is fixed; Huntress reports public proof-of-concept code for all 17 and no exploitation of them in its partners'' environments. Hotfix 4 (build 2026.4.1.40, 2026-11-20) builds on Hotfix 3, updates N-central''s Java for CVE-2026-114938 and re-enables remote control and Intune, and N-able tells customers to move every on-premises server and every Agent and Probe to it, including those upgraded for an earlier hotfix.'
    7  discovered_at: '2026-11-10T03:51:00Z'
    8  updated_at: "2026-12-06T14:54:49Z"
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
  329        - no-patch
  330      affected: "N-central appliances that accept an .nsp update package from an authenticated administrator; N-able's CNA record says N-central through 24.6.1, while Rapid7 demonstrated the chain on 2026.3.1.10, and neither names a fixed build (CVSS 4.0 7.5 per both)"
  331      fixed: "none yet; N-able told Rapid7 on 2026-12-02 that the fix will ship in N-central 2026.4 Hotfix 5"
  332  sources:
  333    - url: https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains
  334      publisher: Huntress
  335      date: '2026-11-09'
  336      role: primary
  337    - url: https://www.bleepingcomputer.com/news/security/n-able-takes-cloud-platform-offline-after-30-plus-zero-days-published/
  338      publisher: BleepingComputer
  339      date: '2026-11-09'
  340      role: corroborating
  341    - url: https://fieldeffect.com/blog/n-central-offline-alleged-zero-days
  342      publisher: Field Effect
  343      date: '2026-11-09'
  344      role: corroborating
  345    - url: https://censys.com/advisory/n-able-n-central/
  346      publisher: Censys
  347      date: '2026-11-09'
  348      role: corroborating
  349    - url: https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/
  350      publisher: N-able (N-central 2026.4 HF2 release notes)
  351      date: '2026-11-10'
  352      role: primary
  353    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122942
  354      publisher: N-able CNA record CVE-2026-125883, via ENISA EUVD
  355      date: '2026-11-10'
  356      role: corroborating
  357    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122961
  358      publisher: N-able CNA record CVE-2026-125881, via ENISA EUVD
  359      date: '2026-11-10'
  360      role: corroborating
  361    - url: https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains
  362      publisher: Huntress (update of 2026-11-10)
  363      date: '2026-11-10'
  364      role: corroborating
  365    - url: https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/
  366      publisher: BleepingComputer
  367      date: '2026-11-12'
  368      role: corroborating
  369    - url: https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers
  370      publisher: Huntback
  371      date: '2026-11-12'
  372      role: corroborating
  373    - url: https://previdian.com/VULN-2026-0009
  374      publisher: Previdian
  375      date: '2026-11-12'
  376      role: corroborating
  377    - url: https://thehackernews.com/2026/11/new-n-central-exploits-work-against.html
  378      publisher: The Hacker News
  379      date: '2026-11-12'
  380      role: corroborating
  381    - url: https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities
  382      publisher: Tenable (FAQ, revised in place)
  383      date: '2026-11-11'
  384      role: corroborating
  385    - url: https://openwall.com/lists/oss-security/2026/11/06/12
  386      publisher: Apache Axis project (via oss-security)
  387      date: '2026-11-06'
  388      role: corroborating
  389    - url: https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains
  390      publisher: Huntress (updates of 2026-11-12)
  391      date: '2026-11-12'
  392      role: corroborating
  393    - url: https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains
  394      publisher: Huntress (updates of 2026-11-13)
  395      date: '2026-11-13'
  396      role: corroborating
  397    - url: https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/
  398      publisher: N-able (N-central 2026.4 HF3 release notes)
  399      date: '2026-11-16'
  400      role: primary
  401    - url: https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains
  402      publisher: Huntress (updates of 2026-11-17)
  403      date: '2026-11-17'
  404      role: corroborating
  405    - url: https://www.cisa.gov/news-events/alerts/2026/11/18/cisa-adds-four-known-exploited-vulnerabilities-catalog
  406      publisher: CISA
  407      date: '2026-11-18'
  408      role: corroborating
  409    - url: https://www.n-able.com/blog/n-able-vulnerability-remediation-update
  410      publisher: N-able (vulnerability remediation update, revised in place)
  411      date: '2026-11-20'
  412      role: primary
  413    - url: https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/
  414      publisher: Rapid7
  415      date: '2026-11-30'
  416      role: corroborating
  417    - url: https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122957
  418      publisher: N-able CNA record (ENISA EUVD)
  419      date: '2026-11-10'
  420      role: corroborating
  421  closed_sources: []
  422  evidence:
        … 16 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 423-470
  471  verification: multi-source
  472  sourcing_note: 'N-able''s release notes carry the builds, scope and upgrade order; the CVE descriptions are Huntress''s, with CVSS 4.0 scores and affected versions from N-able''s CNA records in ENISA''s database. The 33-flaw count and every technical claim are the researcher''s and unvalidated; BleepingComputer dates the repository to the evening of 8 November, Censys the disclosure to 8 November and the proof of concept to 9 November. Exploitation of the second chain rests on Huntback''s mining-pool count and Previdian''s honeypot as BleepingComputer and Tenable report, the proof-of-concept claim for the 17 new ids on Huntress alone, and N-able''s statements are as those sources relay them.'
  473  confidence: medium
  474  references:
  475    - 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  476    - 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  477    - 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain
  478  deep_dive: false
  479  deep_dive_category: null
  480  org_triage: null
  481  classification:
  482    reliability: B
  483    credibility: 2
  484  watchlist_hit: false
  485  actions:
  486    - Upgrade every on-premises N-central server to 2026.4 Hotfix 4 (build 2026.4.1.40) and every Agent and Probe to 2026.4.1.40 even if upgraded for an earlier hotfix, confirm the Legacy API is disabled and not reachable from the internet, and on any server that had the Legacy API on check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path, treating a hit as a full compromise, because public proof-of-concept code exists for all 17 new CVE ids, Hotfix 2 did not stop 4EverAble2Shell and N-able does not say a later hotfix fixes it.
  487  updates:
  488  … 2026-11-11T03:49:03Z update: N-able released N-central 2026.4 Hotfix 2 (build 2026.4.1.26) on 2026-11-10 with seven CVE ids, which replaces the entry's statements that no fix, no CVE ids and no affected or fixed builds existed, and reports scanning activity associated with the public proof-of-concept code but no evidence of successful exploitation; on-premises servers must be upgraded and every Agent and Probe upgraded too.
  503  … 2026-11-13T03:54:38Z update: The researcher's second exploit set, 4EverAble2Shell, chains Apache Axis CVE-2026-90436 with a root escalation, works against Hotfix 2 when the Legacy API is on and is exploited on at least 21 production servers per Huntback, with attempts recorded on Previdian's honeypot; N-able has no fix yet and says it has seen no signs of compromise.
  521  … 2026-11-14T04:00:03Z update: N-able confirmed via Huntress that Agent2Shell, the researcher's other chain set that gives an unauthenticated attacker SYSTEM commands on managed Windows endpoints, also needs the non-default Legacy API, and N-able has published indicators of compromise for customers that have not disabled it; N-able still has no fix, and its earlier statement that it saw no signs of compromise predates the indicators.
  531  … 2026-11-15T15:01:23Z correction internal: N-able requires every customer to upgrade Agents and Probes and recommends Agents first; the summary and the 2026-11-11 section no longer present the order as mandatory.
  539  … 2026-11-18T05:12:35Z update: N-able released Hotfix 3 (build 2026.4.1.39, 2026-11-16): 17 more CVE ids fixed, Agent and Probe authentication hardened, the Legacy API permanently blocked, and every Agent and Probe must be upgraded even from Hotfix 2. N-able does not say Hotfix 3 fixes 4EverAble2Shell or Agent2Shell, and Huntress reports public proof-of-concept code for all 17 ids.
  548  … 2026-11-22T14:52:29Z update: CISA listed the Apache Axis flaw CVE-2026-90436 behind 4EverAble2Shell as exploited on 2026-11-18. N-able's remediation page reads agent impersonation more narrowly than Huntress reads Agent2Shell: it needs an existing foothold on an endpoint and yields only what an agent receives.
  556  … 2026-12-01T04:40:56Z update: Rapid7 disclosed CVE-2026-125958 on 2026-11-30, the third flaw of its unauthenticated root chain: an N-central administrator can upload an unsigned update package that runs as root, N-able's advisory lists no resolution per Rapid7, and a public proof of concept chains it with CVE-2026-86206 and CVE-2026-86207 against a 2026.3.1.10 appliance.
  565    - at: "2026-12-06T14:54:49Z"
  566      run_id: 2026-12-06T1406Z-audit
  567      type: update
  568      summary: >
  569        N-able's Hotfix 4 (build 2026.4.1.40, 2026-11-20) is now the target for on-premises servers and for
  570        every Agent and Probe, and N-able confirmed on 2026-12-02 that CVE-2026-125958 is distinct from
  571        CVE-2026-129271 and will be fixed in Hotfix 5. Two earlier Tenable-sourced clauses are re-cited to
  572        N-able or dropped, and N-able's and Tenable's living pages carry their own page dates.
  573      fields: [actions, body, cves, headline, sources, summary]
  574  migrated_from: null
  575  ---
  576  An independent researcher published what Huntress counts as 33 critical flaws in the N-central appliance, chaining into four exploits, and N-able took its hosted environments offline on 2026-11-09 ([Huntress, 2026-11-09](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  577  
  578  On 2026-11-10 N-able released N-central 2026.4 Hotfix 2, build 2026.4.1.26, for which Huntress lists seven CVE ids ([N-able, 2026-11-10](https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/); [Huntress, 2026-11-10](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains); [N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122942); [N-able CNA record, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-122961)).
  579  
  580  On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthenticated command execution as root that requires the Legacy API to be enabled, per BleepingComputer; it chains CVE-2026-90436, an Apache Axis 1.x deserialization flaw for which Apache does not expect a fix, with a root escalation in N-central's maintenance helper ([BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/); [Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12); [Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)). Huntback counts at least 21 servers, 19 of them on Hotfix 2, in North America, South Africa and Europe but not Switzerland, and Previdian's sensors recorded attempts at the chain ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009)). Agent2Shell is a set of more than ten issues in how the server talks to Windows Agents and Probes, two chains of which let an unauthenticated attacker who can reach the server run commands as SYSTEM on managed endpoints; N-able confirmed it also requires the non-default Legacy API ([The Hacker News, 2026-11-12](https://thehackernews.com/2026/11/new-n-central-exploits-work-against.html); [Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). N-able has published indicators of compromise for customers that have not disabled the Legacy API ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). Hotfix 3 of 2026-11-16 fixes 17 more CVE ids, hardens how Agents and Probes authenticate and blocks the Legacy API permanently, without naming 4EverAble2Shell or Agent2Shell or saying either is fixed ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)); Huntress reports public proof-of-concept code for all 17 and no exploitation of them in its partners' environments ([Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  581  
  582  **Exposure:** an on-premises N-central server, yours or an IT provider's, below build 2026.4.1.39, and for the second set any build up to Hotfix 2 when the Legacy API, off by default, is on and reachable ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)); an Agent or Probe not on Hotfix 3 can be impersonated ([N-able, 2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)). A compromised server reaches the systems N-central manages ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)).
  583  
  584  **Detection:** in N-central's authentication and audit logs from 2026-11-08 onward, unexpected logins, new administrator accounts and changes to stored credentials or API integrations; on managed endpoints, unscheduled software deployments, scripts and remote-control sessions ([Huntress, 2026-11-09](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains); [Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). For 4EverAble2Shell, Huntback names POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file path, a systemd unit or cron entry relaunching a miner and a hidden miner directory under /tmp or /var/tmp ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)). Huntress's Agent2Shell indicators are static analysis only: SYSTEM PowerShell with an encoded command spawned by the Agent, where an Agent child PowerShell is common and the command is what matters ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  585  
  586  **Defender takeaway:** upgrade on-premises servers to Hotfix 4 (build 2026.4.1.40), then every Agent and Probe, those on an earlier hotfix included ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)), and confirm the Legacy API is disabled and not internet-reachable, because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)) and N-able does not say a later hotfix fixes it; treat a hit as a full compromise and rotate the administrator, service and integration credentials the platform holds where activity looks unauthorised ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). Ask each IT provider managing your endpoints through N-central whether it runs a server on premises and has upgraded it.
  587  
  588  ## Update — 2026-11-11T03:49:03Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 119 words, lines 588-591
  592  ## Update — 2026-11-13T03:54:38Z
  593  
  594  The researcher's second exploit set, 4EverAble2Shell, published on 2026-11-12, works against Hotfix 2 builds when the Legacy API is turned on and reachable, and no fix exists. It pairs CVE-2026-90436 in the Apache Axis 1.x SOAP engine ([Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12)) with a separate root escalation ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)). Huntback counts at least 21 production servers, 19 of them on Hotfix 2, mining for one operator ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)), Previdian's sensors recorded attempts at the chain ([Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009)), and BleepingComputer relays both ([BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)). N-able said on 2026-11-12 that it had seen no signs of compromise ([Tenable, 2026-11-11](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities)); Huntress says a Hotfix 2 server with the Legacy API disabled is not exposed to this chain ([Huntress, 2026-11-12](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  595  
  596  ## Update — 2026-11-14T04:00:03Z
  597  
  598  The researcher's 2026-11-12 disclosure also includes Agent2Shell, which The Hacker News describes as more than ten zero-day flaws used to run commands as SYSTEM on managed Windows agents, assuming the attacker knows the target appliance ID ([The Hacker News, 2026-11-12](https://thehackernews.com/2026/11/new-n-central-exploits-work-against.html)). Huntress describes it as a set of more than ten issues in how the N-central server communicates with Windows Agents and Probes, two chains of which let an unauthenticated attacker who can reach the server run commands on managed Windows endpoints, including as SYSTEM ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). Huntress relays that N-able confirmed Agent2Shell, like 4EverAble2Shell, requires the non-default Legacy API to be enabled, which settles the question Huntress and Tenable had left open on 2026-11-12, and that on 2026-11-13 at 13:40 UTC N-able said it had identified indicators of compromise for customers that have not disabled the Legacy API ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)); the statement that N-able had seen no signs of compromise dates from 2026-11-12 ([Tenable, 2026-11-11](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities)). Huntress has not observed exploitation of these issues in its partners' environments, and its Agent2Shell indicators come from static analysis of the proof of concept, not from attacks seen ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). N-able had temporarily disabled the N-central Intune integration and direct Remote Control ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)).
  599  
  600  ## Update — 2026-11-18T05:12:35Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 327 words, lines 600-607
  608  ## Update — 2026-11-22T14:52:29Z
  609  
  610  CISA added the Apache Axis flaw CVE-2026-90436 to its Known Exploited Vulnerabilities catalog on 2026-11-18 ([CISA, 2026-11-18](https://www.cisa.gov/news-events/alerts/2026/11/18/cisa-adds-four-known-exploited-vulnerabilities-catalog)). N-able's own remediation update reads the agent-side risk more narrowly than Huntress: it says the Legacy API is off by default, and that exploiting agent impersonation needs an existing foothold on an endpoint and yields only the information an agent receives and the values an agent can set ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)), while Huntress describes two Agent2Shell chains that let an unauthenticated attacker who can reach the server run commands on managed Windows endpoints ([Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
  611  
  612  ## Update — 2026-12-01T04:40:56Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 231 words, lines 612-615
  616  ## Update — 2026-12-06T14:54:49Z
  617  
  618  N-able released N-central 2026.4 Hotfix 4, build 2026.4.1.40, on 2026-11-20: it builds on Hotfix 3, updates the Java package N-central uses to fix CVE-2026-114938 and re-enables remote control and the Intune integration, and N-able tells on-premises customers to upgrade their servers to 2026.4.1.40 and every customer to move all Agents and Probes to that version, even those upgraded for an earlier hotfix ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)). N-able confirmed to Rapid7 on 2026-12-02 that CVE-2026-129271 and CVE-2026-125958 are two distinct vulnerabilities with distinct root causes, and that CVE-2026-125958 will be remediated in N-central 2026.4 Hotfix 5 ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)). The Intune and Remote Control shutdown in the 2026-11-14 update is N-able's own statement, and the claim that N-able had no fix for the new exploits is dropped from the 2026-11-13 update because Tenable's revised FAQ no longer carries it ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update); [Tenable, 2026-11-11](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -5,2 +5,2 @@ title: 'N-able N-central: 33 alleged flaws published, and Hotfix 3 (build 2026.4
headline: 'N-central: [-Hotfix 3 fixes 17 more CVEs-]{+move servers, Agents+} and [-blocks the Legacy API;-]{+Probes to Hotfix 4 (2026.4.1.40);+} 4EverAble2Shell [-exploited; upgrade Agents too'-]{+exploited, PoCs public'+}
summary: 'An independent researcher published proof-of-concept code on 2026-11-08 and 2026-11-09 for what Huntress counts as 33 critical flaws in N-able''s N-central appliance, and a second disclosure on 2026-11-12 added 4EverAble2Shell, a chain through Apache Axis (CVE-2026-90436) that works against Hotfix 2 when the Legacy API is on and is exploited on at least 21 production servers, and Agent2Shell, SYSTEM commands on managed Windows endpoints. Hotfix 2 (build 2026.4.1.26, 2026-11-10) fixed seven CVE ids and Hotfix 3 (build 2026.4.1.39, 2026-11-16) fixes 17 more, hardens how Agents and Probes authenticate and blocks the Legacy API permanently, but N-able does not name either chain or say it is fixed; Huntress reports public proof-of-concept code for all 17 and no exploitation of them in its partners'' environments. [-Every-]{+Hotfix 4 (build 2026.4.1.40, 2026-11-20) builds on Hotfix 3, updates N-central''s Java for CVE-2026-114938 and re-enables remote control and Intune, and N-able tells customers to move every+} on-premises server and every Agent and Probe [-must be on Hotfix 3,-]{+to it,+} including those [-already on Hotfix 2.'-]{+upgraded for an earlier hotfix.'+}
@@ -8 +8 @@ discovered_at: '2026-11-10T03:51:00Z'
updated_at: [-"2026-12-01T04:40:56Z"-]{+"2026-12-06T14:54:49Z"+}
@@ -331 +331 @@ cves:
    fixed: "none [-listed in N-able's advisory for this id, per-]{+yet; N-able told+} Rapid7 on [-2026-11-30"-]{+2026-12-02 that the fix will ship in N-central 2026.4 Hotfix 5"+}
@@ -382,2 +382,2 @@ sources:
    publisher: Tenable {+(FAQ, revised in place)+}
    date: [-'2026-11-12'-]{+'2026-11-11'+}
@@ -410,2 +410,2 @@ sources:
    publisher: N-able (vulnerability remediation [-update)-]{+update, revised in place)+}
    date: [-'2026-11-13'-]{+'2026-11-20'+}
@@ -486 +486 @@ actions:
  - Upgrade every on-premises N-central server to 2026.4 Hotfix [-3-]{+4+} (build [-2026.4.1.39)-]{+2026.4.1.40)+} and every Agent and Probe to [-2026.4.1 HF3-]{+2026.4.1.40+} even if [-already on Hotfix 2,-]{+upgraded for an earlier hotfix,+} confirm the Legacy API is disabled and not reachable from the internet, and on any server that had the Legacy API on check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path, treating a hit as a full compromise, because public proof-of-concept code exists for all 17 new CVE ids, Hotfix 2 did not stop 4EverAble2Shell and N-able does not say [-Hotfix 3-]{+a later hotfix+} fixes it.
@@ -564,0 +565,9 @@ updates:
  {+- at: "2026-12-06T14:54:49Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      N-able's Hotfix 4 (build 2026.4.1.40, 2026-11-20) is now the target for on-premises servers and for+}
{+      every Agent and Probe, and N-able confirmed on 2026-12-02 that CVE-2026-125958 is distinct from+}
{+      CVE-2026-129271 and will be fixed in Hotfix 5. Two earlier Tenable-sourced clauses are re-cited to+}
{+      N-able or dropped, and N-able's and Tenable's living pages carry their own page dates.+}
{+    fields: [actions, body, cves, headline, sources, summary]+}
@@ -577 +586 @@ On 2026-11-12 the researcher published a second set. 4EverAble2Shell is unauthen
**Defender takeaway:** upgrade on-premises servers to Hotfix [-3,-]{+4 (build 2026.4.1.40),+} then every Agent and Probe, those[-already-] on [-Hotfix 2-]{+an earlier hotfix+} included ([N-able, [-2026-11-16](https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/)),-]{+2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)),+} and confirm the Legacy API is disabled and not internet-reachable, because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)) and N-able does not say [-Hotfix 3-]{+a later hotfix+} fixes it; treat a hit as a full compromise and rotate the administrator, service and integration credentials the platform holds where activity looks unauthorised ([Field Effect, 2026-11-09](https://fieldeffect.com/blog/n-central-offline-alleged-zero-days)). Ask each IT provider managing your endpoints through N-central whether it runs a server on premises and has upgraded it.
@@ -585 +594 @@ N-able released N-central 2026.4 Hotfix 2, build 2026.4.1.26, on 2026-11-10 as a
The researcher's second exploit set, 4EverAble2Shell, published on 2026-11-12, works against Hotfix 2 builds when the Legacy API is turned on and reachable, and no fix exists. It pairs CVE-2026-90436 in the Apache Axis 1.x SOAP engine ([Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12)) with a separate root escalation ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)). Huntback counts at least 21 production servers, 19 of them on Hotfix 2, mining for one operator ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)), Previdian's sensors recorded attempts at the chain ([Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009)), and BleepingComputer relays both ([BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)). N-able said on 2026-11-12 that it had seen no signs of [-compromise, had no fix for the new claims and planned a follow-up hotfix-]{+compromise+} ([Tenable, [-2026-11-12](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities));-]{+2026-11-11](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities));+} Huntress says a Hotfix 2 server with the Legacy API disabled is not exposed to this chain ([Huntress, 2026-11-12](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
@@ -589 +598 @@ The researcher's second exploit set, 4EverAble2Shell, published on 2026-11-12, w
The researcher's 2026-11-12 disclosure also includes Agent2Shell, which The Hacker News describes as more than ten zero-day flaws used to run commands as SYSTEM on managed Windows agents, assuming the attacker knows the target appliance ID ([The Hacker News, 2026-11-12](https://thehackernews.com/2026/11/new-n-central-exploits-work-against.html)). Huntress describes it as a set of more than ten issues in how the N-central server communicates with Windows Agents and Probes, two chains of which let an unauthenticated attacker who can reach the server run commands on managed Windows endpoints, including as SYSTEM ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)). Huntress relays that N-able confirmed Agent2Shell, like 4EverAble2Shell, requires the non-default Legacy API to be enabled, which settles the question Huntress and Tenable had left open on 2026-11-12, and that on 2026-11-13 at 13:40 UTC N-able said it had identified indicators of compromise for customers that have not disabled the Legacy API ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)); the statement that N-able had seen no signs of compromise dates from 2026-11-12 ([Tenable, [-2026-11-12](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities)).-]{+2026-11-11](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities)).+} Huntress has not observed exploitation of these issues in its partners' environments, and its Agent2Shell indicators come from static analysis of the proof of concept, not from attacks seen ([Huntress, 2026-11-13](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).[-Tenable adds that-] N-able [-has-]{+had+} temporarily [-deactivated-]{+disabled+} the {+N-central+} Intune integration [-for on-premises customers running it ([Tenable, 2026-11-12](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities)).-]{+and direct Remote Control ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)).+}
@@ -601 +610 @@ Huntress reports that public proof-of-concept code for all 17 CVE ids appeared o
CISA added the Apache Axis flaw CVE-2026-90436 to its Known Exploited Vulnerabilities catalog on 2026-11-18 ([CISA, 2026-11-18](https://www.cisa.gov/news-events/alerts/2026/11/18/cisa-adds-four-known-exploited-vulnerabilities-catalog)). N-able's own remediation update reads the agent-side risk more narrowly than Huntress: it says the Legacy API is off by default, and that exploiting agent impersonation needs an existing foothold on an endpoint and yields only the information an agent receives and the values an agent can set ([N-able, [-2026-11-13](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)),-]{+2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)),+} while Huntress describes two Agent2Shell chains that let an unauthenticated attacker who can reach the server run commands on managed Windows endpoints ([Huntress, 2026-11-17](https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains)).
@@ -605,0 +615,4 @@ Rapid7 disclosed CVE-2026-125958 on 2026-11-30, the third flaw of an unauthentic

{+## Update — 2026-12-06T14:54:49Z+}

{+N-able released N-central 2026.4 Hotfix 4, build 2026.4.1.40, on 2026-11-20: it builds on Hotfix 3, updates the Java package N-central uses to fix CVE-2026-114938 and re-enables remote control and the Intune integration, and N-able tells on-premises customers to upgrade their servers to 2026.4.1.40 and every customer to move all Agents and Probes to that version, even those upgraded for an earlier hotfix ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update)). N-able confirmed to Rapid7 on 2026-12-02 that CVE-2026-129271 and CVE-2026-125958 are two distinct vulnerabilities with distinct root causes, and that CVE-2026-125958 will be remediated in N-central 2026.4 Hotfix 5 ([Rapid7, 2026-11-30](https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/)). The Intune and Remote Control shutdown in the 2026-11-14 update is N-able's own statement, and the claim that N-able had no fix for the new exploits is dropped from the 2026-11-13 update because Tenable's revised FAQ no longer carries it ([N-able, 2026-11-20](https://www.n-able.com/blog/n-able-vulnerability-remediation-update); [Tenable, 2026-11-11](https://www.tenable.com/blog/able2shell-frequently-asked-questions-for-reported-n-able-n-central-zero-day-vulnerabilities)).+}
