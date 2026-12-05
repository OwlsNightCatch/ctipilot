# review entries/2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws.md against 165652f7afc36a4fbff204ce8d8c8372cbe18017 for 2026-12-05T0355Z-intel: current state and every change whole; collapsed: updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Zimbra Collaboration Suite: 26 of 32 Rapid7-tracked flaws covered here have no confirmed fix in ZCS 10.1.22, across calendar, web-client XSS and admin roles"
    5  headline: "Zimbra: 26 of the 32 flaws covered here have no fix in ZCS 10.1.22; hunt loginAs grants after upgrading"
    6  summary: >
    7    Rapid7 published details and proof-of-concept code on 2026-12-02 for nine Zimbra Collaboration Suite flaws: three iCalendar forgeries, four stored XSS flaws rated CVSS 9.3 and two mailbox-delegation flaws, and its tracker now lists 23 further findings under CVE-2026-137834 to CVE-2026-137857 in the web clients, delegated administration, Ubuntu packaging and pre-authentication denial of service. The tracker lists 26 of the 32 with no confirmed fix in ZCS 10.1.22 of 2026-12-02, which it says updates NGINX and its proxy packages, while NCSC-NL and the CNA record scope the further ids through 10.1.21. The tracker's index lists 44 findings with no confirmed fix in all, more than the 32 covered here. Neither Rapid7's post nor its tracker describes in-the-wild exploitation.
    8  discovered_at: "2026-12-02T18:58:42Z"
    9  updated_at: "2026-12-05T04:41:54Z"
   10  event_date: "2026-12-02"
   11  run_id: 2026-12-02T1823Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, poc-public, patch-available, no-patch, zero-click]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:zimbra-collaboration"]
   18  techniques: [T1190, T1059.007, T1098.002, T1114.003, T1068, T1499.004]
   19  affected_products: ["Zimbra Collaboration Suite"]
   20  cves:
   21    - id: CVE-2026-93627
   22      cvss: "5.3"
   23      epss: null
   24      type: logic-flaw
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, no-patch]
   28      affected: "10.1.16 and 10.1.21 to 10.1.22, complete range unknown (Rapid7 tracker); needs an existing meeting's UID, organizer and sequence"
   29      fixed: "No confirmed fix (Rapid7 tracker)"
   30    - id: CVE-2026-93628
   31      cvss: "5.3"
   32      epss: null
   33      type: logic-flaw
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [poc-public, no-patch]
   37      affected: "10.1.16 and 10.1.21 to 10.1.22, complete range unknown (Rapid7 tracker); needs an existing meeting's UID, organizer, attendee and sequence"
   38      fixed: "No confirmed fix (Rapid7 tracker)"
   39    - id: CVE-2026-93629
   40      cvss: "5.3"
   41      epss: null
   42      type: logic-flaw
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [poc-public, no-patch]
   46      affected: "10.1.16 and 10.1.21 to 10.1.22, complete range unknown (Rapid7 tracker), auto-add enabled (default in the tested release)"
   47      fixed: "No confirmed fix (Rapid7 tracker)"
   48    - id: CVE-2026-93647
   49      cvss: "9.3"
   50      epss: null
   51      type: xss
   52      vector: user-interaction
   53      auth: pre-auth
   54      status: [poc-public, patch-available]
   55      affected: "Before 10.1.21 (Rapid7 tracker)"
   56      fixed: "ZCS 10.1.21"
   57    - id: CVE-2026-93648
   58      cvss: "9.3"
   59      epss: null
   60      type: xss
   61      vector: user-interaction
   62      auth: pre-auth
   63      status: [poc-public, no-patch]
   64      affected: "10.1.0 to 10.1.22 (Rapid7 tracker), Classic client with Group Calendar enabled"
   65      fixed: "No confirmed fix (Rapid7 tracker); ZCS 10.1.22 leaves it unchanged"
   66    - id: CVE-2026-93641
   67      cvss: "9.3"
   68      epss: null
   69      type: xss
   70      vector: user-interaction
   71      auth: pre-auth
   72      status: [poc-public, patch-available]
   73      affected: "Before 10.1.21 (Rapid7 tracker)"
   74      fixed: "ZCS 10.1.21"
   75    - id: CVE-2026-93642
   76      cvss: "9.3"
   77      epss: null
   78      type: xss
   79      vector: user-interaction
   80      auth: pre-auth
   81      status: [poc-public, patch-available]
   82      affected: "Before 10.1.21 (Rapid7 tracker)"
   83      fixed: "ZCS 10.1.21"
   84    - id: CVE-2026-50054
   85      cvss: "7.1"
   86      epss: null
   87      type: logic-flaw
   88      vector: zero-click
   89      auth: post-auth
   90      status: [poc-public, patch-available]
   91      affected: "ZCS 10.1.16 through 10.1.19, earliest affected release unknown (Rapid7 tracker)"
   92      fixed: "ZCS 10.1.20 blocks the original request path"
   93    - id: CVE-2026-137843
   94      cvss: "8.1"
   95      epss: null
   96      type: logic-flaw
   97      vector: zero-click
   98      auth: post-auth
   99      status: [poc-public, no-patch]
  100      affected: "10.1.0 to 10.1.22 (Rapid7 tracker), legacy GrantPermission request"
  101      fixed: "No confirmed fix (Rapid7 tracker)"
  102    - id: CVE-2026-137847
  103      cvss: "7.5"
  104      epss: null
  105      type: auth-bypass
  106      vector: zero-click
  107      auth: post-auth
  108      status: [patch-available]
  109      affected: "10.1.0–10.1.20 with password recovery enabled (Rapid7 tracker)"
  110      fixed: "ZCS 10.1.21 (Rapid7 tracker)"
  111    - id: CVE-2026-137834
  112      cvss: "9.3"
  113      epss: null
  114      type: xss
  115      vector: user-interaction
  116      auth: pre-auth
  117      status: [no-patch]
  118      affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"
  119      fixed: "No confirmed fix (Rapid7 tracker)"
  120    - id: CVE-2026-137835
  121      cvss: "9.3"
  122      epss: null
  123      type: xss
  124      vector: user-interaction
  125      auth: pre-auth
  126      status: [no-patch]
  127      affected: "10.1.0–10.1.22 with the Attach Mail Zimlet enabled (Rapid7 tracker)"
  128      fixed: "No confirmed fix (Rapid7 tracker)"
  129    - id: CVE-2026-137836
  130      cvss: "9.3"
  131      epss: null
  132      type: xss
  133      vector: user-interaction
  134      auth: pre-auth
  135      status: [no-patch]
  136      affected: "10.1.0–10.1.22 (Rapid7 tracker)"
  137      fixed: "No confirmed fix (Rapid7 tracker)"
  138    - id: CVE-2026-137837
  139      cvss: "9.3"
  140      epss: null
  141      type: xss
  142      vector: user-interaction
  143      auth: pre-auth
  144      status: [no-patch]
  145      affected: "10.1.0–10.1.22 (Rapid7 tracker)"
  146      fixed: "No confirmed fix (Rapid7 tracker)"
  147    - id: CVE-2026-137838
  148      cvss: "8.7"
  149      epss: null
  150      type: xss
  151      vector: user-interaction
  152      auth: post-auth
  153      status: [no-patch]
  154      affected: "10.1.0–10.1.22 in the Standard HTML client (Rapid7 tracker)"
  155      fixed: "No confirmed fix (Rapid7 tracker)"
  156    - id: CVE-2026-137839
  157      cvss: "8.7"
  158      epss: null
  159      type: xss
  160      vector: user-interaction
  161      auth: post-auth
  162      status: [no-patch]
  163      affected: "10.1.0–10.1.22 in the Standard HTML client (Rapid7 tracker)"
  164      fixed: "No confirmed fix (Rapid7 tracker)"
  165    - id: CVE-2026-137840
  166      cvss: "8.7"
  167      epss: null
  168      type: xss
  169      vector: user-interaction
  170      auth: post-auth
  171      status: [no-patch]
  172      affected: "10.1.0–10.1.22 (Rapid7 tracker)"
  173      fixed: "No confirmed fix (Rapid7 tracker)"
  174    - id: CVE-2026-137841
  175      cvss: "8.7"
  176      epss: null
  177      type: xss
  178      vector: user-interaction
  179      auth: post-auth
  180      status: [no-patch]
  181      affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"
  182      fixed: "No confirmed fix (Rapid7 tracker)"
  183    - id: CVE-2026-137842
  184      cvss: "4.7"
  185      epss: null
  186      type: logic-flaw
  187      vector: user-interaction
  188      auth: pre-auth
  189      status: [no-patch]
  190      affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"
  191      fixed: "No confirmed fix (Rapid7 tracker)"
  192    - id: CVE-2026-137844
  193      cvss: "8.1"
  194      epss: null
  195      type: auth-bypass
  196      vector: zero-click
  197      auth: post-auth
  198      status: [no-patch]
  199      affected: "10.1.0–10.1.22 with the applicable two-factor and app-password features enabled (Rapid7 tracker)"
  200      fixed: "No confirmed fix (Rapid7 tracker)"
  201    - id: CVE-2026-137845
  202      cvss: "8.1"
  203      epss: null
  204      type: auth-bypass
  205      vector: zero-click
  206      auth: post-auth
  207      status: [no-patch]
  208      affected: "10.1.0–10.1.22 (Rapid7 tracker)"
  209      fixed: "No confirmed fix (Rapid7 tracker)"
  210    - id: CVE-2026-137846
  211      cvss: "6.8"
  212      epss: null
  213      type: auth-bypass
  214      vector: zero-click
  215      auth: post-auth
  216      status: [no-patch]
  217      affected: "10.1.17–10.1.22 for the patched delegated SaveDraftRequest path (Rapid7 tracker)"
  218      fixed: "No confirmed fix (Rapid7 tracker)"
  219    - id: CVE-2026-137848
  220      cvss: "8.8"
  221      epss: null
  222      type: priv-esc
  223      vector: zero-click
  224      auth: post-auth
  225      status: [no-patch]
  226      affected: "10.1.0–10.1.22 with Archiving and Discovery enabled (Rapid7 tracker)"
  227      fixed: "No confirmed fix (Rapid7 tracker)"
  228    - id: CVE-2026-137849
  229      cvss: "8.1"
  230      epss: null
  231      type: priv-esc
  232      vector: zero-click
  233      auth: post-auth
  234      status: [no-patch]
  235      affected: "10.1.0–10.1.22 with the applicable Network HSM and object-store licence features enabled (Rapid7 tracker)"
  236      fixed: "No confirmed fix (Rapid7 tracker)"
  237    - id: CVE-2026-137850
  238      cvss: "7.8"
  239      epss: null
  240      type: lpe
  241      vector: local
  242      auth: post-auth
  243      status: [no-patch]
  244      affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"
  245      fixed: "No confirmed fix (Rapid7 tracker)"
  246    - id: CVE-2026-137851
  247      cvss: "7.3"
  248      epss: null
  249      type: lpe
  250      vector: local
  251      auth: post-auth
  252      status: [no-patch]
  253      affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"
  254      fixed: "No confirmed fix (Rapid7 tracker)"
  255    - id: CVE-2026-137852
  256      cvss: "7.3"
  257      epss: null
  258      type: lpe
  259      vector: local
  260      auth: post-auth
  261      status: [no-patch]
  262      affected: "10.1.7–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"
  263      fixed: "No confirmed fix (Rapid7 tracker)"
  264    - id: CVE-2026-137853
  265      cvss: "7.3"
  266      epss: null
  267      type: lpe
  268      vector: local
  269      auth: post-auth
  270      status: [patch-available]
  271      affected: "10.1.0–10.1.20; conditional on 10.1.21–10.1.22 (Rapid7 tracker)"
  272      fixed: "10.1.21 normally restricts ownership; extended repair reopens it (Rapid7 tracker)"
  273    - id: CVE-2026-137854
  274      cvss: "7.3"
  275      epss: null
  276      type: lpe
  277      vector: local
  278      auth: post-auth
  279      status: [no-patch]
  280      affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"
  281      fixed: "No confirmed fix (Rapid7 tracker)"
  282    - id: CVE-2026-137855
  283      cvss: "4.3"
  284      epss: null
  285      type: xss
  286      vector: user-interaction
  287      auth: pre-auth
  288      status: [no-patch]
  289      affected: "10.1.0–10.1.22 (Rapid7 tracker)"
  290      fixed: "No confirmed fix (Rapid7 tracker)"
  291    - id: CVE-2026-137856
  292      cvss: "7.5"
  293      epss: null
  294      type: dos
  295      vector: zero-click
  296      auth: pre-auth
  297      status: [no-patch]
  298      affected: "10.1.0–10.1.22 with GraphQL enabled (Rapid7 tracker)"
  299      fixed: "No confirmed fix (Rapid7 tracker)"
  300    - id: CVE-2026-137857
  301      cvss: "7.5"
  302      epss: null
  303      type: dos
  304      vector: zero-click
  305      auth: pre-auth
  306      status: [no-patch]
  307      affected: "10.1.0–10.1.22 (Rapid7 tracker)"
  308      fixed: "No confirmed fix (Rapid7 tracker)"
  309  sources:
  310    - url: "https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2"
  311      publisher: "Rapid7 (Untrusted Email to Browser Authority: Calendar Forgery and Stored XSS in Zimbra, Part 2)"
  312      date: "2026-12-02"
  313      role: primary
  314    - url: "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22"
  315      publisher: "Zimbra (ZCS 10.1.22 release notes)"
  316      date: "2026-12-02"
  317      role: corroborating
  318    - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker"
  319      publisher: "Rapid7 (Zimbra vulnerability tracker, living page)"
  320      date: "2026-12-02"
  321      role: corroborating
  322    - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md"
  323      publisher: "Rapid7 (tracker entry for CVE-2026-50054, living page)"
  324      date: "2026-12-02"
  325      role: corroborating
  326    - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md"
  327      publisher: "Rapid7 (tracker entry for CVE-2026-93627, living page)"
  328      date: "2026-12-02"
  329      role: corroborating
  330    - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93628.md"
  331      publisher: "Rapid7 (tracker entry for CVE-2026-93628, living page)"
  332      date: "2026-12-02"
  333      role: corroborating
  334    - url: "https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93629.md"
  335      publisher: "Rapid7 (tracker entry for CVE-2026-93629, living page)"
  336      date: "2026-12-02"
  337      role: corroborating
  338    - url: "https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md"
  339      publisher: "Rapid7 (Zimbra vulnerability tracker index, living page)"
  340      date: "2026-12-03"
  341      role: corroborating
  342    - url: "https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/vulnerabilities/CVE-2026-137848.md"
  343      publisher: "Rapid7 (Zimbra vulnerability tracker, CVE-2026-137848 analysis, living page)"
  344      date: "2026-12-03"
  345      role: corroborating
  346    - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284"
  347      publisher: "ENISA EUVD (record for CVE-2026-137834, assigned by Rapid7 as CNA)"
  348      date: "2026-12-03"
  349      role: corroborating
  350    - url: "https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json"
  351      publisher: "BSI CERT-Bund (WID-SEC-2026-4985)"
  352      date: "2026-12-03"
  353      role: corroborating
  354    - url: "https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json"
  355      publisher: "NCSC-NL (NCSC-2026-0531)"
  356      date: "2026-12-04"
  357      role: corroborating
  358    - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/"
  359      publisher: "CERT-FR (CERTFR-2026-AVI-1675)"
  360      date: "2026-12-04"
  361      role: corroborating
  362  closed_sources: []
  363  evidence: []
  364  verification: single-source
  365  sourcing_note: >
  366    Rapid7 is the discoverer and the only source for the scores and fix status of all 32 findings; its tracker index prints no date, and 2026-12-03 is the publication date of the CNA record for the first further id. NCSC-NL and the CNA record scope the further ids through 10.1.21, where Rapid7 reads 10.1.22.
  367  confidence: medium
  368  references: ["2026-07-22/zimbra-10-1-20-snmp-command-injection-rce-plus-stored-xss", "2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws"]
  369  deep_dive: false
  370  deep_dive_category: null
  371  org_triage: null
  372  classification:
  373    reliability: B
  374    credibility: 2
  375  watchlist_hit: false
  376  actions:
  377    - "Upgrade every self-hosted Zimbra Collaboration Suite to the latest release (10.1.22 carries the 10.1.21 fixes for the two forged-share XSS flaws and the COUNTER XSS flaw and the NGINX2Root patches for the bundled proxy), then list every account holding a loginAs ACE in LDAP and every Sieve forwarding rule and remove any nobody assigned deliberately, because an upgrade leaves earlier grants in place and a password reset does not end them."
  378  updates:
  379    - at: "2026-12-05T04:41:54Z"
  380      run_id: 2026-12-05T0355Z-intel
  381      type: update
  382      summary: >
  383        Rapid7's tracker now lists 23 further Zimbra Collaboration Suite findings under CVE-2026-137834 to
  384        CVE-2026-137857, 21 of them with no confirmed fix in ZCS 10.1.22, which brings the entry's unfixed
  385        count to 26 of 32. NCSC-NL and the CNA record scope the further ids through ZCS 10.1.21, where
  386        Rapid7's tracker reads 10.1.22, and the tracker's index lists 44 findings with no confirmed fix in
  387        all. The section adds the delegated-admin flaw's prerequisites and the check for new global
  388        administrators.
  389      fields: [title, headline, summary, techniques, cves, sources, sourcing_note, body]
  390  migrated_from: null
  391  ---
  392  
  393  Rapid7 published part two of its four-part Zimbra Collaboration Suite (ZCS) research on 2026-12-02: nine flaws, with full analyses and proof-of-concept code in a public tracker ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). An attacker needs no Zimbra account to alter another user's calendar or to deliver stored XSS to the Classic and Modern web clients ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The calendar changes happen during email delivery, before the recipient reads it, and the XSS payloads run when the recipient selects a message or uses its calendar or sharing controls ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).
  394  
  395  Three iCalendar flaws, scored CVSS 5.3 by Rapid7, let an unauthenticated sender cancel or modify an existing meeting (CVE-2026-93627), change an attendee's response (CVE-2026-93628) or create an event with a reminder under a claimed organizer (CVE-2026-93629) ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The first two need an existing meeting's UID, organizer and sequence, plus the attendee for the RSVP forgery, all of which an event shared with the attacker exposes ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).
  396  
  397  Four stored XSS flaws are scored CVSS 9.3 by Rapid7: a COUNTER sender address (CVE-2026-93647) and forged share invitations in the Classic (CVE-2026-93641) and Modern (CVE-2026-93642) clients, all fixed in ZCS 10.1.21, and an organizer address in the Classic Scheduler (CVE-2026-93648), which has no public fix listed and needs an online Classic user with Group Calendar ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). A payload that runs can read the victim's private correspondence, send genuine mail from the account, and install forwarding or, through the delegation flaw, keep mailbox access after the browser session ends ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).
  398  
  399  CVE-2026-50054 (persistent mailbox delegation through GrantRights, 7.1 in its CNA record and 8.1 by Rapid7) was blocked on its original request path in ZCS 10.1.20 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md)), and CVE-2026-137843 (8.1), a bypass through the legacy GrantPermission request, has no public fix ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). The grant request must run with authority over the victim's account, which the XSS findings supply through the victim's authenticated session, and the resulting loginAs entry in LDAP survives a password change or session revocation ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). ZCS 10.1.22, released on 2026-12-02, lists a single security-fix row, the NGINX2Root patches for the bundled NGINX proxy ([Zimbra, 2026-12-02](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22)), and Rapid7 says it leaves the remaining calendar, Scheduler and delegation flaws unchanged ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). Rapid7's post describes no in-the-wild exploitation ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).
  400  
  401  **Exposure:** self-hosted ZCS 10.1.x with the Classic or Modern client. The tracker lists the three flaws fixed in 10.1.21 as affecting earlier versions and the Scheduler XSS and the GrantPermission bypass as affecting 10.1.0 through 10.1.22 ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker)); for the three calendar forgeries it lists 10.1.16 and 10.1.21 through 10.1.22 with the complete range unknown ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md); [Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93628.md); [Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93629.md)).
  402  
  403  **Detection:** for a suspicious calendar change, compare the RFC From, METHOD, UID, SEQUENCE, ORGANIZER and ATTENDEE fields and, where SMTP AUTH was used, the submitting account ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). A markup-bearing quoted From on a METHOD:COUNTER message is a direct indicator for CVE-2026-93647 ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)). After a suspected browser compromise, inventory effective loginAs ACEs in LDAP and Sieve forwarding rules against expected delegation and forwarding policy, since the client may show neither in the interface the user normally checks ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).
  404  
  405  **Defender takeaway:** upgrade to the latest supported release as Rapid7 advises, then review loginAs grants and forwarding rules and remove any nobody assigned deliberately, because an upgrade does not remove objects created before it ([Rapid7, 2026-12-02](https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2)).
  406  
  407  ## Update — 2026-12-05T04:41:54Z
  408  
  409  Rapid7's tracker now lists 23 further findings under CVE-2026-137834 to CVE-2026-137857, a range that also holds CVE-2026-137843, covered above ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). The CNA record for CVE-2026-137834 is dated 2026-12-03 ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)).
  410  
  411  The tracker lists 21 of the 23 as having no confirmed fix in ZCS 10.1.22, CVE-2026-137847 (predictable password-recovery codes, 7.5) as fixed in ZCS 10.1.21, and CVE-2026-137853 (local privilege escalation, 7.3) as restricted in 10.1.21 under normal conditions, with extended repair reopening it ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). It says ZCS 10.1.22 updates NGINX and its proxy packages and leaves the application packages relevant to these findings unchanged from 10.1.21 ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)).
  412  
  413  Four of the unfixed flaws are rated 9.3: stored XSS from a resource attendee in the Classic appointment view (CVE-2026-137834), stored XSS when the Classic Attach Mail picker lists the Inbox, with the Attach Mail Zimlet enabled (CVE-2026-137835), and two XML sanitization bypasses involving attachment content (CVE-2026-137836, CVE-2026-137837) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). The CNA record for CVE-2026-137834 says an unauthenticated email sender triggers it through a crafted iCalendar resource attendee address when automatic invitation insertion and Calendar resource or GAL support are enabled, and that the payload runs when the signed-in recipient opens the event ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)).
  414  
  415  The unfixed set also includes a delegated-admin bypass that creates a chosen-password global administrator where Archiving and Discovery is enabled (CVE-2026-137848, 8.8), cross-account app-password and two-factor control (CVE-2026-137844, 8.1, with the applicable two-factor and app-password features enabled) and an upgrade of a mail-protocol app password to a web session (CVE-2026-137845, 8.1) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). It also includes four stored XSS flaws rated 8.7 in the Standard HTML print view, the Classic shared-contact view and public REST preview (CVE-2026-137838 to CVE-2026-137841), four local privilege escalations on Ubuntu 22.04 (CVE-2026-137850, CVE-2026-137851, CVE-2026-137852 and CVE-2026-137854, 7.3 to 7.8), and two pre-authentication denial-of-service flaws, unbounded GraphQL mutation aliases with GraphQL enabled and AutoDiscover XML parsing (CVE-2026-137856, CVE-2026-137857, 7.5) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)).
  416  
  417  The sources differ on scope. The CNA record lists ZCS 10.1.0 through 10.1.21 as affected by CVE-2026-137834 ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)), and NCSC-NL writes that Zimbra fixed several flaws, specifically in versions 10.1.0 through 10.1.21 (translated from Dutch) ([NCSC-NL, 2026-12-04](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json)), while Rapid7's tracker lists 10.1.22 as affected and unfixed ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). CERT-FR's roll-up of the vendor bulletin lists versions before 10.1.22 as affected and references none of these ids (translated from French) ([CERT-FR, 2026-12-04](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/)). BSI's roll-up of 2026-12-03 carries the aggregate severity critical (translated from German) and names privilege escalation to root or global administrator among the effects ([BSI CERT-Bund, 2026-12-03](https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json)).
  418  
  419  The tracker's index lists 44 findings in all with no confirmed fix, more than the 26 covered here, and the 21 further unfixed findings are not closed by the upgrade the main analysis advises ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). For CVE-2026-137848 the tracker says the attacker needs a delegated-administrator account with archive-management authority over one source account and direct HTTPS access to admin SOAP on port 7071, and it advises comparing newly created global administrators with approved accounts and preceding archive operations ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/vulnerabilities/CVE-2026-137848.md)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 165652f7afc36a4fbff204ce8d8c8372cbe18017: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "Zimbra Collaboration Suite: [-Rapid7 PoCs for nine-]{+26 of 32 Rapid7-tracked+} flaws {+covered here have no confirmed fix+} in [-calendar handling,-]{+ZCS 10.1.22, across calendar,+} web-client XSS and [-mailbox delegation, five without a public fix in ZCS 10.1.22"-]{+admin roles"+}
