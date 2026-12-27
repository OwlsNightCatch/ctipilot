# 0073. Six public sources feed one row, GitHub without a token

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decision D1 of 2026-12-27), platform review session of 2026-12-27 (design and defaults)

## Context

The stream read the CVE list, CISA KEV and EPSS. ENISA's EUVD, Microsoft's update guide and GitHub's advisories were read by research agents only, so two tracks judged the same flaws. The operator decided on 2026-12-27: "Ensure that also ENISA and Microsoft and GitHub pages all relevant information flows into this stream and is parsed."

## Decision

Six sources give one row for each flaw. `tools/vuln.py watch` on GitHub's runners reads all six. A fire (`stream`) reads five: from the cloud container the agent proxy blocks `api.github.com/advisories` by policy, so there the source says "not reachable from this place", without an alarm. A row names who said what. Each source has its own cursor. One that fails leaves a hole and an old cursor, and the next read goes back to it. Only the CVE list and KEV make a read `source-unread`. EUVD leaves the slice of research agent S1, and S8 answers for EUVD and GitHub.

What each new source is read for, with its limits as built:

| Source | Adds | Limit |
|---|---|---|
| ENISA EUVD | Its word on exploitation, and a score where neither the record's author nor CISA gives one | Scores reach back 36 hours at most, exploitation the whole gap |
| Microsoft's update guide | Its word on exploitation, and that customers have nothing to do | Read from two days before the cursor. It gives no day of exploitation |
| GitHub Advisory Database | Reviewed advisories without a CVE id, as rows with their `GHSA-` id | It gives a CVE no score. Read by the watch only. 60 calls an hour for one address without a token |

**Defaults of the build session, which the operator may overrule:**

- **Q9:** "GitHub pages" means the reviewed advisories of the GitHub Advisory Database, not the security pages of single repositories.
- **No token is needed for GitHub.** The fires read it without a token or not at all, and a token changes nothing about a block by policy. `tools/vuln_feeds.py` sends `GITHUB_TOKEN` (else `GH_TOKEN`) when the environment has one, to `api.github.com` only. For the watch it is the token of the run itself, so no new secret exists (`docs/operator-patches.md`, item 8).
- **Q11** is settled in [0069](0069-google-news-and-vendor-advisories-feed-a-personal-non.md): the site may use these sources, and an instance judges the terms itself.

## Consequences

One place judges a flaw, and S1 loses 22.5 percent of the text of its slice. The gain in new facts is small. In the 30 days of the design's reading EUVD alone called 6 CVEs exploited, all with an entry already. EUVD's score decided no row. Microsoft called 4 exploited, each in KEV on the same or the next day. GitHub had 83 advisories without a CVE id, 4 of them critical. GitHub's advisories arrive with the watch, so a deployment without it does not have them unless its fires can reach GitHub. A runner's shared address can get a 403, and the next watch catches up. The marks of exploitation are not complete, and no text may say so.

## Alternatives rejected

- The scores of EUVD over any gap: the service answered 403 after about 190 calls in 90 seconds, so a cursor that fell far behind would never recover.
- OSV's bulk files: 185 MB for the list of changes, then one request for each advisory, without scores.
- GitHub's advisory database as a git repository: about 300,000 folders, and its records hold no scores.
- A token as a condition, or a secret of its own for the cloud runs: a read needs one or two calls, and in the cloud the proxy blocks the address with or without one.
- The security pages of single repositories: no list of them exists, and the reviewed advisories carry what concerns packages.
- The sources left with the research agents: the same flaw judged twice, by two rules.

## Reopen when

The watch has not read GitHub for a week, the proxy of the cloud container opens the address, EUVD or Microsoft changes its interface, or an advisory that only a repository's page carried turns out to be a critical or high miss.

## Links

CHANGELOG 4.166 · `tools/vuln_feeds.py`, `tools/vuln_sources.py`, `tools/plan_sweep.py` (`STREAM_SOURCES`) · `docs/vulnerability-layer.md` "Sources and what leaves the network" · `work/platform-review-2026-12-27/contracts.md` section 3, `lanes/w3-b.md`, `lanes/w3-d.md` · [0051](0051-the-vendor-s-own-list-is-read-where-the-cve-record-is-silent.md) (the lists for an organization's own products, unchanged) · [0052](0052-a-computed-run-between-two-fires-commits-its-state-to-main.md) (the run between fires, which reads the same six) · [0071](0071-every-cve-is-a-row-and-a-rule-chooses-the-leads.md)
