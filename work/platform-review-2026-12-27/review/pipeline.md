# Pipeline facts for the build session (read-only, 2026-12-27)

Base: `/home/user/ctipilot`, HEAD `6d3ae9145` (2026-12-27 08:21Z), branch `claude/loving-gauss-q4tig1`. All paths are relative to the repository unless they start with `/`.
**The clone is shallow:** 64 commits, the oldest from 2026-12-16 06:16Z. Every count from `git log` covers 2026-12-16 to 12-27 only.
**Network:** `tools/fire_review.py` asks the public CVE API for timestamps (`tools/fire_review.py:271`). I ran it at least six times in scratch clones without `--no-cve-records`, so CVE ids went to that API (36 calls a run for `--since 2026-12-20`, at most 150 for a longer range). That broke the "no network" order. Nothing else I ran is known to have used the network.

## T1. Danfoss

**The false entry:** `entries/2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce.md` (high, `updated_at` 2026-11-26).

| Line | Says today | Is |
|---|---|---|
| :107 `actions[0]` | "Upgrade every Danfoss AK-SM 800A … to firmware R4.3.1 or later … the upgrade does not close the unauthenticated stack overflow CVE-2026-129713, which no released firmware, 5.4.0 included, fixes" | 5.5.2 fixes it |
| :156 takeaway | "no released firmware, 5.4.0 included, closes the unauthenticated stack overflow CVE-2026-129713" | same |
| :27-54 `cves[]` | CVE-2025-41450, -41451, -41452. No row for CVE-2026-129713 | gap, noted in `docs/audits/2026-12-25-platform-review.md:525` |
| :136-144, :162-164 | the 2026-11-29 correction ("until 5.5.x") | history, stays as written |

**The right fact is already in the store:** `entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md:512` quotes Danfoss: "This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2." Row at :29: "software 5.5.2 (DSA-2026-12-01, revised 2026-12-22)". Both entries cite DSA-2026-12-01.

**What the correction needs:** type `correction`, not `internal` (a task of a high entry changes), `fields` with `actions` and `body`, target 5.5.2 in :107 and :156. Useful too: a `cves[]` row for CVE-2026-129713 with `fixed`, and the source date (:76-79 still says 2026-11-20). **No change line:** the entry is over 30 days old and `tools/entry_record.py:681-689` refuses one. `affected_products` (:26) and tags (:21) are right.

**Why the watch missed it. The premise is only half right:** the page was watched and the change was reported. `work/2026-12-23T0355Z-intel/revisions.json` and `slice.S1.md:537-540` of that fire list DSA-2026-12-01 as changed ("fixed in … 5.5.2"), but name only the October entry. The fire updated that one. Nobody was told that the August entry cites the same page.

The line that drops it, `tools/revision_watch.py:504-509`:
```python
active = act >= cutoff
if not active and not standing_negative(fm):
    continue
```
The last activity was 2026-11-26, the cutoff of 14 days on 12-23 was 12-09. `standing_negative` (:472-479) reads only `cves[].status` for `no-patch`, and this entry has no row for the flaw.

**How a page is chosen** (`watched_pages`, :482-534). One of:
- its URL matches `LIVING_RE` (`tools/claim_ledger.py:939-947`) or `WATCH_RE` (`revision_watch.py:395-409`) and an entry cites it that was active in the last 14 days (longer after a pause) or has a `no-patch` CVE of any age
- it is a first-party page of an active incident entry
- it is on the vendor's own host and an active critical or high entry cites it

**Smallest change:** at the end of `watched_pages`, a second pass over all entries adds the id of every entry that cites a URL already in `pages`. It costs no extra page read. `render` (:967-971) already prints several entries per page. Today it would add 17 entries (2 critical, 6 high, 9 notable). Test file: `tools/test_revision_watch.py`.
The 8 critical and high: 2026-05-15 nginx CVE-2026-42945, 2026-07-30 Cisco FMC CVE-2026-20316, 2026-08-28 Copeland XWEB Pro, 2026-08-28 Danfoss, 2026-09-17 Cisco ISE CVE-2026-76460, 2026-10-24 node2shell brotli, 2026-11-20 vCenter CVE-2026-123890, 2026-12-11 IIS CVE-2026-105519.

