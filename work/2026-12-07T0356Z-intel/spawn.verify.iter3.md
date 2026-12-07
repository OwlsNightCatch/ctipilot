# Brief verify.iter3: cold-reader verification, iteration 3, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-07T0356Z-intel
- Iteration: 3, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-07T0356Z-intel/scope.iter3.yaml. Write verification.iter3.claims.yaml, verification.iter3.findings.yaml and verification.iter3.notes.yaml under work/2026-12-07T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-07T0356Z-intel iter3` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md
  - entries/2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven.md
  - entries/2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes.md
- Run record: runs/2026-12-07/2026-12-07T0356Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
- Gate result (check_run.py 2026-12-07T0356Z-intel --pre-verify at 2026-12-07T04:39:47Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 13 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 1 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 1 source date(s) match the publication date their page marks; 2 page(s) mark none; 2 not in the cache
  - summary: 67 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-07T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-07T0356Z-intel/verification.iter2*.findings.yaml and work/2026-12-07T0356Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F14 runs/2026-12-07/2026-12-07T0356Z-intel: Run-record Published paragraph (ExtendThemes sentence) still carries the pre-fix scope. Wordfence (https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) says: 'Our investigation found attacker-controlled notificatio… | applied: Run-record Published sentence now states two feeds polled by five plugins, JavaScript observed only in Kubio, all eight plugins printing notices unescaped. The registry summary and the eight relation notes had the same eight-plugins-poll f…
- 2. F3 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693: (low confidence) The Exchange Team post hedges three of the four: 'Inline images might not display correctly in the recipients OWA reading pane', 'OWACalendar.Proxy healthset might start showing unhealthy once the mitigation is in effect',… | applied: Passage re-read (post: Print Calendar does not work; inline images, health set and published calendars hedged with might). Triage line carries the hedges.
- 3. F13 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes: The disambiguation asserts what Gambit's ARTEX is. Gambit (https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents) says only 'The same threat actor, or more precisely “Ling” - its rebranded ARTEX, employed very different tech… | applied: Clause replaced with what the page carries: Gambit calls it Ling, its rebranded ARTEX, and does not say whether that ARTEX is the open-source framework; no tie to the retail operator.
- 4. F14 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes: (low confidence) Gambit's summary bullet says 'While many of today’s autonomous attacks are noisy and relatively easy to spot' and its FAQ says 'Many of today's autonomous AI attacks are relatively noisy'; the body says 'out-of-the-box age… | applied: Section sentence now says many of today's autonomous attacks are noisy.
- 5. F14 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes: (low confidence) The record summary repeats the 'most' quantifier; Gambit says 'many of today’s autonomous attacks are noisy'. Change together with the section sentence. | applied: Record summary changed to many, amended through entry_record.
- 6. F3 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven: (low confidence) Wordfence (https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) writes 'Kubio was the only plugin for which we observed the malicious notice execute. The matching notice on the legacy feed was cach… | applied: Body restored to what Wordfence observed and tested.
- 7. F7 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes: (low confidence) The new section sits on the Strix/Cairn/Hermes retail-campaign entry and, after saying Gambit does not tie the Ling actor to that operator, presents the parking operator, bus company, retailer and print-on-demand cases wit… | applied: Passage re-read (the page ties the retailer cases to a campaign only in the testimony passage, not the parking, bus and print-on-demand cases). One sentence added: the post does not say whether the victims below belong to that retail campa…
- 8. F11 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven: The Triage line carries no discriminator, only the caveat that server logs look normal; the discriminators Wordfence gives (404 on /wp-admin/x, the cache-rebuild.php request, the notification transient) are already in Detection. Either nam… | applied: Triage label dropped (no honest discriminator beyond Detection), its lookalike fact folded into Detection's web-log sentence; T1036 added to techniques for the fake plugin and the must-use plugins posing as legitimate ones.
- 9. F11 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven: (low confidence) The registry description of the entry's incident key (shown by coverage_lookup.py) says eight plugins poll the two poisoned feeds, the framing the entry itself corrected. Wordfence says the four older plugins poll extendth… | applied: Registry summary aligned with the entry (see 1).

## Notes from the main agent

- Fix-check of iteration 2's remediation. The fixes are narrowings and removals; check that no new claim crept in. The Triage line of the ExtendThemes entry was dropped and its lookalike fact folded into Detection: check that sentence against the Wordfence page, and the T1036 mapping against the fake-plugin and must-use plugin passages.
- The registry summary and relation notes of `incident:extendthemes-poisoned-notification-feeds-2026-12` were corrected to the entry's scope (five plugins poll the poisoned feeds, all eight print notices unescaped).
