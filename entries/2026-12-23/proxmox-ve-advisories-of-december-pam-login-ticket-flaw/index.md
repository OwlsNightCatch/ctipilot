---
schema: 1
kind: vulnerability
title: "Proxmox VE advisories of 21 and 22 December: PAM flaw may issue login tickets, several paths to root on the host"
headline: "Proxmox VE: update now; one flaw may issue PAM login tickets; no VE 8 console fix in no-subscription repo"
summary: >
  Proxmox's advisories of 21 and 22 December fix PAM flaws (possible login tickets, passwordless accounts) and
  console flaws giving users with console access root; none reports exploitation. StepSecurity found no fixed
  VE 8 or 7 console packages in pve-no-subscription on 24 December.
discovered_at: "2026-12-23T04:27:00Z"
updated_at: "2026-12-26T04:33:43Z"
event_date: "2026-12-22"
run_id: 2026-12-23T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, auth-bypass, priv-esc, patch-available]
regions: [global]
sectors: [technology, public-sector]
entities: ["product:proxmox-ve"]
techniques: [T1190, T1611, T1068]
affected_products: ["Proxmox VE", "Proxmox Backup Server", "Proxmox Mail Gateway", "Proxmox Datacenter Manager", "LibVNCServer"]
cves:
  - id: CVE-2026-157312
    cvss: "9.4"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "spiceterm before 3.4.3"
    fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
  - id: CVE-2026-157313
    cvss: "5.3"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "spiceterm before 3.4.3"
    fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
  - id: CVE-2026-157866
    cvss: "9.3"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "LibVNCServer through 0.9.15; vncterm before 1.9.3"
    fixed: "vncterm 1.9.3 (Proxmox VE 9); LibVNCServer main branch only, no release"
  - id: CVE-2026-157310
    cvss: "8.5"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "vncterm before 1.9.3"
    fixed: "vncterm 1.9.3 (Proxmox VE 9)"
  - id: CVE-2026-157311
    cvss: "8.5"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "spiceterm before 3.4.3"
    fixed: "spiceterm 3.4.3 (Proxmox VE 9)"
  - id: CVE-2026-158251
    cvss: "9.4"
    epss: null
    type: rce
    vector: zero-click
    auth: admin-required
    status: [patch-available]
    affected: "libpve-network-api-perl before 1.6.16"
    fixed: "libpve-network-api-perl 1.6.16"
sources:
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885"
    publisher: "Proxmox (PSA-2026-00141-1)"
    date: "2026-12-22"
    role: primary
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878896"
    publisher: "Proxmox (PSA-2026-00144-1)"
    date: "2026-12-22"
    role: primary
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878881"
    publisher: "Proxmox (PSA-2026-00140-1)"
    date: "2026-12-22"
    role: primary
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878805"
    publisher: "Proxmox (PSA-2026-00130-1)"
    date: "2026-12-21"
    role: primary
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811"
    publisher: "Proxmox (PSA-2026-00136-1)"
    date: "2026-12-21"
    role: corroborating
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878806"
    publisher: "Proxmox (PSA-2026-00131-1)"
    date: "2026-12-21"
    role: corroborating
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878807"
    publisher: "Proxmox (PSA-2026-00132-1)"
    date: "2026-12-21"
    role: corroborating
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878808"
    publisher: "Proxmox (PSA-2026-00133-1)"
    date: "2026-12-21"
    role: corroborating
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878809"
    publisher: "Proxmox (PSA-2026-00134-1)"
    date: "2026-12-21"
    role: corroborating
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878810"
    publisher: "Proxmox (PSA-2026-00135-1)"
    date: "2026-12-21"
    role: corroborating
  - url: "https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/"
    publisher: "John JEAN"
    date: "2026-12-22"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164548"
    publisher: "ENISA EUVD (CVE-2026-157312)"
    date: "2026-12-22"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164547"
    publisher: "ENISA EUVD (CVE-2026-157313)"
    date: "2026-12-22"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164550"
    publisher: "ENISA EUVD (CVE-2026-157310)"
    date: "2026-12-22"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164549"
    publisher: "ENISA EUVD (CVE-2026-157311)"
    date: "2026-12-22"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164616"
    publisher: "ENISA EUVD (CVE-2026-157866)"
    date: "2026-12-22"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165072"
    publisher: "ENISA EUVD (CVE-2026-158251)"
    date: "2026-12-22"
    role: corroborating
  - url: "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878886"
    publisher: "Proxmox (PSA-2026-00142-1)"
    date: "2026-12-22"
    role: primary
  - url: "https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root"
    publisher: "StepSecurity"
    date: "2026-12-24"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Missing handling of some error conditions during PAM authentication might allow an attacker to obtain an authentication ticket for arbitrary enabled users in the PAM realm."
    publisher: "Proxmox"
  - quote: "The issues allowed an authenticated attacker with access to such consoles to run arbitrary code as root user on the host."
    publisher: "Proxmox"
  - quote: "an account that only holds the console right on one container runs commands as root on the hypervisor, in two independent ways"
    publisher: "John JEAN"
  - quote: "CVSS 4.0 base score 5.3"
    publisher: "ENISA EUVD (CVE-2026-157313)"
    source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164547"
  - quote: "CVSS 4.0 base score 8.5"
    publisher: "ENISA EUVD (CVE-2026-157310)"
    source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164550"
  - quote: "CVSS 4.0 base score 8.5"
    publisher: "ENISA EUVD (CVE-2026-157311)"
    source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164549"
  - quote: "CVSS 4.0 base score 9.4"
    publisher: "ENISA EUVD (CVE-2026-157312)"
    source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164548"
  - quote: "CVSS 4.0 base score 9.3"
    publisher: "ENISA EUVD (CVE-2026-157866)"
    source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164616"