**Limit of that change:** 426 of 486 critical and high entries stay outside the watch (33 of 43 critical, 393 of 443 high, 238 native and 188 migrated). 237 of the 426 cite a page that matches the patterns. 52 native ones use negative fix wording ("unpatched", "no fix"). Own script, 2026-12-27 09:00Z, 400 pages watched.
**Second cause on record:** `docs/audits/2026-12-20-quality-audit.md:201`: "the pages were reported re-rendered on every fire from 12-14 to 12-17 and so never compared".

## T2. Drop check (Apinizer)

`tools/check_run.py:7129-7162` `_unauthenticated_criticals`. The condition (:7158-7160) asks for `PR:N` in the vector or a word like "unauthenticated", "pre-auth", "without authentication" (`_UNAUTH_RE`, :7101). It never reads the field `auth: "none"`.

`work/2026-12-27T0355Z-intel/findings.S1.yaml:77-79` holds CVE-2026-160191 (9.8), -160190 (9.4) and -160189 (9.1), each with `vector: "network"`, `auth: "none"`. The summary (:62) says "network-reachable without privileges or user interaction", which the pattern does not know. `borderline_reason` (:89) says "Unauthenticated authentication bypass of an edge product", which the check does not read.
Drop texts: `work/2026-12-27T0355Z-intel/triage.json:12` and `runs/2026-12-27/2026-12-27T0355Z-intel.md:992`.

`python3 tools/check_run.py 2026-12-27T0355Z-intel --drops` prints today: "17 drop(s) read, 0 questioned, 0 without a reason".

**Fix, tested in memory:** beside the `PR:N` test add `or re.match(r"(?:none|no\b)", str(row.get("auth") or "").strip(), re.I)`. Both drop texts then raise the question for CVE-2026-160191 (CVSS 9.8). **Not done:** a replay over other fires to count new false questions.
Neighbouring tests: `tools/test_check_run.py:1160`, 1461, 2159, 2179, 2195, 2202. Related code: `drop_problems` :7307-7346, `check_drop_reasons` (a WARN) :7452-7470.
**Also:** the triage text says the sources "state no anonymous path to admin control", which contradicts the findings file. The first verifier pass corrected the note in the run record (`verification.iter1.s1.md:22-23` of that fire), the drop stayed.

## T3. A fix logged as applied that was not (Rocket)

- Log: `work/2026-12-26T0355Z-intel/remediation.iter1.txt:22`: `22 | applied | revision | names the 22 December update`. The agent writes it by hand in the format of `prompts/cti-run.md:833`. It holds **neither the old nor the new sentence**.
- Caught one iteration later, `iter2.record.json:39`: "but the text names no date". Then fixed. **The published entry is right:** `entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md:68` reads "In its update of 12/22/2026, Rocket Software says…".
- Same class before: `retros/2026-12-24/2026-12-24T0355Z-intel.md:408`. Its suggestion R3 (:282-293) asks for this print. It was deferred in `retros/dispositions/platform-review-k7x2.yaml` (about :731-739): "Reopen if a verifier again finds a fix logged applied that was not made". That condition is met, so R3 is to be decided as adopted.

**Where it belongs:** `delta_lines` in `tools/claim_ledger.py:2405-2422`, which writes the lines under `## Deltas` of the verifier brief (:2522-2533). `locate()` (:2644-2696, gives `path:line § where`) and `_quoted` (:2699) exist and are used by `findings_text` (:2709-2734).
**Data at hand:** finding number, code, class, entry, the quoted old text (`url_or_quote`), often `claim_id`, and the old sentence from `claims.iterN.yaml` (`_snapshot_claims`, :1774).
**A mechanical signal is possible:** an `applied` fix whose `claim_id` is still in the new ledger, or whose old text can still be located, was not made. It should also print to the main agent before the next spawn (order in `prompts/cti-run.md:801`: remediation file, gate, ledger).
Other readers of the log: `tools/run_record.py:1212-1290`, `tools/fire_review.py:210`, `claim_ledger.py:1705-1741` and :2376-2397. Tests: `tools/test_claim_ledger.py:1163`, :1482, `tools/test_run_record.py:235`.

