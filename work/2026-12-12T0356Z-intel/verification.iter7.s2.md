**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:56:48Z · ended_at=2026-12-12T06:01:10Z · duration_seconds=262

## Verification report: 2026-12-12T0356Z-intel (iter7.s2, role post-fix)

### Deltas

- 4 (Jira ticket dates): confirmed fixed. Raw page of JSWSERVER-27106 and 27107 prints Created 12/Nov/2026 and Resolved 17/Nov/2026; the summary now says tickets were opened 2026-11-12 and resolved 2026-11-17, no longer placed beside the fix versions as a fix date.
- 6 (Apache Exposure split): confirmed fixed. The mod_ssl range and HTTP/2 condition cite the Apache advisory (CVE-2026-130807: 2.4.17 through 2.4.71, TLS error on an HTTP/2 connection); the host-name directive list cites Striga's 'Ways in' paragraph.
- 7 (.htaccess wording): Exposure line confirmed fixed (Require host; Allow from and Deny from = Striga's 'first two'). The body paragraph still says 'two of the triggering directives' without naming them: logged as a low-confidence F3 on claim c30cb0588a.

### F3 Citation does not support the claim

#1 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · claim c30cb0588a · "such as `Require host`, `HostnameLookups On` together with anything that reads the client's name, or `UseCanonicalName DNS` (where the name is the server's own), and that two of the triggering directives are also valid in `.htaccess`"
  (low confidence) Striga says 'The first two are also valid in `.htaccess`', where the first two ways in are `Require host` and 'the older `Allow from` and `Deny from` with a host name'; HostnameLookups and UseCanonicalName DNS are the third and fourth. The body clause lists only Require host, HostnameLookups On and UseCanonicalName DNS and then says 'two of the triggering directives', which a reader can take to mean any two of those three. Name them: 'that `Require host` and the older `Allow from`/`Deny from` are also valid in `.htaccess`' (the Exposure line already does).
  class: count

#2 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · claim 6b600c26de · "against the official `httpd:2.4.71` Docker image in default multi-process mode it ran its command in 20 of 33 five-minute rounds, and with ASLR on it worked 11 of 11 times from another machine"
  (low confidence) Striga ties the 20 of 33 result to a lab setup: 'runs our command in 20 of 33 five-minute rounds, median 72 seconds ... That is with ASLR off' (section 7: `setarch -R` in front of httpd, `Require host localhost`). The entry leaves the ASLR-off bound implicit through the contrast 'and with ASLR on'. Say 'with ASLR switched off' on the first figure.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (shard s2 reads three entries; whole-run checks 19 and 20 belong to s1)
Claims: 46 in scope, 46 with a verdict row (F3 2, ok 44)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race
  claim_id: c30cb0588a
  url_or_quote: "such as `Require host`, `HostnameLookups On` together with anything that reads the client's name, or `UseCanonicalName DNS` (where the name is the server's own), and that two of the triggering directives are also valid in `.htaccess`"
  summary: "(low confidence) Striga says 'The first two are also valid in `.htaccess`', where the first two ways in are `Require host` and 'the older `Allow from` and `Deny from` with a host name'; HostnameLookups and UseCanonicalName DNS are the third and fourth. The body clause lists only Require host, HostnameLookups On and UseCanonicalName DNS and then says 'two of the triggering directives', which a reader can take to mean any two of those three. Name them: 'that `Require host` and the older `Allow from`/`Deny from` are also valid in `.htaccess`' (the Exposure line already does)."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race
  claim_id: 6b600c26de
  url_or_quote: "against the official `httpd:2.4.71` Docker image in default multi-process mode it ran its command in 20 of 33 five-minute rounds, and with ASLR on it worked 11 of 11 times from another machine"
  summary: "(low confidence) Striga ties the 20 of 33 result to a lab setup: 'runs our command in 20 of 33 five-minute rounds, median 72 seconds ... That is with ASLR off' (section 7: `setarch -R` in front of httpd, `Require host localhost`). The entry leaves the ASLR-off bound implicit through the contrast 'and with ASLR on'. Say 'with ASLR switched off' on the first figure."
```

## Retro

NCSC-CH hub post had no cache body under the human URL; the brief's pointer to the ncsc-csh recipe saved a probe.
Jira Created/Resolved dates are only in the raw html (title attributes), not the extract; the page-block's other: path plus a grep for title="..Nov/2026 found them. A dates_in_text line for Jira title attributes would save a step.
