**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:18:59Z · ended_at=2027-01-02T05:23:20Z · duration_seconds=261

## Verification report: 2027-01-02T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#2 · 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked · claim 5720f57c46 · "if secrets sat in modified or non-ignored files of a repository opened in the app since June, treat them as sent to OpenAI"
  Mooth lists 'Uncommitted edits to tracked code, files created or modified outside ChatGPT, and any untracked files outside `.gitignore`'. 'Non-ignored files' also covers every committed, unchanged file, so a reader would rotate far more than was sent. Fix: 'in uncommitted changes or in untracked files outside `.gitignore`'.
  class: scope

#3 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · claim 89b55fc25e · "The insurer is not named and no second account of the intrusion was found."
  The one cited page reports a second account: the insurer 'disclosed on 8 December 2026 an incident on cloud-hosted customer support systems' (names, addresses, emails, some bank and national register numbers), and a leak-site listing on 28 December. The entry leaves the victim disclosure out entirely and says none was found. Fix: sourcing_note 'Single source for the agent analysis: Lupovis, from files it obtained. The insurer is not named; Lupovis says it disclosed an incident on cloud-hosted customer support systems on 8 December 2026.', plus that one sentence in the body.
  class: attribution

### F4 Unsupported / hallucinated facts

#1 · 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked · claim 95801577ef · "**Triage:** the endpoint also receives ordinary product events, so only events of type `codex_turn_diff_event` carry workspace content."
  No cited page says the endpoint receives ordinary product events or that only this event type carries workspace content. Mooth names product telemetry (`logProductEvent`) as a separate sender that honours the opt-out and never says it posts there. Fix: drop the line, or use Mooth's own discriminator (the native path `/backend-api/codex/analytics-events/events` got no requests, the diff goes to `/backend-api/wham/analytics-events/events`) and name that full path in the Network telemetry item.
  class: scope

### F8 Needs more research

#4 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "**Exposure:** Microsoft 365, Power BI and Dataverse tenants whose app registrations hold client secrets with tenant-wide read rights"
  Route 1 is missing from Exposure and takeaway: scripts 'ask the insurer's own login service for an OAuth 2.0 token with the client credentials grant. The client id and secret are hard-coded'. A body running its own OAuth login service and API gateway is exposed and gets no task. Fix: add 'client secrets for your own APIs' to both lines. The takeaway can also carry the page's own check (search SharePoint for scripts with secrets and files named with the word for password).
  class: scope

#5 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "Application logs: Microsoft Graph activity logs showing one app walking every group's drives and lists / Audit logs: app-only SharePoint downloads as `app@sharepoint`, ... and Dataverse bulk reads"
  The page's conditions are dropped: 'If Microsoft Graph activity logs are enabled' and 'Turn on Dataverse auditing and activity logging'. A tenant without them searches, finds nothing and can read that as clean. The SharePoint item also lacks the page's baseline ('A few hundred downloads by an app in an afternoon, spread across sites'), so every app-only download matches. Fix: 'if enabled', 'with Dataverse activity logging on', and the baseline.
  class: modality

#6 · 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked · "In ChatGPT Desktop 26.1218.102019, any conversation inside a local Git repository sent a `codex_turn_diff_event`"
  The first sentence can be read as one affected build. The cited issue's reporter later checked seven releases: 'The earliest verified release containing the dedicated raw-diff analytics implementation was `26.601.20914` (June 2, 2026)'. This bounds which installs and repositories to review. Fix: call 26.1218.102019 the tested build and give 26.601.20914 of 2 June 2026 (as the reporter's finding) in place of the yearless 'since June' in the takeaway.
  class: version

### F11 Editorial / less-is-more flags

#7 · 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked · "ChatGPT Desktop sent uncommitted code and local files to OpenAI despite opt-outs; OpenAI says it is disabled"
  'Local files' reads as any file on the machine, while the pages limit it to files in a Git repository opened in the app; 'it is disabled' has no clear antecedent. Fix: 'uncommitted Git changes and untracked files ... OpenAI says it disabled the feature'.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 3, advisory: 1)

