# review entries/2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset.md against e4cd3bd4a124d889596de03000515144923f436e for 2027-01-01T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-136270: glibc setuid programs keep OUTPUT_CHARSET, local root through translated messages (7.8)"
    5  headline: "glibc: local users can get root through su or sudo messages; default English RHEL installs are exploitable"
    6  summary: >
    7    A glibc flaw lets a local user gain root through setuid programs such as su and sudo
    8    (CVE-2026-136270). Fixes for current Linux distribution releases shipped from 8 December, none yet for OpenShift node images; exploit code is public since 30 December.
    9  discovered_at: "2026-12-31T04:42:00Z"
   10  updated_at: "2027-01-01T04:36:21Z"
   11  event_date: "2026-12-29"
   12  run_id: 2026-12-31T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [vulnerabilities, lpe, poc-public, patch-available]
   16  regions: [global]
   17  sectors: [public-sector]
   18  entities: ["product:gnu-c-library-glibc"]
   19  techniques: [T1068]
   20  affected_products: ["GNU C Library (glibc)"]
   21  cves:
   22    - id: CVE-2026-136270
   23      cvss: "7.8"
   24      cvss_version: "3.1"
   25      type: lpe
   26      vector: local
   27      auth: post-auth
   28      status: [poc-public, patch-available]
   29      affected: "glibc 2.2 to 2.44"
   30      fixed: "RHEL 8, 9 and 10, Ubuntu 22.04 and later, Debian bookworm and trixie packages; none listed for Debian 11, Ubuntu 20.04 and older, RHEL 7 and older or OpenShift 4 and 5 node images (RHEL CoreOS)"
   31  sources:
        … 4 sources record(s) unchanged since e4cd3bd4a124d889596de03000515144923f436e, lines 32-47
   48    - url: "https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux"
   49      publisher: "Tenable"
   50      date: "2026-12-30"
   51      role: corroborating
   52  closed_sources: []
   53  evidence:
        … 1 evidence record(s) unchanged since e4cd3bd4a124d889596de03000515144923f436e, lines 54-56
   57  verification: multi-source
   58  sourcing_note: null
   59  confidence: high
   60  references: []
   61  deep_dive: false
   62  deep_dive_category: null
   63  org_triage: null
   64  classification:
   65    reliability: B
   66    credibility: 1
   67  watchlist_hit: false
   68  actions: []
   69  updates:
   70    - at: "2027-01-01T04:36:21Z"
   71      run_id: 2027-01-01T0355Z-intel
   72      type: update
   73      summary: >
   74        Exploit code for CVE-2026-136270 is public: Ozgun Kultekin, one of the Wakefield researchers who
   75        found the flaw, released it on 30 December and reports root on 16 test setups across seven
   76        distributions, each tied to specific software versions and some needing many attempts.
   77      fields: [body, cves, sources, summary, tags]
   78  migrated_from: null
   79  ---
   80  
   81  glibc does not remove `OUTPUT_CHARSET` from the environment of setuid programs in versions 2.2 to 2.44 ([Red Hat, 2026-12-08](https://access.redhat.com/security/cve/cve-2026-136270)). Wakefield turns this into a root shell on Debian, Ubuntu, RHEL, Fedora, Amazon Linux and Arch: a converted translation runs past its end and a setuid program prints it as a format string ([Wakefield, 2026-12-29](https://wakefield.co/research/glibc-local-privilege-escalation)). One of the Wakefield researchers who found the flaw released proof-of-concept exploit code on 30 December ([Tenable, 2026-12-30](https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux)). Patched packages exist for [Red Hat](https://access.redhat.com/security/cve/cve-2026-136270), [Ubuntu](https://ubuntu.com/security/CVE-2026-136270) and [Debian](https://security-tracker.debian.org/tracker/CVE-2026-136270); no fix is listed for Debian 11 ([Debian](https://security-tracker.debian.org/tracker/CVE-2026-136270)), Ubuntu 20.04 and older ([Ubuntu, 2026-12-08](https://ubuntu.com/security/CVE-2026-136270)) or RHEL 7 and older ([Red Hat, 2026-12-08](https://access.redhat.com/security/cve/cve-2026-136270)); Red Hat also lists OpenShift 4 and 5 node images (RHEL CoreOS) as affected with no fix listed ([Red Hat, 2026-12-08](https://access.redhat.com/security/cve/cve-2026-136270)).
   82  
   83  **Exposure:** exploitation needs installed translations, which desktops and many servers have (default Debian 12 images included); on RHEL and its rebuilds the translations of `su` and `umount` are enough even in an English install, while Ubuntu server and cloud images without a language pack are not exposed. The official `postgres` and `postgis` Docker images install translations, so SQL users who can run `COPY ... TO PROGRAM` get root in the container; Wakefield's technique does not work on CentOS 7 or Amazon Linux 2 ([Wakefield, 2026-12-29](https://wakefield.co/research/glibc-local-privilege-escalation)).
   84  
   85  **Detection:** a failed attempt only crashes the program and is retried ([Wakefield, 2026-12-29](https://wakefield.co/research/glibc-local-privilege-escalation)); alert on bursts of crashes of `su`, `sudo`, `passwd`, `chfn` or `umount` from one user.
   86  
   87  **Defender takeaway:** patch glibc on multi-user hosts, jump hosts and PostgreSQL containers first; Red Hat names no mitigation that meets its criteria ([Red Hat, 2026-12-08](https://access.redhat.com/security/cve/cve-2026-136270)).
   88  
   89  ## Update — 2027-01-01T04:36:21Z
   90  
   91  Exploit code for CVE-2026-136270 is public: Ozgun Kultekin, one of the Wakefield researchers who found the flaw, released it on 30 December and reports root on 16 test setups across seven distributions, each tied to specific software versions and some needing many attempts. Tenable was not aware of exploitation when it published ([Tenable, 2026-12-30](https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain e4cd3bd4a124d889596de03000515144923f436e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -8 +8 @@ summary: >
… shipped from 8 December, none yet for OpenShift node images; [-the technical write-up-]{+exploit code+} is public since [-29-]{+30+} December.
@@ -10 +10 @@ discovered_at: "2026-12-31T04:42:00Z"
updated_at: [-null-]{+"2027-01-01T04:36:21Z"+}
@@ -15 +15 @@ immediate_action: null
tags: [vulnerabilities, lpe, {+poc-public,+} patch-available]
@@ -28 +28 @@ cves:
    status: [-[patch-available]-]{+[poc-public, patch-available]+}
@@ -48,2 +48,2 @@ sources:
  - url: [-"https://www.bleepingcomputer.com/news/linux/26-year-old-linux-glibc-flaw-gives-hackers-root-on-most-distros/"-]{+"https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux"+}
    publisher: [-"BleepingComputer"-]{+"Tenable"+}
@@ -69 +69,9 @@ actions: []
updates:
  [-[]-]{+- at: "2027-01-01T04:36:21Z"+}
{+    run_id: 2027-01-01T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Exploit code for CVE-2026-136270 is public: Ozgun Kultekin, one of the Wakefield researchers who+}
{+      found the flaw, released it on 30 December and reports root on 16 test setups across seven+}
{+      distributions, each tied to specific software versions and some needing many attempts.+}
{+    fields: [body, cves, sources, summary, tags]+}
@@ -73 +81 @@ migrated_from: null
… setuid program prints it as a format string ([Wakefield, 2026-12-29](https://wakefield.co/research/glibc-local-privilege-escalation)). {+One of the+} Wakefield [-had not-]{+researchers who found the flaw+} released[-its own-] proof-of-concept [-as of-]{+exploit code on+} 30 December [-([BleepingComputer, 2026-12-30](https://www.bleepingcomputer.com/news/linux/26-year-old-linux-glibc-flaw-gives-hackers-root-on-most-distros/)).-]{+([Tenable, 2026-12-30](https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux)).+} Patched packages exist for [Red Hat](https://access.redhat.com/security/cve/cve-2026-136270), [Ubuntu](https://ubuntu.com/security/CVE-2026-136270) and [Debian](https://security-tracker.debian.org/tracker/CVE-2026-136270); no …
@@ -79,0 +88,4 @@ glibc does not remove `OUTPUT_CHARSET` from the environment of setuid programs i

{+## Update — 2027-01-01T04:36:21Z+}

{+Exploit code for CVE-2026-136270 is public: Ozgun Kultekin, one of the Wakefield … (54 words, whole in the current state above) … attempts. Tenable was not aware of exploitation when it published ([Tenable, 2026-12-30](https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux)).+}
