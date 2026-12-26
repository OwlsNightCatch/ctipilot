# review entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md against f55a481b5f06b4880e0759331a3fcb67f524048e for 2026-12-26T0355Z-intel: current state and every change whole; collapsed: sources 13/14, evidence 8/8, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Proxmox VE advisories of 21 and 22 December: PAM flaw may issue login tickets, several paths to root on the host"
    5  headline: "Proxmox VE: update now; one flaw may issue PAM login tickets, and no VE 8 console fix was found"
    6  summary: >
    7    Proxmox advisories of 21 and 22 December fix a PAM flaw that might issue login tickets and console paths to
    8    root. StepSecurity found no fixed console packages for unsupported Proxmox VE 8 as of 24 December.
    9  discovered_at: "2026-12-23T04:27:00Z"
   10  updated_at: "2026-12-26T04:33:43Z"
   11  event_date: "2026-12-22"
   12  run_id: 2026-12-23T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, auth-bypass, priv-esc, patch-available]
   16  regions: [global]
   17  sectors: [technology, public-sector]
   18  entities: ["product:proxmox-ve"]
   19  techniques: [T1190, T1611, T1068]
   20  affected_products: ["Proxmox VE", "Proxmox Backup Server", "Proxmox Mail Gateway", "Proxmox Datacenter Manager", "LibVNCServer"]
   21  cves:
   22    - id: CVE-2026-157312
   23      cvss: "9.4"
   24      epss: null
   25      type: memory-corruption
   26      vector: zero-click
   27      auth: post-auth
   28      status: [patch-available]
   29      affected: "spiceterm before 3.4.3"
   30      fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
   31    - id: CVE-2026-157313
   32      cvss: "5.3"
   33      epss: null
   34      type: info-disclosure
   35      vector: zero-click
   36      auth: post-auth
   37      status: [patch-available]
   38      affected: "spiceterm before 3.4.3"
   39      fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
   40    - id: CVE-2026-157866
   41      cvss: "9.3"
   42      epss: null
   43      type: memory-corruption
   44      vector: zero-click
   45      auth: post-auth
   46      status: [patch-available]
   47      affected: "LibVNCServer through 0.9.15; vncterm before 1.9.3"
   48      fixed: "vncterm 1.9.3 (Proxmox VE 9); LibVNCServer main branch only, no release"
   49    - id: CVE-2026-157310
   50      cvss: "8.5"
   51      epss: null
   52      type: memory-corruption
   53      vector: zero-click
   54      auth: post-auth
   55      status: [patch-available]
   56      affected: "vncterm before 1.9.3"
   57      fixed: "vncterm 1.9.3 (Proxmox VE 9)"
   58    - id: CVE-2026-157311
   59      cvss: "8.5"
   60      epss: null
   61      type: memory-corruption
   62      vector: zero-click
   63      auth: post-auth
   64      status: [patch-available]
   65      affected: "spiceterm before 3.4.3"
   66      fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
   67    - id: CVE-2026-158251
   68      cvss: "9.4"
   69      epss: null
   70      type: rce
   71      vector: zero-click
   72      auth: admin-required
   73      status: [patch-available]
   74      affected: "libpve-network-api-perl before 1.6.16"
   75      fixed: "libpve-network-api-perl 1.6.16"
   76  sources:
        … 13 sources record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 77-128
  129    - url: "https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root"
  130      publisher: "StepSecurity"
  131      date: "2026-12-24"
  132      role: corroborating
  133  closed_sources: []
  134  evidence:
        … 8 evidence record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 135-155
  156  verification: multi-source
  157  sourcing_note: >
  158    Proxmox states each flaw and fixed package in its own advisories; the default-configuration prerequisites and log traces of the console flaws come from the reporter's advisory, and the scores from the CVE records VulnCheck assigned. Only the console advisory names CVE ids.
  159  confidence: high
  160  references: []
  161  deep_dive: false
  162  deep_dive_category: null
  163  org_triage: null
  164  classification:
  165    reliability: A
  166    credibility: 2
  167  watchlist_hit: false
  168  actions:
  169    - "Install the packages fixed by Proxmox's advisories of 21 and 22 December (libpve-access-control, qemu-server, pve-container, lxc-pve, libpve-network-api-perl, libpve-rs-perl, spiceterm, vncterm) on every Proxmox VE node now, the PSA-2026-00140-1 builds on Backup Server, Mail Gateway and Datacenter Manager, plus libpmg-rs-perl on Mail Gateway; check that no enabled PAM account is passwordless or, on Backup Server and Datacenter Manager, expired at PAM level."
  170    - "Move Proxmox VE 8 nodes to VE 9: VE 8 is out of support and no fixed spiceterm or vncterm was found for it. Until then keep VM.Console and Sys.Console with accounts trusted with the host."
  171  updates:
  172    - at: "2026-12-26T04:33:43Z"
  173      run_id: 2026-12-26T0355Z-intel
  174      type: update
  175      change:
  176        kind: action
  177        line: No fixed console packages were found for Proxmox VE 8. Keep console rights with trusted accounts and move those nodes to VE 9.
  178      summary: >
  179        StepSecurity found no fixed console packages for Proxmox VE 8, which reached end of support in
  180        August 2026.
  181      fields: [actions, body, cves, headline, sources, summary]
  182  migrated_from: null
  183  ---
  184  None of Proxmox's advisories of 21 and 22 December reports exploitation. Missing handling of some error conditions during PAM authentication might allow an attacker to obtain an authentication ticket for arbitrary enabled users in the PAM realm, fixed in libpve-access-control 9.2.6 ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885)). PAM accounts enabled in a product and left passwordless accepted any password, also on Backup Server, Mail Gateway and Datacenter Manager, and on Backup Server and Datacenter Manager PAM-expired accounts could still log in; fixed in proxmox-backup-server 4.2.16-3, pmg-api 9.1.11 and proxmox-datacenter-manager 1.2.2 ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878881)).
  185  
  186  Flaws in spiceterm and vncterm, which serve the SPICE and VNC consoles, let an authenticated user with console access run arbitrary code as root on the host; xterm.js consoles are not affected ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878896)). The reporter John JEAN, testing Proxmox VE 9.3, says an account holding only the console right on one container, as the built-in `PVEVMUser` role does, is enough in a default configuration through two paths: unchecked console size and clipboard length in spiceterm (CVE-2026-157312 and CVE-2026-157313, needing the SPICE proxy and a shell on the container) or the LibVNCServer encoder inside vncterm (CVE-2026-157866, needing only the API port), which LibVNCServer has fixed only on its main branch, with no release yet ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)). The console right on a virtual machine with a serial-terminal display gives the same result, and an account managing its own machine can set that display ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)). Terminal-emulator writes that a line printed inside a container triggers were not taken to code execution (CVE-2026-157310, CVE-2026-157311) ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).
  187  
  188  A user who may create snapshots with state and change a QEMU guest's configuration could also run code as root on the host through a manipulated snapshot, fixed in qemu-server 9.2.25 ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878805)). Other advisories of 21 December fix host file writes by malicious containers (pve-container 6.1.30, lxc-pve 7.0.0-3) and through remote migration, information leaks from crafted container backups, missing permission checks and a command injection through SDN subnet identifiers that needs PVESDNAdmin or equivalent ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811)) and runs commands as root on every cluster node (CVE-2026-158251) ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165072)). An advisory of 22 December fixes a perlmod flaw that could be abused to trigger panics (libpve-rs-perl 0.16.9, libpmg-rs-perl 0.8.6) ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878886)).
  189  
  190  **Exposure:** every node below the fixed packages: the ticket and passwordless issues concern enabled PAM-realm accounts, and the console and snapshot paths any node where people not trusted with the host hold console rights, or snapshot and guest-configuration rights, the SDN flaw any cluster where such people hold PVESDNAdmin or equivalent, and the file-write flaws any node running untrusted containers or migrating guests to a remote target that may be compromised ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885); [John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).
  191  
  192  **Detection:** console task logs under `/var/log/pve/tasks/`: a `spiceterm_resize` line with a width above 2560 or a height above 1440 in a SPICE proxy task, or a VNC proxy task ending `failed: got signal 11`, while a crashing spiceterm run shows only in the system log; successful runs end `TASK OK` and `dpkg -V` reports no change, so a clean log does not clear a node ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).
  193  
  194  **Defender takeaway:** update now, PAM fixes first on nodes whose web interface others can reach; until a node's console packages are fixed, leave `VM.Console` and `Sys.Console` with accounts trusted with the host ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).
  195  
  196  ## Update — 2026-12-26T04:33:43Z
  197  
  198  StepSecurity found no fixed console packages for Proxmox VE 8, which reached end of support in August 2026. On 24 December the newest VE 8 packages were spiceterm 3.3.1 and vncterm 1.8.2, and it advises treating VE 8 as affected ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)). The default xterm.js viewer is no mitigation, since a user with VM.Console can request a SPICE console through the API ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f55a481b5f06b4880e0759331a3fcb67f524048e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Proxmox VE advisories of 21 and 22 December: PAM flaw may issue login ti
