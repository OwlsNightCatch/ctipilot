# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-29T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module.md
  - entries/2026-12-29/datasport-attackers-copied-online-registrations-and-the-myds.md
  - entries/2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed.md
  - entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-29T0355Z-intel --diff --out work/2026-12-29T0355Z-intel/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md (update, fields actions, body, evidence, sources, techniques)
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md (update, fields actions, body, cves, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, techniques, title)
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T05:46:46Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 107 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 6 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 112 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 30 page(s) mark none; 2 not in the cache
  - summary: 88 pass · 1 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-29T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-29T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 3. F8 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: Dropped vendor condition that changes how a mixed estate upgrades. The bulletin (https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, Steps to upgrade) says 'Upgrade the Application Server and all Site Servers to… | applied: PaperCut actions[0] adds upgrading Application Server and Site Servers together on one release branch (bulletin, steps to upgrade). | now: (no claim row held the quoted text: check the file)
- 4. F11 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: 'Otherwise' also scopes the internet block to servers that are not suspected, so the text gives no containment for a suspected one. The bulletin says 'Keep inbound internet access blocked until you’ve upgraded' for every public-facing serv… | applied: immediate_action puts the internet block first, so it covers suspected servers too. | now: (no claim row held the quoted text: check the file)
- 5. F11 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: The parenthesis reads as the bulletin's full list but leaves out changed settings and administrator rights, which the Detection bullet and the bulletin carry ('Scan actions, Site Servers or settings your team didn’t add or change', 'unexpe… | applied: actions[2] adds changed administrator rights and changed settings to the bulletin signs. | now: (no claim row held the quoted text: check the file)
- 19. F11 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed: Both cited notices are the commune's ('Am 23. Dezember 2026 hat die Gemeinde über den Cyberangriff ... informiert'), as the sourcing note says, but the summary has the utility saying it and the registry record attributes '(EW Berikon, Dece… | applied: Berikon summary attributes to the commune; registry record cites Gemeinde Berikon. | now: "The commune of Berikon (Aargau) says a targeted attack on an external IT service provider of its electricity utility took customer and contact data. Power supply was never at risk."
- 24. F8 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: The record summary of 2026-12-29T04:46:00Z does not state what its section states: the section also corrects the exploitation start ("ENISA's record now dates exploitation from 2026-12-05, four days before F5's fix, where it earlier read 2… | applied: F5 record summary now carries ENISA's corrected exploitation date. | now: "Lupovis reports that on 27 December one unauthenticated request to one of its BIG-IP APM sensors created an administrator account, and a second, signed in as it, opened a reverse shell; files it obtained from one operat…" | CHECK: this claim is unchanged since the finding
- 25. F3 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: (low confidence) The sentence sits after the Lupovis citation, so the ENISA EUVD citation that follows covers it, and that page says nothing on mitigations. The support is on the Lupovis page ("A virtual patch you did not deploy means some… | applied: The unwanted-mitigation sentence moved inside the Lupovis citation. | now: "A mitigation you did not deploy therefore means compromise ("
- 27. F11 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: The new evidence quote is a cut-off fragment (end of one sentence and two words of the next), meaningless on its own. Replace it with a whole clause of the Lupovis page, for example "a single HTTP request to one of our F5 BIG-IP APM sensor… | applied: F5 evidence quote replaced with the whole sentence from the Lupovis page. | now: (no claim row held the quoted text: check the file)
- 28. F11 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: The record revised its date without moving its "updated Dec 16, 2026" stamp, so name the day it was read: "as read on 29 December" instead of "now". | applied: F5 section dates the ENISA reading to 29 December. | now: "ENISA's record, as read on 29 December, dates exploitation from 2026-12-05, four days before F5's fix, where it earlier read 2024-12-05 ("
- 33. F18 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: immediate_action gives the interim workaround without the command that applies it. The release says "Set `SKIP_SOGO=y` in `mailcow.conf` and run `docker compose up -d`", and actions[1] already carries it after iteration 1's fix, which did… | applied: SOGo immediate_action adds docker compose up -d. | now: "Update mailcow to 2026-12b: mailcow reports exploitation of a SOGo flaw that gives access to every mailbox. Update to 2026-12b now, or set SKIP_SOGO=y and run docker compose up -d until you can."

## Notes from the main agent

- The W3C incident post (w3.org/blog/2026/security-incident-of-19-20-december-2026/) answers 403 to the container; it reads through WebFetch.
- The Citrix incident notice on community.citrix.com answers 403 from here; its full text is in the run's cached RSS feed (work/2026-12-29T0355Z-intel/quote-bodies/).
- A CVE-record page (cve.org) is not citable on an entry first published before ADR 0055; the gate refuses it.
