**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:09:08Z · ended_at=2026-12-23T05:12:56Z · duration_seconds=228

## Verification report: 2026-12-23T0355Z-intel (iter4.s1, role post-fix)

### Deltas

- 1 (remote migration in Exposure): confirmed fixed against PSA-2026-00133-1.
- 2 (00142 limited to VE and Mail Gateway builds): confirmed fixed against PSA-2026-00142-1.
- 3 (three fixed builds): confirmed fixed against PSA-2026-00140-1; one package name is shortened (F11).
- 4 (root on every node, SDN administrators in Exposure): root on every cluster node confirmed against EUVD-2026-165072; the Exposure wording is wrong, SDN administrators sit in the console and snapshot list (F3).
- 5 (library flaw needs no privileges): confirmed fixed against EUVD-2026-164616 (PR:N).
- 14 (library-based services in the W3C action): confirmed fixed against GHSA-h42g-x9f9-rgvr.

### F3 Citation does not support the claim

#1 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · claim 76ec3df5c1 · "the console and snapshot paths any node where people not trusted with the host, such as tenants, delegated VM owners or delegated SDN administrators, hold console rights, or snapshot and guest-configuration rights"
  Introduced by the iteration-3 fix: delegated SDN administrators are listed as holders of console or snapshot rights, and the SDN flaw itself has no clause in Exposure. PSA-2026-00136-1 (thread, post-878811) needs 'A privilege level of PVESDNAdmin or equivalent', neither a console nor a snapshot right, and no cited page ties SDN administrators to those paths. Fix: drop 'or delegated SDN administrators' from that list and add a separate clause, e.g. 'the SDN flaw any cluster where people not trusted with the hosts hold PVESDNAdmin or equivalent'.
  class: scope

### F8 Needs more research

#2 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "says an account holding only the console right on one container, as the built-in `PVEVMUser` role does, is enough in a default configuration through two paths"
  The virtual-machine route of the vncterm flaw is missing, so a site running VMs only cannot tell whether tenants reach it. The cited John JEAN page: 'The console right on a virtual machine whose display is a serial terminal gives the same result, and an account that manages its own virtual machine sets that display itself' (role PVEVMAdmin on /vms/<id>); with the default VM display the console is QEMU's. Add one sentence saying so.
  class: scope

### F11 Editorial / less-is-more flags

#3 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "fixed in proxmox-backup-server 4.2.16-3, pmg-api 9.1.11 and datacenter-manager 1.2.2"
  The package in PSA-2026-00140-1 is 'proxmox-datacenter-manager >= 1.2.2'; 'datacenter-manager' is not a package name a reader can look up. Write 'proxmox-datacenter-manager 1.2.2'.
  class: version

#4 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "One of 22 December fixes a perlmod flaw that could be abused to trigger panics"
  Reads as 'one of the 22 December fixes'; the noun is missing after the sentence before it. Write 'An advisory of 22 December fixes a perlmod flaw ...'.

#5 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "a `spiceterm_resize` line larger than 2560 by 1440 in a SPICE proxy task"
  The reporter's successful run logs 'spiceterm_resize: width=563714472 height=1024', whose height is under 1440, so a rule requiring both bounds would miss it. Write 'with a width above 2560 or a height above 1440'.

#6 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "the `schema` and `preset` parameters fetched and compiled any schema named"
  The parameters did not fetch or compile; the advisory says they 'took arbitrary schema URLs ... and the checker fetched and compiled any schema named that way'. Write 'the checker fetched and compiled any schema the `schema` and `preset` parameters named'.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 4)

Coverage: no missed angle found (checks 19 and 20 are not run on a post-fix pass)
Claims: 38 in scope, 38 with a verdict row (F3 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  claim_id: "76ec3df5c1"
  url_or_quote: "the console and snapshot paths any node where people not trusted with the host, such as tenants, delegated VM owners or delegated SDN administrators, hold console rights, or snapshot and guest-configuration rights"
  summary: "Introduced by the iteration-3 fix: delegated SDN administrators are listed as holders of console or snapshot rights, and the SDN flaw itself has no clause in Exposure. PSA-2026-00136-1 (thread, post-878811) needs 'A privilege level of PVESDNAdmin or equivalent', neither a console nor a snapshot right, and no cited page ties SDN administrators to those paths. Fix: drop 'or delegated SDN administrators' from that list and add a separate clause, e.g. 'the SDN flaw any cluster where people not trusted with the hosts hold PVESDNAdmin or equivalent'."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "says an account holding only the console right on one container, as the built-in `PVEVMUser` role does, is enough in a default configuration through two paths"
  summary: "The virtual-machine route of the vncterm flaw is missing, so a site running VMs only cannot tell whether tenants reach it. The cited John JEAN page: 'The console right on a virtual machine whose display is a serial terminal gives the same result, and an account that manages its own virtual machine sets that display itself' (role PVEVMAdmin on /vms/<id>); with the default VM display the console is QEMU's. Add one sentence saying so."
- code: F11
  category: editorial-advisory
  class: version
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "fixed in proxmox-backup-server 4.2.16-3, pmg-api 9.1.11 and datacenter-manager 1.2.2"
  summary: "The package in PSA-2026-00140-1 is 'proxmox-datacenter-manager >= 1.2.2'; 'datacenter-manager' is not a package name a reader can look up. Write 'proxmox-datacenter-manager 1.2.2'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "One of 22 December fixes a perlmod flaw that could be abused to trigger panics"
  summary: "Reads as 'one of the 22 December fixes'; the noun is missing after the sentence before it. Write 'An advisory of 22 December fixes a perlmod flaw ...'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "a `spiceterm_resize` line larger than 2560 by 1440 in a SPICE proxy task"
  summary: "The reporter's successful run logs 'spiceterm_resize: width=563714472 height=1024', whose height is under 1440, so a rule requiring both bounds would miss it. Write 'with a width above 2560 or a height above 1440'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "the `schema` and `preset` parameters fetched and compiled any schema named"
  summary: "The parameters did not fetch or compile; the advisory says they 'took arbitrary schema URLs ... and the checker fetched and compiled any schema named that way'. Write 'the checker fetched and compiled any schema the `schema` and `preset` parameters named'."
```

## Retro

The cached extract of every Proxmox forum post URL holds only the first post of the page, so the scope passages pointed at the wrong advisory and the thread had to be rendered from the raw HTML.
Change: make the extract for a forum `post-<id>` URL hold that post (or the whole thread), which would also give the passage matcher the right text.