## T4. July to September entries nobody read claim by claim

`python3 tools/legacy_review.py --unaudited --stats`: 96 open, 16 of them without any audit verdict.

| Month | Critical | High |
|---|---|---|
| July | 1 | 25 |
| August | 1 | 54 |
| September | 1 | 14 |

Critical: `2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited`, `2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited`, `2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce`.
The other 80 have an old verdict on the whole entry: 66 clean, 13 imprecision, 1 read.

- **Rule of the queue:** `tools/legacy_review.py:144-150`. Rows in `state/legacy_review.json`, but "answered" is also read from `work/*-audit/truth-*.ledger.yaml` (:89, :114), see D1.
- **How the audit works it:** `prompts/quality-audit.md:102`, 15 entries per audit in one extra truth pass, then `--unaudited --done "$RUN_ID"`. No audit has run since the queue was built. At that pace it takes about seven weeks (ADR 0037).
- **Size:** 3,158 claims (mean 33, max 106) on 323 distinct cited pages.
- **Measured cost:** six truth passes on 2026-12-20 read 89 entries and 3,636 claim rows at 7 to 12 USD each, 35 to 55 minutes in parallel (`retros/2026-12-20/2026-12-20T1406Z-audit.md:435,455,459`).
- **Estimate for all 96:** 5 to 7 passes, about 50 to 85 USD, plus the records and the closing verifier loop over the changed claims (24 verifier shards cost about 48 USD on 12-20).
- **"16 of the last 17":** `docs/audits/2026-12-20-quality-audit.md:22,25,196`. Two of the 16 findings were later declined (Gambit, Zimbra). The 17 carried 5 of the 9 factual errors of that week.
- Corrections on these entries take no change line, so nothing returns to the feed.

## D1. `work/` kept for 14 days

`du -sh work`: 719M. Tracked: 672.7 MB in 28,548 files, 307 folders. By month in MB: May 5.6, June 9.7, July 33.7, August 64.1, September 46.5, October 178.2, November 142.7, December 165.9. The weeks W20 to W26 hold 2.0, the non-dated folders about 24.
Dated folders before 2026-12-13: 277 folders, 544.5 MB, 22,711 files. After the prune 138 MB stay. **The git history does not shrink.**
**No prune tool and no retention rule found.** ADR 0022 says each fire's reasoning is committed so that a later audit can rebuild it. A new record has to amend it.

**Tested on two scratch clones, full against pruned:**

| Reader | After the prune |
|---|---|
| `check_run.py --all` | identical: 37 pass, 0 warn, 0 fail, 30 acknowledged |
| `legacy_review.py --unaudited --stats` | 96 becomes 98 open, "without any verdict" 16 becomes 97 |
| `run_summary.py --error-rate-since 2026-11-01` | the six audits 11-01 to 12-06 become "n/a" |
| `fire_review.py`, `retro.py digest --since 2026-12-01` | lose the deleted fires and their costs. Since 12-20: no difference |
| `revision_watch.prior_snapshots` (:600-618) | 55 of 400 pages have their newest snapshot only in an older folder. They would be seeded anew **without a message, so one revision in between is lost** |
| `claim_ledger.readings` (:335-344) | claims read as correct twice: 1,125 becomes 1,016 of 2,502, so verifiers re-read more |
| `--unconfirmed-since`, `--over-budget-since`, `window_review.py`, `--settled-rate`, `cadence.py` | same |
| `build_prior_coverage.py`, `site/build.py` | read no old folder |

