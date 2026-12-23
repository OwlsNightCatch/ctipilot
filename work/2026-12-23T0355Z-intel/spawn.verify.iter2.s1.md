# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md
  - entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - The Proxmox entry covers the whole advisory batch of 2026-12-21 and 12-22: research returned the console and SDN advisories only, and the first verification pass found the rest.
  - - Grafana is kept although unexploited: SQL expressions are on by default from 13.1.0 and an anonymous-Viewer instance needs no account.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T04:55:10Z):
  - PASS quote-literal: 21 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 13 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 57 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 20 source date(s) match the publication date their page marks; 17 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: The cited post-878811 is not the console advisory: it is "PSA-2026-00136-1: Command injection via inconsistent parsing of subnet identifier", Advisory date 2026-12-21, libpve-network-api-perl. The spiceterm/vncterm text ("xterm.js-based co… | applied: console PSA re-anchored to post-878896, SDN to post-878811 (12-21)
- 2. F3 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: post-878811 (the SDN advisory) lists neither id. post-878896 lists CVE-2026-157310 to 157313 and 157866 under References but does not call them terminal-emulator flaws; that wording is John JEAN's section III ("Out-of-bounds writes in the… | applied: ids cited to Proxmox, description to JEAN
- 3. F3 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: "That day" reads as 2026-12-22, but the SDN advisory PSA-2026-00136-1 (post-878811) is "Advisory date: 2026-12-21". Fix: "a second one of 21 December", and date that source record 2026-12-21. | applied: SDN advisory dated 12-21
- 4. F3 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: False for SPICE. The page says: "For `spiceterm` the task of the web interface still ends with `OK`, and the crash appears in the system log." The task lines ending "got signal 11" are vncterm (noVNC) runs; the spiceterm one is a system-lo… | applied: signal-11 limited to the VNC proxy task
- 5. F4 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: Does not follow from the cited mechanism and points the wrong way. (1) The reporter's successful runs do not segfault: both paths print the attacker's output and end "TASK OK". (2) The attacker in the reporter's model is the account that l… | applied: Triage line deleted
- 6. F4 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: Proxmox assigned none of these records. All six cited EUVD records say "Assigner: VulnCheck" (and the CVE Program records for 157312, 157866 and 158251 give CNA VulnCheck). Fix: "the scores come from the CVE records VulnCheck assigned". | applied: VulnCheck as assigner of all records
- 7. F3 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: finews names only "Kunden und Geschädigten" (customers and injured parties); neither the extract nor the raw page has "former customers" or "insured persons". Those two come from Le Matin ("des clients, d’anciens clients, des assurés et de… | applied: former customers and insured cited to Le Matin
- 8. F14 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: Only Le Matin refers to the Q&A ("selon la FAQ publiée par l’assureur"). blue News cites the statement alone ("teilte die Vaudoise am Dienstag mit") and finews the statement and an information page. Fix: "All three outlets relay one compan… | applied: Le Matin alone for the questions and answers
- 9. F8 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: Detection keeps only the crash signal, which successful exploitation does not leave. The same page gives the usable artifacts: spiceterm logs every resize in the task log of the account's spiceproxy task ("spiceterm_resize: width=563714472… | applied: resize line, TASK OK and dpkg -V added
- 10. F8 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: affected_products and cves[] name LibVNCServer through 0.9.15, but no reader-facing sentence says the flaw is in the library itself and has no fixed release. The page: "LibVNCServer fixed [II] on its main branch the same day (commits ee369… | applied: LibVNCServer unfixed stated
- 11. F8 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: Exposure gives no way to tell whether one is affected, although the sources do: Le Matin, "un formulaire sur son site internet pour savoir si l’on est concerné"; finews and blue News, people whose claims data was taken are told by post in… | applied: post letter and web form added
- 12. F11 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: The summary drops the banking details that the body reports from Le Matin ("Des informations bancaires figurent également parmi les données concernées"), the item most relevant to payment fraud. Add "and, per Le Matin, banking details". | applied: banking details in summary
- 13. F11 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: The "(translated from ...)" label belongs on translated quotes; on reader-facing paraphrase it is composition residue. Remove the three labels (the evidence[] quote keeps its own). | applied: translation labels removed from paraphrase
- 14. F10 2026-12-23/cve-2026-157312-proxmox-ve-console-access-to-root: The thread page the entry cites carries further Proxmox advisories that neither the entry, the store nor the run notes mention. In window (2026-12-22), PSA-2026-00141-1: "Missing handling of some error conditions during PAM authentication… | applied: entry rebuilt around the whole Proxmox advisory batch of 21-22 December, path renamed

## Notes from the main agent

- The Proxmox entry was rebuilt around the whole advisory batch (path renamed to proxmox-ve-advisories-of-december-pam-login-ticket-flaw). The thread's anchor pages are cached as raw HTML (.html.txt); their extracts show only the first posts.