headline: "Zimbra: [-public PoCs for nine flaws, five unfixed-]{+26 of the 32 flaws covered here have no fix+} in ZCS 10.1.22; hunt loginAs grants after upgrading"
@@ -7 +7 @@ summary: >
  Rapid7 published details and proof-of-concept code on 2026-12-02 for nine Zimbra Collaboration Suite flaws: three iCalendar [-forgeries that an unauthenticated sender triggers during mail delivery,-]{+forgeries,+} four stored XSS flaws rated CVSS 9.3[-that run when a recipient selects a crafted message or uses its calendar or sharing controls,-] and two mailbox-delegation [-flaws that leave a persistent loginAs grant once a payload supplies-]{+flaws, and its tracker now lists 23 further findings under CVE-2026-137834 to CVE-2026-137857 in+} the [-victim's authenticated session. ZCS 10.1.21 fixes three-]{+web clients, delegated administration, Ubuntu packaging and pre-authentication denial of service. The tracker lists 26+} of the [-XSS flaws-]{+32 with no confirmed fix in ZCS 10.1.22 of 2026-12-02, which it says updates NGINX+} and [-10.1.20 blocked the original delegation path,-]{+its proxy packages,+} while [-Rapid7-]{+NCSC-NL and the CNA record scope the further ids through 10.1.21. The tracker's index+} lists {+44 findings with+} no [-public-]{+confirmed+} fix [-for-]{+in all, more than+} the [-other five and says ZCS 10.1.22 of 2026-12-02 leaves them unchanged.-]{+32 covered here. Neither+} Rapid7's post {+nor its tracker+} describes[-no-] in-the-wild exploitation.