headline: "Proxmox VE: update [-access-control, guest and console packages;-]{+now;+} one flaw may issue PAM login [-tickets"-]{+tickets, and no VE 8 console fix was found"+}
@@ -7 +7,2 @@ summary: >
  Proxmox[-published-] advisories [-on 2026-12-21-]{+of 21+} and [-22: missing-]{+22 December fix a+} PAM [-error handling-]{+flaw that+} might [-let an attacker obtain a-]{+issue+} login [-ticket for any enabled PAM-realm user, passwordless PAM accounts enabled in a product accepted any password,-]{+tickets+} and[-users with-] console [-rights, or snapshot and guest-configuration rights, could run code as root on the host. Fixed packages are out;-]{+paths to+}
{+  root. StepSecurity found+} no [-exploitation is reported.-]{+fixed console packages for unsupported Proxmox VE 8 as of 24 December.+}
@@ -9 +10 @@ discovered_at: "2026-12-23T04:27:00Z"
updated_at: [-null-]{+"2026-12-26T04:33:43Z"+}
@@ -29 +30 @@ cves:
    fixed: "spiceterm [-3.4.3"-]{+3.4.3 (Proxmox VE 9)"+}
@@ -38 +39 @@ cves:
    fixed: "spiceterm [-3.4.3"-]{+3.4.3 (Proxmox VE 9)"+}
@@ -47 +48 @@ cves:
    fixed: "vncterm [-1.9.3;-]{+1.9.3 (Proxmox VE 9);+} LibVNCServer main branch only, no release"
@@ -56 +57 @@ cves:
    fixed: "vncterm [-1.9.3"-]{+1.9.3 (Proxmox VE 9)"+}
@@ -65 +66 @@ cves:
    fixed: "spiceterm [-3.4.3"-]{+3.4.3 (Proxmox VE 9)"+}
@@ -127,0 +129,4 @@ sources:
  {+- url: "https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root"+}
{+    publisher: "StepSecurity"+}
{+    date: "2026-12-24"+}
{+    role: corroborating+}
@@ -165 +170,12 @@ actions:
  {+- "Move Proxmox VE 8 nodes to VE 9: VE 8 is out of support and no fixed spiceterm or vncterm was found for it. Until then keep VM.Console and Sys.Console with accounts trusted with the host."+}
updates:
  [-[]-]{+- at: "2026-12-26T04:33:43Z"+}
{+    run_id: 2026-12-26T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: No fixed console packages were found for Proxmox VE 8. Keep console rights with trusted accounts and move those nodes to VE 9.+}
{+    summary: >+}
{+      StepSecurity found no fixed console packages for Proxmox VE 8, which reached end of support in+}
{+      August 2026.+}
{+    fields: [actions, body, cves, headline, sources, summary]+}
@@ -178 +194,5 @@ A user who may create snapshots with state and change a QEMU guest's configurati
**Defender takeaway:** update now,[-the-] PAM fixes first on nodes whose web interface others can [-reach, and-]{+reach;+} until [-the-]{+a node's+} console packages are [-updated-]{+fixed,+} leave `VM.Console` and `Sys.Console` with accounts trusted with the host …

{+## Update — 2026-12-26T04:33:43Z+}

{+StepSecurity found no fixed console packages for Proxmox VE 8, which reached … (64 words, whole in the current state above) … with VM.Console can request a SPICE console through the API ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)).+}
