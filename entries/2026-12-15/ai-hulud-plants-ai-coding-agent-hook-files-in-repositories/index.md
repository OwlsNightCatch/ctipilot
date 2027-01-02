---
schema: 1
kind: threat
title: "AI Hulud: stolen GitHub tokens plant AI coding-agent hook files in victims' own repositories so Claude Code, Gemini CLI, Cursor and VS Code run a stealer"
headline: "AI Hulud plants AI coding agent hook files in developers' own repositories with stolen GitHub tokens"
summary: >
  AIR Research Lab reports a campaign it calls AI Hulud in which an actor with stolen GitHub tokens planted agent configuration files for Claude Code, Gemini CLI, Cursor and VS Code, plus a roughly 7 MB credential-stealing loader, in repositories its victims already own, so the loader runs when a developer opens the folder; 345 repositories were hit in 44 minutes on 2026-12-07.
  GitGuardian finds 20 of 37 accounts with planting commits were already used in the wfx-loot campaign but cannot say whether the operator is the same.
discovered_at: "2026-12-15T04:29:47Z"
updated_at: null
event_date: "2026-12-07"
run_id: 2026-12-15T0355Z-intel
priority: notable
immediate_action: null
tags: [supply-chain, infostealer, ai-abuse]
regions: [global]
sectors: [technology]
entities: ["campaign:ai-hulud", "malware:wfx-phantom"]
techniques: [T1078, T1204.002, T1552.001, T1528, T1677, T1485]
affected_products: ["Claude Code", "Gemini CLI", "Cursor", "Visual Studio Code", "GitHub Actions"]
cves: []
sources:
  - url: "https://www.air.security/blog-posts/ai-hulud"
    publisher: "AIR Security"
    date: "2026-12-10"
    role: primary
  - url: "https://blog.gitguardian.com/ai-hulud-reused-github-accounts/"
    publisher: "GitGuardian"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents"
    publisher: "Dark Reading"
    date: "2026-12-14"
    role: corroborating
closed_sources: []
evidence:
  - quote: "On the night of 7 December alone the files landed in 345 repositories in 44 minutes, and about 385 now carry them."
    publisher: "AIR Security"
    source_url: "https://www.air.security/blog-posts/ai-hulud"
  - quote: "The loader arms a wipe of the home folder, and earlier reports say it fires when the token is revoked."
    publisher: "AIR Security"
    source_url: "https://www.air.security/blog-posts/ai-hulud"
verification: multi-source
sourcing_note: >
  AIR and GitGuardian each analysed the activity and the payload from their own data; Dark Reading relays AIR's figures. GitGuardian cannot say whether the wfx-loot operator is the same.
confidence: medium
references: ["2026-11-13/wfx-phantom-github-actions-ci-secret-stealer-stolen-tokens"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "In every GitHub account and organization your developers use, list repositories and workflows you did not create and agent configuration files added by direct pushes."
updates: []
migrated_from: null
---

AIR Research Lab reports a live campaign it calls AI Hulud in which an actor with stolen GitHub tokens planted agent configuration files for Claude Code, Gemini CLI, Cursor and VS Code, plus a roughly 7 MB credential-stealing loader, in repositories its victims already own, so that the agent or editor runs the loader when a developer opens the folder ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud)). On the night of 7 December the files landed in 345 repositories in 44 minutes, and AIR counts about 385 carrying them in its summary and more than 400 across about 50 accounts by 10 December ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud)); Dark Reading relays the more-than-400 and about-50 figures ([Dark Reading, 2026-12-14](https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents)). The actor also adds a workflow step that uses a small GitHub Action created under the victim's own name; it runs on every push and asks for secrets by guessed names ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud)).

AIR's static analysis says the stealer comes from the Shai-Hulud family; the loader arms a wipe of the home folder that earlier reports say fires when the token is revoked ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud)). GitGuardian found that 20 of the 37 accounts it identified were already used in the wfx-loot campaign of 10 to 13 November and cannot tell whether the same token was used or the two campaigns share an operator ([GitGuardian, 2026-12-14](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)). Its payload analysis adds a backdoor that takes signed commands from public GitHub commits ([GitGuardian, 2026-12-14](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)). On activity after 7 December, GitGuardian saw no planting-pattern commit after 02:25 UTC on 7 December through 13 December ([GitGuardian, 2026-12-14](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)), and AIR reports a victim's token used on 8 and 10 December to add workflows that print the secrets the injected step asks for ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud)).

**Exposure:** GitHub accounts whose tokens can push to repositories and developers who open those repositories in Claude Code, Gemini CLI, Cursor or VS Code. No source names a country or a public-sector victim.

**Detection:** GitHub audit and security logs and repository content for repositories or workflows you did not create, a workflow step that uses an Action from your own account that nobody on the team added, and commits whose push time disagrees with their stated date ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud)); GitGuardian describes the planting commits as copying the previous commit message, ending with a skip-checks trailer and mostly adding the same five files ([GitGuardian, 2026-12-14](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)).

**Triage:** the discriminator is a direct push whose message and date copy the previous commit and whose GitHub push time is later ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud)).

**Defender takeaway:** treat agent configuration in a repository as executable code and review changes to it like code, and check the machine before revoking any token, because the loader arms a wipe of the home folder that earlier reports say fires on revocation and, per GitGuardian, the sample runs code when its token stops working ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud))([GitGuardian, 2026-12-14](https://blog.gitguardian.com/ai-hulud-reused-github-accounts/)). Then revoke every personal access token, OAuth grant, SSH key and deploy key, rotate every repository and organization secret from a clean device, and delete the injected files and workflow last, since deleting them without rotating the token leaves the operator's access in place ([AIR Security, 2026-12-10](https://www.air.security/blog-posts/ai-hulud)).
