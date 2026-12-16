**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:21:08Z · ended_at=2026-12-16T05:25:04Z · duration_seconds=236

## Verification report: 2026-12-16T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- 5 (ReversingLabs header tail): confirmed fixed. The entry now reads 'no Accept, Accept-Language, Accept-Encoding or Cookie headers', which is the page's own sentence.
- 12 (record summary attribution): confirmed fixed. Censys carries the 404 point (page: 'A 404 does not mean a server is patched'), ReversingLabs the request markers; the ReversingLabs page has no 404 claim.
- 13 (Hacker News partial lists): confirmed fixed. The page prints 'among others' and 'and more' after each country list and has no Switzerland mention; the worm gets no infection count on the page.
- 58 (SA-035 vs SA-036 citations): confirmed fixed. SA-035 carries the combination statement, SA-036 the backend-user condition.
- 59 (Exposure StaticFileCache citation): confirmed fixed. EXT-SA-2026-054 is cited beside SA-035; the setting name enableGeneratorPhp is still not in the entry (finding 1).
- 60 (summary bound): partly fixed. The summary now carries the PHP file generator bound; the sendCacheControlHeaderRedirectAfterCacheTimeout condition on the unauthenticated path is still absent from the summary (low-confidence finding 2).
- 61 (sourcing note range): confirmed fixed. SA-2026-037, 038, 039, 041, 042, 043 and 044 resolve on news.typo3.com, 040 is cited, 045 returns 404; severities of the unread ones are Low or Medium or High (037), none Critical.
- 62 (database, SMTP, encryption-key values): confirmed fixed. The phrase is gone; 'secrets held in them' is generic and attached to SA-035 (advisory finding 4).
- 67 (post-update flush): confirmed fixed. Takeaway and Detection carry the flush and typo3temp/assets/tx_staticfilecache/, matching EXT-SA-2026-054.
- 70 (entities): confirmed fixed. product:typo3-staticfilecache resolves in the registry and is listed.

### F3 Citation does not support the claim

#2 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 44bb2f0acc · "(low confidence) The StaticFileCache extension flaw CVE-2026-149917 (Critical) lets an unauthenticated attacker inject PHP on installations with the PHP file generator enabled"
  (low confidence) The advisory makes the unauthenticated path conditional on a second setting: 'If the setting `sendCacheControlHeaderRedirectAfterCacheTimeout` is enabled, which is the default since version 15.2.0, unauthenticated attackers can inject PHP code into a cache file through a crafted request URI.' The summary keeps the PHP-file-generator bound but drops this one, so on affected 13.0.0 to 15.1.x installations (setting not the default) 'unauthenticated' overstates. The body carries the condition; the summary could say 'with the PHP file generator and sendCacheControlHeaderRedirectAfterCacheTimeout enabled (the default since 15.2.0)'.
  class: modality

#3 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim f988dc6579 · "(low confidence) ReversingLabs analysed a Chinese-language proof-of-concept repository first seen on 2026-12-09"
  (low confidence) The ReversingLabs page dates the sighting to its own dataset: 'First seen in the RL file repository on December 9, 2026, CVE-2026-142748-main.zip is a clone of a GitHub repository containing a Chinese-language proof-of-concept'. The entry drops 'in the RL file repository', so it reads as the repository's first public appearance on 2026-12-09, which the page does not say (the repository is a clone of a GitHub repo; SOCRadar via The Hacker News dates the first public PoC to December 9 separately). Reword to 'first seen in ReversingLabs's file repository on 2026-12-09'.
  class: date

### F8 Needs more research

#1 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · "sites running StaticFileCache with its PHP file generator enabled"
  The Exposure line gives a defender no way to check the condition. TYPO3-EXT-SA-2026-054 names the setting: 'Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected.' The entry says only 'PHP file generator enabled' and never names `enableGeneratorPhp` (it names sendCacheControlHeaderRedirectAfterCacheTimeout in the body but not this one). Add the setting name to the Exposure line, cited to EXT-SA-2026-054.
  class: uncited

### F11 Editorial / less-is-more flags

