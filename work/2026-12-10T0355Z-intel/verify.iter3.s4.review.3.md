# review entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md against 91098b5e37fa886adc72c0ab0830c5799de1c850 for 2026-12-10T0355Z-intel: current state and every change whole; collapsed: sources 1/2, evidence 2/4, updates 1/2, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-120382, Synology DSM OAuth API: an argument injection lets an unauthenticated remote attacker read or write arbitrary files on the NAS (CVSS 3.1 9.8)"
    5  headline: "Synology DSM OAuth flaw: one owner reports a NAS taken over a day after the fix; update or deactivate OAuth Service"
    6  summary: >
    7    Synology's advisory Synology-SA-26:21 (2026-11-19, revised through 2026-12-09) fixes CVE-2026-120382, an argument-injection flaw in the OAuth API of DiskStation Manager that lets remote attackers read or write arbitrary files and cause denial of service, scored CVSS 3.1 9.8 with no privileges or user interaction required. Tom's Hardware (2026-12-07) relays one owner's write-up of a NAS compromised through it one day after the fix shipped, which the advisory does not mention. Every affected branch now has a fix, from DSM 7.4.1-90080-2 and 7.3.2-86009-6 (recommended for the 7.2 lines) down to DSM 6.2.4-25556-9 and BeeStation OS 1.5.6-68000; Synology's mitigation is to deactivate the OAuth Service package.
    8  discovered_at: "2026-11-22T15:05:00Z"
    9  updated_at: "2026-12-10T04:57:00Z"
   10  event_date: "2026-11-19"
   11  run_id: 2026-11-22T1407Z-audit
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, pre-auth, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:synology-diskstation-manager-dsm"]
   18  techniques: [T1190, T1499.004, T1098, T1136.001, T1037]
   19  affected_products: ["Synology DiskStation Manager (DSM)", "Synology BeeStation OS"]
   20  cves:
   21    - id: CVE-2026-120382
   22      cvss: "9.8"
   23      epss: null
   24      type: logic-flaw
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available]
   28      affected: "DSM 7.4 before 7.4.1-90080-2, DSM 7.3 before 7.3.2-86009-6, DSM 7.2.2 before 7.2.2-72806-11, DSM 7.2.1 before 7.2.1-69057-14, DSM 7.1 before 7.1.1-42962-10, DSM 6.2 before 6.2.4-25556-9, BeeStation OS 1.5 before 1.5.6-68000"
   29      fixed: "DSM 7.4.1-90080-2, 7.3.2-86009-6, 7.2.2-72806-11, 7.2.1-69057-14, 7.1.1-42962-10, 6.2.4-25556-9; BeeStation OS 1.5.6-68000 (for 7.2.x Synology recommends 7.3.2-86009-6 or above)"
   30  sources:
        … 1 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 31-34
   35    - url: "https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion"
   36      publisher: "Tom's Hardware"
   37      date: "2026-12-07"
   38      role: corroborating
   39  closed_sources: []
   40  evidence:
        … 2 evidence record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 41-46
   47    - quote: "Exploiting that bug, the attacker changed the administrator password directly, with a log action noted by SYSTEM, without any login required."
   48      publisher: "Tom's Hardware"
   49      source_url: "https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion"
   50    - quote: "That second account then set up a boot-time script that would (re)install a backdoor"
   51      publisher: "Tom's Hardware"
   52      source_url: "https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion"
   53  verification: single-source
   54  sourcing_note: >
   55    Synology is the disclosing vendor and its advisory carries the affected and fixed versions from its product table. The compromise rests on one owner's account relayed by Tom's Hardware, which the advisory does not mention.
   56  confidence: medium
   57  references: ["2026-09-22/cve-2026-13684-synology-dsm-unauth-file-read-write", "2026-11-11/synology-dsm-sa-26-19-preauth-sqli-auth-api-rsync-bypass", "2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws"]
   58  deep_dive: false
   59  deep_dive_category: null
   60  org_triage: null
   61  classification:
   62    reliability: A
   63    credibility: 2
   64  watchlist_hit: false
   65  actions:
   66    - "Update every Synology NAS to the fixed build for its branch (DSM 7.4.1-90080-2, 7.3.2-86009-6, 7.2.2-72806-11, 7.2.1-69057-14, 7.1.1-42962-10 or 6.2.4-25556-9; BeeStation OS 1.5.6-68000), moving 7.2.x systems to 7.3.2-86009-6 where possible as Synology recommends, and deactivate the OAuth Service package on any that must wait, because CVE-2026-120382 lets an unauthenticated attacker read or write arbitrary files on the NAS."
   67    - "On every NAS whose DSM interface was reachable before the update, review administrator password-change and account-creation events and the boot-time tasks for any nobody on the team made, because the reported compromise left a new account and a boot-time script that an update does not remove."
   68  updates:
   69  … 2026-11-29T14:47:27Z update: Synology's advisory revisions of 2026-11-24 and 2026-11-26 list fixed builds for DSM 7.1, 7.2.1 and 7.2.2 and for BeeStation OS 1.5, so every branch affected by CVE-2026-120382 now has a fixed build; the OAuth Service mitigation remains for systems that must wait.
   77    - at: "2026-12-10T04:57:00Z"
   78      run_id: 2026-12-10T0355Z-intel
   79      type: update
   80      summary: >
   81        Tom's Hardware relayed on 2026-12-07 one NAS owner's account of a compromise through CVE-2026-120382
   82        one day after the fix shipped, which Synology's advisory does not mention. Synology's revision 5 of
   83        2026-12-09 lists DSM 6.2 with the fixed release 6.2.4-25556-9.
   84      fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, techniques, title]
   85  migrated_from: null
   86  ---
   87  
   88  Synology published Synology-SA-26:21 on 2026-11-19 and has revised it since, most recently on 2026-12-09 (revision 5) to update the fix status for DSM 6.2 ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). CVE-2026-120382 is an improper neutralization of argument delimiters in a command (CWE-88) in the OAuth API of DiskStation Manager that allows remote attackers to read or write arbitrary files and conduct denial-of-service attacks; Synology rates it Critical at CVSS 3.1 9.8 with network access, low complexity and no privileges or user interaction ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). The fixed releases are DSM 7.4.1-90080-2, 7.3.2-86009-6, 7.2.2-72806-11, 7.2.1-69057-14, 7.1.1-42962-10 and 6.2.4-25556-9 and BeeStation OS 1.5.6-68000, with an upgrade to 7.3.2-86009-6 recommended for the 7.2 lines, while APM, DSM Enterprise and SRM are not affected ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). The advisory does not mention exploitation, but Tom's Hardware relays one NAS owner's write-up of a compromise through this flaw one day after the fix shipped: the attacker changed the administrator password with no login, signed in as administrator, created a second account and had it set up a boot-time script to reinstall a backdoor that connects outward ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)). An unauthenticated file write on a network storage appliance warrants action before the regular cycle, because it reaches the data the NAS holds without credentials.
   89  
   90  **Exposure:** a NAS below its branch's fixed build (DSM 7.4, 7.3, 7.2.2, 7.2.1, 7.1 or 6.2, or BeeStation OS 1.5) whose DSM interface untrusted hosts can reach ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). The owner in the report had the interface reachable from the internet ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)).
   91  
   92  **Detection:** in DSM web and reverse-proxy logs, requests to the OAuth API from addresses that do not normally use it, and file changes on the NAS outside administrator activity, which follow from the mechanism; Synology names no indicators. In the reported compromise the signs were an administrator password change logged as SYSTEM with no login before it, then a second account and a boot-time script, and DSM's own notification mails for the password change and the account creation ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)); an update does not remove an account or boot-time script already planted, so check both after patching.
   93  
   94  **Defender takeaway:** update every branch to its fixed build now, preferring 7.3.2-86009-6 for 7.2.x, and deactivate the OAuth Service package as Synology's mitigation where an update must wait ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)); on any NAS that was reachable before the update, treat an unexplained administrator password change, new account or boot-time task as a compromise ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)).
   95  
   96  ## Update — 2026-11-29T14:47:27Z
   97  
   98  Synology revised the advisory on 2026-11-24 to add fixes for DSM 7.1 (7.1.1-42962-10), 7.2.1 (7.2.1-69057-14) and 7.2.2 (7.2.2-72806-11), and on 2026-11-26 for BeeStation OS 1.5 (1.5.6-68000), so every affected branch except DSM 6.2 now has a fixed release; it still recommends 7.3.2-86009-6 or above for the 7.2 lines and keeps deactivating the OAuth Service package as the mitigation ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). No source reported exploitation as of 2026-11-29.
   99  
  100  ## Update — 2026-12-10T04:57:00Z
  101  
  102  Tom's Hardware reported on 2026-12-07 one NAS owner's account of a compromise through CVE-2026-120382 one day after Synology's fix shipped: the attacker changed the administrator password with a log action noted by SYSTEM and no login, signed in as administrator and created a second account, which set up a boot-time script that would reinstall a backdoor connecting outward. The owner noticed DSM's two notification mails for the password change and the account creation and pulled the network cables, and their DSM interface was reachable from the internet ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)). Synology's advisory does not mention exploitation.
  103  
  104  Synology revised Synology-SA-26:21 on 2026-12-09 (revision 5) to update the fix status for DSM 6.2, which now lists 6.2.4-25556-9 as the fixed release; the OAuth Service mitigation is unchanged ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 91098b5e37fa886adc72c0ab0830c5799de1c850: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
