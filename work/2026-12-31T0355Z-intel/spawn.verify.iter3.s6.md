# Brief verify.iter3.s6: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter3.s6.yaml. Write verification.iter3.s6.claims.yaml, verification.iter3.s6.findings.yaml and verification.iter3.s6.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter3.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers.md
  - entries/2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter3.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md (update, fields sources, techniques, body)
  - entries/2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module.md (update, fields body, classification, headline, sources, sourcing_note, summary, title, verification)
  - entries/2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements.md (update, fields actions, body, sources)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T05:59:33Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 160 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 30. F11 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits: Garbled: after 'reports that', the P7 stealer is the grammatical subject of 'saw' and 'names'. Fix: '... hides its server list in logo images. The firm saw thousands of infected iPhones in late December and names fixed iOS releases and buc… | applied: section and record summary reworded | now: "…that the DarkSword-derived P7 stealer hides its server list in logo images. The firm saw thousands of infected iPhones in late December and names fixed iOS releases and bucket hostnames to search DNS and proxy logs for."
- 34. F3 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers: Netzwoche limits the restriction to digital services ('den Zugang zu seinen digitalen Kundendiensten vorsorglich eingeschränkt ... Die Einschränkung gelte, bis die Sicherheitslücke vollständig geschlossen sei') and says phone, e-mail and a… | applied: digital customer services | now: "When it blocked its customer portal and app, Mobiliar said its digital customer services would stay restricted until the security gap is closed ("
- 39. F8 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first: Misses the most urgent case on the cited BSI page: "Ein Fall mit dringlichem Handlungsbedarf ist Google Trust Services. Die Zertifizierungsstelle plant, ihre P-256-Zwischenzertifikate innerhalb von 90 Tagen nach der Ankündigung vom 3. Deze… | applied: takeaway and action name the Google Trust Services P-256 revocation, cited to BSI | now: "replace other affected certificates before 23 February 2027, migrate DSA and IKE groups 22 to 24 immediately and start moving off P-256 and Ed25519 now."
- 40. F3 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first: Announced plans are stated as fixed. Chrome: "As of March 15, 2027, Chrome intends to stop trusting" (https://blog.google/security/keeping-https-connections-safe-in-chrome/). Microsoft: "The planned removal implementation timeline is as fo… | applied: plans and intends wording in summary, headline and Exposure | now: "Chrome intends to stop trusting publicly rooted chains with a P-256 CA key from 15 March 2027; locally trusted private PKIs are not blocked ("
- 41. F5 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first: No cited page says this, and the sentence follows the paragraph's last citation. The pages say less or something else (BSI: "Eine akute Gefährdung ergibt sich aus den Veröffentlichungen nach derzeitiger Einschätzung nicht", already stated… | applied: deleted No attack is reported | now: (the sentence no longer stands)
- 56. F5 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module: The section sentence follows the last citation, and no cited sentence anywhere in the entry says managed or Linux installs do not auto-update, so the takeaway has nothing to restate. The Anthropic article carries it ("Claude Desktop will a… | applied: sentence moved before the Anthropic citation | now: (no claim row held the quoted text: check the file)
- 58. F8 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module: Decision facts missing from the same article: the mobile apps did collect data ("no longer collecting data. We're also deleting the associated data collected"); "This test never ran on third-party Claude nor Claude for Government"; and wha… | applied: mobile collected data, exclusions and collected classes named | now: (no claim row held the quoted text: check the file)

## Notes from the main agent

None.
