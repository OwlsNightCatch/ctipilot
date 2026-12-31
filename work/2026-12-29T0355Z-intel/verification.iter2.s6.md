**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:35:39Z · ended_at=2026-12-29T05:41:06Z · duration_seconds=327

## Verification report: 2026-12-29T0355Z-intel (iter2.s6, role post-fix)

### Deltas

- 33 (F3 Cacti opening sentence): confirmed fixed in the body; the title still drops the same condition (finding #1).
- 35 (F8 Cacti data read without an account): half applied. SNMP rotation is stated, but the read-without-account fact is in no line and the 'so' ties rotation to the log gap (F11).
- 36 (F8 Cacti Exposure): confirmed fixed (nginx PHP example, Rocky 9/10 guide, EPEL package, matches the advisory).
- 37 (F8 Cacti cgi.fix_pathinfo condition): confirmed fixed.
- 42 (F12 Cacti single-source): confirmed fixed (verification single-source, credibility 2, sourcing_note).
- 57 (F3 PaperCut seven CVEs): confirmed fixed; the bulletin lists seven CVEs, none 94182, and says attacks chained up to 4.
- 65 (F8 PaperCut reconnection condition): confirmed fixed against the bulletin.
- 66 (F11 PaperCut duplicate upgrade instruction): confirmed fixed.
- 84 (F3 Systancia citations for both exploited flaws): confirmed fixed (171 and 172 cited).
- 85 (F3 Systancia 'lets'): confirmed fixed in the body ('could let'); the summary's 'let' is carried by Systancia's own flat statement.

### F3 Citation does not support the claim

#1 · 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated · claim 5aac975111 · "Cacti 1.2.0 to 1.2.31 behind nginx with PHP-FPM: unauthenticated administrator creation, no fixed release (GHSA-qpc4-4j9q-wc9g)"
  The title drops the condition and so covers every Cacti behind nginx with PHP-FPM. https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g is titled "... (nginx without a file check)" and lists "Closed: nginx with a file check, cgi.fix_pathinfo=0, and the EPEL package 1.2.30-2.el9 with its own nginx file." The headline, summary and body carry the condition; the title is the line every list shows. Fix: "Cacti 1.2.0 to 1.2.31 behind nginx with PHP-FPM and no file check: unauthenticated administrator creation, no fixed release (GHSA-qpc4-4j9q-wc9g)" (under the 160 limit).
  class: scope

### F11 Editorial / less-is-more flags

#2 · 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated · claim 8f67725fbf · "researchers report that the application log does not record account creation, so where the pattern shows, treat SNMP community strings as exposed and rotate them"
  The "so" does not follow: Field Effect gives the log gap as the reason to "Review administrator accounts and permissions directly", not to rotate strings. The reason to rotate is still in no line (earlier finding 35, half applied): the advisory says "Without creating an account, /cacti/host.php/logout.php/?action=edit&id=1 shows a device with its SNMP community in the same way". Fix, replacing the log clause: "the same request reads device SNMP community strings without creating any account, so where the pattern shows, rotate them" (cite the Cacti advisory too).
  class: scope

#3 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · claim 7d3f083353 · "PaperCut NG/MF: exploitation attempts on an unauthenticated token flaw; install 26.0.8 or 25.0.15"
  This fire removed "reported" from the headline ("exploitation attempts reported on ..." before), although the attempts still rest on one vendor's sensors alone (sourcing_note; https://previdian.com/CVE-2026-94182: "Exploitation attempts observed by Previdian sensors"). With the word the headline is 106 characters, under the 120 limit. Fix: restore "reported".
  class: modality

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 2)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 45 in scope, 45 with a verdict row (F3 1, ok 44)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated
  claim_id: "5aac975111"
  url_or_quote: "Cacti 1.2.0 to 1.2.31 behind nginx with PHP-FPM: unauthenticated administrator creation, no fixed release (GHSA-qpc4-4j9q-wc9g)"
  summary: 'The title drops the condition and so covers every Cacti behind nginx with PHP-FPM. https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g is titled "... (nginx without a file check)" and lists "Closed: nginx with a file check, cgi.fix_pathinfo=0, and the EPEL package 1.2.30-2.el9 with its own nginx file." The headline, summary and body carry the condition; the title is the line every list shows. Fix: "Cacti 1.2.0 to 1.2.31 behind nginx with PHP-FPM and no file check: unauthenticated administrator creation, no fixed release (GHSA-qpc4-4j9q-wc9g)" (under the 160 limit).'
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated
  claim_id: "8f67725fbf"
  url_or_quote: "researchers report that the application log does not record account creation, so where the pattern shows, treat SNMP community strings as exposed and rotate them"
  summary: 'The "so" does not follow: Field Effect gives the log gap as the reason to "Review administrator accounts and permissions directly", not to rotate strings. The reason to rotate is still in no line (earlier finding 35, half applied): the advisory says "Without creating an account, /cacti/host.php/logout.php/?action=edit&id=1 shows a device with its SNMP community in the same way". Fix, replacing the log clause: "the same request reads device SNMP community strings without creating any account, so where the pattern shows, rotate them" (cite the Cacti advisory too).'
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  claim_id: "7d3f083353"
  url_or_quote: "PaperCut NG/MF: exploitation attempts on an unauthenticated token flaw; install 26.0.8 or 25.0.15"
  summary: 'This fire removed "reported" from the headline ("exploitation attempts reported on ..." before), although the attempts still rest on one vendor''s sensors alone (sourcing_note; https://previdian.com/CVE-2026-94182: "Exploitation attempts observed by Previdian sensors"). With the word the headline is 106 characters, under the 120 limit. Fix: restore "reported".'
```

## Retro

Orange Cyberdefense advisory bodies are single-line JSON, so grep passages repeat as long blobs in the scope file; a pretty-printed cache copy would save reads.
The fetch_source grep over the Systancia extract matched nothing (the text sits only in the raw page), costing one extra call.
