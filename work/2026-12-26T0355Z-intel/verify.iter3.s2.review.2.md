# review entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md against f55a481b5f06b4880e0759331a3fcb67f524048e for 2026-12-26T0355Z-intel: current state and every change whole; collapsed: sources 13/14, evidence 8/8, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Proxmox VE advisories of 21 and 22 December: PAM flaw may issue login tickets, several paths to root on the host"
    5  headline: "Proxmox VE: update now; one flaw may issue PAM login tickets; no VE 8 console fix in no-subscription repo"
    6  summary: >
    7    Proxmox's advisories of 21 and 22 December fix PAM flaws (possible login tickets, passwordless accounts) and
    8    console flaws giving users with console access root; none reports exploitation. StepSecurity found no fixed
    9    VE 8 or 7 console packages in pve-no-subscription on 24 December.
   10  discovered_at: "2026-12-23T04:27:00Z"
   11  updated_at: "2026-12-26T04:33:43Z"
   12  event_date: "2026-12-22"
   13  run_id: 2026-12-23T0355Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [vulnerabilities, auth-bypass, priv-esc, patch-available]
   17  regions: [global]
   18  sectors: [technology, public-sector]
   19  entities: ["product:proxmox-ve"]
   20  techniques: [T1190, T1611, T1068]
   21  affected_products: ["Proxmox VE", "Proxmox Backup Server", "Proxmox Mail Gateway", "Proxmox Datacenter Manager", "LibVNCServer"]
   22  cves:
   23    - id: CVE-2026-157312
   24      cvss: "9.4"
   25      epss: null
   26      type: memory-corruption
   27      vector: zero-click
   28      auth: post-auth
   29      status: [patch-available]
   30      affected: "spiceterm before 3.4.3"
   31      fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
   32    - id: CVE-2026-157313
   33      cvss: "5.3"
   34      epss: null
   35      type: info-disclosure
   36      vector: zero-click
   37      auth: post-auth
   38      status: [patch-available]
   39      affected: "spiceterm before 3.4.3"
   40      fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
   41    - id: CVE-2026-157866
   42      cvss: "9.3"
   43      epss: null
   44      type: memory-corruption
   45      vector: zero-click
   46      auth: post-auth
   47      status: [patch-available]
   48      affected: "LibVNCServer through 0.9.15; vncterm before 1.9.3"
   49      fixed: "vncterm 1.9.3 (Proxmox VE 9); LibVNCServer main branch only, no release"
   50    - id: CVE-2026-157310
   51      cvss: "8.5"
   52      epss: null
   53      type: memory-corruption
   54      vector: zero-click
   55      auth: post-auth
   56      status: [patch-available]
   57      affected: "vncterm before 1.9.3"
   58      fixed: "vncterm 1.9.3 (Proxmox VE 9)"
   59    - id: CVE-2026-157311
   60      cvss: "8.5"
   61      epss: null
   62      type: memory-corruption
   63      vector: zero-click
   64      auth: post-auth
   65      status: [patch-available]
   66      affected: "spiceterm before 3.4.3"
   67      fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
   68    - id: CVE-2026-158251
   69      cvss: "9.4"
   70      epss: null
   71      type: rce
   72      vector: zero-click
   73      auth: admin-required
   74      status: [patch-available]
   75      affected: "libpve-network-api-perl before 1.6.16"
   76      fixed: "libpve-network-api-perl 1.6.16"
   77  sources:
        … 13 sources record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 78-129
  130    - url: "https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root"
  131      publisher: "StepSecurity"
  132      date: "2026-12-24"
  133      role: corroborating
  134  closed_sources: []
  135  evidence:
        … 8 evidence record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 136-156
  157  verification: multi-source
  158  sourcing_note: >
  159    Proxmox states each flaw and fixed package in its own advisories; the default-configuration prerequisites and log traces of the console flaws come from the reporter's advisory, and the scores from the CVE records VulnCheck assigned. Only the console advisory names CVE ids.
  160  confidence: high
  161  references: []
  162  deep_dive: false
  163  deep_dive_category: null
  164  org_triage: null
  165  classification:
  166    reliability: A
  167    credibility: 2
  168  watchlist_hit: false
  169  actions:
  170    - "Install the packages fixed by Proxmox's advisories of 21 and 22 December on every Proxmox VE 9 node, then close consoles opened before the upgrade; patch Backup Server, Mail Gateway and Datacenter Manager (PSA-2026-00140-1, plus libpmg-rs-perl on Mail Gateway); check that no enabled PAM account is passwordless, or PAM-expired on Backup Server and Datacenter Manager."
  171    - "Move Proxmox VE 8 and 7 nodes to VE 9: no fixed spiceterm or vncterm was found for them in pve-no-subscription. Until then keep VM.Console and Sys.Console with accounts trusted with the host, and block port 3128 from untrusted users and networks (SPICE path only)."
  172  updates:
  173    - at: "2026-12-26T04:33:43Z"
  174      run_id: 2026-12-26T0355Z-intel
  175      type: update
  176      change:
  177        kind: action
  178        line: No fixed VE 8 or 7 console packages found in pve-no-subscription; keep console rights with trusted accounts and move to VE 9.
  179      summary: >
  180        StepSecurity found no fixed console packages for Proxmox VE 8 or 7 in pve-no-subscription; open
  181        consoles keep old code until closed, blocking port 3128 covers only SPICE, and the xterm.js default
  182        is no mitigation.
  183      fields: [actions, body, cves, headline, sources, summary]
  184  migrated_from: null
  185  ---
  186  None of Proxmox's advisories of 21 and 22 December reports exploitation. Missing handling of some error conditions during PAM authentication might allow an attacker to obtain an authentication ticket for arbitrary enabled users in the PAM realm, fixed in libpve-access-control 9.2.6 ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885)). PAM accounts enabled in a product and left passwordless accepted any password, also on Backup Server, Mail Gateway and Datacenter Manager, and on Backup Server and Datacenter Manager PAM-expired accounts could still log in; fixed in proxmox-backup-server 4.2.16-3, pmg-api 9.1.11 and proxmox-datacenter-manager 1.2.2 ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878881)).
  187  
  188  Flaws in spiceterm and vncterm, which serve the SPICE and VNC consoles, let an authenticated user with console access run arbitrary code as root on the host; xterm.js consoles are not affected ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878896)). The reporter John JEAN, testing Proxmox VE 9.3, says an account holding only the console right on one container, as the built-in `PVEVMUser` role does, is enough in a default configuration through two paths: unchecked console size and clipboard length in spiceterm (CVE-2026-157312 and CVE-2026-157313, needing the SPICE proxy and a shell on the container) or the LibVNCServer encoder inside vncterm (CVE-2026-157866, needing only the API port), which LibVNCServer has fixed only on its main branch, with no release yet ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)). The console right on a virtual machine with a serial-terminal display gives the same result, and an account managing its own machine can set that display ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)). Terminal-emulator writes that a line printed inside a container triggers were not taken to code execution (CVE-2026-157310, CVE-2026-157311) ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).
  189  
  190  A user who may create snapshots with state and change a QEMU guest's configuration could also run code as root on the host through a manipulated snapshot, fixed in qemu-server 9.2.25 ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878805)). Other advisories of 21 December fix host file writes by malicious containers (pve-container 6.1.30, lxc-pve 7.0.0-3) and through remote migration, information leaks from crafted container backups, missing permission checks and a command injection through SDN subnet identifiers that needs PVESDNAdmin or equivalent ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811)) and runs commands as root on every cluster node (CVE-2026-158251) ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165072)). An advisory of 22 December fixes a perlmod flaw that could be abused to trigger panics (libpve-rs-perl 0.16.9, libpmg-rs-perl 0.8.6) ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878886)).
  191  
  192  **Exposure:** every node below the fixed packages: the ticket and passwordless issues concern enabled PAM-realm accounts, and the console and snapshot paths any node where people not trusted with the host hold console rights, or snapshot and guest-configuration rights, the SDN flaw any cluster where such people hold PVESDNAdmin or equivalent, and the file-write flaws any node running untrusted containers or migrating guests to a remote target that may be compromised ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885); [John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).
  193  
  194  **Detection:** console task logs under `/var/log/pve/tasks/`: in pre-upgrade logs, a `spiceterm_resize` line with width times height above one billion pixels, far beyond any real window ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)), or a VNC proxy task ending `failed: got signal 11`, while a crashing spiceterm run shows only in the system log; successful runs end `TASK OK` and `dpkg -V` reports no change, so a clean log does not clear a node ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).
  195  
  196  **Defender takeaway:** update now, PAM fixes first on nodes whose web interface others can reach.
  197  
  198  ## Update — 2026-12-26T04:33:43Z
  199  
  200  StepSecurity found no fixed console packages for unsupported Proxmox VE 8, or VE 7, in pve-no-subscription on 24 December; it could not check pve-enterprise. It advises treating VE 8 as affected, moving to VE 9 and keeping console rights with trusted accounts until patched ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)). Consoles opened before an upgrade keep the old code until closed; blocking port 3128 covers only SPICE, and the xterm.js default is no mitigation, since users with VM.Console can request SPICE through the API ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f55a481b5f06b4880e0759331a3fcb67f524048e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Proxmox VE advisories of 21 and 22 December: PAM flaw may issue login ti
