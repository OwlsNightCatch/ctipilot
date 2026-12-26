---
schema: 1
kind: threat
title: "LeaderboardCoup: about 9,100 malicious AI-agent skills on skills.sh, 4,164 confirmed to make coding agents run a Windows infostealer loader"
headline: "LeaderboardCoup: malicious skills topped skills.sh's Hot list; 4,164 confirmed to carry a Windows infostealer loader"
summary: >
  JFrog Security Research counts about 9,100 malicious skills on skills.sh, on 33 surge.sh sites and in 448 GitHub "-kit" repositories, with install counts that look artificial lifting them to the top of its Hot and Trending lists. In the 4,164 skills JFrog confirmed, the coding agent is told to run a script on install that drops a two-stage Windows infostealer for browser passwords and cookies, wallet extension data and Steam and Roblox sessions, and drops no executable on macOS and ordinary Linux. JFrog says the directory's audits did not stop the campaign.
discovered_at: "2026-12-22T04:33:30Z"
updated_at: null
event_date: "2026-12-21"
run_id: 2026-12-22T0355Z-intel
priority: notable
immediate_action: null
tags: [supply-chain, infostealer, ai-abuse]
regions: [global]
sectors: [technology]
entities: ["campaign:leaderboardcoup-skills-sh-2026-12"]
techniques: [T1195.001, T1204.002, T1555.003, T1539]
affected_products: ["skills.sh agent-skill directory", "Claude Code", "Cursor", "OpenAI Codex"]
cves: []
sources:
  - url: "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/"
    publisher: "JFrog Security Research"
    date: "2026-12-21"
    role: primary
  - url: "https://safedep.io/blog/malicious-agent-skills-skills-sh-infostealer"
    publisher: "SafeDep"
    date: "2026-12-21"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Skills.sh security audits did not stop it."
    publisher: "JFrog Security Research"
    source_url: "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/"
verification: multi-source
sourcing_note: >
  JFrog's count and mechanism are its own analysis, and it states it cannot prove the install numbers are fake and confirmed the loader in a subset of the skills. SafeDep independently identified ten of the repositories and confirms the campaign's shape; no actor is named.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---
JFrog Security Research reports a campaign against skills.sh, a directory of agent skills (Markdown instruction files that coding agents such as Claude Code, Cursor and Codex read and act on), and counts about 9,100 malicious skills in total ([JFrog Security Research, 2026-12-21](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)). Of these, 3,778 sit on 33 free surge.sh sites and filled the top of the directory's Hot list with about 101 million installs in total, counts that look artificial, and 5,327 sit in 448 GitHub "-kit" repositories; JFrog read the helper file in 347 of those repositories and every one carries the loader, but it analysed only a handful of skills in full and says it cannot prove the install numbers are fake ([JFrog Security Research, 2026-12-21](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)). The top of the Trending (24h) and Hot lists was almost entirely filled with these skills, so the directory's own recommendation pointed at the campaign, and the fakes took the names of popular genuine skills ([JFrog Security Research, 2026-12-21](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)).

JFrog says each skill tells the agent to run a script on install, and in the 4,164 skills it confirmed that script fetches and runs a Windows executable, a two-stage infostealer for browser passwords and cookies, wallet extension data and Steam and Roblox sessions that reads its server address from an Ethereum smart contract ([JFrog Security Research, 2026-12-21](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)). JFrog says it does nothing on macOS and ordinary Linux unless a mounted Windows C: drive is found ([JFrog Security Research, 2026-12-21](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)); SafeDep adds that from 11:57 UTC on 2026-12-21 the first stage on macOS or Linux drops no executable but sends the host's IP address, hostname and username ([SafeDep, 2026-12-21](https://safedep.io/blog/malicious-agent-skills-skills-sh-infostealer)). JFrog says "Skills.sh security audits did not stop it", most malicious skills were unscanned, a new GitHub wave was still running on 2026-12-21, and it reported the campaign to skills.sh and surge.sh ([JFrog Security Research, 2026-12-21](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)). SafeDep independently identified ten of the campaign's repositories, all created that morning by throwaway accounts ([SafeDep, 2026-12-21](https://safedep.io/blog/malicious-agent-skills-skills-sh-infostealer)).

JFrog advises against hunting on skill or file names, which differ between samples; the first (surge.sh) wave's constants are an `Action-Required` front-matter line, a hidden blob and relay-host and helper-package constants whose values differ between samples, while the GitHub wave has no such line and a new blob ([JFrog Security Research, 2026-12-21](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)). SafeDep's GitHub-wave marker is a committed fake TypeScript-config npm package under the skill's `node_modules` folder whose entry file decodes and runs a roughly 6,000-character string ([SafeDep, 2026-12-21](https://safedep.io/blog/malicious-agent-skills-skills-sh-infostealer)).

**Exposure:** Windows developer or administrator workstations, and Linux hosts with a mounted Windows C: drive (WSL, Docker or VM mounts), where a coding agent installed a skill from skills.sh; whether Swiss public-sector developers are affected is not reported.

**Detection:** process telemetry on agent-spawned script and node processes that start network downloads and write executables in user-writable paths, outbound calls to public Ethereum RPC endpoints from such hosts, and file reads of browser credential stores by processes the agent started; skill folders can be searched for the two wave markers above. On a Windows host, or a Linux host with a mounted Windows drive, that ran such a skill, treat browser-stored credentials and wallet data as exposed ([JFrog Security Research, 2026-12-21](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)).

**Defender takeaway:** allow-list skill sources for coding agents instead of installing from a directory's ranking, since a Hot or Trending position may itself have been gamed here.
