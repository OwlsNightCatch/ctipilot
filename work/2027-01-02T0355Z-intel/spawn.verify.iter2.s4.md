# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-02T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-02T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2027-01-02T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-02T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked.md
  - entries/2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data.md
- Run record: runs/2027-01-02/2027-01-02T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py, last run in gate.log):
  - summary: 89 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-02T0355Z-intel/verification.iter1*.findings.yaml and work/2027-01-02T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 44. F4 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked: No cited page says the endpoint receives ordinary product events or that only this event type carries workspace content. Mooth names product telemetry (`logProductEvent`) as a separate sender that honours the opt-out and never says it post… | applied: Triage line cut; Detection names the full endpoint path | now: (the sentence no longer stands)
- 45. F3 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked: Mooth lists 'Uncommitted edits to tracked code, files created or modified outside ChatGPT, and any untracked files outside `.gitignore`'. 'Non-ignored files' also covers every committed, unchanged file, so a reader would rotate far more th… | applied: "uncommitted changes or untracked files outside `.gitignore`" | now: "**Defender takeaway:** if secrets sat in uncommitted changes or untracked files outside `.gitignore` of a repository opened in the app since 2 June 2026, treat them as sent to OpenAI and decide on rotation."
- 46. F3 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data: The one cited page reports a second account: the insurer 'disclosed on 8 December 2026 an incident on cloud-hosted customer support systems' (names, addresses, emails, some bank and national register numbers), and a leak-site listing on 28… | applied: victim disclosure and leak-site listing added to body and sourcing_note, with no link to the agent's operator | now: "Single source for the agent analysis: Lupovis, from files it obtained. The insurer is not named; Lupovis says it disclosed an incident on cloud-hosted customer support systems on 8 December 2026."
- 47. F8 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data: Route 1 is missing from Exposure and takeaway: scripts 'ask the insurer's own login service for an OAuth 2.0 token with the client credentials grant. The client id and secret are hard-coded'. A body running its own OAuth login service and… | applied: Exposure and takeaway add the insurer's own API client secrets and the SharePoint search | now: "**Exposure:** Microsoft 365, Power BI and Dataverse tenants whose app registrations hold client secrets with tenant-wide read rights, and APIs that issue client-credentials tokens for hard-coded secrets ("
- 48. F8 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data: The page's conditions are dropped: 'If Microsoft Graph activity logs are enabled' and 'Turn on Dataverse auditing and activity logging'. A tenant without them searches, finds nothing and can read that as clean. The SharePoint item also lac… | applied: "if enabled", activity logging and the download baseline restored | now: (no claim row held the quoted text: check the file)
- 49. F8 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked: The first sentence can be read as one affected build. The cited issue's reporter later checked seven releases: 'The earliest verified release containing the dedicated raw-diff analytics implementation was `26.601.20914` (June 2, 2026)'. Th… | applied: tested build named; 26.601.20914 of 2 June 2026 as the issue reporter's finding | now: "In the tested ChatGPT Desktop build, 26.1218.102019, any conversation inside a local Git repository sent a `codex_turn_diff_event` with up to 1 MiB of plaintext diffs per turn, past both the training and the analytics o…"
- 50. F11 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked: 'Local files' reads as any file on the machine, while the pages limit it to files in a Git repository opened in the app; 'it is disabled' has no clear antecedent. Fix: 'uncommitted Git changes and untracked files ... OpenAI says it disable… | applied: headline says uncommitted Git changes and untracked files, OpenAI disabled the feature | now: "ChatGPT Desktop sent uncommitted Git changes and untracked files despite opt-outs; OpenAI says it disabled the feature"

## Notes from the main agent

- Apple support pages 149227 and 149230 state no publication date in their metadata; their text shows "Released October 26, 2026".
- The StepSecurity page's metadata states no date; its text shows January 1, 2027.
- verify_in_this_iteration: the new Rocket.Chat paragraph on GHSA-275v-8m8g-q3wq against that advisory.
- verify_in_this_iteration: the rewritten Detection block and takeaway of the Lupovis Rhysida entry against the Lupovis post.
- The declined finding of iteration 1: `fixed_versions` cannot be added to the Keycloak entry, which was first published without these keys (the record tool refuses them).
