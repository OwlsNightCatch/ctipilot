# Brief verify.iter2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-06T0355Z-intel/scope.iter2.yaml. Write verification.iter2.claims.yaml, verification.iter2.findings.yaml and verification.iter2.notes.yaml under work/2026-12-06T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-06T0355Z-intel iter2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T0355Z-intel --diff --out work/2026-12-06T0355Z-intel/verify.iter2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix.md (update, fields body, evidence, sources, sourcing_note, summary)
  - entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md (update, fields body, classification, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-06/2026-12-06T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-06T0355Z-intel --pre-verify at 2026-12-06T04:30:10Z):
  - PASS quote-literal: 1 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: no cited clause names a CVE id
  - PASS citation-tokens: 15 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 3 source date(s) match the publication date their page marks; 1 page(s) mark none
  - summary: 64 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-06T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-06T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-06T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix: The summary has GL.iNet itself calling them "the root reverse shells". The cited GL.iNet page (https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04) says only "outbound investigation connectio… | applied: Summary now says "reverse-shell and other connections" (GL.iNet's wording on its 2026-12-04 page, no "root").
- 2. F3 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix: The updates[] record summary repeats the same overreach as the entry summary: the GL.iNet timeline page says "outbound investigation connections, including reverse-shell connections" and does not say root. Fix the record summary to match t… | applied: Record summary reworded the same way and amended.
- 3. F3 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix: The clause terminates on the BleepingComputer citation, but the BleepingComputer page carries only "RemoteToHome Consulting claims GL.iNet exploited the same AstroWarp/SD-WAN command injection vulnerability the threat actors used" and prin… | applied: Section now says BleepingComputer reports RemoteToHome's claim (BleepingComputer cited), and the review date sits in the sentence cited to the RemoteToHome page.
- 4. F9 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix: Main-analysis paragraph 2 still presents the root reverse shell on those units as a consequence of the attack. The RemoteToHome page's own finding row dates those shells "starting between 20:06 and 21:40 UTC on 20 November" and then adds "… | applied: Confirmed on the RemoteToHome page: its finding row times the GL-AXT1800 and GL-MT6000 shells between 20:06 and 21:40 UTC on 20 November and a 4 December note says GL.iNet now calls them its own. The clause stating that those units opened…
- 5. F4 runs/2026-12-06/2026-12-06T0355Z-intel: In the run record frontmatter (lines 469 to 473) the sources_changed item for censys-advisories carries two change keys and the second belongs to a different, unnamed source (the unreadable revision-watch page is the Acronis advisory SEC-1… | applied: The orphaned second change key of the censys-advisories row in the run record was removed.
- 6. F11 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix: "that message field" has no antecedent in the new section (the section never names a field). The RemoteToHome page means "the address field of a GoodCloud virtual_ip_info message". Name it ("the address field of the GoodCloud virtual_ip_in… | applied: The section names the address field of a GoodCloud virtual_ip_info message, as the RemoteToHome page does.
- 7. F7 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: (low confidence) The entry is routine and, per the incident floor (no vector, no actor, no behaviour beyond impact: routine and two sentences at most), already carries a 3-sentence first paragraph, a 3-sentence Exposure line and a 2-senten… | applied: (low confidence) Confirmed the DPO Partage point is already in the Exposure line: the second section paragraph was removed.
- 8. F11 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: "The entry" here means Infomaniak's status entry, but in a published CTI entry it reads as a reference to this document. Write "Infomaniak's status entry names no ...". | applied: Section now reads "Infomaniak's status entry names no ...".

## Notes from the main agent

- verify_in_this_iteration: delta 4. The GL.iNet main analysis lost the clause saying RemoteToHome's lab units opened a root reverse shell (the shells it recovered started inside GL.iNet's own-activity window) and its Detection line now points to the Triage line; confirm no paragraph still frames the 2026-11-20 and 2026-11-21 shells as attacker activity without that caveat, and that the Triage line, summary and section agree on what GL.iNet says versus what RemoteToHome says.
