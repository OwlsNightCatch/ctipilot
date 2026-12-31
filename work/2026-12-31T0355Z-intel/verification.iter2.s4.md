**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:42:58Z · ended_at=2026-12-31T05:48:04Z · duration_seconds=306

## Verification report: 2026-12-31T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 58 (W3C tags): fixed, tags carry actively-exploited and cisa-kev; the CAREL entry has the same cisa-kev tag gap (advisory).
- 77 (Ansible 'site offline' sentence): fixed, Lava 29 December carries 'said credentials had been rotated and all Galaxy sessions invalidated' and the forum carries the 30 December restart.
- 78 (cache release condition): fixed, matches StepSecurity 'Do not purge or re-sync them yet'.
- 79 (re-download advice): restored with a StepSecurity citation; it now reads undated beside the restart (advisory).
- 80, 81, 82, 83 (withholding clause, title, 'all tokens', record summary): fixed; title is in the record's fields and the summary includes the 31 and 62 tokens.
- 88, 89 (attempts, municipalities): fixed, both match the pages.
- 90 (staff-name e-mail sign): applied, but the fix added 'often', which the page contradicts ('Soms') (F14).
- 91 (switzerland tag): fixed, regions [europe].
- 92 (NemesIIS reference): declined with the gate's dedup reason; accepted.
- 93 (sourcing note): fixed. 95 (on current knowledge): fixed.
- 94 (Mobiliar T1190): Netzwoche sentence added, but it widens 'digital customer services' to all customer services (F3).
- 126 (action), 128 (DNS rebinding), 129 (detection), 130 (tense): fixed, checked on StepSecurity and Pluto.
- 127 (exposure and compromise check): added, but the takeaway drops StepSecurity's 'If you find signs of access' on rotation (F3).

### F3 Citation does not support the claim

#2 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · claim 81170e5171 · "treat a machine as compromised where a server ran with `--port` and no host on a reachable network, and from another machine rotate the SSH keys, cloud credentials and tokens its user could read"
  The only cited page (StepSecurity) conditions the rotation: 'If you find signs of access, rotate the SSH keys, cloud credentials and tokens that the user could read, from a different machine.' The entry drops the condition. Pluto carries the unconditional version ('If a server was ever reachable, investigate ... then rotate'), so either add the Pluto citation to this sentence or restore 'if you find signs of access'.
  class: modality

#3 · 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers · claim e73c7648cd · "Mobiliar said its customer services would stay restricted until the security gap is closed"
  Netzwoche limits the restriction to digital services ('den Zugang zu seinen digitalen Kundendiensten vorsorglich eingeschränkt ... Die Einschränkung gelte, bis die Sicherheitslücke vollständig geschlossen sei') and says phone, e-mail and agencies stay available. 'its customer services' reads as all of them. Added by the iteration 1 fix (item 94). Write 'its digital customer services'.
  class: scope

#4 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · claim 8813a39cf8 · "ByteDance's UI-TARS MCP servers listened on all interfaces without authentication (CVE-2026-81735)"
  The summary drops the condition that decides exposure: Pluto says 'In HTTP mode, the MCP servers that ship with UI-TARS-desktop listen on every network interface', and over stdio nothing listens. Headline and body keep it. Write 'In HTTP mode, ByteDance's UI-TARS MCP servers listened on all interfaces ...'.
  class: scope

### F8 Needs more research

#5 · 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch · "**Detection:** registration and onboarding endpoint logs for bursts per IP address or device"
  The cited NCSC-NL page also reports 'password spraying en andere vormen van brute-force aanvallen waargenomen' (password spraying and other brute-force attacks observed), confirmed on a fresh raw read; the cached extract dropped the glossary-linked terms, so the composer saw a broken sentence. This changes detection: login logs need checking, not only onboarding. Add 'and login logs for password spraying and brute force' to the Detection line (it can replace 'and sees no sign that particular systems are targeted' in the body) and map T1110.003.
  class: exploitation

### F11 Editorial / less-is-more flags

#6 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "Do not re-download from Galaxy until Red Hat publishes which versions, if any, were affected"
  Advice written on 28 December, before the 30 December restart and the Community's finding of no tampering, stands undated as current. Date it in the prose ('StepSecurity advised on 28 December, before the restart, not to re-download until ...').
  class: date

#7 · 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable · "tags: [vulnerabilities, ot-ics, actively-exploited, auth-bypass, pre-auth, patch-available]"
  cves[] now carries cisa-kev but the tags do not, the same gap iteration 1 item 58 closed on the W3C entry. Add cisa-kev to tags and 'tags' to the internal record's fields.

