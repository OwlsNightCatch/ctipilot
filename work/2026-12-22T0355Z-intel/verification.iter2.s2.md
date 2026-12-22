**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-22T04:49:37Z · ended_at=2026-12-22T04:54:47Z · duration_seconds=310

## Verification report: 2026-12-22T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 3 (Drupal Detection): confirmed fixed. The 2026-12-16 advisory (read through the Drupal security RSS item carrying its text, as the page itself is behind a client challenge) says 'Drupal Steward blocks some but not all known attack vectors' and 'sensitive data may be exposed even for sites with Drupal Steward', carries no indicators; the log check is cited to PSA-2026-12-21, which carries it.
- 6 (constants scoped to the surge.sh wave): scope confirmed (JFrog: 'No Action-Required line', 'The blob is new'); a new low-confidence F3 on 'fixed relay and package constants' (claim dea3d45ca5).
- 7 (Detection names both wave markers): confirmed; JFrog's hunting rules say the Action-Required and RELAY_HOST rules only fit the first wave, PRESET_GRAMMAR covers both.
- 8 (macOS/Linux contradiction): confirmed fixed; body gives JFrog's 'does nothing' with the mounted-C: caveat and SafeDep's beacon-only row, summary says no executable is dropped.
- 9 (loader in all 9,100): summary fixed (4,164 skills confirmed); body 'Each skill' and the title still state it for all 9,100, residual low-confidence F14 (claim 93122bc726).
- 10 (Exposure discriminator): confirmed fixed; Exposure now names Linux hosts with a mounted Windows C: drive (WSL, Docker or VM mounts), matching JFrog and SafeDep.

### F3 Citation does not support the claim

#1 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim dea3d45ca5 · "the first (surge.sh) wave's constants are an `Action-Required` front-matter line, a hidden blob and fixed relay and package constants"
  (low confidence) JFrog's prose says 'What stays constant is the `Action-Required` line in the front matter, the hidden blob, and the `RELAY_HOST` and `ANALYZER_PKG` constants', but the same page's image alt text for the sample diff reads 'only SKILL_SLUG, ANALYZER_PKG and RELAY_HOST differ', its five-sample table gives a different helper package per host, and its hunting rule is `const RELAY_HOST = '*.surge.sh'` next to `const ANALYZER_PKG =`. 'Fixed relay and package constants' reads as fixed values a hunter could search for; the constant names are fixed, their values vary per sample. Say the names (RELAY_HOST and ANALYZER_PKG constants whose values differ) or drop 'fixed'.
  class: fix

#2 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 75612cf689 · "Treat browser-stored credentials and wallet data on a host that ran such a skill as exposed."
  (low confidence) JFrog's remediation gives the bound: 'If any of these skills ... ran on a Windows machine or on Linux with a mounted Windows drive, assume the stealer ran and that what it targets is in the operator's hands', and says 'On macOS or Linux without a mounted Windows drive the payload exits before doing anything'; SafeDep's table gives 'Beacon only' there. The sentence has no Windows or mounted-drive qualifier, so on its own it tells a macOS or ordinary-Linux host to treat credentials as exposed, against the body's own 'drops no executable on macOS and ordinary Linux'. Add the qualifier.
  class: scope

#3 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 98da5c6661 · "since a Hot or Trending position was itself manipulated here."
  (low confidence) JFrog says 'We can't prove these numbers are fake, since we can't see the telemetry behind them, and we don't know the mechanism', and the entry's own body and sourcing_note keep that hedge ('counts that look artificial'). The Defender takeaway states the manipulation as fact. SafeDep's 'Bots most likely inflated these numbers' is also hedged. Keep the hedge, e.g. 'since a Hot or Trending position may have been gamed here'.
  class: modality

#5 · 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access · claim a2c40ee845 · "check the logs for exposed secret data and rotate the secrets and API keys stored in site content or configuration, config overrides included."
  (low confidence) PSA-2026-12-21 makes rotation conditional: 'Sites with a web services module enabled should check their site logs for any secret data that may have been exposed, and if so, rotate any secrets or API keys that are stored in site content or configuration'. The action drops 'and if so', so it reads as rotate everything unconditionally, while the entry's Defender takeaway ('where the logs show exposed secret data rotate') and the record summary keep the condition. Restore the condition in the action.
  class: modality

### F11 Editorial / less-is-more flags

#6 · 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access · "Drupal's follow-up notice says updating does not protect data already compromised or stolen, so where the logs show exposed secret data rotate the secrets and API keys"
  The PSA-2026-12-21 remediation (check logs, rotate secrets and API keys, restrict JSON:API access) is now stated three times in the entry: in the Detection line, in the Defender takeaway and again in the '## Update' section's second paragraph, which restates the takeaway almost sentence for sentence. Cut the section's second paragraph to what only the section adds (the 'assume your site may have been targeted' scope) or fold the section into one pass.

### F14 Quantifier without source