headline: "Proxmox VE: update [-access-control, guest and console packages;-]{+now;+} one flaw may issue PAM login [-tickets"-]{+tickets; no VE 8 console fix in no-subscription repo"+}
@@ -7 +7,3 @@ summary: >
  [-Proxmox published-]{+Proxmox's+} advisories [-on 2026-12-21-]{+of 21+} and [-22: missing-]{+22 December fix+} PAM [-error handling might let an attacker obtain a-]{+flaws (possible+} login [-ticket for any enabled PAM-realm user,-]{+tickets,+} passwordless [-PAM accounts enabled in a product accepted any password,-]{+accounts)+} and
  {+console flaws giving+} users with console [-rights,-]{+access root; none reports exploitation. StepSecurity found no fixed+}
{+  VE 8+} or [-snapshot and guest-configuration rights, could run code as root on the host. Fixed-]{+7 console+} packages [-are out; no exploitation is reported.-]{+in pve-no-subscription on 24 December.+}
@@ -9 +11 @@ discovered_at: "2026-12-23T04:27:00Z"
updated_at: [-null-]{+"2026-12-26T04:33:43Z"+}
@@ -29 +31 @@ cves:
    fixed: "spiceterm [-3.4.3"-]{+3.4.3 (Proxmox VE 9)"+}
@@ -38 +40 @@ cves:
    fixed: "spiceterm [-3.4.3"-]{+3.4.3 (Proxmox VE 9)"+}
@@ -47 +49 @@ cves:
    fixed: "vncterm [-1.9.3;-]{+1.9.3 (Proxmox VE 9);+} LibVNCServer main branch only, no release"
@@ -56 +58 @@ cves:
    fixed: "vncterm [-1.9.3"-]{+1.9.3 (Proxmox VE 9)"+}
@@ -65 +67 @@ cves:
    fixed: "spiceterm [-3.4.3"-]{+3.4.3 (Proxmox VE 9)"+}
@@ -127,0 +130,4 @@ sources:
  {+- url: "https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root"+}
{+    publisher: "StepSecurity"+}
{+    date: "2026-12-24"+}
{+    role: corroborating+}
@@ -164,2 +170,14 @@ actions:
… packages fixed by Proxmox's advisories of 21 and 22 December[-(libpve-access-control, qemu-server, pve-container, lxc-pve, libpve-network-api-perl, libpve-rs-perl, spiceterm, vncterm)-] on every Proxmox VE [-node now,-]{+9 node, then close consoles opened before+} the [-PSA-2026-00140-1 builds on-]{+upgrade; patch+} Backup Server, Mail Gateway and Datacenter [-Manager,-]{+Manager (PSA-2026-00140-1,+} plus libpmg-rs-perl on Mail [-Gateway;-]{+Gateway);+} check that no enabled PAM account is [-passwordless or,-]{+passwordless, or PAM-expired+} on Backup Server and Datacenter [-Manager, expired at PAM level."-]{+Manager."+}
{+- "Move Proxmox VE 8 and 7 nodes to VE 9: no … (46 words, whole in the current state above) … and block port 3128 from untrusted users and networks (SPICE path only)."+}
updates:
  [-[]-]{+- at: "2026-12-26T04:33:43Z"+}
{+    run_id: 2026-12-26T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: No fixed VE 8 or 7 console packages found in pve-no-subscription; keep console rights with trusted accounts and move to VE 9.+}
{+    summary: >+}
{+      StepSecurity found no fixed console packages for Proxmox VE 8 or 7 in pve-no-subscription; open+}
{+      consoles keep old code until closed, blocking port 3128 covers only SPICE, and the xterm.js default+}
{+      is no mitigation.+}
{+    fields: [actions, body, cves, headline, sources, summary]+}
@@ -176 +194,5 @@ A user who may create snapshots with state and change a QEMU guest's configurati
**Detection:** console task logs under `/var/log/pve/tasks/`: {+in pre-upgrade logs,+} a `spiceterm_resize` line with[-a-] width [-above 2560 or a-]{+times+} height above [-1440 in a SPICE proxy task,-]{+one billion pixels, far beyond any real window ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)),+} or a VNC proxy task ending `failed: got signal 11`, …

{+**Defender takeaway:** update now, PAM fixes first on nodes whose web interface others can reach.+}

{+## Update — 2026-12-26T04:33:43Z+}
@@ -178 +200 @@ A user who may create snapshots with state and change a QEMU guest's configurati
[-**Defender takeaway:** update now, the PAM fixes first on nodes whose web interface others can reach, and until the-]{+StepSecurity found no fixed+} console packages [-are updated leave `VM.Console`-]{+for unsupported Proxmox VE 8, or VE 7, in pve-no-subscription on 24 December; it could not check pve-enterprise. It advises treating VE 8 as affected, moving to VE 9+} and [-`Sys.Console`-]{+keeping console rights+} with[-accounts-] trusted {+accounts until patched ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)). Consoles opened before an upgrade keep the old code until closed; blocking port 3128 covers only SPICE, and the xterm.js default is no mitigation, since users+} with {+VM.Console can request SPICE through+} the [-host ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).-]{+API ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)).+}