### F14 Quantifier without source

#1 · 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch · claim e219011073 · "sign-up addresses built from staff names, often followed by a digit"
  NCSC-NL says the reverse of 'often' and gives the digit only as an example: 'Soms worden e-mailadressen met daarin namen van medewerkers met vakspecifieke kennis gebruikt (bijv. naam met een cijfer erachter)' (sometimes; e.g. a name with a digit after it). Introduced by the iteration 1 fix (item 90). Write 'and sometimes sign-up addresses built from specialist staff names (for example a name with a digit added)'.
  class: modality

### Verdict

NEEDS_FIXES (truth: 4, editorial: 1, advisory: 2)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 62 in scope, 62 with a verdict row (F14 1, F3 3, ok 58)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: modality
  entry: 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch
  claim_id: e219011073
  url_or_quote: sign-up addresses built from staff names, often followed by a digit
  summary: 'NCSC-NL says the reverse of ''often'' and gives the digit only as an example: ''Soms worden e-mailadressen met daarin namen van medewerkers met vakspecifieke kennis gebruikt (bijv. naam met een cijfer erachter)'' (sometimes; e.g. a name with a digit after it). Introduced by the iteration 1 fix (item 90). Write ''and sometimes sign-up addresses built from specialist staff names (for example a name with a digit added)''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  claim_id: 81170e5171
  url_or_quote: treat a machine as compromised where a server ran with `--port` and no host on a reachable network, and from another machine rotate the SSH keys, cloud credentials and tokens its user could read
  summary: 'The only cited page (StepSecurity) conditions the rotation: ''If you find signs of access, rotate the SSH keys, cloud credentials and tokens that the user could read, from a different machine.'' The entry drops the condition. Pluto carries the unconditional version (''If a server was ever reachable, investigate ... then rotate''), so either add the Pluto citation to this sentence or restore ''if you find signs of access''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers
  claim_id: e73c7648cd
  url_or_quote: Mobiliar said its customer services would stay restricted until the security gap is closed
  summary: Netzwoche limits the restriction to digital services ('den Zugang zu seinen digitalen Kundendiensten vorsorglich eingeschränkt ... Die Einschränkung gelte, bis die Sicherheitslücke vollständig geschlossen sei') and says phone, e-mail and agencies stay available. 'its customer services' reads as all of them. Added by the iteration 1 fix (item 94). Write 'its digital customer services'.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  claim_id: 8813a39cf8
  url_or_quote: ByteDance's UI-TARS MCP servers listened on all interfaces without authentication (CVE-2026-81735)
  summary: 'The summary drops the condition that decides exposure: Pluto says ''In HTTP mode, the MCP servers that ship with UI-TARS-desktop listen on every network interface'', and over stdio nothing listens. Headline and body keep it. Write ''In HTTP mode, ByteDance''s UI-TARS MCP servers listened on all interfaces ...''.'
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch
  url_or_quote: '**Detection:** registration and onboarding endpoint logs for bursts per IP address or device'
  summary: 'The cited NCSC-NL page also reports ''password spraying en andere vormen van brute-force aanvallen waargenomen'' (password spraying and other brute-force attacks observed), confirmed on a fresh raw read; the cached extract dropped the glossary-linked terms, so the composer saw a broken sentence. This changes detection: login logs need checking, not only onboarding. Add ''and login logs for password spraying and brute force'' to the Detection line (it can replace ''and sees no sign that particular systems are targeted'' in the body) and map T1110.003.'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: Do not re-download from Galaxy until Red Hat publishes which versions, if any, were affected
  summary: Advice written on 28 December, before the 30 December restart and the Community's finding of no tampering, stands undated as current. Date it in the prose ('StepSecurity advised on 28 December, before the restart, not to re-download until ...').
- code: F11
  category: editorial-advisory
  entry: 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable
  url_or_quote: 'tags: [vulnerabilities, ot-ics, actively-exploited, auth-bypass, pre-auth, patch-available]'
  summary: cves[] now carries cisa-kev but the tags do not, the same gap iteration 1 item 58 closed on the W3C entry. Add cisa-kev to tags and 'tags' to the internal record's fields.
```

## Retro

The cached ncsc.nl extract dropped glossary-linked terms ('password spraying', 'brute-force'), leaving a broken sentence that only the raw html.txt showed.
Change that would help: have extract keep the text of inline glossary buttons on ncsc.nl.
