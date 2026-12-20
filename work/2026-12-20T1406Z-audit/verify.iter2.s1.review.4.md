# review entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 3/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-52910, Linux kernel BPF socket reuseport: race condition added to CISA KEV on 2026-12-09, EUVD record from 2026-06-19 (CVSS 7.8)"
    5  headline: "Linux kernel CVE-2026-52910 (BPF reuseport race) now on CISA KEV; EUVD record dates from 2026-06-19"
    6  summary: >
    7    CISA added CVE-2026-52910, a race condition in the Linux kernel's BPF socket-reuseport code (CVSS 3.1 7.8, local, low privileges, present since Linux 4.5), to its catalogue on 2026-12-09; ENISA's EUVD record, published 2026-06-19, lists it as exploited since 2026-12-09.
    8    No source says who exploits it or how, so the decision is whether the fixed stable kernel (5.10.259, 5.15.210, 6.1.176, 6.6.143, 6.12.94, 6.18.36, 7.0.13 or 7.1) is installed.
    9  discovered_at: "2026-12-10T04:51:22Z"
   10  updated_at: null
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [vulnerabilities, actively-exploited, cisa-kev, patch-available]
   16  regions: [global]
   17  sectors: [technology]
   18  entities: ["product:linux-kernel"]
   19  techniques: [T1068]
   20  affected_products: ["Linux Kernel"]
   21  cves:
   22    - id: CVE-2026-52910
   23      cvss: "7.8"
   24      epss: null
   25      type: memory-corruption
   26      vector: local
   27      auth: post-auth
   28      status: [exploited, cisa-kev, patch-available]
   29      affected: "Linux kernels from 4.5 before the stable fixes"
   30      fixed: "5.10.259, 5.15.210, 6.1.176, 6.6.143, 6.12.94, 6.18.36, 7.0.13, 7.1"
   31  sources:
        … 3 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 32-43
   44  closed_sources: []
   45  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 46-54
   55  verification: single-source-national-cert
   56  sourcing_note: >
   57    Exploitation rests on CISA's catalogue listing of 2026-12-09, a government authority's own entry, whose text states the local privilege-escalation impact; ENISA's EUVD flags exploitation since the same day, probably mirroring the catalogue, and neither names an actor or a method. The kernel CVE text is read through the EUVD record.
   58  confidence: medium
   59  references: ["2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root"]
   60  deep_dive: false
   61  deep_dive_category: null
   62  org_triage: null
   63  classification:
   64    reliability: A
   65    credibility: 2
   66  watchlist_hit: false
   67  actions: []
   68  updates:
   69  … 2026-12-13T15:19:34Z improvement: CISA's catalogue entry for CVE-2026-52910 states the impact: an attacker with local access may exploit the race to escalate privileges and potentially obtain root-level execution. It names no actor or method.
   77    - at: "2026-12-20T15:25:21Z"
   78      run_id: 2026-12-20T1406Z-audit
   79      type: improvement
   80      internal: true
   81      summary: >
   82        The EUVD record's revision stamp moved after the fire read it, so the sentence keeps the
   83        exploitation date and drops the stamp.
   84      fields: [body]
   85  migrated_from: null
   86  ---
   87  
   88  CISA added CVE-2026-52910, titled "Linux Kernel BPF Reuseport Race Condition Vulnerability", to its Known Exploited Vulnerabilities catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). ENISA's EUVD record lists the flaw as exploited since 2026-12-09 and scores it CVSS 3.1 7.8 with a local attack vector and low privileges required ([ENISA EUVD, 2026-06-19](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034)).
   89  
   90  The kernel CVE text, carried by the EUVD record, says a reproducer replaces a classic-BPF program on a UDP reuseport group while another thread sends a UDP packet to the group, that `sk_reuseport_prog_free()` runs without waiting for RCU readers, "resulting in various bugs", and that the fix frees the program after an RCU grace period ([ENISA EUVD, 2026-06-19](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034)). The record dates the code to Linux 4.5 and lists stable fixes in 5.10.259, 5.15.210, 6.1.176, 6.6.143, 6.12.94, 6.18.36, 7.0.13 and 7.1, and the record itself was published on 2026-06-19 ([ENISA EUVD, 2026-06-19](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034)). Neither source says who exploits the flaw, how, or in what numbers.
   91  
   92  **Exposure:** every Linux kernel from 4.5 before the stable fix of its branch is affected; the score's local vector with low privileges means an attacker needs an account or code execution on the host first, which makes shared and multi-tenant hosts, container hosts and servers that run untrusted workloads the exposed class ([ENISA EUVD, 2026-06-19](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034)). CISA's catalogue entry states that an attacker with local access may exploit the flaw to escalate privileges and potentially obtain root-level execution ([CISA KEV catalogue, 2026-12-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)); no source says who exploits it or how.
   93  
   94  **Detection:** no source describes how the flaw is exploited, so there is no behavior to hunt beyond the generic class on hosts with local users: a process whose user id changes to 0 without a setuid binary or sudo in its lineage. Kernel-level access is not removed by a patch, so a host where such a transition is found stays under compromise review after it is updated.
   95  
   96  **Defender takeaway:** check that hosts run a kernel at or above the fixed stable release of their branch ([ENISA EUVD, 2026-06-19](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034)) or the distribution's backport, and schedule the update for hosts that give untrusted users or workloads local access first, since CISA lists the flaw as exploited ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)).
   97  
   98  ## Improvement — 2026-12-13T15:19:34Z
   99  
  100  CISA's catalogue entry for CVE-2026-52910 describes the flaw as a race in the BPF reuseport mechanism that can lead to use-after-free and memory corruption, and states that an attacker with local access may exploit it to escalate privileges and potentially obtain root-level execution ([CISA KEV catalogue, 2026-12-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The catalogue names no actor or method.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -76,0 +77,8 @@ updates:
  {+- at: "2026-12-20T15:25:21Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The EUVD record's revision stamp moved after the fire read it, so the sentence keeps the+}
{+      exploitation date and drops the stamp.+}
{+    fields: [body]+}
@@ -80 +88 @@ migrated_from: null
… Known Exploited Vulnerabilities catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). ENISA's EUVD [-record, updated 2026-12-09,-]{+record+} lists the flaw as exploited since [-that day-]{+2026-12-09+} and scores it CVSS 3.1 7.8 with a local attack …
