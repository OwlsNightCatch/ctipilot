# review entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 2/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Dirty Wrap, CVE-2026-145930: Linux kTLS page-cache write gives an unprivileged local user root on kernels since 4.20, public exploit"
    5  headline: "Dirty Wrap Linux kTLS local root: ENISA lists it exploited since 30 December; patch or livepatch"
    6  summary: >
    7    One of the discoverers of Dirty Wrap (CVE-2026-145930) published a working exploit on 2026-12-16 for a flaw in the Linux kernel's kTLS path that lets an unprivileged local user change the in-memory contents of a file it can only read and so become root, on every kernel since 4.20. Fixed stable kernels shipped on 2026-12-14, Debian, AlmaLinux and CloudLinux have fixed kernels, and ENISA has marked the flaw exploited since 30 December; the researcher's interim mitigation is to stop the tls module from loading.
    8  discovered_at: "2026-12-17T04:29:25Z"
    9  updated_at: "2026-12-31T04:50:55Z"
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, lpe, priv-esc, actively-exploited, poc-public, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:linux-kernel"]
   18  techniques: [T1068, T1611]
   19  affected_products: ["Linux Kernel"]
   20  cves:
   21    - id: CVE-2026-145930
   22      cvss: "7.8"
   23      cvss_version: "3.1"
   24      epss: null
   25      type: lpe
   26      vector: local
   27      auth: post-auth
   28      status: [exploited, poc-public, patch-available]
   29      affected: "Linux kernel since 4.20 with kTLS, including the 4.18 kernel of RHEL 8.10 where the code is backported; RHEL 7.9 is not affected"
   30      fixed: "The first fixed stable kernels, released 2026-12-14: 6.1.195, 6.6.165, 6.12.122, 6.18.68 and 7.3.9, and 7.4-rc6 in mainline on 2026-12-06; Debian 12 and 13 kernels 6.1.195-1 and 6.12.122-1"
   31  sources:
        … 2 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 32-39
   40    - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-158386"
   41      publisher: "ENISA EUVD (EUVD-2026-158386)"
   42      date: "2026-12-16"
   43      role: corroborating
   44    - url: "https://cloudlinux.zendesk.com/hc/en-us/articles/32647222344732-CVE-2026-145930-Dirty-Wrap-CloudLinux-and-KernelCare-status"
   45      publisher: "CloudLinux"
   46      date: "2026-12-25"
   47      role: corroborating
   48  closed_sources: []
   49  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 50-55
   56    - quote: "Public exploit code exists, and the exploit file has been found on shared hosting servers since December 17, 2026."
   57      publisher: "CloudLinux"
   58      source_url: "https://cloudlinux.zendesk.com/hc/en-us/articles/32647222344732-CVE-2026-145930-Dirty-Wrap-CloudLinux-and-KernelCare-status"
   59  verification: single-source
   60  sourcing_note: >
   61    The mechanism, the exploit's reliability and the tested distributions are the exploit author's own account; The Hacker News relays it and adds the stable kernel table and distribution status. ENISA's record carries the CVSS 3.1 score and the exploitation flag, naming no source for the flag.
   62  confidence: medium
   63  references: ["2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root", "2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after"]
   64  deep_dive: false
   65  deep_dive_category: null
   66  org_triage: null
   67  classification:
   68    reliability: B
   69    credibility: 3
   70  watchlist_hit: false
   71  actions:
   72    - "Patch or livepatch Linux hosts where unprivileged users or footholds can run code; where that waits, add `install tls /bin/false` and run `modprobe -r bonding tls` (this disables bonded interfaces). Reboot any host you suspect was attacked."
   73  updates:
   74  … 2026-12-20T15:25:21Z update: Debian 12's fixed kernel 6.1.195-1 is now released (Debian 13's fix was already out), and CloudLinux said it will ship no livepatch for older Debian 12 and 13 kernels.
   81    - at: "2026-12-31T04:50:55Z"
   82      run_id: 2026-12-31T0355Z-intel
   83      type: update
   84      change:
   85        kind: exploited
   86        line: "ENISA now marks Dirty Wrap exploited since 30 December. Patch or livepatch multi-user Linux hosts, or stop the tls module from loading."
   87      summary: >
   88        ENISA's vulnerability database has marked the flaw as exploited since 30 December and names no
   89        source.
   90      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags]
   91  migrated_from: null
   92  ---
   93  
   94  Juan Agustin Niccolini disclosed on 2026-12-16 a flaw in the Linux kernel's kTLS path: splicing a file into a kTLS socket makes the record write land in the file's page-cache page, so an unprivileged local user can rewrite the in-memory contents of a file it can only read ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). The public exploit rewrites `su` in memory and runs it for root using only unprivileged socket, pipe and `splice` calls ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). The researcher reports root in under a second with perfect reliability on every kernel since 4.20, the 4.18 kernel of RHEL 8.10 included because the vulnerable code is backported, that SELinux in enforcing mode does not stop it, and that RHEL 7.9 is not affected ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). Docker's default seccomp profile allows the calls, and the researcher escaped a default container to host root on Ubuntu 22.04 and 24.04, where a container cannot load the `tls` module itself but the host loads it ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). The Hacker News reports the first fixed stable kernels were released on 2026-12-14 and that Red Hat rates the flaw Important with a preliminary score of 7.8 ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)). ENISA's vulnerability database marks it exploited since 30 December, without naming a source ([ENISA EUVD, 2026-12-16](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-158386)). When The Hacker News first reported, Debian 13 already had the fix in a trixie security update while Debian 12's packages were still marked vulnerable, Red Hat had listed no fixed packages and Ubuntu had published no page for the CVE ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)).
   95  
   96  **Exposure:** any Linux host where an unprivileged account or a foothold can run code and the `tls` module is loaded or loadable, container hosts included; `lsmod | grep -w tls` shows whether it is loaded ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)).
   97  
   98  **Detection:** the write lands only in the page cache, so nothing touches disk and a reboot or `drop_caches` restores `su` ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)), and disk-based integrity checks will not see the change on their own ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)). The write-up gives no detection guidance; the mechanism points to syscall and process-execution telemetry for unprivileged processes that enable kTLS on a socket and splice a file into it, and for `su` executing as root from an unexpected parent.
   99  
  100  **Defender takeaway:** treat this as a post-foothold amplifier on every Linux host with an affected kernel and move to a fixed kernel as the distribution ships it; where that waits, the researcher's mitigation is an `install tls /bin/false` modprobe entry and `modprobe -r bonding tls`, because `blacklist tls` is not enough as `bonding` loads `tls`, and it disables kernel TLS and `bonding` on that host ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). The mitigations of the earlier page-cache flaws do not cover this one ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)).
  101  
  102  ## Update — 2026-12-20T15:25:21Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 69 words, lines 102-105
  106  ## Update — 2026-12-31T04:50:55Z
  107  
  108  ENISA's vulnerability database has marked the flaw as exploited since 30 December and names no source ([ENISA EUVD, 2026-12-16](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-158386)). CloudLinux reports the public exploit file found on shared hosting servers since 17 December, lists fixed kernels for AlmaLinux 8, 9 and 10 and for CloudLinux, says CageFS and LVE do not protect, and notes that a livepatch does not undo changes already made to cached files, so reboot a suspected server ([CloudLinux, 2026-12-25](https://cloudlinux.zendesk.com/hc/en-us/articles/32647222344732-CVE-2026-145930-Dirty-Wrap-CloudLinux-and-KernelCare-status)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Dirty Wrap, CVE-2026-145930: Linux kTLS page-cache write gives an unpriv
