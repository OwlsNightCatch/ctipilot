**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-15T05:02:01Z · ended_at=2026-12-15T05:06:36Z · duration_seconds=275

## Verification report: 2026-12-15T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 2 (AI Hulud F13 differ claim): confirmed fixed; body and sourcing_note present GitGuardian's no-commit-after-02:25-UTC-7-Dec observation and AIR's 8 and 10 December workflow additions side by side, both match their pages.
- 3 (AI Hulud Triage): confirmed fixed; the legitimate-commit-date clause is gone and the AIR discriminator (message and date copy the previous commit, push time gives them away) matches the AIR page.
- 4 (AI Hulud actions): partly fixed; the since-2026-12-03 bound and rotation steps are gone, but the keep-out-of-agents and check-the-machine steps still restate the body and name no machine set or artifact (low-confidence F18 re-raised).
- 6 (AI Hulud counts): confirmed fixed; 385 (summary) and more than 400 in about 50 accounts by 10 December are AIR's own, Dark Reading relays the second, sourcing_note no longer says neither.
- 7 (AI Hulud techniques): confirmed fixed; T1485 is active per attack_data and maps the wipe handler; exfiltration mapping left unmapped by decision.
- 9 and 15 (NemesIIS Etherscan date): confirmed fixed; raw HTML prints Posted Dec 14, 2026 - 06:17 UTC (data-datetime-unix 1797229072000 = 2026-12-14 06:17:52 UTC), sourcing_note and both inline cites carry it.
- 16 (FortiWeb as-of date): declined by the main agent; reading again, Fortinet's sidebar still shows Known Exploited: No and the 2026-12-11 as-of wording stays true, no new finding.

### F8 Needs more research

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "Update 2026-12-15 section: "adding SENTRON Powermanager V8, V9 and V10 to the affected products alongside Desigo CC"; affected_products lists only "Siemens Desigo CC", "Siemens SENTRON Powermanager""
  The SSA-774070 page's Known Affected Products table (raw HTML rows desigo-cc-family, sentron-powermanager, sipass, siport, siveillance-video) also lists SiPass and Siveillance Video as "All versions affected by all CVEs" (CVE-2026-142748 and CVE-2026-145705) and SIPORT for CVE-2026-145705, none of which the entry names, so "alongside Desigo CC" reads as the whole Siemens list. Name SiPass and Siveillance Video (and SIPORT for IIS2Bleed) in the section and affected_products, or word the clause as a partial list.

### F18 Action-item discipline

#1 · 2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories · claim dd7c69bc51 · "actions[0]: "keep any affected repository out of Claude Code, Gemini CLI, Cursor and VS Code, and check the machine for the home-folder wipe handler before revoking anything.""
  (low confidence) After the trim the action still carries two response steps the body already states (the Defender takeaway says "check the machine before revoking any token"; AIR's response list gives "Keep the affected repository out of VS Code, Cursor, Claude Code and Gemini CLI"), and "the machine" has no antecedent and no artifact: AIR gives only "Check the machine before revoking anything" and names a ~/.cheopis/ folder, GitGuardian lists the gh-token-monitor files. Keep the bounded account sweep and either name which machines and which artifact to check or drop the two restated steps.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: no missed angle found (post-fix pass, whole-run checks not run)
Claims: 34 in scope, 34 with a verdict row (F18 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories
  claim_id: dd7c69bc51
  url_or_quote: 'actions[0]: "keep any affected repository out of Claude Code, Gemini CLI, Cursor and VS Code, and check the machine for the home-folder wipe handler before revoking anything."'
  summary: '(low confidence) After the trim the action still carries two response steps the body already states (the Defender takeaway says "check the machine before revoking any token"; AIR''s response list gives "Keep the affected repository out of VS Code, Cursor, Claude Code and Gemini CLI"), and "the machine" has no antecedent and no artifact: AIR gives only "Check the machine before revoking anything" and names a ~/.cheopis/ folder, GitGuardian lists the gh-token-monitor files. Keep the bounded account sweep and either name which machines and which artifact to check or drop the two restated steps.'
- code: F8
  category: needs-more-research
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: 'Update 2026-12-15 section: "adding SENTRON Powermanager V8, V9 and V10 to the affected products alongside Desigo CC"; affected_products lists only "Siemens Desigo CC", "Siemens SENTRON Powermanager"'
  summary: The SSA-774070 page's Known Affected Products table (raw HTML rows desigo-cc-family, sentron-powermanager, sipass, siport, siveillance-video) also lists SiPass and Siveillance Video as "All versions affected by all CVEs" (CVE-2026-142748 and CVE-2026-145705) and SIPORT for CVE-2026-145705, none of which the entry names, so "alongside Desigo CC" reads as the whole Siemens list. Name SiPass and Siveillance Video (and SIPORT for IIS2Bleed) in the section and affected_products, or word the clause as a partial list.
```

## Retro

Ledger body claims end at the first citation, so the second sentence of an update section (for example the 'ranges are unchanged' sentence in the FortiWeb section) has no row; a row per sentence of a changed section would remove the manual check.
The Etherscan status page extract carries no date and the posted time is only in the raw HTML; the pages block could print raw-HTML date lines like it does for dates_in_text.
