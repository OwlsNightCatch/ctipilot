# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - borderline-drop: imperia CMS CVE-2026-110355 — needs a PHP binary on the server, niche product, no Swiss use and no exploitation reported ([RCE Security advisory](https://www.rcesecurity.com/advisories/cve-2026-110355/)). Reopen on exploitation or a Swiss public body running imperia.
  - - late coverage: CVE-2026-103052 RSA Authentication Manager — RSA's advisory is dated 2026-11-16; the CVE record followed on 2026-12-25.
  - - Single-source: the RSA Authentication Manager, MongoDB, authentik, Adminer, WordPress campaign and ZeroTier entries rest on one first-hand account each, stated in their sourcing notes; the SEPPmail entry stays single-source.
  - - borderline-drop: amendes.gouv.fr fine-payment data compromise (France, 2026-12-24) — no access route, actor or behaviour stated and no constituency link ([Le Monde, 2026-12-24](https://www.lemonde.fr/pixels/article/2026/12/24/le-ministere-de-l-interieur-vise-par-deux-piratages-dont-un-effectue-da…
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:07:29Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 19 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 64 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 71 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 22 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F8 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: The fix target leaves an unauthenticated RCE open. The entry's own cited changelog (https://wordpress.org/plugins/drag-and-drop-multiple-file-upload-contact-form-7/) lists under 1.3.9.9 'Security – Fixed unauthenticated remote code executi… | applied: action targets Contact Form 7 uploader 1.4.2+, Podlove 4.5.2+; Exposure names the 1.3.9.9 and 1.4.2 fixes
- 2. F8 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: 3.3.27 fixes CVE-2026-0740 only. Patchstack pages read this pass (not cited by the entry) list later unauthenticated flaws: arbitrary file upload <= 3.3.34, CVE-2026-92820, fixed 3.3.35 (https://patchstack.com/database/wordpress/plugin/nin… | applied: action targets 3.3.37+; Exposure cites both Patchstack pages
- 3. F8 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: A hunter following this misses the Podlove webshell. Censys's file table puts it outside upload folders, under /wp-content/cache/podlove/<2 hex>/<30 hex>/, and Ninja Forms drops also land directly in /wp-content/. The Podlove attack is not… | applied: headline, summary and Detection say anywhere under /wp-content/; date scoped to this operator; Podlove outbound fetch added
- 4. F8 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: Dropped condition: LocateAndFilter has no patch (the body cites Patchstack 'No official patch available'), so patching is not enough for one of the plugins. Say 'patch, and remove LocateAndFilter, which has no fix'. | applied: summary names LocateAndFilter has no fix
- 5. F4 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: The unpatched one is LocateAndFilter, a map plugin, not an upload plugin: WordPress.org says 'Create Maps exactly the way you want', Censys says the attack 'stores PHP code in a map preview setting', and EUVD describes a cache-file include… | applied: title and headline say WordPress plugins
- 6. F4 runs/2026-12-26/2026-12-26T0355Z-intel.md: The linked advisory is by Julien Ahrens of RCE Security GmbH ('discovered and researched by Julien Ahrens from RCE Security GmbH'), not RedTeam: the page names no RedTeam anywhere (RedTeam Pentesting is the discoverer of the Docusnap item)… | applied: link label is RCE Security advisory
- 7. F9 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce: This contradicts the entry's main analysis, silently. Wordfence (https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864) says the forged record is carried… | applied: cut the text-field sentence
- 8. F11 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: 'for which Censys lists no CVE' can be read as covering Elementor Pro and Forminator too, while Censys lists CVE-2026-32475 and CVE-2026-15748 for them. Give those two ids in parentheses, and write 'targeted' for 'used'. | applied: Elementor and Forminator CVE ids added; targeted for used
- 31. F7 2026-12-26/amendes-gouv-fr-anssi-confirms-compromise-of-french-fine: French incident with no access vector, no actor and no behavior beyond impact, and the body names no relevance ground (no clause on a shared threat, actor, TTP or global significance); it runs four sentences plus a takeaway where the rule… | applied: entry dropped: no access route, actor, behaviour or constituency link
- 32. F3 2026-12-26/amendes-gouv-fr-anssi-confirms-compromise-of-french-fine: States as fact that the compromise happened at the provider. franceinfo: 'D'apres le ministere de l'Interieur, la fuite proviendrait d'un prestataire de l'ANTAI' (conditional); the ministry in Le Monde says only where the data is hosted; t… | applied: moot, entry dropped
- 33. F3 2026-12-26/amendes-gouv-fr-anssi-confirms-compromise-of-french-fine: Le Monde's quote is bounded: 'a ce stade [et] sous reserve d'investigations toujours en cours, les elements disponibles ne permettent pas d'etablir ...'. The bound is dropped, so a preliminary finding reads as settled. Add 'at this stage,… | applied: moot, entry dropped
- 34. F11 2026-12-26/amendes-gouv-fr-anssi-confirms-compromise-of-french-fine: The evidence quote is untranslated French: give the English with '(translated from French)' and move the original to original:. The summary states a changeable status without a date: add 'as of 25 December'. | applied: moot, entry dropped

## Notes from the main agent

None.