… read or write arbitrary files on the NAS (CVSS 3.1 [-9.8); fixed in DSM 7.4.1-90080-2, 7.3.2-86009-6, 7.2.2-72806-11, 7.2.1-69057-14 and 7.1.1-42962-10 and BeeStation OS 1.5.6-68000"-]{+9.8)"+}
headline: "Synology DSM OAuth [-API flaw lets anyone read or write-]{+flaw: one owner reports a+} NAS [-files;-]{+taken over a day after the fix;+} update[-to 7.4.1-90080-2-] or [-7.3.2-86009-6"-]{+deactivate OAuth Service"+}
@@ -7 +7 @@ summary: >
  Synology's advisory Synology-SA-26:21 (2026-11-19, revised through [-2026-11-26)-]{+2026-12-09)+} fixes CVE-2026-120382, an argument-injection flaw in the OAuth API of … CVSS 3.1 9.8 with no privileges or user interaction required. {+Tom's Hardware (2026-12-07) relays one owner's write-up of a NAS compromised through it one day after the fix shipped, which the advisory does not mention.+} Every affected branch now has a [-fix:-]{+fix, from+} DSM [-7.4.1-90080-2, 7.3.2-86009-6, 7.2.2-72806-11, 7.2.1-69057-14-]{+7.4.1-90080-2+} and[-7.1.1-42962-10 and BeeStation OS 1.5.6-68000, with-] 7.3.2-86009-6 [-or above recommended-]{+(recommended+} for the 7.2 [-lines;-]{+lines) down to DSM 6.2.4-25556-9 and BeeStation OS 1.5.6-68000;+} Synology's mitigation is to deactivate the OAuth Service package.[-No source reports exploitation.-]
@@ -9 +9 @@ discovered_at: "2026-11-22T15:05:00Z"
updated_at: [-"2026-11-29T14:47:27Z"-]{+"2026-12-10T04:57:00Z"+}
@@ -12 +12 @@ run_id: 2026-11-22T1407Z-audit
priority: [-notable-]{+high+}
@@ -18 +18 @@ entities: ["product:synology-diskstation-manager-dsm"]
techniques: [T1190, [-T1499.004]-]{+T1499.004, T1098, T1136.001, T1037]+}
@@ -27,3 +27,3 @@ cves:
    status: [-[patch-available]-]{+[exploited, patch-available]+}