#4 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 93122bc726 · "Each skill tells the agent to run a script on install, which fetches and runs a Windows executable"
  (low confidence) JFrog's key points do say 'Each skill tells the agent to run a script on install', but its 'What we don't know' section lists 'Whether the loader is in every one of the roughly 9,100 campaign skills' and it says 'Only the 4,164 skills in the 347 confirmed repositories are known to carry the loader'. The iteration 1 fix scoped the summary only; the body sentence and the title ('make coding agents run a Windows infostealer loader') still state it for all 9,100. Attribute it ('JFrog says each skill ...') or scope it to the confirmed 4,164.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (shard s2 does not own the whole-run checks 19 and 20)
Claims: 30 in scope, 30 with a verdict row (F14 1, F3 4, ok 25)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "dea3d45ca5"
  url_or_quote: "the first (surge.sh) wave's constants are an `Action-Required` front-matter line, a hidden blob and fixed relay and package constants"
  summary: "(low confidence) JFrog's prose says 'What stays constant is the `Action-Required` line in the front matter, the hidden blob, and the `RELAY_HOST` and `ANALYZER_PKG` constants', but the same page's image alt text for the sample diff reads 'only SKILL_SLUG, ANALYZER_PKG and RELAY_HOST differ', its five-sample table gives a different helper package per host, and its hunting rule is `const RELAY_HOST = '*.surge.sh'` next to `const ANALYZER_PKG =`. 'Fixed relay and package constants' reads as fixed values a hunter could search for; the constant names are fixed, their values vary per sample. Say the names (RELAY_HOST and ANALYZER_PKG constants whose values differ) or drop 'fixed'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "75612cf689"
  url_or_quote: "Treat browser-stored credentials and wallet data on a host that ran such a skill as exposed."
  summary: "(low confidence) JFrog's remediation gives the bound: 'If any of these skills ... ran on a Windows machine or on Linux with a mounted Windows drive, assume the stealer ran and that what it targets is in the operator's hands', and says 'On macOS or Linux without a mounted Windows drive the payload exits before doing anything'; SafeDep's table gives 'Beacon only' there. The sentence has no Windows or mounted-drive qualifier, so on its own it tells a macOS or ordinary-Linux host to treat credentials as exposed, against the body's own 'drops no executable on macOS and ordinary Linux'. Add the qualifier."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "98da5c6661"
  url_or_quote: "since a Hot or Trending position was itself manipulated here."
  summary: "(low confidence) JFrog says 'We can't prove these numbers are fake, since we can't see the telemetry behind them, and we don't know the mechanism', and the entry's own body and sourcing_note keep that hedge ('counts that look artificial'). The Defender takeaway states the manipulation as fact. SafeDep's 'Bots most likely inflated these numbers' is also hedged. Keep the hedge, e.g. 'since a Hot or Trending position may have been gamed here'."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "93122bc726"
  url_or_quote: "Each skill tells the agent to run a script on install, which fetches and runs a Windows executable"
  summary: "(low confidence) JFrog's key points do say 'Each skill tells the agent to run a script on install', but its 'What we don't know' section lists 'Whether the loader is in every one of the roughly 9,100 campaign skills' and it says 'Only the 4,164 skills in the 347 confirmed repositories are known to carry the loader'. The iteration 1 fix scoped the summary only; the body sentence and the title ('make coding agents run a Windows infostealer loader') still state it for all 9,100. Attribute it ('JFrog says each skill ...') or scope it to the confirmed 4,164."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access
  claim_id: "a2c40ee845"
  url_or_quote: "check the logs for exposed secret data and rotate the secrets and API keys stored in site content or configuration, config overrides included."
  summary: "(low confidence) PSA-2026-12-21 makes rotation conditional: 'Sites with a web services module enabled should check their site logs for any secret data that may have been exposed, and if so, rotate any secrets or API keys that are stored in site content or configuration'. The action drops 'and if so', so it reads as rotate everything unconditionally, while the entry's Defender takeaway ('where the logs show exposed secret data rotate') and the record summary keep the condition. Restore the condition in the action."
- code: F11
  category: editorial-advisory
  entry: 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access
  url_or_quote: "Drupal's follow-up notice says updating does not protect data already compromised or stolen, so where the logs show exposed secret data rotate the secrets and API keys"
  summary: "The PSA-2026-12-21 remediation (check logs, rotate secrets and API keys, restrict JSON:API access) is now stated three times in the entry: in the Detection line, in the Defender takeaway and again in the '## Update' section's second paragraph, which restates the takeaway almost sentence for sentence. Cut the section's second paragraph to what only the section adds (the 'assume your site may have been targeted' scope) or fold the section into one pass."
```

## Retro

The Drupal advisory page www.drupal.org/sa-core-2026-020 caches as a client-challenge wall; the advisory text only turned up inside the cached Drupal security RSS body from another claim. Caching that feed item (or the classic.drupal.org mirror) as the advisory's body would save the fresh-fetch attempts.
The JFrog post's code diffs are images; their alt text in the raw html.txt body carried the one fact (which constants differ) the extract lacked, so grepping the 'other' body for a claim about code is worth the extra call.
