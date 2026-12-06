---
name: Source attribution on shared hosts and two health-check false flags
description: Why a github.com link counts only for the source's own account, why host fallback picks the longest shared path, and why CrowdStrike and Trellix no longer sit on the UNSOLVED list
type: project
---

Platform review, 2026-12-06. Keep these rules when editing the site's source annotation, run_summary's promotion or source_health.

**Shared hosts match by account (`content_model.cites_source`).** On github.com, gitlab.com, medium.com, x.com and the other hosts in `content_model.SHARED_HOSTS`, a cited URL belongs to a source only when its first path segment is the source's own account (raw.githubusercontent.com and gist.github.com count as github.com). Before this, every github.com link went to the honeypot-data repository (107 "citing entries", really one), and run_summary promoted zammad-github-advisories (one own-account run) and unit42-timely-threat-intel (two) on unrelated repositories. Both went back to candidate. Candidates stay in the sweep (`plan_sweep` probes active and candidate), so the status is honest at no coverage cost.

**Host fallback picks the most shared path** (site `_resolve_source_id`): same host before a parent domain, then the most leading path segments in common. cisa.gov has four records, and alerts and ICS advisories had counted toward the KEV catalogue because its URL is longest.

**Health check, two false repair orders cleared.**
- A titles-only feed on the same host as the record's page is judged by the page's vocabulary (`_page_backs_feed`). CrowdStrike's all-blog feed is product titles, its counter-adversary category page is the research. A feed on another host never borrows the verdict. The probe keeps the dated feed: the category page's link parse picks up site navigation.
- On a webfetch record, "The read operation timed out" (connect succeeded, host stalls the container) is a wall like a 403 or a reset, and the wall check has 50 s so fetch_source can report it. Trellix moved from bridge to webfetch.
- Sophos stays flagged by design: its page stalls the container and its feed works only some of the time. Not a code defect.

**Ops tile shows the median run duration.** Early audit records carry multi-day wall-clock from resumed sessions and run records are immutable.
