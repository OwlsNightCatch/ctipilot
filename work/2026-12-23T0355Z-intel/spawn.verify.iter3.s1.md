# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields actions, evidence, sources, summary)
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md (update, fields body, evidence, headline, sources, sourcing_note, summary, tags)
  - entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md (update internal, fields cves, evidence, sources, sourcing_note)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T05:01:52Z):
  - PASS quote-literal: 21 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 13 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 62 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 21 source date(s) match the publication date their page marks; 18 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The list leaves out PSA-2026-00142-1 (Advisory date 2026-12-22, post-878886 on the cached thread page): perlmod 'is used by Proxmox VE and Proxmox Mailgateway', could be abused to trigger panics, fixed in librust-perlmod-dev >= 0.15.0-1, l… | applied: perlmod advisory and libpve-rs-perl added to body and action
- 2. F14 runs/2026-12-23/2026-12-23T0355Z-intel.md: False against the thread page: PSA-2026-00142-1 (12-22, perlmod) appears nowhere in the entry, PSA-2026-00134-1 (12-21, path escape in a crafted container backup, 'could lead to information leaks') is not among the body's listed 21 Decembe… | applied: entry now covers 00134, 00142 and the expired-account half, so the note stands
- 3. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: Two conditions are dropped in the summary. PSA-00140 limits the password bypass to PAM accounts 'explicitly configured in PVE/PBS/PMG/PDM's user configuration' and says system accounts not enabled there are not affected. PSA-00130 requires… | applied: both conditions restored in summary and exposure
- 4. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: PSA-2026-00136-1 says 'A privilege level of PVESDNAdmin or equivalent is needed to execute such an attack.' The bound 'or equivalent' is dropped, so a reader checks only holders of that one role. Write 'PVESDNAdmin or equivalent'. | applied: or equivalent added
- 5. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The expired-account flaw in the same advisory dropped out of every field: 'Proxmox Backup Server and Proxmox Datacenter Manager did not verify expiry settings at the PAM level, allowing logins for configured PAM accounts that had expired (… | applied: expired accounts added to body and action
- 6. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: PSA-00131/00132 say these writes are driven by 'symlinks planted by a malicious container', so a node running an untrusted container is exposed without any console or snapshot right, which the Exposure line does not say; and the fixed vers… | applied: malicious-container condition and the two versions added
- 7. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: Neither cited page mentions students (John JEAN names a hosting provider's customer and an account that manages its own VM). Cut the illustration or keep the two the reporter gives. | applied: students cut
- 8. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The SDN advisory PSA-2026-00136-1 names none either; CVE-2026-158251 is tied to it by the VulnCheck record. 'Only the console advisory names CVE ids' states it exactly. | applied: only the console advisory names CVE ids

## Notes from the main agent

None.
