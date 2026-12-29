**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:48:46Z · ended_at=2026-12-29T05:53:19Z · duration_seconds=273

## Verification report: 2026-12-29T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- #1 W3C summary date: confirmed fixed (W3C update: 'On 26 December 2026 we discovered a secondary intrusion').
- #2 W3C change line: confirmed fixed (dates discovery, names CVE-2026-161211, matches GHSA).
- #6 W3C revision naming: section names the post's update and the advisory's 28 December update (GHSA updated 2026-12-28). The main-analysis sentence added this fire still does not name the update (F11).
- #9 HaloPSA order: confirmed fixed (copy and backup before, checks after upgrading, as Halo's guide says).
- #10 HaloPSA Triage citation: Huntress added and carries the renderer behaviour. The line still drops the guide's non-browser and 2xx conditions (new F3).
- #11 HaloPSA IIS bullet: confirmed fixed, Halo's guide carries the paths, the three-request order and the conditions.
- #13 HaloPSA Huntress web-log pattern: confirmed (hedged 'possibly', two POST /api/Tickets requests, 201).
- #14 HaloPSA record summary: confirmed, it now states logs and backup, checks after upgrading, SQL hardening and portal logins. The 'unchanged' CHECK flag points at the section text, not the record summary.

### F3 Citation does not support the claim

#1 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 2b418867fa · "A clean result does not rule compromise out: the tool deletes its traces ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit))"
  The cited guide says 'The tool can delete what it created and put the settings back' and 'Its clean-up works through Halo, so it does not touch the request logs'. 'Deletes its traces' drops 'can' and widens it to all traces, so a reader may think the IIS evidence the bullet above relies on is wiped. Write: 'the tool can delete what it created and restore settings, although not the request logs'.
  class: modality

#2 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 0dbbfc20e9 · "each of the three requests is normal alone; a renderer starting a shell, or the three together from one client, is the signal"
  Halo's guide makes the sign narrower: 'one client address, a few minutes apart, a client that is not a browser, and answers in the 200s'. The Triage line, whose job is to separate benign from hostile, drops the non-browser and success conditions, so normal admin work (ticket, email, template preview from one browser) would match. Write 'the three together from one non-browser client, answered 2xx'.
  class: scope

### F11 Editorial / less-is-more flags

#6 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "On 26 December it discovered a secondary intrusion of smaller scope and disabled more public services ... ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/))"
  The main-analysis sentence this fire added reports a 26 December event under a 21 December citation without naming the post's update (the section does). Start it 'An update to W3C's post says'.
  class: revision

#7 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "kind: exploited, line: W3C says it discovered a second, smaller intrusion on 26 December; the validator flaw now has CVE-2026-161211, fixed in 26.12.22."
  The change kind is 'exploited', but the delta reports no new exploitation of the flaw (the post does not tie the second intrusion to it) and asks nothing new of a team that already upgraded to 26.12.22. Make the record quiet (drop the change line), or change its kind so the second intrusion is not read as a further exploitation.
  class: exploitation

#8 · 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache · "Attackers exploited CVE-2026-90436 to copy customer data from Citrix's Endpoint Management cloud"
  Citrix reports one attacker ('an attacker gained unauthorized access ... and copied customer data'). Write 'An attacker exploited'.
  class: count

### F13 Analytical link as fact

#4 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 029d7fedfc · "Halo reported exploitation of some unpatched self-hosted HaloPSA servers (CVE-2026-160777, CVE-2026-160778)"
  (low confidence) The record summary puts both ids inside the exploitation sentence, but Halo reports exploitation of 'the zero-day vulnerability published yesterday' (singular), only VulnCheck's 160777 page shows its KEV listing, and cves[] marks 160778 patch-available only. A reader can take 160778 as exploited. Name only 160777 as the exploited one, or move 160778 to the 'also fixes' position.
  class: exploitation

#5 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 10180a2e60 · "exploitation of some unpatched self-hosted HaloPSA servers, whose flaws are now CVE-2026-160777 and CVE-2026-160778"
  (low confidence) Same ambiguity in the section: 'whose flaws are now' can read as both CVEs being exploited, which no cited page states for CVE-2026-160778. Fix together with the record summary.
  class: exploitation

### F18 Action-item discipline

