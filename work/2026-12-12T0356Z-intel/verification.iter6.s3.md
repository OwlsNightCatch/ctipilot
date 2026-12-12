**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:48:23Z · ended_at=2026-12-12T05:53:29Z · duration_seconds=306

## Verification report: 2026-12-12T0356Z-intel (iter6.s3, role post-fix)

### Deltas

- iter5 #2 (Apache F8, trigger and interim lists): confirmed applied. Summary, affected, body, Exposure and takeaway carry Striga's four trigger families and the four interim measures (section 3 and section 9 of the page); the new Exposure wording introduces two F3 defects, filed as findings 1 and 2.
- iter5 #4 (Apache F11, composition-rationale closing sentence): confirmed fixed. The takeaway now ends on the mod_h2 no-fixed-release decision, supported by NCSC-CH and Apache's all-GitHub-releases-affected line.
- iter5 #5 (Secret Blizzard F14, sourcing_note): confirmed fixed. It reads 'the only source reviewed for the ShadowWraith and Storm-2453 analysis', and Google's K1MORPHER and STOCKSTAY naming is on the Google page.

### F3 Citation does not support the claim

#1 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · claim e13ebc19c3 · ""Any httpd 2.4.17 through 2.4.71 serving HTTP/2 over TLS is in the range of the mod_ssl flaw" (clause terminated by [Striga, 2026-12-10](https://striga.ai/research/h2oodwink))"
  The first clause of the Exposure line rests on the Striga citation that ends the sentence, but the Striga page never mentions CVE-2026-130807 or its affected range: its only Affected line reads "2.4.17 through 2.4.71 with HTTP/2 and any configuration that resolves the client's name" (CVE-2026-137827), and its single mod_ssl mention is the different CVE-2026-106165. The mod_ssl range and the HTTP/2 condition are on the Apache page ("Apache HTTP Server 2.4.17 through 2.4.71 ... TLS protocol error sent on an HTTP/2 connection"), which the entry cites only for the body sentence that gives no range. Split the sentence and cite the Apache page for the mod_ssl clause, keeping Striga for the host-name list.
  class: version

#2 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · claim e13ebc19c3 · ""including `.htaccess` rules on shared hosting: `Require host`, `Allow from` or `Deny from` with a host name, `HostnameLookups On` together with anything that reads the client's name, and `UseCanonicalName DNS`""
  (low confidence) The colon list reads as four .htaccess rules, but Striga says only "The first two are also valid in `.htaccess`" (Require host; Allow from and Deny from with a host name), while HostnameLookups On and UseCanonicalName DNS are listed as ways in with no .htaccess statement. The body paragraph states it correctly as "two of the triggering directives". Say which two are valid in .htaccess, e.g. "`.htaccess` rules on shared hosting (`Require host`, `Allow from` or `Deny from`) and, in server or virtual-host configuration, `HostnameLookups On` ... and `UseCanonicalName DNS`".
  class: scope

#3 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · ""The article dates the group's first activity to the end of June 2026, which agrees with Proven Data and not with The Record's end of July, describes it as acting mainly in the USA and lists two earlier Swiss listings ... ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550))""
  The clause ends on the Nau.ch citation, which carries only "Aktiv wurde sie laut Wolanin erstmals Ende Juni 2026", the USA focus and the Zynex and Dureco listings. The comparison "agrees with Proven Data and not with The Record's end of July" rests on two other pages (Proven Data: "It began posting victims to its Tor leak site in late June 2026"; The Record: "The group emerged at the end of July"), and no sentence of the entry states those two dates with a citation (the sourcing_note now says only that the two "differ on when it first posted victims"). Add the Proven Data and The Record citations to the clause, or state the two dates in the main analysis with their citations and keep the update to the Nau.ch finding.
  class: date

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 1)

Coverage: no missed angle found
Claims: 38 in scope, 38 with a verdict row (F3 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race
  claim_id: e13ebc19c3
  url_or_quote: >-
    "Any httpd 2.4.17 through 2.4.71 serving HTTP/2 over TLS is in the range of the mod_ssl flaw" (clause terminated by [Striga, 2026-12-10](https://striga.ai/research/h2oodwink))
  summary: >-
    The first clause of the Exposure line rests on the Striga citation that ends the sentence, but the Striga page never mentions CVE-2026-130807 or its affected range: its only Affected line reads "2.4.17 through 2.4.71 with HTTP/2 and any configuration that resolves the client's name" (CVE-2026-137827), and its single mod_ssl mention is the different CVE-2026-106165. The mod_ssl range and the HTTP/2 condition are on the Apache page ("Apache HTTP Server 2.4.17 through 2.4.71 ... TLS protocol error sent on an HTTP/2 connection"), which the entry cites only for the body sentence that gives no range. Split the sentence and cite the Apache page for the mod_ssl clause, keeping Striga for the host-name list.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race
  claim_id: e13ebc19c3
  url_or_quote: >-
    "including `.htaccess` rules on shared hosting: `Require host`, `Allow from` or `Deny from` with a host name, `HostnameLookups On` together with anything that reads the client's name, and `UseCanonicalName DNS`"
  summary: >-
    (low confidence) The colon list reads as four .htaccess rules, but Striga says only "The first two are also valid in `.htaccess`" (Require host; Allow from and Deny from with a host name), while HostnameLookups On and UseCanonicalName DNS are listed as ways in with no .htaccess statement. The body paragraph states it correctly as "two of the triggering directives". Say which two are valid in .htaccess, e.g. "`.htaccess` rules on shared hosting (`Require host`, `Allow from` or `Deny from`) and, in server or virtual-host configuration, `HostnameLookups On` ... and `UseCanonicalName DNS`".
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  url_or_quote: >-
    "The article dates the group's first activity to the end of June 2026, which agrees with Proven Data and not with The Record's end of July, describes it as acting mainly in the USA and lists two earlier Swiss listings ... ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550))"
  summary: >-
    The clause ends on the Nau.ch citation, which carries only "Aktiv wurde sie laut Wolanin erstmals Ende Juni 2026", the USA focus and the Zynex and Dureco listings. The comparison "agrees with Proven Data and not with The Record's end of July" rests on two other pages (Proven Data: "It began posting victims to its Tor leak site in late June 2026"; The Record: "The group emerged at the end of July"), and no sentence of the entry states those two dates with a citation (the sourcing_note now says only that the two "differ on when it first posted victims"). Add the Proven Data and The Record citations to the clause, or state the two dates in the main analysis with their citations and keep the update to the Nau.ch finding.
```

## Retro

The scope file's passages for the NCSC-CH hub post pointed at neighbouring advisories; the ncsc-csh post recipe gave the right text in one call.
The Booba update's second paragraph was not a scope row, so its Proven Data and The Record comparator was found only by reading the section whole; a row per section paragraph would help.
