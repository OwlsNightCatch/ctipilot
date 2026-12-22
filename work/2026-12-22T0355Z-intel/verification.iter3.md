**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-22T04:58:43Z · ended_at=2026-12-22T05:03:18Z · duration_seconds=275

## Verification report: 2026-12-22T0355Z-intel (iter3, role fix-check)

### Deltas

- 1 Ivanti Detection (Graph activity logs, Exchange audit, Microsoft infrastructure addresses): confirmed fixed, Nomios UK carries each clause (MicrosoftGraphActivityLogs, MailItemsAccessed, OfficeActivity correlation, 'may appear in Exchange audit records using Microsoft infrastructure addresses').
- 2 Ivanti registry summary: confirmed fixed, Nomios UK states the database-access fact and the limited-environments reports; Storm-3429 and 2026-12-19 come from The Hacker News.
- 3 Ivanti Exposure: confirmed fixed, IT-Connect says 'tous les secrets confiés à Ivanti ITSM doivent être considérés comme potentiellement exposés' for cloud users; the Defender takeaway's 'treat ... as exposed' is an instruction, not a fact claim.
- 4 Run-record Ivanti note: confirmed fixed, Huntress no longer named in the Ivanti note (line 560); the Huntress mention left in the ClickDimensions note is supported by The Hacker News.
- 5 JFrog constants: confirmed fixed, the page's sample-diff alt text reads 'only SKILL_SLUG, ANALYZER_PKG and RELAY_HOST differ', matching 'values differ between samples'.
- 6 JFrog credential exposure scope: confirmed fixed, matches 'ran on a Windows machine or on Linux with a mounted Windows drive, assume the stealer ran'.
- 7 JFrog takeaway 'may itself have been gamed': confirmed fixed, matches 'We can't prove these numbers are fake'.
- 8 JFrog 4,164 scoping: body, title and summary confirmed fixed; headline ('4,164 confirmed to run a Windows infostealer') and registry summary ('infostealer confirmed in 4,164') still overstate loader-confirmed as infostealer-confirmed, low-confidence F3 on both.
- 9 Drupal rotation action: confirmed fixed, 'where there is any' restores the PSA's conditional ('and if so, rotate').
- 10 Drupal update section and record summary: confirmed fixed, the section carries exploitation, assume-targeted, the quote and the config-entity review, and the record summary states exactly those.
- 11 ClickDimensions owner-account wording: confirmed fixed, eSentire's bullet is 'Secure the account that owns the application and review its access, including MFA'.
- 12 NemesIIS T1003.004 and T1003.005: confirmed fixed, attack_data resolves them to LSA Secrets and Cached Domain Credentials, and JPCERT/CC's timeline lists lsadump::cache and lsadump::secrets for r2.bat (it hedges that it is unclear whether the files were used).

### F3 Citation does not support the claim

#1 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 5726658928 · "4,164 confirmed to run a Windows infostealer"
  (low confidence) the headline says the 4,164 skills are 'confirmed to run a Windows infostealer', but JFrog (https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) says 'We read the helper file in 347 of them (4,164 skills), and every one carries the loader' and 'We confirmed the dropper in 347 of these repositories (4,164 skills)'; what is confirmed is the loader in the skill, and the infostealer is the Windows executable that loader downloads. The title already reads 'run a Windows infostealer loader'; align the headline ('4,164 confirmed to carry the loader for a Windows infostealer').
  class: scope

#2 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim c75664c014 · "with a Windows infostealer confirmed in 4,164 of them"
  (low confidence) same gap in the registry summary: JFrog confirmed 'the dropper in 347 of these repositories (4,164 skills)' and that 'every one carries the loader', not the infostealer itself in each skill. Reword to 'with the infostealer loader confirmed in 4,164 of them'.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (fix-check: whole-run checks not run)
Claims: 26 in scope, 26 with a verdict row (F3 2, ok 24)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "5726658928"
  url_or_quote: "4,164 confirmed to run a Windows infostealer"
  summary: "(low confidence) the headline says the 4,164 skills are 'confirmed to run a Windows infostealer', but JFrog (https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) says 'We read the helper file in 347 of them (4,164 skills), and every one carries the loader' and 'We confirmed the dropper in 347 of these repositories (4,164 skills)'; what is confirmed is the loader in the skill, and the infostealer is the Windows executable that loader downloads. The title already reads 'run a Windows infostealer loader'; align the headline ('4,164 confirmed to carry the loader for a Windows infostealer')."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "c75664c014"
  url_or_quote: "with a Windows infostealer confirmed in 4,164 of them"
  summary: "(low confidence) same gap in the registry summary: JFrog confirmed 'the dropper in 347 of these repositories (4,164 skills)' and that 'every one carries the loader', not the infostealer itself in each skill. Reword to 'with the infostealer loader confirmed in 4,164 of them'."
```

## Retro

none
