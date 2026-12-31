# Brief verify.iter2.s8: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-29T0355Z-intel/scope.iter2.s8.yaml. Write verification.iter2.s8.claims.yaml, verification.iter2.s8.findings.yaml and verification.iter2.s8.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter2.s8` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox.md
  - entries/2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module.md
  - entries/2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-29T0355Z-intel --diff --out work/2026-12-29T0355Z-intel/verify.iter2.s8.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md (update internal, fields cves, evidence, sources)
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T05:26:47Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 104 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 6 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 112 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 30 page(s) mark none; 2 not in the cache
  - summary: 87 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-29T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-29T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 15. F3 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox: Registry record actor:wasp. Le Matin calls it 'le groupe cybercriminel WASP' and reports a listing with a countdown ('une fiche au nom de la Ville de Lausanne, assortie d'un compte à rebours'); neither it nor swissinfo says extortion or ra… | applied: Registry actor:wasp summary now says the group listed the city and claims data it has neither named nor sampled. | now: "Cybercriminal group calling itself Wasp that listed the City of Lausanne and claims to hold city data it has neither named nor sampled (Le Matin, 2026-12-28)."
- 21. F8 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox: Whether resident data left is the open decision, and the entry never says the group claims to hold data or that no theft is confirmed. Le Matin: 'des données qu'ils affirment détenir. Aucun échantillon publié ne permet pour l'instant de co… | applied: Lausanne entry says Wasp claims to hold city data without saying what and that no theft of residents' data is confirmed. | now: "A group calling itself Wasp claims to hold city data without saying what; no theft of residents' data is confirmed ("
- 26. F13 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox: (low confidence) This presents the locker outage as an effect of the IT disruption, while the body says the city does not tie even the site outage to the attack (Le Matin: 'ne précise pas si la cyberattaque détectée est à l'origine de la p… | applied: Takeaway no longer presents the locker outage as an effect of the attack; it now says only that nothing is confirmed yet (the gate requires a takeaway or action). | now: (the sentence no longer stands)
- 89. F3 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module: The report was published on 26 December, not 28: the GitHub commit history of README.en.md shows its first commit 2026-12-26T13:27:20Z ('docs: add three-platform Claude risk-control reporting disclosure', evidence publication 13:42Z); 2026… | declined: The report page prints 2026-12-28 as its update date and 25 December as observation date and prints no publication date; the entry cites the 28 December version, so event_date stands.
- 90. F3 2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module: IT-Connect's sentence carries a limit the entry drops: 'Il n'a trouvé aucune trace de leur lecture, même si certaines requêtes du module n'ont pas pu être déchiffrées' (no trace found, although some of the module's requests could not be de… | applied: Added that some of the module's requests could not be decrypted. | now: "One live capture showed 20 readable fields plus an encrypted block of unknown content, and no reading of conversations was found, although some of the module's requests could not be decrypted."
- 91. F3 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code: The summary drops the condition: the advisory says 'View right on that page is enough, which unauthenticated users have by default'; an instance that denies guests view right is not open to unauthenticated visitors. The body keeps 'by defa… | applied: XWiki summary now opens "By default" for the unauthenticated case. | now: "By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki, and the OpenID Connect Authenticator can accept unverified tokens. Upgrade XWiki and move the authenticator to 2.26.0."
- 92. F8 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code: The entry's own cited WZ-IT page changes the upgrade decision and the entry omits it: 16.10.17 was the last officially supported 16.10 release and CVE-2026-144296, -147171, -147545 and -152807 have no 16.10 fix; three other guest code-exec… | applied: Takeaway says to move off 16.10 and names the releases fixing all 13 December advisories. | now: (no claim row held the quoted text: check the file)
- 93. F18 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code: No cited page reports exploitation, so the sign-in review is not the bounded compromise check an exploited flaw may carry: it is open-ended ('since it was deployed') and repeats the Detection line ('administrator sign-ins that no identity-… | applied: Open-ended sign-in review removed from the XWiki action. | now: "Upgrade the OpenID Connect Authenticator to 2.26.0 (2.25.3 is a partial fix and there is no workaround)."

## Notes from the main agent

- The W3C incident post (w3.org/blog/2026/security-incident-of-19-20-december-2026/) answers 403 to the container; it reads through WebFetch.
- The Citrix incident notice on community.citrix.com answers 403 from here; its full text is in the run's cached RSS feed (work/2026-12-29T0355Z-intel/quote-bodies/).
- A CVE-record page (cve.org) is not citable on an entry first published before ADR 0055; the gate refuses it.
