# Lane B: collection and discovery

**Verdict: holds with changes.** Collection finds the signal. All 36 reference items reached a fire's files. Triage and one pause cost the time, not the sources and not the daily schedule.

Marks: **[M]** measured, **[J]** judged. Times are UTC. Scripts: `work/architecture-challenge-2026-12-26/scratch/B/` (paths inside point to `/tmp/ac-B`, now deleted, so they need the inputs fetched again).

## Standard

- Plain recall and latency against lists the fires did not write.
- FIRST CTI SIG curriculum, read on 2026-12-26: [source evaluation](https://www.first.org/global/sigs/cti/curriculum/source-evaluation), [methods](https://www.first.org/global/sigs/cti/curriculum/methods-methodology), [PIR](https://www.first.org/global/sigs/cti/curriculum/pir).
  - It asks for a reliability letter and a credibility number for each source and item. The platform does that (ADR 0010).
  - It names Direction and Collection as steps of the cycle, and wants output that is timely and gives a decision.
  - I found no chapter on collection planning in the curriculum or the program pages. A phrase search for collection plan, management, gap or requirement met nothing. So no judgment here rests on a collection-planning standard.

## Question 1. Recall and latency

### Reference set

Windows: W1 is 12-07 to 12-13, W2 is 12-14 to 12-20. Outside lists read directly:

- CISA KEV.
- The Swiss NCSC Cyber Security Hub, CERT-FR alerts, BSI WID "kritisch", CERT.at warnings, NCSC-NL high/high, CERT-EU, CSIRT Italia.
- PSIRT lists of Microsoft, Cisco, Google Chrome, Fortinet, Oracle, Apple and Siemens.
- Not read: Broadcom, Citrix and Apache pages (Citrix returned a script shell, the other two were not tried). The CERT lists stand in. Linux and GitHub rank in the top ten by entries but have no PSIRT list of this kind, so I left them out.
- NCSC-UK's feed held nothing in the windows. CERT-PL and CCN-CERT were not compared.

Bar for the core set **[J]**: an outside authority says exploited, or an alert-grade list rates it critical and it is reachable without login in the default setup, in a product a public body may run. One judge, no second rater.

### Result **[M]**

| | Items | Reached a fire's files | Entry today | No entry |
|---|---|---|---|---|
| Core set | 36 | 36 | 33 (92%) | 3 |
| KEV additions, CVE ids of 2026 | 35 | 35 | 33 | 2 (F5 AI Guardrails, WhatsApp) |
| KEV additions, older CVE ids | 14 | 14 | 0 | 14, dropped in one line |
| NCSC-NL high/high and CERT-EU | 16 | 16 | 16 | 0 (`recall_check.py`) |

The three core items without an entry, all seen and dropped:

| Item | Outside signal | Drop reason |
|---|---|---|
| Exchange Server CVE-2026-118158 | Microsoft, 9.8. A mailed attachment is processed on the server. Nobody opens it | "Exploitation Less Likely", inside one line for the whole Patch Tuesday (`runs/2026-12-10/2026-12-10T0355Z-intel.md:2227`) |
| XWiki CVE-2026-152679 | Swiss NCSC post 13402: guest runs code, default component, proof of concept. BSI also rated an XWiki advisory critical on 12-18 | "same reasoning as Xen Orchestra" (12-22 run record) |
| Xen Orchestra CVE-2026-91974 | Swiss NCSC post 13401: root without login, proof of concept | "no exploitation or scanning and no known Swiss public-sector deployment" (12-22 run record) |

Borderline, kept apart: PaperCut (12-10 bulletin), PHP, Node.js, Airflow, Craft CMS, Cirrus Link, SharePoint CVE-2026-130196, Windows DNS, Windows Kerberos CVE-2026-132566, FG-IR-26-296, F5 AI Guardrails, WhatsApp, the 14 old KEV rows. The Patch Tuesday drop line names neither the DNS nor the Kerberos flaw.

- **PaperCut shows the price.** The Swiss NCSC warned on 12-10 at 08:43. A fire dropped it on 12-12 for "no exploitation stated". On 12-25 it became a `critical` entry for a zero-day campaign. PaperCut says the 12-10 releases do not include all the fixes, so an earlier entry would have helped with exposure, not closed the hole.
- **The same happens to incidents.** Abacus supplies ERP software to about 570 Swiss municipalities and cities. The incident became public on 12-09. Intel fires logged a drop in four run records (12-10, 12-11, 12-12, 12-15). The audit published it on 12-20. PD-11 (c) says a supplier incident counts "even when no customer is named yet".

### Latency **[M]**

19 core items had a new signal with a usable time (CVE record, vendor or Swiss NCSC time). Samba has only a day, set to 12:00. Exchange OWA is left out of the sums because the entry came before the first time I had. That leaves 18.

- Signal to `discovered_at`: median 22.2 h, mean 35.3 h, worst 120.2 h (Ivanti ITSM).
- Nine had no drop and no pause: median 9.2 h, worst 13.1 h.

| Cause | Hours of 635 | Share | Items |
|---|---|---|---|
| Dropped first | 334 | 53% | FortiWeb, NetScaler, Ivanti, ServiceNow, Keycloak, Samba |
| Waiting for the daily slot | 204 | 32% | all |
| No fire on 12-08 and 12-09 | 96 | 15% | TeamViewer, NemesIIS, HTTP.sys |

- `discovered_at` is not the time a reader sees. My attempt to measure the gap to "live" failed on a parse error. The two fires in the step ledger went live about 1.8 and 2.4 h after their start.
- Against the Swiss NCSC hub: 16 items stand in both. The store was first in 8. Median: 2.4 h behind the hub.

## Question 2. Sources

116 entries from intel fires since 12-01 could be tied to the source the agent names as "first seen at" **[M]**. It is the first source read, not the earliest published.

| Class | Active records | First for, of 116 | Critical or high, of 39 | Ledger attempts | Record ids that returned nothing |
|---|---|---|---|---|---|
| KEV and EUVD | 3 | 28 | 12 | 74 | 0 of 3 |
| National CERT, government | 37 | 14 | 6 | 840 | 30 of 58 |
| Vendor PSIRT | 46 | 10 | 9 | 456 | 32 of 70 |
| Research labs | 127 | 25 | 5 | 1345 | 88 of 170 |
| Press, breach trackers | 44 | 27 | 5 | 1266 | 16 of 72 |
| Press sweep (search) | none | 8 | 0 | not counted | not counted |
| Backlog, other | none | 4 | 2 | 76 | 6 of 16 |

- KEV and EUVD carry most per read. Research labs cost the most attempts per find.
- An attempt is often only a line for a feed the planner already called quiet. Those lines are about 8 KB a fire. Cutting them saves almost nothing, so I propose no source diet.
- 18 of 257 active records have a host that no entry ever cited. Some, like `hackernews`, are leads by design.

Events with thin or no cover:

- **A vendor's own incident notice** on a status page. ZeroTier was missed that way (yesterday's L5). `hn-incident-notices` was added for it and failed on its first fire (HTTP 502, `work/2026-12-26T0355Z-intel/probe.json`).
- **An advisory without a CVE id**, such as a GHSA. Yesterday's authentik case. No class covers it as a class.
- **Advisories behind a login.** Trellix was dropped on 12-15 for that reason and published a day later.
- **Closed or peer reports.** `intel/` holds only its README, so nothing arrives there.

