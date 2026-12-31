# review entries/2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 5/5, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-137688, QEMU vhost-net: use-after-free could let guest root reach the KVM host (CVSS 8.2)"
    5  headline: "A QEMU flaw could give guest root host root on Proxmox VE, which has a fix; Red Hat and Debian list none"
    6  summary: >
    7    CVE-2026-137688, a use-after-free in QEMU's vhost-net handling, could let root inside a KVM guest with a
    8    virtio-net card gain code execution on the host; its reporter states host root on stock Proxmox VE 9.2. Proxmox fixed it
    9    in pve-qemu-kvm 11.1.3-5; Red Hat and Debian list no fix, and no exploitation is reported, as of 2026-12-24.
   10  discovered_at: "2026-12-24T04:33:33Z"
   11  updated_at: "2026-12-31T04:46:47Z"
   12  event_date: "2026-12-23"
   13  run_id: 2026-12-24T0355Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [vulnerabilities, lpe, poc-public, patch-available]
   17  regions: [global]
   18  sectors: [public-sector, technology]
   19  entities: [product:qemu, product:proxmox-ve]
   20  techniques: [T1611]
   21  affected_products: ["QEMU", "Proxmox VE", "Red Hat Enterprise Linux", "Debian GNU/Linux", "Ubuntu"]
   22  cves:
   23    - id: CVE-2026-137688
   24      cvss: "8.2"
   25      epss: null
   26      type: lpe
   27      vector: local
   28      auth: admin-required
   29      status: [poc-public, patch-available]
   30      affected: "QEMU 5.1.0 and later; pve-qemu-kvm before 11.1.3-5"
   31      fixed: "pve-qemu-kvm 11.1.3-5; Red Hat and Debian: none listed"
   32  sources:
        … 5 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 33-52
   53  closed_sources: []
   54  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 55-58
   59  verification: multi-source
   60  sourcing_note: >
   61    Host root on the named distributions is the reporter's claim; Proxmox, a party that ships the fix, describes the
   62    impact as root on the host.
   63  confidence: high
   64  references: [2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw]
   65  deep_dive: false
   66  deep_dive_category: null
   67  org_triage: null
   68  classification:
   69    reliability: A
   70    credibility: 1
   71  watchlist_hit: false
   72  actions:
   73    - "Update Proxmox VE hosts to pve-qemu-kvm 11.1.3-5 or later, hosts with guests run by others first."
   74    - "On RHEL libvirt hosts with untrusted guests, set the virtio interface backend to qemu, shut each guest down and start it again (an in-guest reboot is not enough) and check that its QEMU command line shows vhost=off or no vhost option."
   75  updates:
   76    - at: "2026-12-31T04:46:47Z"
   77      run_id: 2026-12-31T0355Z-intel
   78      type: update
   79      change:
   80        kind: action
   81        line: "Red Hat now gives a mitigation: take vhost-net off untrusted guests on RHEL libvirt hosts until packages ship."
   82      summary: >
   83        As of 31 December, Red Hat's page advises disabling vhost-net on untrusted or multi-tenant guests:
   84        shut the guest down, set the virtio interface backend to qemu, start it again (a reboot from inside
   85        the guest is not enough) and verify that its QEMU command line shows vhost=off or no vhost option.
   86      fields: [actions, body]
   87  migrated_from: null
   88  ---
   89  
   90  CVE-2026-137688 is a use-after-free in QEMU's vhost-net handling, which Red Hat scores 8.2 (CVSS 3.1) ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688)). According to the reporter, root inside a KVM guest with a virtio-net card on vhost-net, the libvirt and Proxmox VE default, can make the host kernel's vhost worker keep writing into a ring QEMU has already freed ([QEMU issue tracker, 2026-12-22](https://gitlab.com/qemu-project/qemu/-/work_items/4940)). The reporter states they turned this into code execution in QEMU and, with the distributions' own builds, into host root on Proxmox VE 9.2 directly, where QEMU runs as root without seccomp, and on Debian 13, Ubuntu 26.04 and AlmaLinux 10.2 only together with a separate libvirt bug; a program that triggers the writes into freed memory and a proposed patch are attached to the public report, while the guest programs for code execution and host root are not ([QEMU issue tracker, 2026-12-22](https://gitlab.com/qemu-project/qemu/-/work_items/4940)). Proxmox says the bug could be used to modify arbitrary QEMU memory, giving code execution as root on the host ([Proxmox, 2026-12-23](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-879002)). Red Hat says code execution in the QEMU process has been demonstrated, including on SELinux-enabled builds, and that on RHEL, under libvirt's sVirt confinement, an escape gains only the privileges of the confined context ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688)).
   91  
   92  **Exposure:** KVM and Proxmox VE hosts whose guests use virtio-net on vhost-net, above all where the guests are run by others, since the attacker needs root inside a guest. Affected are Proxmox VE with pve-qemu-kvm below 11.1.3-5 ([Proxmox, 2026-12-23](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-879002)) and RHEL 8, 9 and 10 and OpenShift CoreOS, which Red Hat lists as affected with no fixed package; RHEL 6, 7 and 8.4 are not affected ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688)). Debian lists bookworm, trixie and its newer releases as vulnerable with no fixed build ([Debian, 2026-12-22](https://security-tracker.debian.org/tracker/CVE-2026-137688)), and Ubuntu shows "Needs evaluation" for every release, 26.04 LTS included ([Ubuntu, 2026-12-22](https://ubuntu.com/security/CVE-2026-137688)).
   93  
   94  **Defender takeaway:** patch Proxmox hosts out of band ([Proxmox, 2026-12-23](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-879002)). On other KVM hosts treat guest root as a possible route to the host until the distribution ships a build. On RHEL disable vhost-net for untrusted guests (at some CPU and network cost) and keep SELinux sVirt confinement enforced, which Red Hat says limits an escape to the confined QEMU context ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688)), although the reporter states a separate libvirt bug gave them host root on AlmaLinux 10.2 with SELinux enforcing ([QEMU issue tracker, 2026-12-22](https://gitlab.com/qemu-project/qemu/-/work_items/4940)).
   95  
   96  ## Update — 2026-12-31T04:46:47Z
   97  
   98  As of 31 December, Red Hat's page advises disabling vhost-net on untrusted or multi-tenant guests: shut the guest down, set the virtio interface backend to `qemu`, start it again (a reboot from inside the guest is not enough) and verify that its QEMU command line shows `vhost=off` or no vhost option ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688)). RHEL 8, 9, 10 and OpenShift packages are still marked affected, and the change costs some CPU and network throughput ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -11 +11 @@ discovered_at: "2026-12-24T04:33:33Z"
updated_at: [-null-]{+"2026-12-31T04:46:47Z"+}
@@ -74 +74,13 @@ actions:
  {+- "On RHEL libvirt hosts with untrusted guests, set the virtio interface … (42 words, whole in the current state above) … check that its QEMU command line shows vhost=off or no vhost option."+}
updates:
  [-[]-]{+- at: "2026-12-31T04:46:47Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Red Hat now gives a mitigation: take vhost-net off untrusted guests on RHEL libvirt hosts until packages ship."+}
{+    summary: >+}
{+      As of 31 December, Red Hat's page advises disabling vhost-net on untrusted or multi-tenant guests:+}
{+      shut the guest down, set the virtio interface backend to qemu, start it again (a reboot from inside+}
{+      the guest is not enough) and verify that its QEMU command line shows vhost=off or no vhost option.+}
{+    fields: [actions, body]+}
@@ -80 +92 @@ CVE-2026-137688 is a use-after-free in QEMU's vhost-net handling, which Red Hat
… 9 and 10 and OpenShift CoreOS, which Red Hat lists {+as affected+} with no [-fix and no usable mitigation;-]{+fixed package;+} RHEL 6, 7 and 8.4 are not affected ([Red Hat, …
@@ -82 +94,5 @@ CVE-2026-137688 is a use-after-free in QEMU's vhost-net handling, which Red Hat
… the host until the distribution ships a build. On RHEL {+disable vhost-net for untrusted guests (at some CPU and network cost) and+} keep SELinux sVirt confinement enforced, which Red Hat says limits …

{+## Update — 2026-12-31T04:46:47Z+}

{+As of 31 December, Red Hat's page advises disabling vhost-net on untrusted … (77 words, whole in the current state above) … and the change costs some CPU and network throughput ([Red Hat, 2026-12-22](https://access.redhat.com/security/cve/CVE-2026-137688)).+}
