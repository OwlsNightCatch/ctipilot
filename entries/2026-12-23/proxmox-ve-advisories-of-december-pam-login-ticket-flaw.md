---
schema: 1
kind: vulnerability
title: "Proxmox VE advisories of 21 and 22 December: PAM flaw may issue login tickets, several paths to root on the host"
headline: "Proxmox VE: update access-control, guest and console packages; one flaw may issue PAM login tickets"
summary: >
  Proxmox published advisories on 2026-12-21 and 22: missing PAM error handling might let an attacker obtain a login ticket for any enabled PAM-realm user, passwordless PAM accounts enabled in a product accepted any password, and users with console rights, or snapshot and guest-configuration rights, could run code as root on the host. Fixed packages are out; no exploitation is reported.
discovered_at: "2026-12-23T04:27:00Z"
updated_at: null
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
    fixed: "spiceterm 3.4.3"
  - id: CVE-2026-157313
    cvss: "5.3"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "spiceterm before 3.4.3"
    fixed: "spiceterm 3.4.3"
  - id: CVE-2026-157866
    cvss: "9.3"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "LibVNCServer through 0.9.15; vncterm before 1.9.3"
    fixed: "vncterm 1.9.3; LibVNCServer main branch only, no release"
  - id: CVE-2026-157310
    cvss: "8.5"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "vncterm before 1.9.3"
    fixed: "vncterm 1.9.3"
  - id: CVE-2026-157311
    cvss: "8.5"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "spiceterm before 3.4.3"
    fixed: "spiceterm 3.4.3"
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
  Proxmox states each flaw and fixed package in its own advisories; the default-configuration prerequisites and log traces of the console flaws come from the reporter's advisory, and the scores from the CVE records VulnCheck assigned. Only the console advisory names CVE ids.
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
  - "Install the packages fixed by Proxmox's advisories of 21 and 22 December (libpve-access-control, qemu-server, pve-container, lxc-pve, libpve-network-api-perl, libpve-rs-perl, spiceterm, vncterm) on every Proxmox VE node now, the PSA-2026-00140-1 builds on Backup Server, Mail Gateway and Datacenter Manager, plus libpmg-rs-perl on Mail Gateway; check that no enabled PAM account is passwordless or, on Backup Server and Datacenter Manager, expired at PAM level."
updates: []
migrated_from: null
---
None of Proxmox's advisories of 21 and 22 December reports exploitation. Missing handling of some error conditions during PAM authentication might allow an attacker to obtain an authentication ticket for arbitrary enabled users in the PAM realm, fixed in libpve-access-control 9.2.6 ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885)). PAM accounts enabled in a product and left passwordless accepted any password, also on Backup Server, Mail Gateway and Datacenter Manager, and on Backup Server and Datacenter Manager PAM-expired accounts could still log in; fixed in proxmox-backup-server 4.2.16-3, pmg-api 9.1.11 and proxmox-datacenter-manager 1.2.2 ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878881)).

Flaws in spiceterm and vncterm, which serve the SPICE and VNC consoles, let an authenticated user with console access run arbitrary code as root on the host; xterm.js consoles are not affected ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878896)). The reporter John JEAN, testing Proxmox VE 9.3, says an account holding only the console right on one container, as the built-in `PVEVMUser` role does, is enough in a default configuration through two paths: unchecked console size and clipboard length in spiceterm (CVE-2026-157312 and CVE-2026-157313, needing the SPICE proxy and a shell on the container) or the LibVNCServer encoder inside vncterm (CVE-2026-157866, needing only the API port), which LibVNCServer has fixed only on its main branch, with no release yet ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)). The console right on a virtual machine with a serial-terminal display gives the same result, and an account managing its own machine can set that display ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)). Terminal-emulator writes that a line printed inside a container triggers were not taken to code execution (CVE-2026-157310, CVE-2026-157311) ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).

A user who may create snapshots with state and change a QEMU guest's configuration could also run code as root on the host through a manipulated snapshot, fixed in qemu-server 9.2.25 ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878805)). Other advisories of 21 December fix host file writes by malicious containers (pve-container 6.1.30, lxc-pve 7.0.0-3) and through remote migration, information leaks from crafted container backups, missing permission checks and a command injection through SDN subnet identifiers that needs PVESDNAdmin or equivalent ([Proxmox, 2026-12-21](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811)) and runs commands as root on every cluster node (CVE-2026-158251) ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165072)). An advisory of 22 December fixes a perlmod flaw that could be abused to trigger panics (libpve-rs-perl 0.16.9, libpmg-rs-perl 0.8.6) ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878886)).

**Exposure:** every node below the fixed packages: the ticket and passwordless issues concern enabled PAM-realm accounts, and the console and snapshot paths any node where people not trusted with the host hold console rights, or snapshot and guest-configuration rights, the SDN flaw any cluster where such people hold PVESDNAdmin or equivalent, and the file-write flaws any node running untrusted containers or migrating guests to a remote target that may be compromised ([Proxmox, 2026-12-22](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885); [John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).

**Detection:** console task logs under `/var/log/pve/tasks/`: a `spiceterm_resize` line with a width above 2560 or a height above 1440 in a SPICE proxy task, or a VNC proxy task ending `failed: got signal 11`, while a crashing spiceterm run shows only in the system log; successful runs end `TASK OK` and `dpkg -V` reports no change, so a clean log does not clear a node ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).

**Defender takeaway:** update now, the PAM fixes first on nodes whose web interface others can reach, and until the console packages are updated leave `VM.Console` and `Sys.Console` with accounts trusted with the host ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/)).