@@ -9 +9 @@ discovered_at: "2026-12-02T18:58:42Z"
updated_at: [-null-]{+"2026-12-05T04:41:54Z"+}
@@ -18 +18 @@ entities: ["product:zimbra-collaboration"]
techniques: [T1190, T1059.007, T1098.002, [-T1114.003]-]{+T1114.003, T1068, T1499.004]+}
@@ -101,0 +102,207 @@ cves:
  {+- id: CVE-2026-137847+}
{+    cvss: "7.5"+}
{+    epss: null+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [patch-available]+}
{+    affected: "10.1.0–10.1.20 with password recovery enabled (Rapid7 tracker)"+}
{+    fixed: "ZCS 10.1.21 (Rapid7 tracker)"+}
{+  - id: CVE-2026-137834+}
{+    cvss: "9.3"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137835+}
{+    cvss: "9.3"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 with the Attach Mail Zimlet enabled (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137836+}
{+    cvss: "9.3"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137837+}
{+    cvss: "9.3"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137838+}
{+    cvss: "8.7"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 in the Standard HTML client (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137839+}
{+    cvss: "8.7"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 in the Standard HTML client (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137840+}
{+    cvss: "8.7"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137841+}
{+    cvss: "8.7"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137842+}
{+    cvss: "4.7"+}
{+    epss: null+}
{+    type: logic-flaw+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 in the Classic Web Client (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137844+}
{+    cvss: "8.1"+}
{+    epss: null+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 with the applicable two-factor and app-password features enabled (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137845+}
{+    cvss: "8.1"+}
{+    epss: null+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137846+}
{+    cvss: "6.8"+}
{+    epss: null+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.17–10.1.22 for the patched delegated SaveDraftRequest path (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137848+}
{+    cvss: "8.8"+}
{+    epss: null+}
{+    type: priv-esc+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 with Archiving and Discovery enabled (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137849+}
{+    cvss: "8.1"+}
{+    epss: null+}
{+    type: priv-esc+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 with the applicable Network HSM and object-store licence features enabled (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137850+}
{+    cvss: "7.8"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137851+}
{+    cvss: "7.3"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137852+}
{+    cvss: "7.3"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.7–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137853+}
{+    cvss: "7.3"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [patch-available]+}
{+    affected: "10.1.0–10.1.20; conditional on 10.1.21–10.1.22 (Rapid7 tracker)"+}
{+    fixed: "10.1.21 normally restricts ownership; extended repair reopens it (Rapid7 tracker)"+}
{+  - id: CVE-2026-137854+}
{+    cvss: "7.3"+}
{+    epss: null+}
{+    type: lpe+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 on Ubuntu 22.04 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137855+}
{+    cvss: "4.3"+}
{+    epss: null+}
{+    type: xss+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137856+}
{+    cvss: "7.5"+}
{+    epss: null+}
{+    type: dos+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 with GraphQL enabled (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
{+  - id: CVE-2026-137857+}
{+    cvss: "7.5"+}
{+    epss: null+}
{+    type: dos+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [no-patch]+}
{+    affected: "10.1.0–10.1.22 (Rapid7 tracker)"+}
{+    fixed: "No confirmed fix (Rapid7 tracker)"+}
@@ -130,0 +338,24 @@ sources:
  {+- url: "https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md"+}
{+    publisher: "Rapid7 (Zimbra vulnerability tracker index, living page)"+}
{+    date: "2026-12-03"+}
{+    role: corroborating+}
{+  - url: "https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/vulnerabilities/CVE-2026-137848.md"+}
{+    publisher: "Rapid7 (Zimbra vulnerability tracker, CVE-2026-137848 analysis, living page)"+}
{+    date: "2026-12-03"+}
{+    role: corroborating+}
{+  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284"+}
{+    publisher: "ENISA EUVD (record for CVE-2026-137834, assigned by Rapid7 as CNA)"+}
{+    date: "2026-12-03"+}
{+    role: corroborating+}
{+  - url: "https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json"+}
{+    publisher: "BSI CERT-Bund (WID-SEC-2026-4985)"+}
{+    date: "2026-12-03"+}
{+    role: corroborating+}
{+  - url: "https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json"+}
{+    publisher: "NCSC-NL (NCSC-2026-0531)"+}
{+    date: "2026-12-04"+}
{+    role: corroborating+}
{+  - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/"+}
{+    publisher: "CERT-FR (CERTFR-2026-AVI-1675)"+}
{+    date: "2026-12-04"+}
{+    role: corroborating+}
@@ -135 +366 @@ sourcing_note: >
  Rapid7 is the discoverer and the only source for the[-nine findings, their-] scores and[-their-] fix [-status; the CVSS values are Rapid7's table except CVE-2026-50054, where Rapid7 as CNA records 7.1 and-]{+status of all 32 findings;+} its[-own table gives 8.1 (the-] tracker [-shows a separate CNA score for-]{+index prints+} no[-other of the nine). The affected ranges come from Rapid7's living tracker as read on 2026-12-02, which Rapid7 updates as fixes ship. Zimbra's own release page confirms what ZCS 10.1.22 fixes. Rapid7's page metadata marks 2026-11-30 as the publication-] date,[-while the post's own timeline-] and [-its feed item date the disclosure to 2026-12-02, which-]{+2026-12-03+} is the {+publication+} date [-used. The post describes no in-the-wild exploitation,-]{+of the CNA record for the first further id. NCSC-NL+} and [-no source read states any.-]{+the CNA record scope the further ids through 10.1.21, where Rapid7 reads 10.1.22.+}
@@ -147 +378,12 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-05T04:41:54Z"+}
{+    run_id: 2026-12-05T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Rapid7's tracker now lists 23 further Zimbra Collaboration Suite findings under CVE-2026-137834 to+}
{+      CVE-2026-137857, 21 of them with no confirmed fix in ZCS 10.1.22, which brings the entry's unfixed+}
{+      count to 26 of 32. NCSC-NL and the CNA record scope the further ids through ZCS 10.1.21, where+}
{+      Rapid7's tracker reads 10.1.22, and the tracker's index lists 44 findings with no confirmed fix in+}
{+      all. The section adds the delegated-admin flaw's prerequisites and the check for new global+}
{+      administrators.+}
{+    fields: [title, headline, summary, techniques, cves, sources, sourcing_note, body]+}
@@ -163,0 +406,14 @@ CVE-2026-50054 (persistent mailbox delegation through GrantRights, 7.1 in its CN

{+## Update — 2026-12-05T04:41:54Z+}

{+Rapid7's tracker now lists 23 further findings under CVE-2026-137834 to CVE-2026-137857, a range that also holds CVE-2026-137843, covered above ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). The CNA record for CVE-2026-137834 is dated 2026-12-03 ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)).+}

{+The tracker lists 21 of the 23 as having no confirmed fix in ZCS 10.1.22, CVE-2026-137847 (predictable password-recovery codes, 7.5) as fixed in ZCS 10.1.21, and CVE-2026-137853 (local privilege escalation, 7.3) as restricted in 10.1.21 under normal conditions, with extended repair reopening it ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). It says ZCS 10.1.22 updates NGINX and its proxy packages and leaves the application packages relevant to these findings unchanged from 10.1.21 ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)).+}

{+Four of the unfixed flaws are rated 9.3: stored XSS from a resource attendee in the Classic appointment view (CVE-2026-137834), stored XSS when the Classic Attach Mail picker lists the Inbox, with the Attach Mail Zimlet enabled (CVE-2026-137835), and two XML sanitization bypasses involving attachment content (CVE-2026-137836, CVE-2026-137837) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). The CNA record for CVE-2026-137834 says an unauthenticated email sender triggers it through a crafted iCalendar resource attendee address when automatic invitation insertion and Calendar resource or GAL support are enabled, and that the payload runs when the signed-in recipient opens the event ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)).+}

{+The unfixed set also includes a delegated-admin bypass that creates a chosen-password global administrator where Archiving and Discovery is enabled (CVE-2026-137848, 8.8), cross-account app-password and two-factor control (CVE-2026-137844, 8.1, with the applicable two-factor and app-password features enabled) and an upgrade of a mail-protocol app password to a web session (CVE-2026-137845, 8.1) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). It also includes four stored XSS flaws rated 8.7 in the Standard HTML print view, the Classic shared-contact view and public REST preview (CVE-2026-137838 to CVE-2026-137841), four local privilege escalations on Ubuntu 22.04 (CVE-2026-137850, CVE-2026-137851, CVE-2026-137852 and CVE-2026-137854, 7.3 to 7.8), and two pre-authentication denial-of-service flaws, unbounded GraphQL mutation aliases with GraphQL enabled and AutoDiscover XML parsing (CVE-2026-137856, CVE-2026-137857, 7.5) ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)).+}

{+The sources differ on scope. The CNA record lists ZCS 10.1.0 through 10.1.21 as affected by CVE-2026-137834 ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284)), and NCSC-NL writes that Zimbra fixed several flaws, specifically in versions 10.1.0 through 10.1.21 (translated from Dutch) ([NCSC-NL, 2026-12-04](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0531.json)), while Rapid7's tracker lists 10.1.22 as affected and unfixed ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). CERT-FR's roll-up of the vendor bulletin lists versions before 10.1.22 as affected and references none of these ids (translated from French) ([CERT-FR, 2026-12-04](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/)). BSI's roll-up of 2026-12-03 carries the aggregate severity critical (translated from German) and names privilege escalation to root or global administrator among the effects ([BSI CERT-Bund, 2026-12-03](https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4985.json)).+}

{+The tracker's index lists 44 findings in all with no confirmed fix, more than the 26 covered here, and the 21 further unfixed findings are not closed by the upgrade the main analysis advises ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md)). For CVE-2026-137848 the tracker says the attacker needs a delegated-administrator account with archive-management authority over one source account and direct HTTPS access to admin SOAP on port 7071, and it advises comparing newly created global administrators with approved accounts and preceding archive operations ([Rapid7 tracker, 2026-12-03](https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/vulnerabilities/CVE-2026-137848.md)).+}