## Question 3. Is a daily fire the right shape?

**Yes for a reader who works office hours. No for a team on call at night.**

Method **[M]**: 82 critical or high vulnerability entries since 09-01 with a CVE record within 48 h of the event date. I replayed schedules against the record times and assumed no drop and 2.2 h from start to live. 53 of the 82 records appeared between 15:00 and 21:59, the Swiss evening. "Extra wait" counts from the next Swiss office hour (07 to 17, weekdays) after the signal.

| Schedule | Signal to live, median | Extra office wait, mean | No extra wait |
|---|---|---|---|
| Daily 03:55 (today) | 12.0 h | 6.7 h | 69% |
| Daily 21:55 | 7.9 h | 9.8 h | 58% |
| 03:55 and 11:55 | 10.9 h | 4.0 h | 69% |
| 03:55 and 15:55 | 9.8 h | 6.7 h | 69% |
| Four a day | 4.9 h | 4.1 h | 69% |
| Start on signal, hourly poll, 1 h fire | 1.6 h | 2.0 h | 70% |

The 03:55 slot is well placed. It ends just before the Swiss morning. Six times the fires would not raise the 69%.

**The watch between fires starts no work.** `vuln.py watch` writes leads for the next fire, and ADR 0052 says so. The next fire reads the same CVE list itself. So the watch moves no entry forward. It changes the public lead list and makes a commit and a site build three times a day.

**Cost of an event-driven design**

- Daily fires with a 24 h gap: mean about $42 (20 fires since 12-04, `usage.json` estimates) **[M]**.
- Fit over 24 fires: about $6.9 fixed and $3.2 for each new or updated entry **[M]**. It is a rough line, not a price.
- One real case: `2026-12-02T2329Z-intel`, one new entry, $8.0, 28 minutes. Two other short-gap fires cost $11.0 and $18.5 for three updates each **[M]**.
- KEV gained rows on 8 of 14 days. One started fire for each such day is about 0.6 a day, near $5 a day, about 11% more **[J, from the numbers above]**.
- Open technical point: I found no described way in `docs/operating.md` to start a routine from a signal. Two fires at once would take the same window (ADR 0035).

## Question 4. Single points

