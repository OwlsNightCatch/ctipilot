# review entries/2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december.md against f55a481b5f06b4880e0759331a3fcb67f524048e for 2026-12-26T0355Z-intel: current state and every change whole; collapsed: sources 7/11, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-159651, anacron: backdoor in Debian and Ubuntu packages lets a planted file run as root (CVSS 7.0)"
    5  headline: "anacron backdoor fixed in Debian testing, Kali and Ubuntu 26.10: update, and check hosts that ran it"
    6  summary: >
    7    Google researchers found a backdoor in anacron 2.3-46 through 2.3-53 that can run one specific payload as
    8    root from a file a local user places. Fixed builds are out for Debian testing and unstable, Kali and Ubuntu 26.10.
    9  discovered_at: "2026-12-25T04:30:00Z"
   10  updated_at: "2026-12-26T04:31:03Z"
   11  event_date: "2026-12-24"
   12  run_id: 2026-12-25T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [vulnerabilities, supply-chain, lpe, patch-available]
   16  regions: [global]
   17  sectors: [public-sector, technology]
   18  entities: ["product:debian-gnu-linux", "product:kali-linux", "product:ubuntu"]
   19  techniques: [T1195.002, T1554, T1053, T1564]
   20  affected_products: ["Debian GNU/Linux", "Kali Linux", "Ubuntu"]
   21  cves:
   22    - id: CVE-2026-159651
   23      cvss: "7.0"
   24      epss: null
   25      type: lpe
   26      vector: local
   27      auth: post-auth
   28      status: [patch-available]
   29      affected: "anacron 2.3-46 through 2.3-53, including 2.3-50ubuntu1 but not the fixed 2.3-50ubuntu1.1"
   30      fixed: "2.3-53.1 (Debian unstable and testing, Kali); 2.3-50ubuntu1.1 (Ubuntu 26.10)"
   31  sources:
        … 7 sources record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 32-59
   60    - url: "https://ubuntu.com/security/notices/USN-9926-1"
   61      publisher: "Ubuntu (USN-9926-1)"
   62      date: "2026-12-25"
   63      role: corroborating
   64    - url: "https://tracker.debian.org/news/1842923/anacron-23-531-migrated-to-testing/"
   65      publisher: "Debian package tracker"
   66      date: "2026-12-25"
   67      role: corroborating
   68    - url: "https://pkg.kali.org/news/733449/anacron-23-531-imported-into-kali-rolling/"
   69      publisher: "Kali package tracker"
   70      date: "2026-12-25"
   71      role: corroborating
   72    - url: "https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor"
   73      publisher: "Tenable Research"
   74      date: "2026-12-25"
   75      role: corroborating
   76  closed_sources: []
   77  evidence:
        … 2 evidence record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 78-81
   82  verification: multi-source
   83  sourcing_note: "Google disclosed the backdoor on oss-security, Debian Security reverted it, Apiiro tested the built binaries and Chainguard stated Ubuntu's status, all on 24 and 25 December."
   84  confidence: high
   85  references: ["2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root"]
   86  deep_dive: false
   87  deep_dive_category: null
   88  org_triage: null
   89  classification:
   90    reliability: B
   91    credibility: 1
   92  watchlist_hit: false
   93  actions: []
   94  updates:
   95    - at: "2026-12-26T04:31:03Z"
   96      run_id: 2026-12-26T0355Z-intel
   97      type: update
   98      summary: >
   99        Ubuntu 26.10 now has a fix, 2.3-50ubuntu1.1, and 2.3-53.1 reached Debian testing and Kali rolling; a
  100        version-range check still flags the patched Ubuntu host.
  101      fields: [affected_products, body, cves, entities, headline, sources, summary]
  102  migrated_from: null
  103  ---
  104  
  105  While auditing Debian packages, Google researchers found that a commit presented as a bug fix that adds hash checking to anacron hid code that makes anacron run a specific 4 KB payload as root from a file in the temporary directory, via its mail-output path, and keeps the job out of the logs ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1312)). Only the payload's hash is embedded, so what it does is unknown; the researchers assume a stager that runs further code ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1312)). Exploiting it needs a user able to create that file, the CNA record adds that the content matching the hash may realistically be known only to the backdoor's author, and it scores the flaw 7.0 ([ENISA EUVD, 2026-12-24](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-166916)). Debian Security reverted the code and released a new version ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1320)): 2.3-53.1 in unstable ([Debian, 2026-12-24](https://tracker.debian.org/news/1842524/accepted-anacron-23-531-source-into-unstable/)).
  106  
  107  **Exposure:** hosts and images with anacron 2.3-46 through 2.3-53 ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1312)), except Ubuntu's fixed 2.3-50ubuntu1.1 ([Tenable Research, 2026-12-25](https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor)); 2.3-46 reached Debian unstable on 18 December 2025 ([Debian, 2026-12-25](https://tracker.debian.org/pkg/anacron)). Ubuntu 26.10 desktop installs it by default ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1324)); 26.04 LTS and older are not affected ([oss-security, 2026-12-25](https://seclists.org/oss-sec/2026/q4/1327)). The Debian stable releases ship versions below the range ([Debian, 2026-12-25](https://tracker.debian.org/pkg/anacron)). Read the installed version with `apt-cache policy anacron`.
  108  
  109  **Detection:** After a match anacron appends mail headers, a Message-ID line with the base64 hash and the payload text to the trigger file, so look for a `/tmp/anacron-*` file grown past 4 KB; any output of the payload overwrites the start of the file, so hashing its first 4,096 bytes can miss it, and the planter can delete it, so finding nothing does not rule out use ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1324)).
  110  
  111  **Defender takeaway:** on affected hosts and images, update or remove anacron, starting with hosts where untrusted users have shell access, and do not read a clean temporary directory as proof it was never used ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1324)).
  112  
  113  ## Update — 2026-12-26T04:31:03Z
  114  
  115  Ubuntu 26.10 now has a fixed build, 2.3-50ubuntu1.1, published on 25 December ([Ubuntu, 2026-12-25](https://ubuntu.com/security/notices/USN-9926-1)). 2.3-53.1 also reached Debian testing ([Debian, 2026-12-25](https://tracker.debian.org/news/1842923/anacron-23-531-migrated-to-testing/)) and Kali rolling ([Kali, 2026-12-25](https://pkg.kali.org/news/733449/anacron-23-531-imported-into-kali-rolling/)). Ubuntu's fixed build lies inside the affected range, so a version-range check still flags a patched host ([Tenable Research, 2026-12-25](https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f55a481b5f06b4880e0759331a3fcb67f524048e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-159651, anacron: backdoor in Debian and Ubuntu packages lets a
headline: [-"Backdoor found-]{+"anacron backdoor fixed+} in[-anacron 2.3-46 to 2.3-53: check-] Debian testing, [-unstable-]{+Kali+} and Ubuntu [-26.10 hosts"-]{+26.10: update, and check hosts that ran it"+}
@@ -7,4 +7,2 @@ summary: >
… researchers found a backdoor in anacron 2.3-46 through 2.3-53 that [-runs-]{+can run+} one specific[-4 KB-] payload as
  root from a file a local user [-places and hides the job from logs. Ubuntu 26.10 desktop installs it by-]
[-  default; 26.04 and older-]{+places. Fixed builds+} are [-not affected.-]{+out for+} Debian[-unstable fixed it in 2.3-53.1,-] testing[-still held-]
[-  2.3-53 on 25 December,-] and [-Debian's stable releases ship versions below the affected range.-]{+unstable, Kali and Ubuntu 26.10.+}
@@ -12 +10 @@ discovered_at: "2026-12-25T04:30:00Z"
updated_at: [-null-]{+"2026-12-26T04:31:03Z"+}
@@ -20 +18 @@ sectors: [public-sector, technology]
entities: ["product:debian-gnu-linux", {+"product:kali-linux",+} "product:ubuntu"]
@@ -22 +20 @@ techniques: [T1195.002, T1554, T1053, T1564]
affected_products: ["Debian GNU/Linux", {+"Kali Linux",+} "Ubuntu"]
@@ -31,2 +29,2 @@ cves:
    affected: "anacron 2.3-46 through 2.3-53, including [-2.3-50ubuntu1"-]{+2.3-50ubuntu1 but not the fixed 2.3-50ubuntu1.1"+}
    fixed: "2.3-53.1 (Debian [-unstable); Ubuntu 26.10 backport in preparation"-]{+unstable and testing, Kali); 2.3-50ubuntu1.1 (Ubuntu 26.10)"+}
@@ -61,0 +60,16 @@ sources:
  {+- url: "https://ubuntu.com/security/notices/USN-9926-1"+}
{+    publisher: "Ubuntu (USN-9926-1)"+}
{+    date: "2026-12-25"+}
{+    role: corroborating+}
{+  - url: "https://tracker.debian.org/news/1842923/anacron-23-531-migrated-to-testing/"+}
{+    publisher: "Debian package tracker"+}
{+    date: "2026-12-25"+}
{+    role: corroborating+}
{+  - url: "https://pkg.kali.org/news/733449/anacron-23-531-imported-into-kali-rolling/"+}
{+    publisher: "Kali package tracker"+}
{+    date: "2026-12-25"+}
{+    role: corroborating+}
{+  - url: "https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor"+}
{+    publisher: "Tenable Research"+}
{+    date: "2026-12-25"+}
{+    role: corroborating+}
@@ -80 +94,8 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-26T04:31:03Z"+}
{+    run_id: 2026-12-26T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Ubuntu 26.10 now has a fix, 2.3-50ubuntu1.1, and 2.3-53.1 reached Debian testing and Kali rolling; a+}
{+      version-range check still flags the patched Ubuntu host.+}
{+    fields: [affected_products, body, cves, entities, headline, sources, summary]+}
@@ -86 +107 @@ While auditing Debian packages, Google researchers found that a commit presented
**Exposure:** [-Hosts-]{+hosts+} and images with anacron 2.3-46 through 2.3-53 ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1312)), [-including Ubuntu 26.10 (2.3-50ubuntu1), where the desktop edition installs it by default ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1324));-]{+except Ubuntu's fixed 2.3-50ubuntu1.1 ([Tenable Research, 2026-12-25](https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor));+} 2.3-46 reached Debian unstable on 18 December 2025[-and testing on 22 December 2025 ([Debian, 2026-12-25](https://tracker.debian.org/pkg/anacron)); the Debian tracker listed testing at 2.3-53, unstable at 2.3-53.1 and the stable releases (2.3-30, 2.3-36, 2.3-43) below the affected range-] ([Debian, [-2026-12-25](https://tracker.debian.org/pkg/anacron));-]{+2026-12-25](https://tracker.debian.org/pkg/anacron)).+} Ubuntu {+26.10 desktop installs it by default ([oss-security, 2026-12-24](https://seclists.org/oss-sec/2026/q4/1324));+} 26.04 LTS and older are not [-affected, and a 26.10 backport is being prepared-]{+affected+} ([oss-security, 2026-12-25](https://seclists.org/oss-sec/2026/q4/1327)). {+The Debian stable releases ship versions below the range ([Debian, 2026-12-25](https://tracker.debian.org/pkg/anacron)).+} Read the installed version with [-`dpkg -l-]{+`apt-cache policy+} anacron`.
@@ -90 +111,5 @@ While auditing Debian packages, Google researchers found that a commit presented
**Defender takeaway:**[-Upgrade or remove anacron-] on[-any host or image with an-] affected [-version,-]{+hosts and images, update or remove anacron,+} starting with hosts where untrusted users have shell access, and …

{+## Update — 2026-12-26T04:31:03Z+}

{+Ubuntu 26.10 now has a fixed build, 2.3-50ubuntu1.1, published on 25 December … (46 words, whole in the current state above) … so a version-range check still flags a patched host ([Tenable Research, 2026-12-25](https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor)).+}
