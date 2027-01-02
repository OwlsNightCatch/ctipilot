**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:35:19Z · ended_at=2027-01-02T05:38:56Z · duration_seconds=217

## Verification report: 2027-01-02T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 44 confirmed fixed: the Triage line is gone and the network item names the full path chatgpt.com/backend-api/wham/analytics-events/events, as Mooth prints it.
- 45 confirmed fixed: the takeaway now reads 'uncommitted changes or untracked files outside `.gitignore`', matching Mooth.
- 46 confirmed fixed: body and sourcing_note carry the 8 December disclosure as Lupovis reports it. The leak-site listing the log says was added is not in either text; the finding did not require it.
- 47 confirmed: Exposure and takeaway cover the own-API client secrets and the SharePoint search; the new Exposure wording is muddled (advisory F11).
- 48 confirmed fixed: 'if enabled', 'with Dataverse activity logging on' and the download baseline match the page.
- 49 confirmed fixed: 26.1218.102019 is named as the tested build and 26.601.20914 of 2 June 2026 rests on the issue (comment of 1 January, advisory F11).
- 50 confirmed fixed: headline says uncommitted Git changes and untracked files and that OpenAI says it disabled the feature.

### F8 Needs more research

#1 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "**Defender takeaway:** rotate app secrets that read Graph, SharePoint, Power BI or Dataverse tenant-wide and client secrets for your own APIs, prefer certificates or managed identities, restrict sign-ins by location"
  The one Power BI control the page gives is missing: 'Check the tenant setting that lets service principals use the Power BI APIs, and limit it to one security group.' Power BI was the largest source in the ledger. It changes a configuration decision that holds even if a secret leaks again. The body is past its 220-word bound, so replace: swap 'prefer certificates or managed identities' for 'limit which service principals may use the Power BI APIs to one security group' (same Lupovis page).
  class: actions

### F11 Editorial / less-is-more flags

#2 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "**Exposure:** ... and APIs that issue client-credentials tokens for hard-coded secrets"
  Reads as a property of the API, which no tenant can test. The page says the attacker's scripts held the hard-coded id and secret ('Finding them in an attacker's script means they leaked'). Say 'and own APIs that issue client-credentials tokens, if those secrets sit in code, configuration or documents'.

#3 · 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked · "A second user reproduced it on a clean Linux ARM64 install and dates the earliest build with the upload to 26.601.20914 of 2 June 2026"
  The build date is in a follow-up comment posted 2027-01-01, not in the 31 December report, and it says 'earliest verified release containing the dedicated raw-diff analytics implementation' (code inspection, no upload observed). Say 'and in a 1 January follow-up found the upload code from 26.601.20914 of 2 June 2026'.
  class: date

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 2)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (ok 34)

### Findings summary (machine-readable)

```yaml
- code: "F8"
  category: "needs-more-research"
  class: "actions"
  entry: "2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data"
  url_or_quote: "**Defender takeaway:** rotate app secrets that read Graph, SharePoint, Power BI or Dataverse tenant-wide and client secrets for your own APIs, prefer certificates or managed identities, restrict sign-ins by location"
  summary: "The one Power BI control the page gives is missing: 'Check the tenant setting that lets service principals use the Power BI APIs, and limit it to one security group.' Power BI was the largest source in the ledger. It changes a configuration decision that holds even if a secret leaks again. The body is past its 220-word bound, so replace: swap 'prefer certificates or managed identities' for 'limit which service principals may use the Power BI APIs to one security group' (same Lupovis page)."
- code: "F11"
  category: "editorial-advisory"
  entry: "2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data"
  url_or_quote: "**Exposure:** ... and APIs that issue client-credentials tokens for hard-coded secrets"
  summary: "Reads as a property of the API, which no tenant can test. The page says the attacker's scripts held the hard-coded id and secret ('Finding them in an attacker's script means they leaked'). Say 'and own APIs that issue client-credentials tokens, if those secrets sit in code, configuration or documents'."
- code: "F11"
  category: "editorial-advisory"
  class: "date"
  entry: "2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked"
  url_or_quote: "A second user reproduced it on a clean Linux ARM64 install and dates the earliest build with the upload to 26.601.20914 of 2 June 2026"
  summary: "The build date is in a follow-up comment posted 2027-01-01, not in the 31 December report, and it says 'earliest verified release containing the dedicated raw-diff analytics implementation' (code inspection, no upload observed). Say 'and in a 1 January follow-up found the upload code from 26.601.20914 of 2 June 2026'."
```

## Retro

The brief quotes iteration 1 findings 44-50 but their records sit in verification.iter1.s5.findings.yaml, not s4; I opened the wrong file first.
Naming that file in the brief's Deltas header would save a round trip.
