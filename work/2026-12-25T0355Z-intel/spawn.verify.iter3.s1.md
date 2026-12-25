# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-25T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md
  - entries/2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed.md
  - entries/2026-12-25/oberentfelden-utility-customer-data-copied-at-software.md
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-25T0355Z-intel --diff --out work/2026-12-25T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update, fields actions, body, cves, sources, sourcing_note, summary)
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py 2026-12-25T0355Z-intel --pre-verify at 2026-12-25T05:01:29Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 5 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 60 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 36 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 18 page(s) mark none; 4 not in the cache
  - summary: 71 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-25T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-25T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F11 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed: The notice reads "We have temporarily taken api.adoptium.net offline". The summary states a changeable status with neither "temporarily" nor a date, so it will read as current after the API is back. Fix: "As of 25 December, Adoptium had te… | applied: Adoptium: "As of 25 December" and "temporarily" carried
- 7. F3 2026-12-25/oberentfelden-utility-customer-data-copied-at-software: The summary drops the notice's hedge. The page says "Nach aktuellem Kenntnisstand handelt es sich insbesondere um Kunden- und Adressdaten" (as far as currently known); the body keeps it ("as far as known"), the summary states the data type… | applied: Oberentfelden: "as far as known"
- 9. F3 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: No NuPoint description on Mitel's page mentions a web server: CVE-2026-155121, -155120 and -155119 run 'within the context of the system'. 'Web server' appears only for the Client Service (146868) and AWV (155111, 155104). The iteration 1… | applied: Mitel Detection and actions[0]: NuPoint processes, not web-server processes
- 10. F13 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: 'NuPoint' does not follow from the premise: the only confirmed NuPoint flaw, CVE-2026-155117, needs 'an authenticated attacker with local access', and no page calls the NuPoint surface 'web'. As written a reader takes NuPoint flaws to be a… | applied: Mitel Exposure reworded to the confirmed flaws
- 11. F3 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: (low confidence) The label 'AI-generated. Assessed 24 Dec 2026.' is a caption under the page's Assessment card (assessment, What Changed, Recommended Action), judged from the page markup, not over the sensor telemetry or the whole page. A… | applied: Previdian labels that page's summary assessment AI-generated
- 12. F11 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: Sensors do not list a proof of concept; the grammar makes them the subject of 'list'. Write 'Previdian reports exploitation attempts seen by its sensors ... and lists an unverified public proof of concept'. | applied: record summary grammar fixed
- 17. F3 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: Introduced by the iteration 1 fix. The nonce is not leaked: it is the MessageId, which the attacker picks. The page says 'With AES-128-GMAC the attacker chooses the MessageId and so the nonce of such signatures, so the nonce reuse doesn't… | applied: SMB: attacker chooses the nonce
- 19. F3 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: (low confidence) Same point as iteration 1 finding 35, fixed in the body but not here: MSRC marks the flaw 'Publicly disclosed: Yes' and the body says it was already public (Samba, 10 December), so 'Microsoft disclosed' can read as first d… | applied: SMB summary: Microsoft published an advisory for the already public flaw

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
