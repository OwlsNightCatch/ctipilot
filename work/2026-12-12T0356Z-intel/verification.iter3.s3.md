**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:14:55Z · ended_at=2026-12-12T05:23:23Z · duration_seconds=508

## Verification report: 2026-12-12T0356Z-intel (iter3.s3, role post-fix)

### Deltas

- 5 (IIS, Tenable sentence): confirmed fixed. The body now reads 'Tenable noted on 2026-12-10, before revision 2, that Microsoft's advisory lists only the out-of-band Windows updates'; Tenable's page is dated 2026-12-10 and carries 'lists only its out-of-band Windows updates, not the December 8 .NET Framework updates'; the summary, immediate_action and actions[0] say 'since revision 2, Visual Studio updates' per the MSRC revision note.
- 6 (IIS, Detection clause): confirmed fixed in substance. The MSRC citation on 'web access logs ... sessions that never authenticated' is gone and the clause now stands as a derived hunt inside a paragraph whose later sentences cite Censys and Microsoft Threat Intelligence ('reach protected request handlers which would normally require authentication'). The remediation note's wording 'turns the bypass mechanism into a hunt' is not in the file text, which is harmless for readers.
- 12 (HashiCorp, status dated): confirmed fixed. Summary says 'the service was still suspended as of that update' and Exposure 'was still suspended as of 2026-12-11'; the bulletin's 2026-12-11 18:25 UTC update says 'HCP Terraform services continue to be suspended'.
- 17 (Vite, unauthenticated): confirmed fixed. The clause 'An unauthenticated request can therefore inject an import' now cites the EUVD record, which carries 'A remote unauthenticated attacker can inject an import'. The fix introduced nothing new.

### F14 Quantifier without source

#1 · 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads · claim ad95ab042c · "Scanning for exposed Vite dev servers is established attacker behaviour: Singapore's CSA relayed F5 Labs' report of a mass-scanning campaign against them in September 2026, for a different flaw, CVE-2026-39364"
  (low confidence) The CSA page (https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-124/, 17 September 2026) says only 'F5 Labs recently reported on a mass scanning campaign exploiting a high-severity vulnerability (CVE-2026-39364) that affects Vite development servers'. One reported campaign for another flaw does not make scanning 'established attacker behaviour'; narrow the lead clause to what the page states, for example 'Mass scanning of Vite dev servers was reported in September 2026'.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (shard s3 only; whole-run checks 19 and 20 belong to s1)
Claims: 55 in scope, 55 with a verdict row (F14 1, ok 54)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads
  claim_id: ad95ab042c
  url_or_quote: "Scanning for exposed Vite dev servers is established attacker behaviour: Singapore's CSA relayed F5 Labs' report of a mass-scanning campaign against them in September 2026, for a different flaw, CVE-2026-39364"
  summary: "(low confidence) The CSA page (https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-124/, 17 September 2026) says only 'F5 Labs recently reported on a mass scanning campaign exploiting a high-severity vulnerability (CVE-2026-39364) that affects Vite development servers'. One reported campaign for another flaw does not make scanning 'established attacker behaviour'; narrow the lead clause to what the page states, for example 'Mass scanning of Vite dev servers was reported in September 2026'."
```

## Retro

The GHSA extract drops the Impact list items (the --host / server.host condition shows only in the raw HTML); a note on the pages block that list items can be missing from extracts would save a fresh fetch.
A derived (uncited) labelled-line row carries passages chosen by word overlap that point at pages the clause does not rest on; marking which labelled lines are analyst heuristics would cut the page reads.
none otherwise: the scope file and grep recipe were enough for 55 claims.
