# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-25T0355Z-intel/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter2.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned.md
  - entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-25T0355Z-intel --diff --out work/2026-12-25T0355Z-intel/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md (improvement internal, fields evidence, sources, sourcing_note)
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-25T0355Z-intel --pre-verify at 2026-12-25T04:52:28Z):
  - PASS quote-literal: 19 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions: https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitteilung_Cyberangriff_23122026_DE.pdf), so the verifier checks these by hand
  - PASS citation-cve: 4 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 58 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 34 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 18 page(s) mark none; 4 not in the cache
  - summary: 73 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-25T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-25T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 4. F6 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: This fire added Vaudoise's own release of 22 December (the victim statement, fetched and resolving) with role corroborating and left the blue News Keystone-SDA relay as the first, primary record. The victim statement is the primary source… | applied: Vaudoise release made primary, blue News corroborating
- 9. F11 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: sources[] and sourcing_note both render on the entry page (site/build.py appends sourcing_note to the fact rail), so "no reader-facing change" is inaccurate. The record is internal and never rendered; drop the last clause. | applied: record summary no longer claims no reader-facing change
- 33. F4 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: The cited EUVD page names no scorer ('Assigner: apple ... CVSS 3.1 base score 8.1'), and the CVE record lookup shows CNA Apple gave no score: the 8.1 is CISA-ADP's. Attribute it to the EUVD record ('ENISA's EUVD record gives it 8.1 and lis… | applied: 8.1 attributed to the EUVD record
- 34. F3 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: Apple's page says 'An attacker in a privileged network position may be able to intercept network traffic'; the hedge is dropped. Write 'Apple says an attacker in a privileged network position may be able to intercept network traffic'. | applied: "may be able to"
- 35. F3 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: MSRC says 'Publicly disclosed: Yes' (already public) and 'Released 2026-12-23'; The Hacker News, also cited, says 'The flaw has been public since December 10, when the Samba project shipped fixes'. The sentence turns that flag into a Micro… | applied: advisory publication and "already publicly disclosed" stated as Microsoft marks it
- 36. F3 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: Microsoft, the Windows advisory, says an on-path attacker 'could forge validly signed SMB requests and responses'; the headline states it flatly. Use 'could let on-path attackers forge Windows file traffic'. | applied: headline "could let"
- 37. F3 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: (low confidence) The primary (MSRC) says 'could forge'; Samba's own advisory says flatly 'This allows an attacker in a man-in-the-middle position to forge', so the flat verb has one cited support. Prefer 'could let' to match the primary. | applied: title "could let"
- 38. F3 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: The cited Samba advisory carries no port number (no '445' anywhere on the page); only MSRC names TCP 445. Drop 'on port 445' or cite MSRC for it. | applied: port 445 dropped from the Samba-cited clause
- 39. F8 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: The exploitation prerequisite is missing from every surface. Calif (https://calif.io/research/airdrop): 'the attacker needs the certificate and the validation record of an account that the victim's phone trusts'; a contact nearby can colle… | applied: prerequisite, proximity and the unfixed stranger bug added to summary and body
- 40. F8 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: The Exposure line names no version, so a reader cannot check an inventory. The cited EUVD record lists iOS/iPadOS 27.3.1 and 18.7.13, iPadOS 26.7.5 and 17.7.12, macOS 27.3.1/26.7.5/15.8.5/14.8.10, tvOS/visionOS 27.3.1, watchOS 27.3.1/26.6.… | applied: fixed versions listed in Exposure from the EUVD record
- 41. F8 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: A public proof of concept is omitted. Samba (cited): 'The problem was discussed in public during the review of patches adding AES-GMAC signing to ksmbd, with a proof of concept by Ian Bridges'; The Hacker News says the same and that the fl… | applied: proof of concept stated; status poc-public
- 42. F8 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: Samba's second path is missing. The cited Samba advisory: the server signs error responses to bad-signature SESSION_SETUP requests with the named session's key, attacker picks the MessageId, 'so the nonce reuse doesn't even need multichann… | applied: Samba signed-error-response path added
- 43. F8 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: The mitigate-now advice omits the breaking trade-off on MSRC's page: 'Clients without SMB 3.0 or later cannot connect' (legacy SMB1/2.x clients) for enforced encryption, and that removing AES-GMAC on SMB over RDMA systems bugchecks Windows… | applied: legacy-client and RDMA crash caveats added
- 44. F9 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: The cited Hacker News article says the advisory 'lists five Windows 11 releases, versions 23H2 through 26H2 ... as affected'. MSRC's table and affected-product API do list 23H2 (ARM64, x64) but with no status; known_affected starts at 24H2… | applied: 23H2 listed without status
- 45. F16 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: (low confidence) Unpatched, in the default signing algorithm of current Windows clients and servers, public proof of concept, and the reader has to decide on an interim mitigation now: this looks like the high bar, and the 'mitigate now' h… | partial: priority stays notable (on-path position, not exploited, Exploitation Less Likely); headline no longer says "mitigate now"
- 46. F11 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: Calif describes a kernel exploit taking over the phone (T1068) with no id mapped. The Lockdown Mode clause drops Calif's caveat 'But the forged identity still works', so a prompt can look like one from the user's own device. 'could so auth… | applied: T1068 added, wording and Lockdown Mode caveat fixed
- 47. F11 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: The site renders references as 'Builds on:', so readers are told the TLS finding builds on an unrelated Brotli decoder flaw (link apparently added to clear the gate's shared-product warning). Drop it unless the main agent prefers the warni… | declined: the gate's dedup check requires a shared product entity to be declared in references[]; dropping it re-raises the warning

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
