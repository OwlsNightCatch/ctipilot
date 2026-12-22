**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-22T04:36:52Z · ended_at=2026-12-22T04:42:09Z · duration_seconds=317

## Verification report: 2026-12-22T0355Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim e81e3acf69 · "what stays constant is an `Action-Required` line in the skill's front matter, a hidden blob and fixed relay and package constants in the helper script"
  JFrog's 'What stays constant is the Action-Required line in the front matter, the hidden blob, and the RELAY_HOST and ANALYZER_PKG constants' is said of the six surge.sh samples. The same page later says of the GitHub wave (347 repositories, 4,164 confirmed skills, more than half the campaign): 'No Action-Required line. SKILL.md looks clean' and 'The blob is new (6,080 characters ...), so anything keyed on the first wave's blob hash will miss it.' The clause drops that bound. Fix: scope the constants to the surge.sh wave and say the GitHub variant has no such line and a new blob (SafeDep's constant for it is a fake node_modules/@tsconfig/strictest/index.js containing PRESET_GRAMMAR).
  class: scope

#6 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim c7aa5e0852 · "on another server ZoomEye results grouped by prefecture identified 145 targets, two of them attacked successfully"
  JPCERT/CC: 'we identified 145 targeted servers, although the actual number may have been higher.' The clause drops the floor-count hedge. Also 'On several servers it investigated it found a prompt ... with a generated list of 10,000 target addresses and evidence of successful attacks against three' merges two scopes: JPCERT says 'On several of the servers we investigated, we found prompts and lists of targets', then describes one prompt and one server ('A list of IP addresses for 10,000 targeted servers had been generated on the server ... successful attacks against three of them'). Fix: 'at least 145 targets' and 'on one of them, a prompt ...'.
  class: modality

#7 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim b5d1c20c5e · "(low confidence) ASP.NET events 3005 (an unhandled HttpException in `w3wp.exe`) and 3007 (a compilation failure) in the Windows Application log match the creation of each staging folder to the second."
  (low confidence) Seqrite's executive summary does say 'Event ID 3005 / 3007 on /?x match DeviceHealth_<ID> folder creation to the exact second', but its own detail contradicts 'each' and the 3007 half: the wave table shows second folders created 1 to 2 seconds after the event record (Wave 2 event 12:04:14, DeviceHealth_3a44754aa0 at 12:04:16; Wave 3 00:04:54 and 00:04:55; Wave 4 10:25:24 and 10:25:25), the body ties only 3005 to 'the exact second these exceptions fired', and the two 3007 records it prints are dated 2026-12-11 21:37:16 UTC and 2026-12-14 10:25:22 UTC, not at any listed folder creation. Fix: attribute the match to Seqrite, limit it to the 3005 events and the first folder of each wave.
  class: scope

### F4 Unsupported / hallucinated facts

#2 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 62f4c9fddf · "the skill files themselves can be searched for the front-matter marker above"
  The Detection line offers an `Action-Required` front-matter search as the file-level hunt. JFrog says the GitHub-wave skills (the larger share of the 9,100) carry 'No Action-Required line', so that search misses them; the same JFrog sentence that says hunt names would miss samples also says the blob hash differs in the new wave. Same root cause as the e81e3acf69 finding. Fix: name the marker both pages give for the GitHub wave (a committed skills/<name>/node_modules/@tsconfig/strictest folder holding a PRESET_GRAMMAR loader, SafeDep 'Repository markers') beside the surge.sh one.
  class: scope

### F8 Needs more research

#5 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 1d4222c453 · "**Exposure:** Windows developer or administrator workstations where a coding agent installed a skill from skills.sh or a similar public directory"
  Both cited pages give the exposure discriminator the line drops: JFrog 'The payload continues on Windows, or on Linux if it can find a mounted Windows C: drive (WSL, Docker and VM mount points)'; SafeDep 'WSL, or Linux with a Windows drive mounted | Stealer can be dropped'. With 'ordinary Linux does nothing' in the body, a defender running the agent in WSL or a container with a mounted C: drive would read themselves out. Also 'or a similar public directory' is not in either page (the campaign is on skills.sh only). Fix: add the WSL / mounted-C: case, drop or flag the similar-directory extension as the entry's own inference.
  class: scope

### F9 Surface contradiction

#3 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 1753e11787 · "on macOS and ordinary Linux it does nothing (JFrog); summary: 'it does nothing on macOS and ordinary Linux'"
  JFrog says 'On macOS and ordinary Linux it does nothing.' SafeDep, cited two sentences later in the same entry, says its stage-1 table gives 'macOS or Linux, after 11:57 UTC on 21 Dec | Drops no .exe, sends your IP, hostname and username | Beacon only', and 'If the script ran after 11:57 UTC on 21 December, the attacker has your IP, hostname and username.' The entry (body and summary) states JFrog's version flatly and does not resolve it. SafeDep also says WSL or Linux with a Windows drive mounted 'Stealer can be dropped'. Fix: say the executable is not dropped on macOS and ordinary Linux but SafeDep saw a host/user beacon there, and keep JFrog's mounted-C: caveat.
  class: scope

### F11 Editorial / less-is-more flags

#8 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "techniques: [T1190, T1059.001, ... T1105]"
  The new section's JPCERT case describes Mimikatz runs (sekurlsa::logonpasswords; lsadump::sam, cache, secrets) and Hashcat password cracking, which the entry's techniques[] does not map (no T1003.001/T1003.002, no T1110.002). Advisory: add them if the main agent revises techniques, and declare the field in the record.

### F14 Quantifier without source

#4 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 90ca139f96 · "(low confidence) Each skill tells the coding agent to run a script on install that drops a two-stage Windows infostealer"
  (low confidence) JFrog's key points do say 'Each skill tells the agent to run a script on install', but its 'What we don't know' section says it does not know 'Whether the loader is in every one of the roughly 9,100 campaign skills' and 'Only the 4,164 skills in the 347 confirmed repositories are known to carry the loader'; 101 repositories were deleted unread and 639 surge.sh skills unanalysed. The body bounds this (347 repositories, handful analysed); the summary and the title's 'about 9,100 malicious' do not. Consider 'the skills JFrog examined' or naming the confirmed 4,164.
  class: scope

### Verdict

NEEDS_FIXES (truth: 3, editorial: 2, advisory: 3)

Coverage: no missed angle found (run-record checks 19 and 20 belong to shard s1; this shard's dedup lookup found LeaderboardCoup only on its own entry)
Claims: 32 in scope, 32 with a verdict row (F14 1, F3 3, F4 1, ok 27)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "e81e3acf69"
  url_or_quote: "what stays constant is an `Action-Required` line in the skill's front matter, a hidden blob and fixed relay and package constants in the helper script"
  summary: "JFrog's 'What stays constant is the Action-Required line in the front matter, the hidden blob, and the RELAY_HOST and ANALYZER_PKG constants' is said of the six surge.sh samples. The same page later says of the GitHub wave (347 repositories, 4,164 confirmed skills, more than half the campaign): 'No Action-Required line. SKILL.md looks clean' and 'The blob is new (6,080 characters ...), so anything keyed on the first wave's blob hash will miss it.' The clause drops that bound. Fix: scope the constants to the surge.sh wave and say the GitHub variant has no such line and a new blob (SafeDep's constant for it is a fake node_modules/@tsconfig/strictest/index.js containing PRESET_GRAMMAR)."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "62f4c9fddf"
  url_or_quote: "the skill files themselves can be searched for the front-matter marker above"
  summary: "The Detection line offers an `Action-Required` front-matter search as the file-level hunt. JFrog says the GitHub-wave skills (the larger share of the 9,100) carry 'No Action-Required line', so that search misses them; the same JFrog sentence that says hunt names would miss samples also says the blob hash differs in the new wave. Same root cause as the e81e3acf69 finding. Fix: name the marker both pages give for the GitHub wave (a committed skills/<name>/node_modules/@tsconfig/strictest folder holding a PRESET_GRAMMAR loader, SafeDep 'Repository markers') beside the surge.sh one."
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "1753e11787"
  url_or_quote: "on macOS and ordinary Linux it does nothing (JFrog); summary: 'it does nothing on macOS and ordinary Linux'"
  summary: "JFrog says 'On macOS and ordinary Linux it does nothing.' SafeDep, cited two sentences later in the same entry, says its stage-1 table gives 'macOS or Linux, after 11:57 UTC on 21 Dec | Drops no .exe, sends your IP, hostname and username | Beacon only', and 'If the script ran after 11:57 UTC on 21 December, the attacker has your IP, hostname and username.' The entry (body and summary) states JFrog's version flatly and does not resolve it. SafeDep also says WSL or Linux with a Windows drive mounted 'Stealer can be dropped'. Fix: say the executable is not dropped on macOS and ordinary Linux but SafeDep saw a host/user beacon there, and keep JFrog's mounted-C: caveat."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "90ca139f96"
  url_or_quote: "(low confidence) Each skill tells the coding agent to run a script on install that drops a two-stage Windows infostealer"
  summary: "(low confidence) JFrog's key points do say 'Each skill tells the agent to run a script on install', but its 'What we don't know' section says it does not know 'Whether the loader is in every one of the roughly 9,100 campaign skills' and 'Only the 4,164 skills in the 347 confirmed repositories are known to carry the loader'; 101 repositories were deleted unread and 639 surge.sh skills unanalysed. The body bounds this (347 repositories, handful analysed); the summary and the title's 'about 9,100 malicious' do not. Consider 'the skills JFrog examined' or naming the confirmed 4,164."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: "1d4222c453"
  url_or_quote: "**Exposure:** Windows developer or administrator workstations where a coding agent installed a skill from skills.sh or a similar public directory"
  summary: "Both cited pages give the exposure discriminator the line drops: JFrog 'The payload continues on Windows, or on Linux if it can find a mounted Windows C: drive (WSL, Docker and VM mount points)'; SafeDep 'WSL, or Linux with a Windows drive mounted | Stealer can be dropped'. With 'ordinary Linux does nothing' in the body, a defender running the agent in WSL or a container with a mounted C: drive would read themselves out. Also 'or a similar public directory' is not in either page (the campaign is on skills.sh only). Fix: add the WSL / mounted-C: case, drop or flag the similar-directory extension as the entry's own inference."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "c7aa5e0852"
  url_or_quote: "on another server ZoomEye results grouped by prefecture identified 145 targets, two of them attacked successfully"
  summary: "JPCERT/CC: 'we identified 145 targeted servers, although the actual number may have been higher.' The clause drops the floor-count hedge. Also 'On several servers it investigated it found a prompt ... with a generated list of 10,000 target addresses and evidence of successful attacks against three' merges two scopes: JPCERT says 'On several of the servers we investigated, we found prompts and lists of targets', then describes one prompt and one server ('A list of IP addresses for 10,000 targeted servers had been generated on the server ... successful attacks against three of them'). Fix: 'at least 145 targets' and 'on one of them, a prompt ...'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "b5d1c20c5e"
  url_or_quote: "(low confidence) ASP.NET events 3005 (an unhandled HttpException in `w3wp.exe`) and 3007 (a compilation failure) in the Windows Application log match the creation of each staging folder to the second."
  summary: "(low confidence) Seqrite's executive summary does say 'Event ID 3005 / 3007 on /?x match DeviceHealth_<ID> folder creation to the exact second', but its own detail contradicts 'each' and the 3007 half: the wave table shows second folders created 1 to 2 seconds after the event record (Wave 2 event 12:04:14, DeviceHealth_3a44754aa0 at 12:04:16; Wave 3 00:04:54 and 00:04:55; Wave 4 10:25:24 and 10:25:25), the body ties only 3005 to 'the exact second these exceptions fired', and the two 3007 records it prints are dated 2026-12-11 21:37:16 UTC and 2026-12-14 10:25:22 UTC, not at any listed folder creation. Fix: attribute the match to Seqrite, limit it to the 3005 events and the first folder of each wave."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "techniques: [T1190, T1059.001, ... T1105]"
  summary: "The new section's JPCERT case describes Mimikatz runs (sekurlsa::logonpasswords; lsadump::sam, cache, secrets) and Hashcat password cracking, which the entry's techniques[] does not map (no T1003.001/T1003.002, no T1110.002). Advisory: add them if the main agent revises techniques, and declare the field in the record."
```

## Retro

The Seqrite and JFrog pages are 47K and 56K characters; a per-claim grep did not carry the sections that bound a claim (JFrog 'What we don't know' and the GitHub-wave variant, Seqrite detail table), so the cost was reading them with sed. A scope passage tied to the claim's nearest heading would help.
A cves[] row that restates every vendor's fixed build is one claim; only the changed Siemens clause is checkable cheaply, the rest needs about ten living pages. Splitting such a row per vendor would let a pass check the changed clause alone.
none otherwise