#3 · 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache · claim d6cea88f3e · "then check servers that were reachable before the fix: web and proxy logs for requests carrying a SOAP Fault, and shells or download tools started by the Java process"
  Ordinary web and proxy access logs record method, path and status, not request bodies, and a SOAP Fault is in the body (bulletin: 'Deserialisation of an inbound SOAP fault'), so as written the log check returns nothing on a default setup. Name logs that keep request bodies (WAF or proxy body logging), and leave the process check as the one that works without them.
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 5)

Coverage: No missed angle check run (post-fix pass, whole-run checks belong to the first and confirmation passes).
Claims: 39 in scope, 39 with a verdict row (F13 2, F18 1, F3 2, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: "2b418867fa"
  url_or_quote: "A clean result does not rule compromise out: the tool deletes its traces ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit))"
  summary: "The cited guide says 'The tool can delete what it created and put the settings back' and 'Its clean-up works through Halo, so it does not touch the request logs'. 'Deletes its traces' drops 'can' and widens it to all traces, so a reader may think the IIS evidence the bullet above relies on is wiped. Write: 'the tool can delete what it created and restore settings, although not the request logs'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: "0dbbfc20e9"
  url_or_quote: "each of the three requests is normal alone; a renderer starting a shell, or the three together from one client, is the signal"
  summary: "Halo's guide makes the sign narrower: 'one client address, a few minutes apart, a client that is not a browser, and answers in the 200s'. The Triage line, whose job is to separate benign from hostile, drops the non-browser and success conditions, so normal admin work (ticket, email, template preview from one browser) would match. Write 'the three together from one non-browser client, answered 2xx'."
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache
  claim_id: "d6cea88f3e"
  url_or_quote: "then check servers that were reachable before the fix: web and proxy logs for requests carrying a SOAP Fault, and shells or download tools started by the Java process"
  summary: "Ordinary web and proxy access logs record method, path and status, not request bodies, and a SOAP Fault is in the body (bulletin: 'Deserialisation of an inbound SOAP fault'), so as written the log check returns nothing on a default setup. Name logs that keep request bodies (WAF or proxy body logging), and leave the process check as the one that works without them."
- code: F13
  category: analytical-link-as-fact
  class: exploitation
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: "029d7fedfc"
  url_or_quote: "Halo reported exploitation of some unpatched self-hosted HaloPSA servers (CVE-2026-160777, CVE-2026-160778)"
  summary: "(low confidence) The record summary puts both ids inside the exploitation sentence, but Halo reports exploitation of 'the zero-day vulnerability published yesterday' (singular), only VulnCheck's 160777 page shows its KEV listing, and cves[] marks 160778 patch-available only. A reader can take 160778 as exploited. Name only 160777 as the exploited one, or move 160778 to the 'also fixes' position."
- code: F13
  category: analytical-link-as-fact
  class: exploitation
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: "10180a2e60"
  url_or_quote: "exploitation of some unpatched self-hosted HaloPSA servers, whose flaws are now CVE-2026-160777 and CVE-2026-160778"
  summary: "(low confidence) Same ambiguity in the section: 'whose flaws are now' can read as both CVEs being exploited, which no cited page states for CVE-2026-160778. Fix together with the record summary."
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "On 26 December it discovered a secondary intrusion of smaller scope and disabled more public services ... ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/))"
  summary: "The main-analysis sentence this fire added reports a 26 December event under a 21 December citation without naming the post's update (the section does). Start it 'An update to W3C's post says'."
- code: F11
  category: editorial-advisory
  class: exploitation
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "kind: exploited, line: W3C says it discovered a second, smaller intrusion on 26 December; the validator flaw now has CVE-2026-161211, fixed in 26.12.22."
  summary: "The change kind is 'exploited', but the delta reports no new exploitation of the flaw (the post does not tie the second intrusion to it) and asks nothing new of a team that already upgraded to 26.12.22. Make the record quiet (drop the change line), or change its kind so the second intrusion is not read as a further exploitation."
- code: F11
  category: editorial-advisory
  class: count
  entry: 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache
  url_or_quote: "Attackers exploited CVE-2026-90436 to copy customer data from Citrix's Endpoint Management cloud"
  summary: "Citrix reports one attacker ('an attacker gained unauthorized access ... and copied customer data'). Write 'An attacker exploited'."
```

## Retro

The deltas 'now:' text for item 14 showed the section rather than the record summary it was about, which needed a second look.
The Citrix notice has no extract of its own (403), so it had to be cut from a 437 KB RSS body with a script; caching the single item as its own file would save that.
none other
