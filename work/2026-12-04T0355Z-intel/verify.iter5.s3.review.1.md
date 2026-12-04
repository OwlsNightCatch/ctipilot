# review entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md against 093c17e266d85f8157633cd605589fa7e0c045ad for 2026-12-04T0355Z-intel: current state and every change whole; collapsed: evidence 3/3, updates 4/5, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "NFS2ROOT, CVE-2026-99362, Linux kernel NFS server (nfsd): unauthenticated heap overflow over NFSv4.1 or 4.2, root shell claimed by OpenSec, CVSS 3.1 9.8"
    5  headline: "NFS2ROOT: Linux nfsd pre-auth heap overflow, root shell claimed; fixed in RHEL 9 and 10, not Ubuntu; limit TCP 2049"
    6  summary: >
    7    CVE-2026-99362 is an unauthenticated heap overflow in the Linux kernel NFS server (nfsd) over NFSv4.1 or 4.2,
    8    scored CVSS 3.1 9.8 in the CVE record, that OpenSec says it turned into a root shell with one TCP connection to
    9    port 2049. It is fixed upstream in 6.12.117, 6.18.61, 7.3.2 and 7.4-rc1 (later also 5.10.275, 5.15.226, 6.1.193
   10    and 6.6.163); as of 2026-12-03 Debian's bookworm and trixie kernels and Red Hat's RHEL 7 extended lifecycle support, RHEL 8, RHEL 9 and RHEL 10 kernels are fixed,
   11    while Ubuntu still lists no fixed kernel; the exploit is private and no exploitation is reported.
   12  discovered_at: "2026-11-27T04:45:00Z"
   13  updated_at: "2026-12-03T04:15:15Z"
   14  event_date: "2026-11-19"
   15  run_id: 2026-11-27T0355Z-intel
   16  priority: notable
   17  immediate_action: null
   18  tags: [vulnerabilities, rce, pre-auth, patch-available]
   19  regions: [global]
   20  sectors: [technology]
   21  entities: ["trend:nfs2root-linux-nfsd-cve-2026-99362", "product:linux-kernel", "product:debian-gnu-linux", "product:ubuntu", "product:red-hat-enterprise-linux"]
   22  techniques: [T1190, T1059.004]
   23  affected_products: ["Linux kernel", "Debian GNU/Linux", "Ubuntu", "Red Hat Enterprise Linux"]
   24  cves:
   25    - id: CVE-2026-99362
   26      cvss: "9.8"
   27      epss: null
   28      type: memory-corruption
   29      vector: zero-click
   30      auth: pre-auth
   31      status: [patch-available]
   32      affected: "Linux kernel from 3.16 to before 6.12.117, 6.18.61, 7.3.2 and 7.4-rc1 (and 5.10.275, 5.15.226, 6.1.193, 6.6.163 on those branches), on hosts that serve NFSv4.1 or 4.2 through nfsd"
   33      fixed: "6.12.117, 6.18.61, 7.3.2, 7.4-rc1; 5.10.275, 5.15.226, 6.1.193, 6.6.163 in the updated CVE record; Debian bookworm 6.1.192-3 (DLA-4942-1), bookworm 6.12.117-1~deb12u1 and trixie 6.12.117-1; RHEL 8 (RHSA-2026:103817), RHEL 9 (RHSA-2026:105696), RHEL 10 (RHSA-2026:105695), RHEL 10.0 EUS (RHSA-2026:104032) and RHEL 10.2 EUS (RHSA-2026:104044) and RHEL 7 Extended Lifecycle Support (RHSA-2026:107000, kernel-rt RHSA-2026:107001); other distribution kernels per vendor"
   34  sources:
   35    - url: "https://lore.kernel.org/linux-cve-announce/2026111950-CVE-2026-99362-c6f2@gregkh/"
   36      publisher: "Linux kernel CVE team"
   37      date: "2026-11-19"
   38      role: primary
   39    - url: "https://opensec.in/blog/nfs2root-cve-2026-99362"
   40      publisher: "OpenSec"
   41      date: "2026-11-25"
   42      role: corroborating
   43    - url: "https://watchtowr.com/intelligence/nfs2root-linux-nfs-cve-2026-99362-faq/"
   44      publisher: "watchTowr"
   45      date: "2026-11-26"
   46      role: corroborating
   47    - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130020"
   48      publisher: "ENISA EUVD"
   49      date: "2026-11-28"
   50      role: corroborating
   51    - url: "https://access.redhat.com/security/cve/cve-2026-99362"
   52      publisher: "Red Hat"
   53      date: "2026-11-19"
   54      role: corroborating
   55    - url: "https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json"
   56      publisher: "Red Hat Security Data API"
   57      date: "2026-11-19"
   58      role: corroborating
   59    - url: "https://security-tracker.debian.org/tracker/CVE-2026-99362"
   60      publisher: "Debian Security Tracker"
   61      date: "2026-11-27"
   62      role: corroborating
   63    - url: "https://lists.debian.org/debian-lts-announce/2026/11/msg00069.html"
   64      publisher: "Debian LTS (DLA-4942-1)"
   65      date: "2026-11-27"
   66      role: corroborating
   67    - url: "https://ubuntu.com/security/CVE-2026-99362"
   68      publisher: "Ubuntu"
   69      date: "2026-11-19"
   70      role: corroborating
   71    - url: "https://lore.kernel.org/linux-nfs/20260817-jean-v1-1-9e356596ab85@kernel.org/"
   72      publisher: "linux-nfs mailing list"
   73      date: "2026-08-17"
   74      role: corroborating
   75    - url: "https://access.redhat.com/errata/RHSA-2026:105696"
   76      publisher: "Red Hat (RHSA-2026:105696)"
   77      date: "2026-12-01"
   78      role: corroborating
   79    - url: "https://access.redhat.com/errata/RHSA-2026:105695"
   80      publisher: "Red Hat (RHSA-2026:105695)"
   81      date: "2026-12-01"
   82      role: corroborating
   83    - url: "https://access.redhat.com/errata/RHSA-2026:107000"
   84      publisher: "Red Hat (RHSA-2026:107000)"
   85      date: "2026-12-02"
   86      role: corroborating
   87    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   88      publisher: "CISA Known Exploited Vulnerabilities Catalog"
   89      date: "2026-11-30"
   90      role: corroborating
   91  closed_sources: []
   92  evidence:
        … 3 evidence record(s) unchanged since 093c17e266d85f8157633cd605589fa7e0c045ad, lines 93-101
  102  verification: multi-source
  103  sourcing_note: >
  104    The flaw and its fixes come from the kernel CVE announcement; the four older branch fixes come from the later-updated CVE record that ENISA's EUVD and watchTowr
  105    carry. The root shell, the exploit chain and the hunt signals are OpenSec's own claims, shown in its recording and not
  106    reproduced by another source. The 9.8 score is the CVE record's (Red Hat scores it 9.4), and OpenSec dates the CVE one
  107    day later than the announcement, the Red Hat record and EUVD do. Red Hat's errata pages print Issued 2026-12-01 for RHEL 9 and RHEL 10, while its Security Data API lists 2026-12-02 for RHEL 9.
  108  confidence: medium
  109  references: []
  110  deep_dive: false
  111  deep_dive_category: null
  112  org_triage: null
  113  classification:
  114    reliability: B
  115    credibility: 2
  116  watchlist_hit: false
  117  actions:
  118    - "On every Linux host that serves NFS (nfsd loaded, NFSv4.1 or 4.2 on, TCP 2049 listening on a non-loopback address), limit TCP 2049 to the storage network now, where clients do not need NFSv4.1 and 4.2 set vers4.1=n and vers4.2=n in /etc/nfs.conf and restart nfs-server, then install your distribution's kernel for CVE-2026-99362 and reboot (fixed kernels exist for Debian bookworm and trixie and for RHEL 7 extended lifecycle support, 8, 9 and 10; Ubuntu lists none), because OpenSec says one unauthenticated connection reaches a root shell."
  119  updates:
  120  … 2026-11-29T04:37:44Z update: Debian fixed bookworm's default kernel in 6.1.192-3 (DLA-4942-1, 2026-11-27) and Red Hat released fixed kernels for RHEL 10.0 and RHEL 10.2 Extended Update Support on 2026-11-27, beside RHEL 8, while RHEL 9 and every Ubuntu release still list no fixed kernel on 2026-11-29.
  128  … 2026-11-29T14:37:08Z correction internal: Citation: the ENISA source pointed at a search query; it now points at the EUVD record itself (EUVD-2026-130020), which carries the same score and fixed versions.
  136  … 2026-12-02T16:45:58Z update: Red Hat issued fixed kernels for RHEL 9 and RHEL 10 on 2026-12-01 and earlier ones for its 9.x extended-support and SAP streams, so RHEL 9 operators move from limiting port 2049 to installing the kernel. Ubuntu, RHEL 6, RHEL 7 extended lifecycle support and the OpenShift CoreOS images still list no fix, the exploit stays private and CISA's catalog lists no entry for the CVE.
  145  … 2026-12-03T04:15:15Z update: Red Hat issued a fixed kernel for RHEL 7 Extended Lifecycle Support on 2026-12-02, so RHEL 7 operators that export NFS can install it instead of relying only on the port 2049 restriction. RHEL 6 and the OpenShift CoreOS images still list no fix.
  153    - at: "2026-12-04T04:25:45Z"
  154      run_id: 2026-12-04T0355Z-intel
  155      type: correction
  156      summary: >
  157        Red Hat's record for CVE-2026-99362, re-read on 2026-12-04, lists RHEL 6 as not affected, where the
  158        entry described it as affected; the OpenShift Container Platform CoreOS images remain affected.
  159      fields: [body]
  160  migrated_from: null
  161  ---
  162  
  163  CVE-2026-99362 is a heap out-of-bounds write in the Linux kernel's NFS server: nfsd4_sequence() narrows the reply buffer to the session's cached-reply limit before it accepts the slot sequence id, a client can negotiate that limit down so every slot has a zero-length buffer, and the server then caches a whole reply into a buffer with no room; the flaw has been present since Linux 3.16 ([Linux kernel CVE team, 2026-11-19](https://lore.kernel.org/linux-cve-announce/2026111950-CVE-2026-99362-c6f2@gregkh/)). The announcement lists fixes in 6.12.117, 6.18.61, 7.3.2 and 7.4-rc1 ([Linux kernel CVE team, 2026-11-19](https://lore.kernel.org/linux-cve-announce/2026111950-CVE-2026-99362-c6f2@gregkh/)); ENISA's record, last updated on 2026-11-28, adds 5.10.275, 5.15.226, 6.1.193 and 6.6.163 ([ENISA EUVD, 2026-11-28](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130020)).
  164  
  165  OpenSec, which reported it, says an unauthenticated client reaches a root shell with one TCP connection to port 2049 over NFSv4.1 or 4.2, shows this in its own recording and says its exploit stays private ([OpenSec, 2026-11-25](https://opensec.in/blog/nfs2root-cve-2026-99362)). watchTowr reports no exploitation in the wild as of 2026-11-26 ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/nfs2root-linux-nfs-cve-2026-99362-faq/)), CISA's catalog, version 2026.11.30 read on 2026-12-02, lists no entry for the CVE ([CISA KEV, 2026-11-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and the fix with its root-cause text has been public on the linux-nfs list since 2026-08-17 ([linux-nfs, 2026-08-17](https://lore.kernel.org/linux-nfs/20260817-jean-v1-1-9e356596ab85@kernel.org/)).
  166  
  167  Distribution status as read on 2026-12-03 (Red Hat's record re-read on 2026-12-04): Red Hat issued fixed kernels for RHEL 9 (RHSA-2026:105696) and RHEL 10 (RHSA-2026:105695) on 2026-12-01 ([Red Hat, 2026-12-01](https://access.redhat.com/errata/RHSA-2026:105696)) ([Red Hat, 2026-12-01](https://access.redhat.com/errata/RHSA-2026:105695)) and for RHEL 7 Extended Lifecycle Support (RHSA-2026:107000) on 2026-12-02 ([Red Hat, 2026-12-02](https://access.redhat.com/errata/RHSA-2026:107000)), after RHEL 8 and the Extended Update Support and SAP streams, and lists RHEL 6 as not affected and the OpenShift CoreOS images as affected ([Red Hat, 2026-11-19](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json)). Debian fixed bookworm's default 6.1 kernel in 6.1.192-3 through DLA-4942-1, and trixie and the 6.12 backport kernel for bookworm were already fixed ([Debian, 2026-11-27](https://security-tracker.debian.org/tracker/CVE-2026-99362)) ([Debian LTS, 2026-11-27](https://lists.debian.org/debian-lts-announce/2026/11/msg00069.html)). Ubuntu shows no fixed kernel on any release from 16.04 to 26.10 ([Ubuntu, 2026-11-19](https://ubuntu.com/security/CVE-2026-99362)).
  168  
  169  **Exposure:** a host that serves NFS. Red Hat says default RHEL does not run nfsd, which limits the attack surface to systems configured to export NFSv4.1 or 4.2 shares ([Red Hat, 2026-11-19](https://access.redhat.com/security/cve/cve-2026-99362)). OpenSec's test is nfsd loaded, `/proc/fs/nfsd/versions` showing +4.1 or +4.2 and a listener on port 2049 on a non-loopback address, with a kernel older than the fixed one and no distribution backport ([OpenSec, 2026-11-25](https://opensec.in/blog/nfs2root-cve-2026-99362)). No source says whether an empty export list or client-address restrictions reduce the reach.
  170  
  171  **Detection:** OpenSec says the traffic is valid NFS with no network signature and names kernel warnings from nfsd4_check_resp_size, oopses with nfsd4, svc or call_usermodehelper frames, shells spawned by kernel workers on a file server and bursts of short NFSv4.1 sessions from one source; no vendor confirms these ([OpenSec, 2026-11-25](https://opensec.in/blog/nfs2root-cve-2026-99362)). On a server that was reachable while unpatched, the kernel-worker-spawned shell is the compromise check.
  172  
  173  **Defender takeaway:** on NFS servers, restrict TCP 2049 to trusted networks, the step OpenSec, watchTowr and Red Hat all name, or stop nfs-server where it is not needed ([Red Hat, 2026-11-19](https://access.redhat.com/security/cve/cve-2026-99362)); Red Hat and watchTowr both name turning off NFSv4.1 and 4.2 as a mitigation ([Red Hat, 2026-11-19](https://access.redhat.com/security/cve/cve-2026-99362)) ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/nfs2root-linux-nfs-cve-2026-99362-faq/)). Then install the distribution kernel that fixes the CVE and reboot, where Debian or RHEL 7 ELS, 8, 9 or 10 already ship one ([Debian, 2026-11-27](https://security-tracker.debian.org/tracker/CVE-2026-99362)) ([Red Hat, 2026-11-19](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json)) ([Red Hat, 2026-12-01](https://access.redhat.com/errata/RHSA-2026:105696)) ([Red Hat, 2026-12-01](https://access.redhat.com/errata/RHSA-2026:105695)), or the first one Ubuntu lists, and keep the port restriction on every host that still runs an unfixed kernel.
  174  
  175  ## Update — 2026-11-29T04:37:44Z   … unchanged since 093c17e266d85f8157633cd605589fa7e0c045ad, 105 words, lines 175-178
  179  ## Update — 2026-12-02T16:45:58Z   … unchanged since 093c17e266d85f8157633cd605589fa7e0c045ad, 106 words, lines 179-182
  183  ## Update — 2026-12-03T04:15:15Z   … unchanged since 093c17e266d85f8157633cd605589fa7e0c045ad, 96 words, lines 183-186
  187  ## Correction — 2026-12-04T04:25:45Z
  188  
  189  As read on 2026-12-04, Red Hat's record for CVE-2026-99362 lists Red Hat Enterprise Linux 6 (kernel) as "Not affected", so the port 2049 restriction is not needed on that ground there, while the OpenShift Container Platform 4 and 5 CoreOS images stay "Affected" ([Red Hat, 2026-11-19](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 093c17e266d85f8157633cd605589fa7e0c045ad: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -152,0 +153,7 @@ updates:
  {+- at: "2026-12-04T04:25:45Z"+}
{+    run_id: 2026-12-04T0355Z-intel+}
{+    type: correction+}
{+    summary: >+}
{+      Red Hat's record for CVE-2026-99362, re-read on 2026-12-04, lists RHEL 6 as not affected, where the+}
{+      entry described it as affected; the OpenShift Container Platform CoreOS images remain affected.+}
{+    fields: [body]+}
@@ -160 +167 @@ OpenSec, which reported it, says an unauthenticated client reaches a root shell
Distribution status as read on [-2026-12-03:-]{+2026-12-03 (Red Hat's record re-read on 2026-12-04):+} Red Hat issued fixed kernels for RHEL 9 (RHSA-2026:105696) and RHEL 10 (RHSA-2026:105695) on 2026-12-01 ([Red Hat, 2026-12-01](https://access.redhat.com/errata/RHSA-2026:105696)) ([Red Hat, 2026-12-01](https://access.redhat.com/errata/RHSA-2026:105695)) and for RHEL 7 Extended Lifecycle Support (RHSA-2026:107000) on 2026-12-02 ([Red Hat, 2026-12-02](https://access.redhat.com/errata/RHSA-2026:107000)), after RHEL [-8, the RHEL 10.0 and 10.2 Extended Update Support kernels-]{+8+} and the[-9.x-] Extended Update Support and SAP streams, and[-still-] lists RHEL 6 {+as not affected+} and the OpenShift CoreOS images as affected ([Red Hat, 2026-11-19](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json)). Debian fixed bookworm's default 6.1 kernel in 6.1.192-3 through DLA-4942-1, and trixie and the 6.12 backport kernel for bookworm were already fixed ([Debian, 2026-11-27](https://security-tracker.debian.org/tracker/CVE-2026-99362)) ([Debian LTS, 2026-11-27](https://lists.debian.org/debian-lts-announce/2026/11/msg00069.html)). Ubuntu shows no fixed kernel on any release from 16.04 to 26.10 ([Ubuntu, 2026-11-19](https://ubuntu.com/security/CVE-2026-99362)).
@@ -178,0 +186,4 @@ Red Hat's record now lists a fixed kernel for RHEL 7 Extended Lifecycle Support,

{+## Correction — 2026-12-04T04:25:45Z+}

{+As read on 2026-12-04, Red Hat's record for CVE-2026-99362 lists Red Hat Enterprise Linux 6 (kernel) as "Not affected", so the port 2049 restriction is not needed on that ground there, while the OpenShift Container Platform 4 and 5 CoreOS images stay "Affected" ([Red Hat, 2026-11-19](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json)).+}