**Keep in `state/` before the first prune:** the newest watch snapshot per page, the answered entries of the audits (into `state/legacy_review.json`), the error rate per audit, the readings of settled claims.
**Longer memories to check when building:** `tools/threat_model.py:67-68` `SEARCH_MEMORY_DAYS = 21`, `ASKED_MEMORY_DAYS = 100`. Both read `work/` folders (:162, :191), so 14 days cut them short: a name searched or a question asked 15 days ago counts as never asked. The layer is new since 2026-12-25, so nothing is lost today.
**Links into `work/`:** `docs/operator-patches.md:9` links `work/platform-review-2026-12-25/` on the public site. ADRs 0037, 0042, 0043, 0053 and 0060 name `work/platform-review-*` as text.
**To settle:** the rule for folders without a date, and a pause (`cadence.stretch_days`) must stretch the 14 days.

## D2. Outages without an attacker

**No text excludes them by name.** `config/org-profile.yaml` has `scope_exclusions: []`. They fall out through:
- `prompts/cti-run.md:91` PD-11(c) and :96 (incident with a nexus and a transferable lesson), :624 (incident floor, `routine`, two sentences), :635 (ATT&CK)
- `.claude/agents/cti-verification.md:177` (F16)
- `docs/pipeline.md:317`, :417, :1809-1811

**The gate blocks an honest entry:** `tools/check_run.py:4573` requires techniques for `incident`, and :4771-4776 FAILs an empty `techniques[]`. The only exception (:4591-4604) is a `routine` incident in the home region and sector, and it WARNs above 120 words (:4759-4766).
`policy` may map nothing, but `site/taxonomy.yaml` defines it as a regulatory action. No tag for outage or availability exists. Kinds: `site/content_model.py:48-55`.

**Asked in 11 audits**, first `docs/audits/2026-10-11-quality-audit.md:443`: "**Non-adversarial items.** Decide whether resilience incidents without an adversary (DENIC's DNSSEC outage) stay in scope. If they do, add a kind, or a rule exempting them from ATT&CK mapping; `policy` is a stopgap." Last: `docs/audits/2026-12-20-quality-audit.md:195`.
**Precedent:** `entries/2026-05-09/denic-de-dnssec-outage-faulty-key-rollover-3-5-h-disruption.md` (`kind: policy`, `techniques: []`).
**Dropped since November as no attack:** `runs/2026-11-13/2026-11-13T0256Z-intel.md:1088`, 11-14:550, 11-15:470, 11-17:472, 11-18:581 (Microsoft 365), 12-19:1265 (Erding), 12-19:1277 (Schaffhausen 112/117/118), 12-22:1112 (HUG Geneva), 12-27:997 (Blackboard).
**To decide when building:** a kind of its own or an `incident` with a marker, and a size bar, so that not every short outage gets an entry.

## D3. Past entries are not trimmed

**The rule to remove:** `prompts/quality-audit.md:153` item 5, from "**Over the budget:**" to "No other entry is shortened". Its reason: ADR 0043 ("The audit shortens critical and high entries of its week that exceed 1.5 times a bound, by cuts alone: at most 10 an audit"), so a new record is needed.
**Text and code that support it:** `prompts/quality-audit.md:147`, `prompts/cti-run.md:575` ("a length-only trim"), `tools/run_summary.py:830-838` (`--over-budget-since`), `tools/check_run.py:6542-6559` and :6604-6615 (`trim`, `word_budget.TRIM_FACTOR`), `docs/pipeline.md:1724`, `CLAUDE.md:43`, `.claude/memory/operator-directive-2026-12-25-feed-and-vulnerabilities.md:11`, and the watch item in `docs/audits/2026-12-20-quality-audit.md:203` (Zammad, eMudhra, AhsayCBS: "each trimmed by a record").
**Also cut in corrections:** the 12-20 audit removed background sentences to meet a bound (`docs/audits/2026-12-20-quality-audit.md:85`). The new wording should forbid that too.
**Stays:** the budget for new entries (`tools/check_run.py:7626`, `docs/pipeline.md:630-660`), which only notes and warns.

## D4. What returns to the feed

