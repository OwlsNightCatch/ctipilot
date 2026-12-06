**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T16:31:03Z · ended_at=2026-12-06T16:43:29Z · duration_seconds=746

## Verification report: 2026-12-06T1406Z-audit (iter3.s1, role post-fix)

### Deltas

- 1 (cves_seen note): confirmed fixed; report section 7 names CVE-2026-145755 (Shibboleth) as the one new cves_seen row, and git diff HEAD -- state/cves_seen.json adds exactly that row with last_updated 2026-12-06.
- 2 (page-check WARN count): confirmed fixed; page-checks.txt holds 17 WARN rows (2 quote-literal, 14 field-tokens, 1 source-date) and the report says 17.
- 3 (G1/G3 bullets): confirmed fixed; findings.G1.yaml holds 27 items (report 26, #5 recovered), findings.G3.yaml 13 items (report 12, #2 recovered), 26 + 15 + 12 = 53.
- 4 (SD-WAN words): confirmed fixed; entry_record.py outline prints 546/550 for the SD-WAN entry, and 548/550 for Cacti as the report says.
- 5 (revision_watch NORM 4): confirmed fixed; the report (section 7) and the run record name normalisation 4 (reader headers, cookie banners, list markers); tools/test_revision_watch.py, test_check_run.py and test_source_health.py give 76 passed (19 + 37 + 20 as the report states).
- 6 (revision-watch note): confirmed fixed; the run record restates 8 of 12 in-scope plus Cacti and Brotli, two surfaced (nginx v1.9, node-js v1.16 behind Brotli), six page families unwatched.
- 7 (sub-agent tokens): confirmed fixed; run record 267202/204379/176475 for G1/G2/G3 equal budget.tsv, and the five truth rows agree.
- 10 (CODESYS takeaway date): confirmed fixed; the takeaway reads as of 2026-12-05 and Ostorlab's page prints no in-the-wild exploitation is reported as of that revision.
- 11 (Azure tags): confirmed fixed; tags carry cisa-kev beside cves[].status exploited and cisa-kev, and the CISA 2026-12-04 alert lists CVE-2026-139934.
- 14 (nginx summary count): confirmed fixed; Cisco v1.9 affected table holds 29 rows with Intersight among them, the summary says Intersight and 28 other products, and the fix dates run Nov 2026 to Dec 2027 or TBD.
- 17 (vBulletin record summary): confirmed fixed; the record states the fact (VulnCheck KEV listing without an exploitation report, CISA catalogue 2026.12.04 does not list CVE-2026-137330) instead of narrating the edit.

### Verdict

CLEAN

Coverage: no missed angle found (KEV window of 6 additions all covered; the CISA catalogue read is release 2026.12.04)
Claims: 65 in scope, 65 with a verdict row (ok 64, unreadable 1)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

The scope lists a changed summary whole, so pre-existing date clauses (Zimbra 10.1.20 release, probing start) need pages the audit run never cached; a per-claim 'new text' marker on a changed field would save the fresh reads.
The vBulletin forum patch note answers 403 on every rung (direct, trafilatura, jina, WebFetch), so that clause stays unreadable for each pass; a cached copy from the 2026-12-02 fire would settle it.
Token-presence scripting over the scope's pages block located the unmatched dates and versions in two calls; the ledger could print that pre-check itself.
