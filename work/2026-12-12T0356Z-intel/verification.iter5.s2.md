**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:36:35Z · ended_at=2026-12-12T05:43:44Z · duration_seconds=429

## Verification report: 2026-12-12T0356Z-intel (iter5.s2, role post-fix)

### Deltas

- iteration-4 #2 (F14, Jira CCB clause): confirmed fixed. Summary reads 'Belgium's CCB warned on 2026-12-09, for CVE-2026-21606 only, that a public proof of concept exists and no exploitation was confirmed' and the body reads 'whose 2026-12-09 warning covers CVE-2026-21606 only'; the CCB page lists only 'CVE-2026-21606: 8.7' and 'no exploitation in the wild has been confirmed'. No new defect from the fix.
- iteration-4 #11 (F8 low confidence, IIS Visual Studio fixed builds): declined by the main agent; I read MSRC's affectedProduct feed fresh and it carries 15.9.87, 16.11.65, 17.14.47, 18.11.6 and 18.13.1, so the gap is still there. Re-raised once as a (low confidence) F8, advisory only.

### F8 Needs more research

#1 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · "Check the version with `httpd -v`, the `Protocols` directive, and the configuration and `.htaccess` files for host-name-based access rules."
  The Exposure check and the interim mitigation name only host-name-based access rules and `Require ip` instead of `Require host`, but the finder (https://striga.ai/research/h2oodwink, section 3) lists further ways in that each crashed the official image: 'the older `Allow from` and `Deny from` with a host name; `HostnameLookups On` together with anything that reads the client's name while the request is processed (`%{REMOTE_HOST}` in an expression or a `RewriteCond`, `SetEnvIf Remote_Host`, the `REMOTE_HOST` variable handed to CGI, SSI or FastCGI); and `UseCanonicalName DNS`, where the name is the server's own and the client needs no DNS record at all'. Section 9 gives the full interim list: '`Require ip` instead of `Require host`, addresses instead of host names in `Allow from` and `Deny from`, `HostnameLookups Off`, no `UseCanonicalName DNS`'. A responder grepping only for host-name access rules would miss exposed servers. Add the other triggers to the Exposure check (and to the interim list in the takeaway), cited to Striga; note that UseCanonicalName DNS resolves the server's own name, so 'resolves client host names' in the summary and Exposure is narrower than the finder's list.
  class: scope

#2 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · "Microsoft's revision of 2026-12-11 adds Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14, and 2026 versions 18.11 and 18.13"
  (low confidence) Same gap iteration 4 raised and the main agent declined: cves[].affected and the update section add five Visual Studio versions as affected but no fixed build, while MSRC's affectedProduct data for CVE-2026-105519 (https://api.msrc.microsoft.com/sug/v2.0/en-US/affectedProduct filter cveNumber eq 'CVE-2026-105519', read fresh this iteration) gives fixedBuildNumber 15.9.87 (VS 2017 15.9), 16.11.65 (2019 16.11), 17.14.47 (2022 17.14), 18.11.6 (2026 18.11) and 18.13.1 (2026 18.13), article 'Release Notes'. The cached MSRC extract drops the Security Updates table, which is why the gate refuses the values; the page itself carries them through that API. Either add the five builds to cves[].fixed with the MSRC record (or its affectedProduct feed) cited for them, or leave the decision as is knowing a reader on Visual Studio gets an affected list with no target build.
  class: version

### F11 Editorial / less-is-more flags

#3 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · "This is a patch-cycle item pulled forward by the public reproducer and the described RCE chain on a pre-authentication network component."
  Closing sentence of the Defender takeaway is composition rationale (why the item was promoted) rather than a decision for the reader, and it labels the item a regular-cycle patch while the entry exists because the reproducer changes the timing. State the deadline decision directly (for example 'Patch this week where HTTP/2 is enabled and a host-name lookup is configured') or drop the sentence. Advisory.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 2)

Coverage: no missed angle found within shard s2 (whole-run checks 19 and 20 belong to s1)
Claims: 49 in scope, 49 with a verdict row (ok 49)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race
  url_or_quote: "Check the version with `httpd -v`, the `Protocols` directive, and the configuration and `.htaccess` files for host-name-based access rules."
  summary: "The Exposure check and the interim mitigation name only host-name-based access rules and `Require ip` instead of `Require host`, but the finder (https://striga.ai/research/h2oodwink, section 3) lists further ways in that each crashed the official image: 'the older `Allow from` and `Deny from` with a host name; `HostnameLookups On` together with anything that reads the client's name while the request is processed (`%{REMOTE_HOST}` in an expression or a `RewriteCond`, `SetEnvIf Remote_Host`, the `REMOTE_HOST` variable handed to CGI, SSI or FastCGI); and `UseCanonicalName DNS`, where the name is the server's own and the client needs no DNS record at all'. Section 9 gives the full interim list: '`Require ip` instead of `Require host`, addresses instead of host names in `Allow from` and `Deny from`, `HostnameLookups Off`, no `UseCanonicalName DNS`'. A responder grepping only for host-name access rules would miss exposed servers. Add the other triggers to the Exposure check (and to the interim list in the takeaway), cited to Striga; note that UseCanonicalName DNS resolves the server's own name, so 'resolves client host names' in the summary and Exposure is narrower than the finder's list."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  url_or_quote: "Microsoft's revision of 2026-12-11 adds Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14, and 2026 versions 18.11 and 18.13"
  summary: "(low confidence) Same gap iteration 4 raised and the main agent declined: cves[].affected and the update section add five Visual Studio versions as affected but no fixed build, while MSRC's affectedProduct data for CVE-2026-105519 (https://api.msrc.microsoft.com/sug/v2.0/en-US/affectedProduct filter cveNumber eq 'CVE-2026-105519', read fresh this iteration) gives fixedBuildNumber 15.9.87 (VS 2017 15.9), 16.11.65 (2019 16.11), 17.14.47 (2022 17.14), 18.11.6 (2026 18.11) and 18.13.1 (2026 18.13), article 'Release Notes'. The cached MSRC extract drops the Security Updates table, which is why the gate refuses the values; the page itself carries them through that API. Either add the five builds to cves[].fixed with the MSRC record (or its affectedProduct feed) cited for them, or leave the decision as is knowing a reader on Visual Studio gets an affected list with no target build."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race
  url_or_quote: "This is a patch-cycle item pulled forward by the public reproducer and the described RCE chain on a pre-authentication network component."
  summary: "Closing sentence of the Defender takeaway is composition rationale (why the item was promoted) rather than a decision for the reader, and it labels the item a regular-cycle patch while the entry exists because the reproducer changes the timing. State the deadline decision directly (for example 'Patch this week where HTTP/2 is enabled and a host-name lookup is configured') or drop the sentence. Advisory."
```

## Retro

The Apache NCSC-CH hub post only reads through ncsc-csh post <id> (the human URL caches a list page); the scope passage for it was the list-page summary, so every NCSC-CH claim needed a separate fresh call.
The IIS MSRC extract drops the Security Updates table, so Visual Studio fixed builds need the affectedProduct API through fetch_source url; a recipe for it (msrc affected <CVE>) would save two calls.
none otherwise
