# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
  - entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, entities, sources, body)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields affected_products, sources, body, entities)
  - entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md (update, fields actions, body, headline, sourcing_note, summary)
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md (update internal, fields cves)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:47:45Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 146 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 123 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 21 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Huntress (https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) says 'HTTP status codes don't reliably tell whether an exploit worked' and 'a 404 or 400 on a crafted path does not by itself show that a server is patched'. The ent… | applied: NemesIIS Detection: "do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched" (Huntress passage re-read); the CVSS 3.1 parenthetical and the reverse-shell clause were c…
- 2. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) GreyNoise is not among the entry's sources and appears on no cited page except CERT-EU, which relays it: 'Searchlight Cyber ... has since reported that a proof-of-concept exploit was published by VulnCheck and that GreyNoi… | applied: NemesIIS sourcing_note: GreyNoise dropped from the list of exploitation sources (it appears only in CERT-EU's relay of Searchlight Cyber).
- 3. F9 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) Neuchatel's release says 'en appliquant le correctif publie le 9 decembre 2026' while the body states Microsoft fixed the flaw on 2026-12-08 (MSRC 'Released 2026-12-08', revised 2026-12-09 only to remove table rows). The e… | applied: NemesIIS Neuchatel clause: "a patch it dates 2026-12-09, a day after Microsoft's release; its release names no CVE" (page re-read: "le correctif publie le 9 decembre 2026", names Microsoft servers, no CVE).
- 4. F11 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: (low confidence) Advisory, frontmatter hygiene: the update adds Schneider Electric Modicon M241, M251, M262, M660, PacDrive 3 LMC and VIVAVIS ACOS 750 to affected_products, and entities/registry.yaml now holds product:vivavis-acos-750 (fir… | applied: CODESYS entities[] now lists the six product keys the update registered (Schneider Modicon M241, M251, M262, M660, PacDrive 3 LMC, VIVAVIS ACOS 750); the fire's record amended with entities.
- 5. F11 runs/2026-12-10/2026-12-10T0355Z-intel: Advisory: work/2026-12-10T0355Z-intel/kev-window.txt (refreshed 05:35) and `python3 tools/kev_window_diff.py --since 2026-12-07` both print 'KEV additions since 2026-12-07: 7 (2 not covered by the store)'. The generated facts line says 1 b… | applied: Run record KEV paragraph states that the generated facts line counts only the NOT COVERED row and CVE-2026-144435 is MENTION-ONLY.
- 6. F7 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: (low confidence) The entry stays priority routine, an incident naming no access vector and no actor, but this update grew its main analysis from 129 to 210 words before the labelled lines, above the two-sentences-plus-relevance floor of ab… | declined: Infomaniak: the entry has T1530 mapped, the routine floor of about 120 words applies to routine incidents with an empty techniques[], and this update's facts (encryption key reached, data treated as exposed, rotation action for customers)…

## Notes from the main agent

- Iteration 3 fixes (14 findings, 13 applied, #6 Infomaniak priority declined): NemesIIS Detection wording now Huntress's ("do not reliably show ... does not by itself show a server is patched"), GreyNoise dropped from the sourcing_note, Neuchatel clause dates its patch 2026-12-09, a day after Microsoft's release; the CVSS parenthetical and the reverse-shell clause were cut to hold the 550-word bound.
- FortiManager: summary, headline and immediate_action restored to the vendor's "may allow" modality; clusterd grammar fixed. F5: NCSC-NL's CVSS 3.1 9.8 and the EUVD copy of F5's CNA record's CVSS 4.0 9.3 are stated separately. Nestle summary dates the statement as reported on 2026-12-08. HashiCorp Exposure narrowed to the credentials, releases and distribution processes still under assessment (signing-key check is complete). ARTEX uses SpyCloud's own Moscow 04:00 to 13:00 wording. CODESYS entities[] now links the six product keys the update registered (record amended with entities). Run record KEV paragraph explains the facts-line count.
- Infomaniak stays routine: T1530 is mapped, so the routine-incident prose floor does not bind, and this update's new facts are the reader-facing delta.
- verify_in_this_iteration: the NemesIIS second and fourth paragraphs, the F5 first paragraph and the FortiManager summary, headline and immediate_action carry the largest text changes.