#4 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · "until then, treat environment variables and the site configuration of an exposed Form Framework site, and any secrets held in them, as disclosed"
  'until then' (the update) reads as if the disclosure assumption ends once the update is applied, but the update cannot un-disclose values an unauthenticated visitor may already have read (SA-035: 'disclosed server parameters (including environment variables) and the site configuration'). The sentence should say to rotate those secrets on exposed sites after updating, or drop 'until then'. Advisory: the page does not itself say to treat them as disclosed, so the clause is the entry's inference attached to the SA-035 citation.

#5 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "Trend Micro confirms a partner-portal data leak from one server compromised through the flaw."
  The record summary ties the leak to the flaw, but the section never says so: it reports only that 'one of its IIS servers leaked partner-portal data'. The notice does make the link (the Japanese notice opens: NemesIIS を悪用した攻撃の影響を受け、お客さまの情報の一部が漏洩), and that link is the reason the paragraph belongs in this entry. Add one clause to the section saying Trend Micro attributes the leak to the NemesIIS attacks, so the record summary and section agree.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 4)

Coverage: no missed angle found
Claims: 33 in scope, 33 with a verdict row (F3 2, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: uncited
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  url_or_quote: "sites running StaticFileCache with its PHP file generator enabled"
  summary: "The Exposure line gives a defender no way to check the condition. TYPO3-EXT-SA-2026-054 names the setting: 'Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected.' The entry says only 'PHP file generator enabled' and never names `enableGeneratorPhp` (it names sendCacheControlHeaderRedirectAfterCacheTimeout in the body but not this one). Add the setting name to the Exposure line, cited to EXT-SA-2026-054."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  claim_id: "44bb2f0acc"
  url_or_quote: "(low confidence) The StaticFileCache extension flaw CVE-2026-149917 (Critical) lets an unauthenticated attacker inject PHP on installations with the PHP file generator enabled"
  summary: "(low confidence) The advisory makes the unauthenticated path conditional on a second setting: 'If the setting `sendCacheControlHeaderRedirectAfterCacheTimeout` is enabled, which is the default since version 15.2.0, unauthenticated attackers can inject PHP code into a cache file through a crafted request URI.' The summary keeps the PHP-file-generator bound but drops this one, so on affected 13.0.0 to 15.1.x installations (setting not the default) 'unauthenticated' overstates. The body carries the condition; the summary could say 'with the PHP file generator and sendCacheControlHeaderRedirectAfterCacheTimeout enabled (the default since 15.2.0)'."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "f988dc6579"
  url_or_quote: "(low confidence) ReversingLabs analysed a Chinese-language proof-of-concept repository first seen on 2026-12-09"
  summary: "(low confidence) The ReversingLabs page dates the sighting to its own dataset: 'First seen in the RL file repository on December 9, 2026, CVE-2026-142748-main.zip is a clone of a GitHub repository containing a Chinese-language proof-of-concept'. The entry drops 'in the RL file repository', so it reads as the repository's first public appearance on 2026-12-09, which the page does not say (the repository is a clone of a GitHub repo; SOCRadar via The Hacker News dates the first public PoC to December 9 separately). Reword to 'first seen in ReversingLabs's file repository on 2026-12-09'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  url_or_quote: "until then, treat environment variables and the site configuration of an exposed Form Framework site, and any secrets held in them, as disclosed"
  summary: "'until then' (the update) reads as if the disclosure assumption ends once the update is applied, but the update cannot un-disclose values an unauthenticated visitor may already have read (SA-035: 'disclosed server parameters (including environment variables) and the site configuration'). The sentence should say to rotate those secrets on exposed sites after updating, or drop 'until then'. Advisory: the page does not itself say to treat them as disclosed, so the clause is the entry's inference attached to the SA-035 citation."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "Trend Micro confirms a partner-portal data leak from one server compromised through the flaw."
  summary: "The record summary ties the leak to the flaw, but the section never says so: it reports only that 'one of its IIS servers leaked partner-portal data'. The notice does make the link (the Japanese notice opens: NemesIIS を悪用した攻撃の影響を受け、お客さまの情報の一部が漏洩), and that link is the reason the paragraph belongs in this entry. Add one clause to the section saying Trend Micro attributes the leak to the NemesIIS attacks, so the record summary and section agree."
```

## Retro

The scope file was complete and its passages pointed at the right pages; the cost was reading four advisories whole to settle conditions the passages cut short.
A per-claim hint for derived absence claims such as 'No source reports exploitation' (which pages to grep, and a note that the CNA record's ADP SSVC reads none) would save a call.
none
