# Brief verify.iter4.s4: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter4.s4.yaml. Write verification.iter4.s4.claims.yaml, verification.iter4.s4.findings.yaml and verification.iter4.s4.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter4.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter4.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md (update, fields sources, techniques, body)
  - entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md (update, fields body, classification, cves, evidence, sources, sourcing_note)
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md (update, fields actions, body, classification, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, verification)
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md (update, fields actions, body, cves, sources)
  - entries/2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do.md (update, fields body)
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md (update, fields actions, body, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, techniques, verification)
  - entries/2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code.md (update, fields actions, body, cves, sources, summary, title)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T06:16:47Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 161 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 2. F17 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: Credibility 3 ("possibly true") contradicts the corroboration the entry now shows: Trellix's own page reports exploitation of a zero-day ("remediate a zero-day vulnerability for which we had received reports of exploitation"), NCSC-NL repo… | applied: credibility set to 1, classification added to the record fields | now: (no claim row held the quoted text: check the file)
- 10. F11 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: 'this flaw' follows a clause about the LDAP flaws, so its referent is unclear. Fix: 'Debian fixes CVE-2026-125632 and CVE-2026-135113'. | applied: named both CVE ids | now: (no claim row held the quoted text: check the file)
- 14. F11 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: The fact comes from the page's later note 'Update 29.12.: STARFACE hat eine FAQ und je ein Modul zur Bereinigung von Anlagen und Backups veröffentlicht', while the sentence shows only the 22 December label. Fix: 'In a 29 December update, F… | applied: clause names the 29 December revision of Fluxpunkt's page | now: (no claim row held the quoted text: check the file)
- 15. F3 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more: ReconX never names Deadtag (0 matches in its cached extract and raw HTML). It carries only the first half: 'A forgotten tag | The web address in an old script tag ran out, and somebody registered it again | A radio station in the United St… | applied: Nextgov/FCW cited beside ReconX, worded as the same method | now: "One hiding place ReconX found, a re-registered expired script tag, is also the method of the [Deadtag campaign](2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits) ("
- 16. F8 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more: No network-side sign, so a SOC cannot tell whether a staff iPhone already reached a kit. ReconX, under 'If your company manages its employees' iPhones': 'Block the addresses under Identifiers and search your web logs for them since July.'… | applied: Detection names web logs since July for the addresses ReconX lists | now: "**Detection:** hidden off-screen frames in served pages, file-integrity monitoring of every script a page loads, own or third-party, and web logs since July for the attack addresses ReconX lists ("
- 19. F3 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: The fact comes from a later revision of the page ("Update 29.12.: STARFACE hat eine FAQ und je ein Modul zur Bereinigung von Anlagen und Backups veröffentlicht"), but the clause is labelled 2026-12-22 and names no revision. It reads as if… | applied: same edit as 14 | now: "Fluxpunkt's page, updated 29 December, says STARFACE released one module for systems and one for backups ("
- 31. F8 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits: Who is exposed is cut short. The page says the loader 'covers iOS 18.0 to 18.7 and also names files for iOS 26' and 'The flaws that the iOS 18 stealer relies on were fixed by iOS 26.3 and iOS 18.7.7'. The unchanged Exposure line still read… | applied: section names iOS 26 files and the fixed releases (iVerify re-read) | now: "One loader covers iOS 18.0 to 18.7 and also names files for iOS 26; the flaws the stealer relies on were fixed by iOS 26.3 and 18.7.7. iVerify recommends iOS 27.3.1, 18.7.13 where iOS 27 cannot run, or 16.7.16 or 15.8.8…"

## Notes from the main agent

None.