| Point | What rests on it **[M]** | The day it fails |
|---|---|---|
| Google News | The only engine behind `news-search` (`tools/fetch_source.py:5005`). First source for 7 of about 20 Swiss incident or home entries in December | It happened on 12-10: 503 for almost every query. Agents fell back to WebSearch, which "cannot see same-day Swiss local press" (their note). Two findings files of 12-02 note partial failures |
| One daily start | Everything | 12-08 and 12-09 had no fire and nobody was told. 96 h of delay on three items, one critical. The alarm patch is written and not applied |
| Reader pool | Last rung for walled pages. Empty since 12-24 | Failed feeds rose from 5 to 10. No core item was lost to it that I can show |
| cisa.gov KEV file | First for 7 of 39 critical or high finds. `fetch_source.py:291` has one URL | Low effect. EUVD, CERTs and the CVE stream, which reads the GitHub copy (`tools/vuln_sources.py:33`), overlap |

- By product name in feed titles, 18 of 36 critical or high finds showed in two or more feeds, 12 in one, 6 in none **[M]**. This is a lower bound, because KEV, EUVD, page watches and backlog are not in it.
- **A second engine works from the container.** Bing News RSS answered 200. Eight general queries showed 3 of the 7 finds above (Axpo, Vaudoise, RailAway) **[M]**. It is a partial fallback. I ran it today, not on the days of the events.

## Findings, by effect on a reader

1. **Critical and high items are found and then dropped.** 53% of all delay hours, all 3 core misses, plus PaperCut and Abacus. Yesterday's review saw the pattern from inside the store. The outside set confirms it and adds incidents.
2. **The shipped fix catches about half.** I replayed the v4.157 gate warning (`_generic_critical_drops` in `tools/check_run.py`) on the old drop lines **[M]**. Of the 9 core items dropped first or still missing, it warns at the first drop for 5: FortiWeb, NetScaler, Ivanti, Exchange, Xen Orchestra. It warns only at a later drop for ServiceNow and Keycloak. It is silent for Samba and XWiki. "Same reasoning as Xen Orchestra" and "without exploitation or a public exploit" pass. Incidents are outside it. It also runs after the entries are written.
3. **A missed day is silent.** 15% of the delay hours.
4. **Local Swiss incidents rest on one search engine** that has already failed once for a whole fire.
5. **The schedule is not the problem** for an office-hours reader.

## Proposals

### P1. Judge the drop when it is made
- **What is:** the drop warning runs in the final gate and accepts reasons that name nothing.
- **Change:** run the same check in Phase 2, before writing. Three phrases stop counting as reasons: an earlier drop, "same as" another item, and "no known deployment here". An item the home CERT published, or an incident at a supplier of home public bodies, needs the failing PD-11 clause named.
- **Replaces:** the late gate warning for this class, and repeated drop lines for one item.
- **Alternative:** publish every critical flaw a CERT lists. ADR 0028 rejects a score rule, and I agree.
- **Cost:** no new fetches. If all 6 Swiss NCSC advisories without an entry in the two weeks had passed, that is 3 a week, about $10 a week by the fit.
- **Could break:** more marginal entries.
- **Test:** replay the 16 drop lines I used. Then count first drops in four weeks with `fire_review.py`.

### P2. Keep one fire at 03:55. Decide the watch by who reads at night
- **What is:** an optional patch commits leads that no agent takes up before the next fire.
- **Change:** do not apply it to gain speed. If the reader has a night duty, a signal starts a small fire instead, for exploited flaws only.
- **Replaces:** the CVE watch patch.
- **Cost:** none for office hours. About 11% more for the signal fire, plus a lock against overlap.
- **Could break:** two fires on one window.
- **Test:** one started fire on one KEV addition. Measure signal to live, and dollars.

### P3. Apply the fire-watch patch
- **Replaces:** the operator noticing by chance. It is already written (`docs/operator-patches.md` item 2).
- **Cost:** a read-only job every six hours, no tokens. It may send a mail too many.
- **Test:** a manual run with a threshold of 1 hour must turn red.

### P4. A second engine behind `news-search`
- **Change:** ask Bing News RSS when Google fails for a language.
- **Replaces:** the third Google retry and the WebSearch fallback for local press.
- **Cost:** about 30 lines and a test. No tokens. Bing's date filter and terms of use are not checked.
- **Could break:** more off-topic lines. The 45-line cap holds them.
- **Test:** block Google in a replay of one S4 slice and compare the lines.

## Questions to the operator

1. Does anyone act on a finding between 18:00 and 07:00 Swiss time? If not, keep the daily fire. If yes, the signal fire is worth about 11% more.
2. The 14 old CVEs that KEV added on 12-16 include a Zyxel firewall, Grafana, Tomcat and Liferay. They were dropped because nobody reported use "against European public bodies". PD-11 (b) lists "exploited in the wild" and asks for no region. Should such a batch get one short entry?

## Not tested

- Recall for incidents. I have two web searches and one news list, no full outside list.
- Whether the rules of v4.157 to v4.162 change decisions. One or two fires have run on them.
- Reads per source class in dollars. `usage.json` does not split them.
- The first-signal time is the CVE record for most items. The vendor may have been earlier, so latency is a lower bound.
- The core bar is one person's judgment. Moving PaperCut, PHP and Node.js into it gives 33 of 39 with an entry for the December bulletin items (85%).