| Record | Returns today when | Age limit |
|---|---|---|
| `update` (ADR 0042) | it has a change line. Required on: newly exploited, priority raised, first fix, new action. Allowed for `affected` and `check` on critical, high and home-region entries (`tools/entry_record.py:603-668`) | **none** |
| `correction` (ADR 0060) | critical or high, and a task or the priority changed. The line is then required | 30 days (`CORRECTION_RETURN_DAYS`, `tools/entry_record.py:678`) |
| `improvement`, internal | never | |

Code: `site/content_model.py:895-913`. Prompt: `prompts/cti-run.md` § Updating an existing entry, step 3a. Quiet updates show in the entry's history, in the closed list under the feed and on `/changes/`.

**Counted** (own script, 2026-12-27 09:00Z, with the site's own rule `reader_view.change_of`). Change lines exist only since 2026-12-26: 7 records, all updates. For older records the site derives the kind from the text, so the kinds are the site's reading:

| Returning updates, last 60 days | Entry at most 30 days old | Older |
|---|---|---|
| action | 146 | 35 |
| priority | 20 | 9 |
| fix | 7 | 2 |
| exploited | 1 | 2 |
| affected | 1 | 0 |
| no kind (exploitation or proof of concept, from text) | 10 | 3 |
| **Total 236** | **185** | **51** |

Quiet updates in the same 60 days: 115 (94 on younger, 21 on older entries). Corrections: 73 reader-facing, none has a change line. Last 14 days: 66 returned (51 younger, 15 older), 40 quiet.

The two older entries with a real change line are both **newly exploited flaws**: Forminator (128 days old) and Elementor Pro (119 days), 2026-12-26.
**So only a limit on updates would be new.** A plain 30-day cut would hide these two. The operator's sentence "If something critically changes or if there is an impact on the defender" reads as the exception. The build session needs one clear rule, for example: older than 30 days returns only on `exploited`, `priority` or a withdrawn fix.

## D5. Fires that change tools

**Allowed today:** `CLAUDE.md:133` ("full authority to modify `prompts/`, `docs/` … `.claude/agents/` … and `tools/`"), `prompts/cti-run.md:953` ("An intel fire uses it where the fire itself needed the change … and leaves every other improvement to the quality audit as a retrospective suggestion"). Process with a real check: `prompts/cti-run.md:984`. ADR 0038 rejects blocking such commits. `CLAUDE.md:133` does not name `site/` as a whole (only `site/taxonomy.yaml`) nor `.claude/hooks/`.
**Made visible:** `tools/publish_run.py:314-321` (`PLATFORM_PATHS`) prints the platform files of the commit (:587).

**Is there a review step in the audit? Only in part.** `prompts/quality-audit.md:155` item 7 checks for each shipped fix "by an audit, a fire or an interactive session" that the behaviour changed. It finds them through `prompts/CHANGELOG.md` and the reviews. A tool change needs no version bump, so it can stand in neither. No step reads the diff of tools changed by fires. Item 14 (:164) reads the retrospectives.

**`git log` with the commit title is not enough.** Fire commits read `run: <run-id>`. In the shallow range 11 intel fires ran, and **no** `run:` commit touched `tools/`, `prompts/`, `.claude/` or `site/`. But one fire (2026-12-25) made two commits of its own under other titles:
- `1329d084a` "tools: fetch_source reads MSRC advisory (ADV) pages through the MSRC API" (`tools/fetch_source.py`, 2 lines)
- `b896c4219` "retro: record the publish race…" (a memory file)

They carry the same `Claude-Session:` trailer as the fire's `run:` commit. That trailer is the reliable key: take the session of each `run: …-intel` commit and list all commits of that session under `PLATFORM_PATHS`.
Other sessions made 21 of the 23 commits on these paths in that range (reviews and versions v4.144 to v4.163, the audit).
**30 days: not countable in this clone.** On record: "11 of 83 intel runs since 10-01 changed a tool or a hook" (`docs/adr/0059-…`, `docs/audits/2026-12-26-architecture-challenge.md:153`).
**The audit needs the full range:** its clone may be shallow too, so `git fetch --shallow-since=<last audit>` first.

## D6. Notifications

**What exists** (since v4.163): `publish_run.py live` prints a text for each critical finding the run published or raised and writes it as `owed` into `publish_notifications` (`tools/publish_run.py:726-760`). The agent is told to send it with the `PushNotification` tool and to record it with `notified` (`prompts/cti-run.md:926-932`). ADR 0014 sets the two cases, ADR 0057 the record. The repository has no code that sends anything.

**Is a push ever sent? Not found.** No run record has the key `publish_notifications` (0 of 310). Of the 17 records since 2026-12-13 only `2026-12-27T0355Z-intel` ran on v4.163, and it had no critical finding. ADR 0057: no record names a sent message "for 32 critical findings since 2026-09-01. Whether they were sent is unknown."
Due in the last 14 days by today's rule (`critical_news`): 7. 12-16 vCenter VMSA-2026-0011 (raised), 12-17 FortiWeb CVE-2026-142383 (raised), Cisco ASA/FTD CVE-2026-131524, Barracuda ESG CVE-2026-151754, 12-18 PingAM CVE-2026-133146, 12-25 PaperCut and SEPPmail GINA.

**Texts that promise a message and need new wording:**
- `CLAUDE.md:81-83` ("go to the operator's phone and inbox")
- `docs/pipeline.md:410-414` ("the run notifies the operator") and :428-432 ("The agent sends it"), :1267-1269, :1331-1335
- `docs/architecture.md:210`, :219, :394 ("Notify the operator of a new critical finding")
- `prompts/cti-run.md:616`, :926-932, `tools/publish_run.py:744`
- ADR 0014 and 0057 stay as written. A new record says that the channel is not in use yet

If the step stays as it is, the first critical finding leaves `owed` or `failed`, and `check_run.py --all` warns on an `owed` row after a day (`tools/check_run.py:6324-6351`). Either pause the step or accept `failed`.
`README.md:42` and `site/build.py:5779` ("Notification-hook surface") describe `data/alerts.json`, which others poll. That is true, only the word is misleading.
**One real alarm exists now:** `.github/workflows/fire-watch.yml` (added 2026-12-27, `ce6c9e68c`). GitHub mails a red run when no fire landed for 36 hours.

## D7. Google News

**Where:** `tools/fetch_source.py:5065` `news_search`, the address at :5082 (`https://news.google.com/rss/search?`). `tools/plan_sweep.py:1576` (neighbours) and :1668 (home press) and the watches for threats and suppliers. Prompts: `prompts/cti-run.md:374`, :383, `prompts/research-missions.md`. ADR 0064 keeps it as the only engine. In `sources/sources.json` it is no source of its own, only named in three notes.
Its links are never cited, only used as leads (`tools/fetch_source.py:4988-4992`).

**The question, verbatim:**
- `docs/audits/2026-12-26-platform-review.md:89`: "**Decide on the news feed's terms.** `news-search` uses Google's feed, which says "for personal, non-commercial use" (`impl/T2.md`, "For the operator"). This is not new and nothing was changed."
- `work/platform-review-2026-12-26/impl/T2.md:61`: "solely … within a personal feed reader for personal, non-commercial use. Any other use of the feed is expressly prohibited"
- `docs/adr/0064-incident-press-search-stays-on-one-news-engine.md:23`: "it is for the operator to judge"

The 2026-12-25 platform review asks about other vendors' terms (:532, and row 2 of the table in Wave 6), not about Google.
**Two notes for the record:** the terms say "personal feed reader", which is narrower than "non-commercial". And an organization's own instance is no personal project, so the operator's reason does not cover it. `docs/private-deployment.md:100` names what goes to Google, but not the terms. ADR 0064 names this decision as a reopen condition ("the operator decides against the present feed"). The decision is for it, so a line in `docs/private-deployment.md` and a short record are enough.

## D8. Reader feedback through GitHub issues

- **Issue template:** not found. `.github/` holds only `workflows/`.
- **Feedback link:** only on the 404 page (`site/build.py:15597-15609`, "Did a link on this site bring you here? Please open an issue at …"). No entry page, footer or about page has one. The header, menu and footer link the repository itself (:2100-2104, :2311-2317).
- **Repository address:** `config/branding.yaml:80` `github_repo: "OwlsNightCatch/ctipilot"`, read through `github_repo()` (`site/build.py:958`). It may be empty, then no GitHub link is shown, so a feedback link must handle that.
- **Security reports** go through private reporting (`write_security_txt`, `site/build.py:14255` ff.).
- **To know when building:** a session cannot push files under `.github/workflows/` (`docs/operator-patches.md:5`). `.github/ISSUE_TEMPLATE/` lies outside it. It has no line in `config/fork-manifest.yaml` (only `.github/workflows/` at :159 and `instance-*` at :115), and the gate asks for a line per path (`tools/fork_sync.py:833`), so it needs one. Whether issues are switched on for the repository: not checked (network).
- **Who reads the issues:** no prompt or tool reads them. The routine container ships no `gh` (`CLAUDE.md`). An issue is text by anybody, so ADR 0038 (content is data) applies.

## Stale documents found on the way

The operator applied four items on 2026-12-27 (`git log -- .github`): fire watch `ce6c9e68c`, removal of the weekly source check `9bf1d0462`, workflow patch `5679ed8e1`, CVE watch `bff387747`.
- `docs/operator-patches.md:13-20` still lists items 1, 2, 3 and 6 as open, and :11 says "Item 2 is still open"
- `docs/architecture.md:330` and `docs/operating.md:23`, :243 still describe `source-health.yml`
- Item 7 (rule for `main`): only `auto-merge-claude.yml` and `cve-watch.yml` still push to `main`

## Open decisions

**Settled by the decisions of today:** `work/` (row 7), feedback (row 8), Google's terms, outages, trimming, unattended tool changes (question 4, second half).

**Still open, verbatim.** `docs/audits/2026-12-25-platform-review.md`, table of Wave 6 (:634-644, it replaces all earlier lists):
1. :634 "May a private instance keep product versions in its profile?"
2. :635 "Vendor terms: may advisories of Microsoft, Cisco, Fortinet, Broadcom and Citrix, or the OpenCVE knowledge base, feed the public site?" (now more urgent: the operator wants Microsoft, ENISA and GitHub in the stream)
3. :636 "Do you want to run an OpenCVE instance of your own?"
4. :637 "Deadlines: the table of CISA, or your own classes?"
5. :638 "A phone message for a row that is affected, exposed and exploited and has no entry?" (waits for notifications)
6. :639 "May build numbers of Microsoft's update guide settle the Windows rows of the list to confirm?"
7. :642 "Do verifier passes stay outside the audit's cap of 20 spawns?"
8. :643 "A second daily fire?"
9. :644 "May the site keep a page for every CVE that was ever a lead?" (touches the merged Vulnerability view and the size of the site)

`docs/audits/2026-12-26-architecture-challenge.md` § 7 (questions 1 to 3 were answered, see `docs/audits/2026-12-26-platform-review.md:61-67`):

10. :279 "Should `main` get a rule that refuses direct pushes, as two documents already say?"
11. :280 "Does anyone act between 18:00 and 07:00 Swiss time?" and "Should an instance be able to send a critical finding to an on-call channel by webhook"
12. :281 "Is a truthful label a filter? This waits for the first instance."
13. :282 "Keep the code in data and exports and take it off the reader's first line, or keep it?"
14. :283 "Who owns `prompts/research-missions.md`?" … "Is it a requirement or a prompt?"
15. :284 "Old flaws that KEV adds in a batch." … "One short entry for such a batch, or the drop?"

`docs/audits/2026-12-26-platform-review.md` § 5:

16. :86 "**Decide on the rule for `main`.**" (same as 10)
17. :90 "**If an OpenCTI or MISP consumer polls only `recent.json`,** import `bundle.json` once." (an action, only if such a consumer exists)

Also open as actions: the reader key (announced by the operator) and the two old branches (`docs/operator-patches.md` items 4 and 5).
**New question from D4:** does the 30-day limit also hold back an update on an older entry whose flaw is newly exploited?
