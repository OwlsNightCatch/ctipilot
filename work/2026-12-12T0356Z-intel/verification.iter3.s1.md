**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:14:55Z · ended_at=2026-12-12T05:21:51Z · duration_seconds=416

## Verification report: 2026-12-12T0356Z-intel (iter3.s1, role post-fix)

### Deltas

- 7 (run record, 'only interim measure' clause): confirmed fixed. The run record now says the clause is superseded by Microsoft's 2026-12-11 post, and the IIS entry (2026-12-11/cve-2026-105519...) names restricting access and Azure WAF rules as interim measures.
- 13 (Hudson Rock qualifiers): confirmed fixed. The section says 'the second-server material it reviewed does not independently establish ARTEX attribution, a particular AI model or autonomous operation', matching the page.
- 18 (immediate_action 'within a day of' the fix): confirmed fixed. Consistent with Huntress's 2026-12-08 first-exploitation date and its 2026-12-09 background date; record fields list immediate_action.
- 20 (Czech Exposure emergency-service dependency): confirmed fixed. The clause is gone from Exposure; the Defender takeaway keeps only a mapping recommendation.
- 21 (POZARY.cz attribution): confirmed fixed. Body reads 'POZARY.cz reports that the fire service's operational control systems and the 112 and 150 lines stayed up', matching the page.

### F4 Unsupported / hallucinated facts

#1 · runs/2026-12-12/2026-12-12T0356Z-intel · "Huntress dates the first ARTEX exploitation it saw 2026-12-08 in one paragraph and 2026-12-09 in another"
  Huntress (https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) never says it saw ARTEX exploitation: Update #7 says 'since the first exploitation we observed on December 8' and Background says 'On December 9, Huntress observed exploitation of NemesIIS'; ARTEX appears there only as Microsoft's observation relayed in 'Microsoft's analysis'. Write 'the first NemesIIS exploitation it saw' in the contradictions note.
  class: attribution

#2 · runs/2026-12-12/2026-12-12T0356Z-intel · "hub posts 13354 (NetScaler), 13358 and 13359 (Apache httpd), 13353 and 13320 (Neuchatel), 13336 (PaperCut)"
  `ncsc-csh post 13353` is '[Advisory] Microsoft IIS: New Access Bypass Leading to RCE, Actively Exploited (CVE-2026-105519)' and `post 13320` is '[Advisory] Microsoft IIS & .NET Framework: Unauthenticated RCE via Code Injection (CVE-2026-142748)'; neither mentions Neuchatel. Label them as the two IIS advisories.
  class: scope

#3 · runs/2026-12-12/2026-12-12T0356Z-intel · "the ne.ch communique for the Neuchâtel shutdown was not reachable (the 2026-12-10 and 2026-12-11 La Télé headlines did not resolve to URLs)"
  (low confidence) The NemesIIS entry cites the ne.ch communique of 2026-12-09 (https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives) and the run cache holds its body (printed 'Publié le 09 décembre 2026', 'Contenu mis à jour le 10 décembre 2026'), so the gap note is stale as written; only a communique for the 2026-12-11 shutdown may remain unreached. Say which communique was unreachable.
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · "the ASP.NET flaw covered under the existing entry; hosts exposed since 2026-12-08 are checked as described there."
  Reader-facing prose points at 'the existing entry' and 'the existing IIS patching and key-rotation work' (composition cross-reference). Name the flaw and its fix state in a clause (CVE-2026-142748, fixed 2026-12-08, exploited) and leave the link to references[].

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 2)

Coverage: no missed angle found
Claims: 55 in scope, 55 with a verdict row (ok 55)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "Huntress dates the first ARTEX exploitation it saw 2026-12-08 in one paragraph and 2026-12-09 in another"
  summary: "Huntress (https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) never says it saw ARTEX exploitation: Update #7 says 'since the first exploitation we observed on December 8' and Background says 'On December 9, Huntress observed exploitation of NemesIIS'; ARTEX appears there only as Microsoft's observation relayed in 'Microsoft's analysis'. Write 'the first NemesIIS exploitation it saw' in the contradictions note."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "hub posts 13354 (NetScaler), 13358 and 13359 (Apache httpd), 13353 and 13320 (Neuchatel), 13336 (PaperCut)"
  summary: "`ncsc-csh post 13353` is '[Advisory] Microsoft IIS: New Access Bypass Leading to RCE, Actively Exploited (CVE-2026-105519)' and `post 13320` is '[Advisory] Microsoft IIS & .NET Framework: Unauthenticated RCE via Code Injection (CVE-2026-142748)'; neither mentions Neuchatel. Label them as the two IIS advisories."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "the ne.ch communique for the Neuchâtel shutdown was not reachable (the 2026-12-10 and 2026-12-11 La Télé headlines did not resolve to URLs)"
  summary: "(low confidence) The NemesIIS entry cites the ne.ch communique of 2026-12-09 (https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives) and the run cache holds its body (printed 'Publié le 09 décembre 2026', 'Contenu mis à jour le 10 décembre 2026'), so the gap note is stale as written; only a communique for the 2026-12-11 shutdown may remain unreached. Say which communique was unreachable."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  url_or_quote: "the ASP.NET flaw covered under the existing entry; hosts exposed since 2026-12-08 are checked as described there."
  summary: "Reader-facing prose points at 'the existing entry' and 'the existing IIS patching and key-rotation work' (composition cross-reference). Name the flaw and its fix state in a clause (CVE-2026-142748, fixed 2026-12-08, exploited) and leave the link to references[]."
```

## Retro

The ledger omits the run record's own factual statements (hub post labels, Huntress/ARTEX contradiction note, coverage gaps), so every run-record claim had to be found by reading the record against the pages.
Cached NCSC-CH hub bodies are empty under the human URL, so each hub-post claim costs a separate ncsc-csh recipe call; listing the post title in the pages block would save the calls.
none further