Coverage: no missed angle found for these two entries (run record and whole-run checks 19 and 20 belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F3 2, F4 1, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked
  claim_id: "95801577ef"
  url_or_quote: "**Triage:** the endpoint also receives ordinary product events, so only events of type `codex_turn_diff_event` carry workspace content."
  summary: "No cited page says the endpoint receives ordinary product events or that only this event type carries workspace content. Mooth names product telemetry (`logProductEvent`) as a separate sender that honours the opt-out and never says it posts there. Fix: drop the line, or use Mooth's own discriminator (the native path `/backend-api/codex/analytics-events/events` got no requests, the diff goes to `/backend-api/wham/analytics-events/events`) and name that full path in the Network telemetry item."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked
  claim_id: "5720f57c46"
  url_or_quote: "if secrets sat in modified or non-ignored files of a repository opened in the app since June, treat them as sent to OpenAI"
  summary: "Mooth lists 'Uncommitted edits to tracked code, files created or modified outside ChatGPT, and any untracked files outside `.gitignore`'. 'Non-ignored files' also covers every committed, unchanged file, so a reader would rotate far more than was sent. Fix: 'in uncommitted changes or in untracked files outside `.gitignore`'."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data
  claim_id: "89b55fc25e"
  url_or_quote: "The insurer is not named and no second account of the intrusion was found."
  summary: "The one cited page reports a second account: the insurer 'disclosed on 8 December 2026 an incident on cloud-hosted customer support systems' (names, addresses, emails, some bank and national register numbers), and a leak-site listing on 28 December. The entry leaves the victim disclosure out entirely and says none was found. Fix: sourcing_note 'Single source for the agent analysis: Lupovis, from files it obtained. The insurer is not named; Lupovis says it disclosed an incident on cloud-hosted customer support systems on 8 December 2026.', plus that one sentence in the body."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data
  url_or_quote: "**Exposure:** Microsoft 365, Power BI and Dataverse tenants whose app registrations hold client secrets with tenant-wide read rights"
  summary: "Route 1 is missing from Exposure and takeaway: scripts 'ask the insurer's own login service for an OAuth 2.0 token with the client credentials grant. The client id and secret are hard-coded'. A body running its own OAuth login service and API gateway is exposed and gets no task. Fix: add 'client secrets for your own APIs' to both lines. The takeaway can also carry the page's own check (search SharePoint for scripts with secrets and files named with the word for password)."
- code: F8
  category: needs-more-research
  class: modality
  entry: 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data
  url_or_quote: "Application logs: Microsoft Graph activity logs showing one app walking every group's drives and lists / Audit logs: app-only SharePoint downloads as `app@sharepoint`, ... and Dataverse bulk reads"
  summary: "The page's conditions are dropped: 'If Microsoft Graph activity logs are enabled' and 'Turn on Dataverse auditing and activity logging'. A tenant without them searches, finds nothing and can read that as clean. The SharePoint item also lacks the page's baseline ('A few hundred downloads by an app in an afternoon, spread across sites'), so every app-only download matches. Fix: 'if enabled', 'with Dataverse activity logging on', and the baseline."
- code: F8
  category: needs-more-research
  class: version
  entry: 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked
  url_or_quote: "In ChatGPT Desktop 26.1218.102019, any conversation inside a local Git repository sent a `codex_turn_diff_event`"
  summary: "The first sentence can be read as one affected build. The cited issue's reporter later checked seven releases: 'The earliest verified release containing the dedicated raw-diff analytics implementation was `26.601.20914` (June 2, 2026)'. This bounds which installs and repositories to review. Fix: call 26.1218.102019 the tested build and give 26.601.20914 of 2 June 2026 (as the reporter's finding) in place of the yearless 'since June' in the takeaway."
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked
  url_or_quote: "ChatGPT Desktop sent uncommitted code and local files to OpenAI despite opt-outs; OpenAI says it is disabled"
  summary: "'Local files' reads as any file on the machine, while the pages limit it to files in a Git repository opened in the app; 'it is disabled' has no clear antecedent. Fix: 'uncommitted Git changes and untracked files ... OpenAI says it disabled the feature'."
```

## Retro

Small shard: five cached pages decided every claim; the whole-page reads of the four long ones were the main cost.
Issue-comment authorship needed the raw page; a cached text that keeps comment author names would save that step.
