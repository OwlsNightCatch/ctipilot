# review entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Dirty Wrap, CVE-2026-145930: Linux kTLS page-cache write gives an unprivileged local user root on kernels since 4.20, public exploit"
    5  headline: "Dirty Wrap: public Linux kTLS exploit gives local root on major distributions; stable kernels fixed, no attacks reported"
    6  summary: >
    7    One of the discoverers of Dirty Wrap (CVE-2026-145930) published a working exploit on 2026-12-16 for a flaw in the Linux kernel's kTLS path that lets an unprivileged local user change the in-memory contents of a file it can only read and so become root, on every kernel since 4.20. Fixed stable kernels shipped on 2026-12-14, distribution packages lag, and The Hacker News says no attacks have been reported; the researcher's interim mitigation is to stop the tls module from loading.
    8  discovered_at: "2026-12-17T04:29:25Z"
    9  updated_at: "2026-12-20T15:25:21Z"
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, lpe, priv-esc, poc-public, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:linux-kernel"]
   18  techniques: [T1068, T1611]
   19  affected_products: ["Linux Kernel"]
   20  cves:
   21    - id: CVE-2026-145930
   22      cvss: null
   23      epss: null
   24      type: lpe
   25      vector: local
   26      auth: post-auth
   27      status: [poc-public, patch-available]
   28      affected: "Linux kernel since 4.20 with kTLS, including the 4.18 kernel of RHEL 8.10 where the code is backported; RHEL 7.9 is not affected"
   29      fixed: "The first fixed stable kernels, released 2026-12-14: 6.1.195, 6.6.165, 6.12.122, 6.18.68 and 7.3.9, and 7.4-rc6 in mainline on 2026-12-06; Debian 12 and 13 kernels 6.1.195-1 and 6.12.122-1"
   30  sources:
        … 2 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 31-38
   39  closed_sources: []
   40  evidence:
        … 2 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 41-46
   47  verification: single-source
   48  sourcing_note: >
   49    The mechanism, the exploit's reliability and the tested distributions are the exploit author's own account; The Hacker News relays it and adds the stable kernel table and distribution status. The kernel CNA's score is not carried by either page, so no CVSS is given.
   50  confidence: medium
   51  references: ["2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root", "2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after"]
   52  deep_dive: false
   53  deep_dive_category: null
   54  org_triage: null
   55  classification:
   56    reliability: B
   57    credibility: 3
   58  watchlist_hit: false
   59  actions: []
   60  updates:
   61    - at: "2026-12-20T15:25:21Z"
   62      run_id: 2026-12-20T1406Z-audit
   63      type: update
   64      summary: >
   65        Debian 12's fixed kernel 6.1.195-1 is now released (Debian 13's fix was already out), and
   66        CloudLinux said it will ship no livepatch for older Debian 12 and 13 kernels.
   67      fields: [body, cves]
   68  migrated_from: null
   69  ---
   70  
   71  Juan Agustin Niccolini disclosed on 2026-12-16 a flaw in the Linux kernel's kTLS path: splicing a file into a kTLS socket makes the record write land in the file's page-cache page, so an unprivileged local user can rewrite the in-memory contents of a file it can only read ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). The public exploit rewrites `su` in memory and runs it for root using only unprivileged socket, pipe and `splice` calls ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). The researcher reports root in under a second with perfect reliability on every kernel since 4.20, the 4.18 kernel of RHEL 8.10 included because the vulnerable code is backported, that SELinux in enforcing mode does not stop it, and that RHEL 7.9 is not affected ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). Docker's default seccomp profile allows the calls, and the researcher escaped a default container to host root on Ubuntu 22.04 and 24.04, where a container cannot load the `tls` module itself but the host loads it ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). The Hacker News reports the first fixed stable kernels were released on 2026-12-14, Red Hat rates the flaw Important with a preliminary score of 7.8, and no attacks have been reported in public sources ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)). When The Hacker News first reported, Debian 13 already had the fix in a trixie security update while Debian 12's packages were still marked vulnerable, Red Hat had listed no fixed packages and Ubuntu had published no page for the CVE ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)).
   72  
   73  **Exposure:** any Linux host where an unprivileged account or a foothold can run code and the `tls` module is loaded or loadable, container hosts included; `lsmod | grep -w tls` shows whether it is loaded ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)).
   74  
   75  **Detection:** the write lands only in the page cache, so nothing touches disk and a reboot or `drop_caches` restores `su` ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)), and disk-based integrity checks will not see the change on their own ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)). The write-up gives no detection guidance; the mechanism points to syscall and process-execution telemetry for unprivileged processes that enable kTLS on a socket and splice a file into it, and for `su` executing as root from an unexpected parent.
   76  
   77  **Defender takeaway:** treat this as a post-foothold amplifier on every Linux host with an affected kernel and move to a fixed kernel as the distribution ships it; where that waits, the researcher's mitigation is an `install tls /bin/false` modprobe entry and `modprobe -r bonding tls`, because `blacklist tls` is not enough as `bonding` loads `tls`, and it disables kernel TLS and `bonding` on that host ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)). The mitigations of the earlier page-cache flaws do not cover this one ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap)).
   78  
   79  ## Update — 2026-12-20T15:25:21Z
   80  
   81  The Hacker News added an undated update to its report, modified on 2026-12-19: Debian 12 and 13 servers need the fixed kernel, 6.1.195-1 or 6.12.122-1, and a reboot, and Debian has now released both, including the Debian 12 kernel still pending when the article was first published; CloudLinux said on 2026-12-18 that its KernelCare service will not ship livepatches for the flaw on older Debian 12 and 13 kernels ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-12-17T04:29:25Z"
updated_at: [-null-]{+"2026-12-20T15:25:21Z"+}
@@ -29 +29 @@ cves:
… 6.12.122, 6.18.68 and 7.3.9, and 7.4-rc6 in mainline on 2026-12-06; [-distribution packages lag"-]{+Debian 12 and 13 kernels 6.1.195-1 and 6.12.122-1"+}
@@ -60 +60,8 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-20T15:25:21Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Debian 12's fixed kernel 6.1.195-1 is now released (Debian 13's fix was already out), and+}
{+      CloudLinux said it will ship no livepatch for older Debian 12 and 13 kernels.+}
{+    fields: [body, cves]+}
@@ -64 +71 @@ migrated_from: null
… have been reported in public sources ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)). [-As of that report,-]{+When The Hacker News first reported,+} Debian {+13 already+} had the fix in[-unstable and in-] a trixie security update while [-its bookworm-]{+Debian 12's+} packages were still marked vulnerable, Red Hat had listed no …
@@ -70,0 +78,4 @@ Juan Agustin Niccolini disclosed on 2026-12-16 a flaw in the Linux kernel's kTLS

{+## Update — 2026-12-20T15:25:21Z+}

{+The Hacker News added an undated update to its report, modified on … (73 words, whole in the current state above) … flaw on older Debian 12 and 13 kernels ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)).+}
