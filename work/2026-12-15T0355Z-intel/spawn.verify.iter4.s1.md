# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential.md
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md (update, fields sources, body)
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:17:38Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 4. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: The cited Microsoft page says only that the updater 'would periodically pull updates from a different domain' than the official deutz.com, and its IOC table says deutz-diagnose[.]de 'Also hosts the legitimate update service; domain-only ma… | applied: DEUTZ: the updater pulls updates from a different domain than the vendor's official site, which also hosts the legitimate update service (Microsoft's wording).
- 5. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) Microsoft's list reads 'Amazon Web Services (AWS) and Git credentials, vault tokens, and Kubernetes, Docker, and node package manager (npm) configuration', under a heading for 'credentials and related files'. The entry tur… | applied: DEUTZ: "AWS and Git credentials, vault tokens, and Kubernetes, Docker and npm configuration" (Microsoft's list).
- 6. F14 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) 'on every host found' applies credential rotation to every host that merely has the updater installed. Microsoft's guidance is 'Isolate devices with confirmed malicious execution', 'Review devices that received the payload… | applied: DEUTZ actions[0]: removal and proxy-log check on every host found, credential rotation only on any host that received the payloads.
- 7. F14 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) Microsoft's recommended-settings list carries several hardening steps (cloud-delivered protection, tamper protection, EDR in block mode, attack surface reduction rules for VBScript, App Control or AppLocker); 'the hardenin… | applied: DEUTZ hardening sentence cut (it presented one of Microsoft's several settings as the hardening step).
- 10. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) The summary makes the deputy minister the subject of the silence. The ČTK texts on forum24.cz and denik.cz report what Klučka said (union application on the external internet, account address from 2014 last active August 2… | applied: Czech summary: "the reports do not say whether a flaw or a valid account was used".
- 13. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) T1190 (Exploit Public-Facing Application) now rests only on Deník N's unconfirmed anonymous-source flaw claim, while the new section says 'The sources do not say whether the application was exploited through a flaw or reac… | declined: T1190 stays: the gate needs a non-empty mapping, the internet-facing application is the reported route and the body states that flaw-or-credential is open.

## Notes from the main agent

- Booba: the Nau.ch article (2026-12-11, Keystone-SDA) says ransomware.live listed the school on the Thursday morning and gave the Wednesday as the attack day ("Die Schule sei am Mittwoch Ziel eines Hackerangriffs geworden"); the entry states "the Wednesday before Nau.ch's article of 2026-12-11".
- DEUTZ: Microsoft's page says the updater "would periodically pull updates from a different domain" than the official deutz.com, and its IOC table says that domain "also hosts the legitimate update service". The hardening sentence was removed.
- Hostile Harbor: T1098.005 is Huntress's own mapping for the authenticator enrolment.
- verify_in_this_iteration: the DEUTZ actions[0] wording now scopes credential rotation to hosts that received the payloads.