… before 7.2.2-72806-11, DSM 7.2.1 before 7.2.1-69057-14, DSM 7.1 before 7.1.1-42962-10, {+DSM 6.2 before 6.2.4-25556-9,+} BeeStation OS 1.5 before 1.5.6-68000"
    fixed: "DSM 7.4.1-90080-2, 7.3.2-86009-6, 7.2.2-72806-11, 7.2.1-69057-14, [-7.1.1-42962-10;-]{+7.1.1-42962-10, 6.2.4-25556-9;+} BeeStation OS 1.5.6-68000 (for 7.2.x Synology recommends 7.3.2-86009-6 or above)"
@@ -34,0 +35,4 @@ sources:
  {+- url: "https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion"+}
{+    publisher: "Tom's Hardware"+}
{+    date: "2026-12-07"+}
{+    role: corroborating+}
@@ -42,0 +47,6 @@ evidence:
  {+- quote: "Exploiting that bug, the attacker changed the administrator password directly, with a log action noted by SYSTEM, without any login required."+}
{+    publisher: "Tom's Hardware"+}
{+    source_url: "https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion"+}
{+  - quote: "That second account then set up a boot-time script that would (re)install a backdoor"+}
{+    publisher: "Tom's Hardware"+}
{+    source_url: "https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion"+}
@@ -45 +55 @@ sourcing_note: >
  Synology is the disclosing vendor and its advisory [-is-]{+carries+} the[-only source. The-] affected and fixed versions [-follow the advisory's-]{+from its+} product [-table,-]{+table. The compromise rests on one owner's account relayed by Tom's Hardware,+} which[-since revisions 3 and 4 (2026-11-24 and 2026-11-26) lists-] the [-older-branch and BeeStation OS builds.-]{+advisory does not mention.+}
@@ -56 +66,2 @@ actions:
… the fixed build for its branch (DSM 7.4.1-90080-2, 7.3.2-86009-6, 7.2.2-72806-11, [-7.2.1-69057-14-]{+7.2.1-69057-14, 7.1.1-42962-10+} or [-7.1.1-42962-10;-]{+6.2.4-25556-9;+} BeeStation OS 1.5.6-68000), moving 7.2.x systems to 7.3.2-86009-6 where possible …
  {+- "On every NAS whose DSM interface was reachable before the update, … (47 words, whole in the current state above) … new account and a boot-time script that an update does not remove."+}
@@ -65,0 +77,8 @@ updates:
  {+- at: "2026-12-10T04:57:00Z"+}
{+    run_id: 2026-12-10T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Tom's Hardware relayed on 2026-12-07 one NAS owner's account of a compromise through CVE-2026-120382+}
{+      one day after the fix shipped, which Synology's advisory does not mention. Synology's revision 5 of+}
{+      2026-12-09 lists DSM 6.2 with the fixed release 6.2.4-25556-9.+}
{+    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, techniques, title]+}
@@ -69 +88 @@ migrated_from: null
Synology published Synology-SA-26:21 on 2026-11-19 and {+has+} revised it {+since, most recently+} on [-2026-11-20-]{+2026-12-09 (revision 5)+} to update the fix status for DSM [-7.3 and 7.4-]{+6.2+} ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). CVE-2026-120382 is an improper neutralization of argument delimiters … ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). The fixed releases are DSM 7.4.1-90080-2, 7.3.2-86009-6, 7.2.2-72806-11, [-7.2.1-69057-14 and-]{+7.2.1-69057-14,+} 7.1.1-42962-10 and {+6.2.4-25556-9 and+} BeeStation OS 1.5.6-68000, with an upgrade to 7.3.2-86009-6 recommended for … are not affected ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). The advisory does not mention [-exploitation.-]{+exploitation, but Tom's Hardware relays one NAS owner's write-up of a compromise … (56 words, whole in the current state above) … boot-time script to reinstall a backdoor that connects outward ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)).+} An unauthenticated file write on a network storage appliance warrants …
@@ -71 +90 @@ Synology published Synology-SA-26:21 on 2026-11-19 and revised it on 2026-11-20
… NAS below its branch's fixed build (DSM 7.4, 7.3, 7.2.2, [-7.2.1-]{+7.2.1, 7.1+} or [-7.1,-]{+6.2,+} or BeeStation OS 1.5) whose DSM interface untrusted hosts can [-reach.-]{+reach ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). The owner in the report had the interface reachable from the internet ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)).+}
@@ -73 +92 @@ Synology published Synology-SA-26:21 on 2026-11-19 and revised it on 2026-11-20
… activity, which follow from the mechanism; Synology names no indicators. {+In the reported compromise the signs were an administrator password change logged … (60 words, whole in the current state above) … an account or boot-time script already planted, so check both after patching.+}
@@ -75 +94 @@ Synology published Synology-SA-26:21 on 2026-11-19 and revised it on 2026-11-20
… package as Synology's mitigation where an update must wait ([Synology, [-2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)).-]{+2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)); on any NAS that was reachable before the update, treat an unexplained administrator password change, new account or boot-time task as a compromise ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)).+}
@@ -79 +98,7 @@ Synology published Synology-SA-26:21 on 2026-11-19 and revised it on 2026-11-20
… 2026-11-26 for BeeStation OS 1.5 (1.5.6-68000), so every affected branch {+except DSM 6.2+} now has a fixed release; it still recommends 7.3.2-86009-6 or … OAuth Service package as the mitigation ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)). No source [-reports-]{+reported exploitation as of 2026-11-29.+}

{+## Update — 2026-12-10T04:57:00Z+}

{+Tom's Hardware reported on 2026-12-07 one NAS owner's account of a compromise … (95 words, whole in the current state above) … reachable from the internet ([Tom's Hardware, 2026-12-07](https://www.tomshardware.com/tech-industry/cyber-security/synology-nas-unit-gets-hacked-via-an-exploit-whose-fix-was-only-one-day-old-owner-forced-to-yank-out-network-cables-a-few-minutes-after-intrusion)). Synology's advisory does not mention+} exploitation.

{+Synology revised Synology-SA-26:21 on 2026-12-09 (revision 5) to update the fix status for DSM 6.2, which now lists 6.2.4-25556-9 as the fixed release; the OAuth Service mitigation is unchanged ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_21)).+}
