**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T16:44:11Z · ended_at=2026-12-06T16:54:22Z · duration_seconds=611

## Verification report: 2026-12-06T1406Z-audit (iter4.s2, role confirmation)

### F3 Citation does not support the claim

#1 · 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day · claim 4da660429e · "**Exposure:** Cacti Core 1.2.31 with the Guest user enabled and set as the anonymous user, reachable by an attacker; with the guest account off, any account holding the default Normal User permissions reaches the same flaw ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53))"
  The cited GitHub advisory lists the affected range as 'Package: other cacti/cacti · affected <= 1.2.31 · patched 1.2.32' (HTML 'Affected versions <= 1.2.31'), and Previdian writes '1.2.31 and earlier, according to the vendor advisory'. The Exposure line names only 'Cacti Core 1.2.31', a rounded version boundary that tells an operator on 1.2.30 or earlier they are not exposed. Say 'Cacti Core 1.2.31 and earlier (the advisory lists <= 1.2.31)'.
  class: version

### F11 Editorial / less-is-more flags

#2 · 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · claim 4dec5b336a · "Huntback, which runs decoys and scans the servers attackers use, published on 2026-12-04 the Zimbra module of one botnet operator's exploitation kit, collected from two of the operator's staging servers between 17 and 24 November"
  (low confidence) The wording can be read as Huntback publishing the module's code; Huntback's post is an analysis of it and says 'We do not reproduce the exploit request'. Suggest 'published on 2026-12-04 an analysis of the Zimbra module of ...'.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 1)

Coverage: no missed angle found
Claims: 72 in scope, 72 with a verdict row (F3 1, ok 71)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day
  claim_id: 4da660429e
  url_or_quote: "**Exposure:** Cacti Core 1.2.31 with the Guest user enabled and set as the anonymous user, reachable by an attacker; with the guest account off, any account holding the default Normal User permissions reaches the same flaw ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53))"
  summary: "The cited GitHub advisory lists the affected range as 'Package: other cacti/cacti · affected <= 1.2.31 · patched 1.2.32' (HTML 'Affected versions <= 1.2.31'), and Previdian writes '1.2.31 and earlier, according to the vendor advisory'. The Exposure line names only 'Cacti Core 1.2.31', a rounded version boundary that tells an operator on 1.2.30 or earlier they are not exposed. Say 'Cacti Core 1.2.31 and earlier (the advisory lists <= 1.2.31)'."
- code: F11
  category: editorial-advisory
  entry: 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited
  claim_id: 4dec5b336a
  url_or_quote: "Huntback, which runs decoys and scans the servers attackers use, published on 2026-12-04 the Zimbra module of one botnet operator's exploitation kit, collected from two of the operator's staging servers between 17 and 24 November"
  summary: "(low confidence) The wording can be read as Huntback publishing the module's code; Huntback's post is an analysis of it and says 'We do not reproduce the exploit request'. Suggest 'published on 2026-12-04 an analysis of the Zimbra module of ...'."
```

## Retro

Wide cves[] rows (Brotli, F5 per-CVE records) cost the most: the owning per-CVE authority (F5 CNA JSON via cveawg) is not in the cited pages cache, so each record needed its own fetch.
The scope header counts 144 claims for the whole run, the shard holds 72; stating the shard count in the header would avoid a recount.
A scope row for a derived count (uncited 'eleven of the twelve') carries no passage, so the arithmetic has to be redone from the neighbouring claims.
