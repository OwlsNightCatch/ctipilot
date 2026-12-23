**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:02:27Z · ended_at=2026-12-23T05:06:56Z · duration_seconds=269

## Verification report: 2026-12-23T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 1 (perlmod in body and action): applied, body matches post-878886; the new action wording wrongly gives PSA-00142-1 builds to Backup Server and Datacenter Manager (F3).
- 2 (run record note): confirmed, the entry now covers every 12-21/22 post on the thread page (00130-00138, 00140-00142, 00144).
- 3 (summary and Exposure conditions): confirmed fixed.
- 4 (or equivalent): confirmed fixed.
- 5 (expired accounts): confirmed fixed, matches post-878881.
- 6 (malicious containers and versions): versions confirmed; the Exposure wording now drops the remote-migration file write (F3).
- 7 (students cut): confirmed fixed.
- 8 (only the console advisory names CVE ids): confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · claim 345c8b13c4 · "and the file-write flaws any node running untrusted containers"
  PSA-2026-00133-1 is a file write with no container involved: 'Incomplete validation of the NBD URI returned by the target of a remote migration could trick the source node into writing VM disk contents into arbitrary host paths' (thread page, post-878808). The Exposure line (iteration-2 fix) tells a node with no untrusted containers that no file-write flaw concerns it, and the body itself lists the remote-migration write. Write 'the file-write flaws any node running untrusted containers or remote-migrating guests to a target that may be compromised'.
  class: scope

#2 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · claim 6a763ed2ff · "and the builds of PSA-2026-00140-1 and 00142-1 on Backup Server, Mail Gateway and Datacenter Manager"
  PSA-2026-00142-1 has no Backup Server or Datacenter Manager build: the perlmod library 'is used by Proxmox VE and Proxmox Mailgateway', packages librust-perlmod-dev, libpve-rs-perl, libpmg-rs-perl (post-878886). Introduced by the iteration-2 fix. Write 'the PSA-2026-00140-1 builds on Backup Server, Mail Gateway and Datacenter Manager, plus libpmg-rs-perl on Mail Gateway'.
  class: scope

### F8 Needs more research

#3 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "the builds of PSA-2026-00140-1 and 00142-1 on Backup Server, Mail Gateway and Datacenter Manager"
  PSA-2026-00140-1 gives the fixed builds 'pmg-api >= 9.1.11', 'proxmox-backup-server >= 4.2.16-3' and 'proxmox-datacenter-manager >= 1.2.2' (post-878881); none appears anywhere in the entry although affected_products names all three products, so a Backup Server admin cannot tell whether a host is patched. Add the three versions to the passwordless/expired sentence.
  class: version

#4 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "a command injection through SDN subnet identifiers that needs PVESDNAdmin or equivalent"
  The cited record for CVE-2026-158251 (EUVD-2026-165072) says the flaw lets SDN administrators execute commands 'as root on every cluster node'. The entry states neither root nor the cluster-wide reach, and Exposure leaves out delegated SDN administrators, although this is one of the two 9.4 flaws. Add 'as root on every cluster node' and name delegated PVESDNAdmin holders in Exposure.
  class: scope

### F9 Surface contradiction

#5 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "affected: "LibVNCServer through 0.9.15; vncterm before 1.9.3" ... auth: post-auth"
  (low confidence) The cited record for CVE-2026-157866 (EUVD-2026-164616) scores the LibVNCServer flaw PR:N and speaks of 'connected VNC clients', so for other LibVNCServer applications a login may not be needed. 'post-auth' is right for the vncterm path (VM.Console) but the row also lists LibVNCServer itself; if kept, say in the body that the post-auth condition is Proxmox's.
  class: fix

### F11 Editorial / less-is-more flags

#6 · 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland · "that need no users there during the holidays, as BACS recommends and the two Basel cantons are doing over the holidays"
  The action says 'during the holidays' and then 'over the holidays' again in one sentence. End it at 'as BACS recommends and the two Basel cantons are doing'.
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 2, advisory: 2)

Coverage: no missed angle found (whole-run checks not run on a post-fix pass)
Claims: 40 in scope, 40 with a verdict row (F3 2, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  claim_id: "345c8b13c4"
  url_or_quote: "and the file-write flaws any node running untrusted containers"
  summary: "PSA-2026-00133-1 is a file write with no container involved: 'Incomplete validation of the NBD URI returned by the target of a remote migration could trick the source node into writing VM disk contents into arbitrary host paths' (thread page, post-878808). The Exposure line (iteration-2 fix) tells a node with no untrusted containers that no file-write flaw concerns it, and the body itself lists the remote-migration write. Write 'the file-write flaws any node running untrusted containers or remote-migrating guests to a target that may be compromised'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  claim_id: "6a763ed2ff"
  url_or_quote: "and the builds of PSA-2026-00140-1 and 00142-1 on Backup Server, Mail Gateway and Datacenter Manager"
  summary: "PSA-2026-00142-1 has no Backup Server or Datacenter Manager build: the perlmod library 'is used by Proxmox VE and Proxmox Mailgateway', packages librust-perlmod-dev, libpve-rs-perl, libpmg-rs-perl (post-878886). Introduced by the iteration-2 fix. Write 'the PSA-2026-00140-1 builds on Backup Server, Mail Gateway and Datacenter Manager, plus libpmg-rs-perl on Mail Gateway'."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "the builds of PSA-2026-00140-1 and 00142-1 on Backup Server, Mail Gateway and Datacenter Manager"
  summary: "PSA-2026-00140-1 gives the fixed builds 'pmg-api >= 9.1.11', 'proxmox-backup-server >= 4.2.16-3' and 'proxmox-datacenter-manager >= 1.2.2' (post-878881); none appears anywhere in the entry although affected_products names all three products, so a Backup Server admin cannot tell whether a host is patched. Add the three versions to the passwordless/expired sentence."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "a command injection through SDN subnet identifiers that needs PVESDNAdmin or equivalent"
  summary: "The cited record for CVE-2026-158251 (EUVD-2026-165072) says the flaw lets SDN administrators execute commands 'as root on every cluster node'. The entry states neither root nor the cluster-wide reach, and Exposure leaves out delegated SDN administrators, although this is one of the two 9.4 flaws. Add 'as root on every cluster node' and name delegated PVESDNAdmin holders in Exposure."
- code: F9
  category: surface-contradiction
  class: fix
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "affected: \"LibVNCServer through 0.9.15; vncterm before 1.9.3\" ... auth: post-auth"
  summary: "(low confidence) The cited record for CVE-2026-157866 (EUVD-2026-164616) scores the LibVNCServer flaw PR:N and speaks of 'connected VNC clients', so for other LibVNCServer applications a login may not be needed. 'post-auth' is right for the vncterm path (VM.Console) but the row also lists LibVNCServer itself; if kept, say in the body that the post-auth condition is Proxmox's."
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
  url_or_quote: "that need no users there during the holidays, as BACS recommends and the two Basel cantons are doing over the holidays"
  summary: "The action says 'during the holidays' and then 'over the holidays' again in one sentence. End it at 'as BACS recommends and the two Basel cantons are doing'."
```

## Retro

Every Proxmox post permalink's cached extract shows the same single post (PSA-00140-1), so scope passages and grep point at the wrong advisory; I had to parse the raw page post by post. A per-post extract keyed on the post id would remove that step.
