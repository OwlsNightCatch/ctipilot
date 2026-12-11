**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T06:10:06Z · ended_at=2026-12-11T06:14:47Z · duration_seconds=281

## Verification report: 2026-12-11T0355Z-intel (iter5.s3, role post-fix)

### Deltas

- 3 (IIS hotpatch restart note): confirmed fixed in summary and immediate_action (Tenable: 'marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart'); actions[0] still says 'restart every IIS server', see finding F3 (low confidence)
- 7 (DGFiP title count): confirmed fixed, title now 'CNIL notice counts over one million individuals and professionals', which is the CNIL page's own figure ('plus d'un million de particuliers et professionnels'); the 678,000 stays attributed to the ministry
- 8 (Nestle summary hedge): confirmed fixed, 'preliminary findings point, among other things' matches Inside IT 'Vorlaeufigen Untersuchungsergebnissen zufolge ... unter anderem'
- 9 (Nestle record summary hedge): confirmed fixed, record summary and section agree
- 12 (DGFiP priority, declined): still a high on a 119-day-old single-victim event; restated as an advisory low-confidence F16, no new evidence
- 13 (FortiWeb actions[0]): confirmed fixed, each affected range paired with its fixed build, matching the PSIRT table (8.0.2-8.0.5 -> 8.0.6, 7.6.5-7.6.9 -> 7.6.10, 7.4.10-7.4.12 -> 7.4.14, 7.2.12 -> 7.2.13)

### F3 Citation does not support the claim

#1 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 3f42791402 · "Install the out-of-band Windows update (builds in the Exposure line) and restart every IIS server, internet-facing ones first"
  (low confidence) actions[0] says to restart every IIS server, while Tenable (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart'. The iteration 4 fix put that hedge into the summary and immediate_action ('some hotpatch packages need none, per Tenable') but not into actions[0]; either carry the same parenthetical or write 'restart where the package requires it'.
  class: modality

### F16 Org-triage or priority miscalibration

#2 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · "priority: high"
  (low confidence) Read cold on 2026-12-11 the entry is a single-victim event dated 2026-08-14 (119 days old) with no Swiss nexus and no decision inside 7 days beyond the regular cycle; check 13 lists 'a single-victim event older than 30 days' as F16 on a high. Priority is not a field this fire changed and the main agent already declined it, so this is advisory only.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found in shard s3 (whole-run checks 19 and 20 belong to s1)
Claims: 48 in scope, 48 with a verdict row (F3 1, ok 47)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 3f42791402
  url_or_quote: "Install the out-of-band Windows update (builds in the Exposure line) and restart every IIS server, internet-facing ones first"
  summary: "(low confidence) actions[0] says to restart every IIS server, while Tenable (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart'. The iteration 4 fix put that hedge into the summary and immediate_action ('some hotpatch packages need none, per Tenable') but not into actions[0]; either carry the same parenthetical or write 'restart where the package requires it'."
- code: F16
  category: org-triage
  class: scope
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  url_or_quote: "priority: high"
  summary: "(low confidence) Read cold on 2026-12-11 the entry is a single-victim event dated 2026-08-14 (119 days old) with no Swiss nexus and no decision inside 7 days beyond the regular cycle; check 13 lists 'a single-victim event older than 30 days' as F16 on a high. Priority is not a field this fire changed and the main agent already declined it, so this is advisory only."
```

## Retro

The Fortinet PSIRT info panel (Known Exploited, Virtual Patch, Acknowledgement, CVSS) is absent from the cached extract and only in the .url.txt raw copy; a scope note pointing to the raw copy for that page would save a fresh fetch and a jina attempt.
NCSC-CH security-hub posts are a single-page app that extract and jina render as the dashboard; the ncsc-csh post recipe reads them directly, and listing that recipe in the pages block for security-hub URLs would save two failed calls.