headline: "Dirty [-Wrap: public-]{+Wrap+} Linux kTLS[-exploit gives-] local [-root on major distributions; stable kernels fixed, no attacks reported"-]{+root: ENISA lists it exploited since 30 December; patch or livepatch"+}
@@ -7 +7 @@ summary: >
… every kernel since 4.20. Fixed stable kernels shipped on 2026-12-14, [-distribution packages lag,-]{+Debian, AlmaLinux+} and [-The Hacker News says no attacks-]{+CloudLinux+} have [-been reported;-]{+fixed kernels, and ENISA has marked the flaw exploited since 30 December;+} the researcher's interim mitigation is to stop the tls module …
@@ -9 +9 @@ discovered_at: "2026-12-17T04:29:25Z"
updated_at: [-"2026-12-20T15:25:21Z"-]{+"2026-12-31T04:50:55Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, lpe, priv-esc, {+actively-exploited,+} poc-public, patch-available]
@@ -22 +22,2 @@ cves:
    cvss: [-null-]{+"7.8"+}
{+    cvss_version: "3.1"+}
@@ -27 +28 @@ cves:
    status: [-[poc-public,-]{+[exploited, poc-public,+} patch-available]
@@ -38,0 +40,8 @@ sources:
  {+- url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-158386"+}
{+    publisher: "ENISA EUVD (EUVD-2026-158386)"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://cloudlinux.zendesk.com/hc/en-us/articles/32647222344732-CVE-2026-145930-Dirty-Wrap-CloudLinux-and-KernelCare-status"+}
{+    publisher: "CloudLinux"+}
{+    date: "2026-12-25"+}
{+    role: corroborating+}
@@ -46,0 +56,3 @@ evidence:
  {+- quote: "Public exploit code exists, and the exploit file has been found on shared hosting servers since December 17, 2026."+}
{+    publisher: "CloudLinux"+}
{+    source_url: "https://cloudlinux.zendesk.com/hc/en-us/articles/32647222344732-CVE-2026-145930-Dirty-Wrap-CloudLinux-and-KernelCare-status"+}
@@ -49 +61 @@ sourcing_note: >
… it and adds the stable kernel table and distribution status. [-The kernel CNA's-]{+ENISA's record carries the CVSS 3.1+} score [-is not carried by either page, so-]{+and the exploitation flag, naming+} no [-CVSS is given.-]{+source for the flag.+}
@@ -59 +71,2 @@ watchlist_hit: false
actions:
  [-[]-]{+- "Patch or livepatch Linux hosts where unprivileged users or footholds can run code; where that waits, add `install tls /bin/false` and run `modprobe -r bonding tls` (this disables bonded interfaces). Reboot any host you suspect was attacked."+}
@@ -67,0 +81,10 @@ updates:
  {+- at: "2026-12-31T04:50:55Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "ENISA now marks Dirty Wrap exploited since 30 December. Patch or livepatch multi-user Linux hosts, or stop the tls module from loading."+}
{+    summary: >+}
{+      ENISA's vulnerability database has marked the flaw as exploited since 30 December and names no+}
{+      source.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags]+}
@@ -71 +94 @@ migrated_from: null
… News reports the first fixed stable kernels were released on [-2026-12-14,-]{+2026-12-14 and that+} Red Hat rates the flaw Important with a preliminary score of [-7.8, and no attacks have been reported in public sources-]{+7.8+} ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)). {+ENISA's vulnerability database marks it exploited since 30 December, without naming a source ([ENISA EUVD, 2026-12-16](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-158386)).+} When The Hacker News first reported, Debian 13 already had …
@@ -81,0 +105,4 @@ The Hacker News added an undated update to its report, modified on 2026-12-19: D

{+## Update — 2026-12-31T04:50:55Z+}

{+ENISA's vulnerability database has marked the flaw as exploited since 30 December … (73 words, whole in the current state above) … already made to cached files, so reboot a suspected server ([CloudLinux, 2026-12-25](https://cloudlinux.zendesk.com/hc/en-us/articles/32647222344732-CVE-2026-145930-Dirty-Wrap-CloudLinux-and-KernelCare-status)).+}