verification: multi-source
sourcing_note: >
  Proxmox's advisories state flaws and fixed packages; console prerequisites and traces come from the reporter and StepSecurity, VE 8/7 status from StepSecurity, scores from VulnCheck's CVE records. Only the console advisory names CVE ids.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Install the packages fixed by Proxmox's advisories of 21 and 22 December on every Proxmox VE 9 node, then close consoles opened before the upgrade; patch Backup Server, Mail Gateway and Datacenter Manager (PSA-2026-00140-1, plus libpmg-rs-perl on Mail Gateway); check that no enabled PAM account is passwordless, or PAM-expired on Backup Server and Datacenter Manager."
  - "Move Proxmox VE 8 and 7 nodes to VE 9: no fixed spiceterm or vncterm was found for them in pve-no-subscription. Until then keep VM.Console and Sys.Console with accounts trusted with the host, and block port 3128 from untrusted users and networks (SPICE path only), and limit port 8006 to trusted networks."
updates:
  - at: "2026-12-26T04:33:43Z"
    run_id: 2026-12-26T0355Z-intel
    type: update
    change:
      kind: action
      line: No fixed VE 8 or 7 console packages found in pve-no-subscription; keep console rights with trusted accounts and move to VE 9.
    summary: >
      StepSecurity found no fixed console packages for Proxmox VE 8 or 7 in pve-no-subscription; open
      consoles keep old code until closed, blocking port 3128 covers only SPICE, port 8006 needs
      restricting too, and the xterm.js default is no mitigation.
    fields: [actions, body, cves, headline, sources, sourcing_note, summary]
migrated_from: null
---
None of Proxmox's advisories of 21 and 22 December reports exploitation. Missing handling of some error conditions during PAM authentication might allow an attacker to obtain an authentication ticket for arbitrary enabled users in the PAM realm, fixed in libpve-access-control 9.2.6 ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885)). PAM accounts enabled in a product and left passwordless accepted any password, also on Backup Server, Mail Gateway and Datacenter Manager, and on Backup Server and Datacenter Manager PAM-expired accounts could still log in; fixed in proxmox-backup-server 4.2.16-3, pmg-api 9.1.11 and proxmox-datacenter-manager 1.2.2 ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878881)).

Flaws in spiceterm and vncterm, which serve the SPICE and VNC consoles, let an authenticated user with console access run arbitrary code as root on the host; xterm.js consoles are not affected ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878896)). The reporter John JEAN, testing Proxmox VE 9.3, says an account holding only the console right on one container, as the built-in `PVEVMUser` role does, is enough in a default configuration through two paths: unchecked console size and clipboard length in spiceterm (CVE-2026-157312 and CVE-2026-157313, needing the SPICE proxy and a shell on the container) or the LibVNCServer encoder inside vncterm (CVE-2026-157866, needing only the API port), which LibVNCServer has fixed only on its main branch, with no release yet ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)). The console right on a virtual machine with a serial-terminal display gives the same result, and an account managing its own machine can set that display ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)). Terminal-emulator writes that a line printed inside a container triggers were not taken to code execution (CVE-2026-157310, CVE-2026-157311) ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).

A user who may create snapshots with state and change a QEMU guest's configuration could also run code as root on the host through a manipulated snapshot, fixed in qemu-server 9.2.25 ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878805)). Other advisories of 21 December fix host file writes by malicious containers that use host-managed DHCP (pve-container 6.1.30, lxc-pve 7.0.0-3) ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878807)) or are backed up in suspend mode ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878806)), and through remote migration ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878808)), information leaks from crafted container backups ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878809)), missing permission checks ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878810)) and a command injection through SDN subnet identifiers that needs PVESDNAdmin or equivalent ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811)) and runs commands as root on every cluster node (CVE-2026-158251) ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165072)). An advisory of 22 December fixes a perlmod flaw that could be abused to trigger panics (libpve-rs-perl 0.16.9, libpmg-rs-perl 0.8.6) ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878886)).

**Exposure:** every node below the fixed packages. Ticket and passwordless issues concern enabled PAM-realm accounts; console and snapshot paths, users not trusted with the host who hold console, or snapshot and guest-configuration, rights; the SDN flaw, such users with PVESDNAdmin or equivalent; file writes, untrusted containers with host-managed DHCP or suspend-mode backups, or remote migration to a possibly compromised target.

**Detection:** console task logs under `/var/log/pve/tasks/`: in pre-upgrade logs, a `spiceterm_resize` line with width times height above one billion pixels, far beyond any real window ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)), or a VNC proxy task ending `failed: got signal 11`, while a crashing spiceterm run shows only in the system log; successful runs end `TASK OK` and `dpkg -V` reports no change, so a clean log does not clear a node ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).

**Defender takeaway:** update now, PAM fixes first on nodes whose web interface others can reach.

## Update — 2026-12-26T04:33:43Z

StepSecurity found no fixed console packages for unsupported Proxmox VE 8, or VE 7, in pve-no-subscription on 24 December; it could not check pve-enterprise. It advises treating VE 8 as affected, moving to VE 9 and keeping console rights with trusted accounts until patched ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)). Consoles opened before an upgrade keep the old code until closed; blocking port 3128 covers only SPICE (restrict port 8006 too), and the xterm.js default is no mitigation, since users with VM.Console can request SPICE through the API ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)).
